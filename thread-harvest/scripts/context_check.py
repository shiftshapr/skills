#!/usr/bin/env python3
"""thread-harvest: how full is this thread, and is it time to say so?

Two ways to run it:

  hook mode (default): a UserPromptSubmit hook. Reads the hook's JSON on stdin, measures
    the session's transcript, and prints one [thread-harvest] line the first time a
    threshold is crossed. Prints nothing otherwise. Never fails the prompt: any error
    exits 0 silently.

  --report [--session ID | --transcript PATH]: prints the numbers for the check mode of
    the skill. With neither option it takes the most recently written transcript.

Reads only. The one thing it writes is a small state file per session, so that each
threshold speaks once.
"""
import glob
import json
import os
import sys
import time

SOFT = int(os.environ.get("THREAD_HARVEST_SOFT", "200000"))
HARD = int(os.environ.get("THREAD_HARVEST_HARD", "350000"))
PROJECTS = os.path.expanduser("~/.claude/projects")
STATE_DIR = os.path.expanduser("~/.claude/cache/thread-harvest")


def measure(path):
    """Tokens carried by the last main-thread turn, compaction count, first timestamp."""
    tokens = 0
    compactions = 0
    first_ts = None
    turns = 0
    entrypoint = None
    with open(path, errors="replace") as fh:
        for line in fh:
            if ('"usage"' not in line and "compact_boundary" not in line
                    and first_ts and entrypoint):
                continue
            try:
                d = json.loads(line)
            except ValueError:
                continue
            if first_ts is None and d.get("timestamp"):
                first_ts = d["timestamp"]
            if entrypoint is None and d.get("entrypoint"):
                entrypoint = d["entrypoint"]
            if d.get("type") == "system" and d.get("subtype") == "compact_boundary":
                compactions += 1
                continue
            if d.get("type") != "assistant" or d.get("isSidechain"):
                continue
            msg = d.get("message")
            usage = msg.get("usage") if isinstance(msg, dict) else None
            if not isinstance(usage, dict):
                continue
            total = sum(
                int(usage.get(k) or 0)
                for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")
            )
            if total:
                tokens = total
                turns += 1
    return {"tokens": tokens, "compactions": compactions, "first_ts": first_ts, "turns": turns,
            "entrypoint": entrypoint}


def find_transcript(session=None):
    if session:
        hits = glob.glob(os.path.join(PROJECTS, "*", session + ".jsonl"))
        return hits[0] if hits else None
    files = glob.glob(os.path.join(PROJECTS, "*", "*.jsonl"))
    return max(files, key=os.path.getmtime) if files else None


def age(first_ts):
    if not first_ts:
        return "unknown"
    try:
        t = time.mktime(time.strptime(first_ts[:19], "%Y-%m-%dT%H:%M:%S")) - time.timezone
    except ValueError:
        return "unknown"
    hours = max(0, (time.time() - t) / 3600)
    return "%.0f h" % hours if hours < 48 else "%.0f days" % (hours / 24)


def report(argv):
    path = None
    if "--transcript" in argv:
        path = argv[argv.index("--transcript") + 1]
    elif "--session" in argv:
        path = find_transcript(argv[argv.index("--session") + 1])
    else:
        path = find_transcript()
    if not path or not os.path.exists(path):
        print("no transcript found")
        return 1
    m = measure(path)
    print("transcript: %s" % os.path.basename(path))
    print("context carried by the last turn: %dk tokens (soft %dk, hard %dk)"
          % (m["tokens"] // 1000, SOFT // 1000, HARD // 1000))
    print("compactions so far: %d" % m["compactions"])
    print("assistant turns: %d, thread age: %s" % (m["turns"], age(m["first_ts"])))
    return 0


def hook():
    data = json.load(sys.stdin)
    path = data.get("transcript_path")
    session = data.get("session_id") or "unknown"
    if not path or not os.path.exists(path):
        return
    m = measure(path)
    # Unattended runs (scheduled jobs, scripts: entrypoint sdk-cli, sdk-py, ...) have no one
    # to answer the question, so they get no note.
    if (m["entrypoint"] or "").startswith("sdk"):
        return
    os.makedirs(STATE_DIR, exist_ok=True)
    state_path = os.path.join(STATE_DIR, os.path.basename(session) + ".json")
    try:
        with open(state_path) as fh:
            state = json.load(fh)
    except (OSError, ValueError):
        state = {}
    said = state.get("level", 0)
    seen_compactions = state.get("compactions", 0)

    level = 2 if m["tokens"] >= HARD else 1 if m["tokens"] >= SOFT else 0
    note = None
    if m["compactions"] > seen_compactions:
        note = ("this thread has now been compacted %d time(s); earlier detail is only a summary."
                % m["compactions"])
        # A compaction empties the context, so let the thresholds speak again later.
        # On the first look at an old thread, count the current level as said, so it
        # gets one note, not two on consecutive turns.
        said = level if not state else 0
    elif level > said:
        note = ("this thread is carrying about %dk tokens of context%s."
                % (m["tokens"] // 1000, " and is past the hard mark" if level == 2 else ""))
        said = level
    with open(state_path, "w") as fh:
        json.dump({"level": said, "compactions": m["compactions"]}, fh)
    if note:
        print("[thread-harvest] " + note + " Do what the user just asked first. Then, at the end "
              "of your reply, run the thread-harvest skill's quick check and tell them in two or "
              "three lines whether to keep going or harvest and move to a new thread. If their "
              "message says they are finished with this thread, offer the full harvest. Say it "
              "once; do not repeat it on later turns.")


if __name__ == "__main__":
    if "--report" in sys.argv:
        sys.exit(report(sys.argv))
    try:
        hook()
    except Exception:
        pass
    sys.exit(0)
