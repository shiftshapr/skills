#!/usr/bin/env python3
"""Map text, a file, a URL or a question to the Desirable Properties through a DP map endpoint.

Reads the endpoint and key from the environment, never from arguments:
  DP_MAP_URL  base URL of the service, e.g. https://example.org (the script adds /api/dp/map)
  DP_MAP_KEY  this client's bearer key

Usage:
  dp_map.py --kind text --file notes.md
  dp_map.py --kind question --text "How do we contain agents at runtime?"
  dp_map.py --kind url --text https://example.org/post
  echo "..." | dp_map.py --kind transcript --file -
Options: --title, --source-url, --realm (default dp), --mode map|map_and_propose,
         --max-proposals 0-5, --dp-focus 13,14, --timeout seconds (default 240)

Progress goes to stderr, one line per step. The finished job is printed to stdout as JSON.
Exit codes: 0 complete, 2 unverifiable, 3 not configured, 4 request refused, 5 network error.
Standard library only.
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request

STEP_LABELS = {
    "received": "Request received",
    "read": "Reading the input",
    "search": "Finding candidate properties",
    "think": "Linking and drafting",
    "check": "Checking links and folding near-duplicates",
    "evidence": "Assigning evidence labels",
    "validate": "Validating the result",
}


def fail(code, message):
    print(f"dp-map: {message}", file=sys.stderr)
    sys.exit(code)


def config():
    base = os.environ.get("DP_MAP_URL", "").strip().rstrip("/")
    key = os.environ.get("DP_MAP_KEY", "").strip()
    if not base:
        fail(3, "DP_MAP_URL is not set. Set it to the DP map service's base URL.")
    if not key:
        fail(3, "DP_MAP_KEY is not set. Set it to this client's key.")
    if not base.startswith(("https://", "http://")):
        fail(3, "DP_MAP_URL must start with https://")
    return base, key


def request(method, url, key, body=None, timeout=30):
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
        "Accept": "application/json",
    })
    try:
        with urllib.request.urlopen(req, timeout=timeout) as res:
            return res.status, json.loads(res.read().decode("utf-8") or "{}"), dict(res.headers)
    except urllib.error.HTTPError as err:
        try:
            payload = json.loads(err.read().decode("utf-8") or "{}")
        except ValueError:
            payload = {}
        return err.code, payload, dict(err.headers or {})
    except (urllib.error.URLError, TimeoutError, OSError) as err:
        fail(5, f"could not reach the service ({err})")


def absolute(base, path):
    return path if path.startswith(("http://", "https://")) else f"{base}{path}"


def follow_events(url, key, deadline):
    """Print each step as it finishes. Returns when the stream ends; polling covers any gap."""
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {key}", "Accept": "text/event-stream"})
    seen = set()
    try:
        with urllib.request.urlopen(req, timeout=max(5, deadline - time.time())) as res:
            event, data = None, None
            for raw in res:
                line = raw.decode("utf-8").rstrip("\n")
                if line.startswith("event:"):
                    event = line[6:].strip()
                elif line.startswith("data:"):
                    data = line[5:].strip()
                elif line == "" and event:
                    if event == "step" and data:
                        step = json.loads(data)
                        key_ = (step.get("id"), step.get("status"))
                        if step.get("status") == "done" and key_ not in seen:
                            seen.add(key_)
                            print(f"dp-map: {STEP_LABELS.get(step.get('id'), step.get('id'))} ... done", file=sys.stderr)
                    if event in ("result", "unverifiable"):
                        return
                    event, data = None, None
    except (urllib.error.URLError, TimeoutError, OSError, ValueError):
        return


def main(argv=None):
    p = argparse.ArgumentParser(description="Map input to the Desirable Properties.")
    p.add_argument("--kind", required=True, choices=["text", "url", "transcript", "question"])
    src = p.add_mutually_exclusive_group(required=True)
    src.add_argument("--text", help="the content itself (for --kind url, the URL)")
    src.add_argument("--file", help="a file to read, or - for stdin")
    p.add_argument("--title")
    p.add_argument("--source-url")
    p.add_argument("--realm", default="dp")
    p.add_argument("--mode", default="map_and_propose", choices=["map", "map_and_propose"])
    p.add_argument("--max-proposals", type=int, default=3)
    p.add_argument("--dp-focus", default="")
    p.add_argument("--timeout", type=int, default=240)
    args = p.parse_args(argv)

    base, key = config()
    if args.file:
        content = sys.stdin.read() if args.file == "-" else open(args.file, encoding="utf-8").read()
    else:
        content = args.text
    body = {
        "input": {"kind": args.kind, "content": content},
        "realm": args.realm,
        "mode": args.mode,
        "max_proposals": args.max_proposals,
    }
    if args.title:
        body["input"]["title"] = args.title
    if args.source_url:
        body["input"]["source_url"] = args.source_url
    if args.dp_focus.strip():
        body["dp_focus"] = [x.strip() for x in args.dp_focus.split(",") if x.strip()]

    status, started, headers = request("POST", f"{base}/api/dp/map", key, body)
    if status not in (200, 202):
        retry = headers.get("Retry-After") or headers.get("retry-after")
        extra = f" Try again in {retry} s." if status == 429 and retry else ""
        fail(4, f"request refused ({status}): {started.get('error', 'no detail')}.{extra}")

    deadline = time.time() + args.timeout
    follow_events(absolute(base, started["events_url"]), key, deadline)
    status_url = absolute(base, started["status_url"])
    while True:
        status, job, _ = request("GET", status_url, key)
        if status != 200:
            fail(4, f"could not read the job ({status}): {job.get('error', 'no detail')}")
        if job.get("status") in ("complete", "unverifiable"):
            break
        if time.time() > deadline:
            fail(2, f"no result after {args.timeout} s; treat the mapping as unverifiable (job {started['job_id']})")
        time.sleep(2)

    print(json.dumps(job, indent=2, ensure_ascii=False))
    if job["status"] == "unverifiable":
        print(f"dp-map: unverifiable: {job.get('reason', 'no reason given')}", file=sys.stderr)
        sys.exit(2)
    return 0


if __name__ == "__main__":
    main()
