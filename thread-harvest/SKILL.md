---
name: thread-harvest
description: Close out a thread properly - mine it for learnings and save each one where a future session will find it, spot the makings of a new skill or a fix to an existing one, clean up what the thread left behind, and write a handoff if the work continues. Also the quick "should we move to a new thread?" check. Use when the owner says they are done with a thread ("that's it", "we're done here", "wrap up", "closing this", "anything left?", "what did we learn", "harvest this"), when they ask whether to start a new thread, when a [thread-harvest] context note arrives from the hook, or when they type /thread-harvest (optionally "check" for the quick assessment only).
---

# Thread harvest

A thread ends and takes with it whatever it learned and did not write down, and it leaves
behind whatever it started and did not clear. This skill makes the close the same every
time. "The owner" is the person whose machine and threads these are. Two modes:

- **check**: a one-minute assessment of whether this thread should keep going. Changes nothing.
- **harvest** (the default): leftovers → learnings → skills → handoff → verdict.

Do the checks. Never answer from memory of the conversation: it does not show what
subagents, hooks or other sessions did, and after a compaction it does not show the early
part of the thread at all.

## Check: keep going, or move to a new thread?

Run this when the hook's `[thread-harvest]` note arrives, or when asked. Never interrupt a
task in the middle for it: finish the step in hand, then put the assessment at the end of
the reply.

Get the numbers:

```bash
python3 ~/.claude/skills/thread-harvest/scripts/context_check.py --report --session <session id>
```

The session id is the long id in your scratchpad path; without `--session` the script takes
the most recently written transcript, which may be another session's. It prints the tokens
the last turn carried, how many times the thread was compacted, and its age. For scale (one Mac,
November 2026): a fresh thread starts at 50-95k tokens (tools and memory), and threads
have auto-compacted anywhere from 200k up. Then weigh:

| Points to a new thread | Points to staying |
|---|---|
| The thread has been compacted, and more than once is a strong sign | One task still in flight whose state lives mostly in this thread |
| The topic has changed: the current work builds on little from the early part | The next step leans on details worked out here and not yet written anywhere |
| You have re-read files or re-derived facts already established here | A verification is half done |
| The owner has had to repeat or correct something already settled | The owner said to keep it here |
| A natural seam: a PR merged, a release shipped, a question answered | |

Answer in two or three lines, with one of three verdicts first:

- **Keep going**: say why in one line. Do not raise it again until the next hook note.
- **Finish this, then harvest**: name the piece that should be finished first.
- **Harvest now**: say what the new thread would start with, and offer to run the harvest.

It is the owner's decision. Offer once; if they say keep going, drop it.

If the thread already holds an obvious, strong skill opportunity (see Harvest step 3 for
the bar), add one line: "Worth a skill before the detail is lost: <what>." A compaction
keeps the result and drops the trial and error, which is the part a skill is made of. Do
not review the thread for it here, and do not build anything: check changes nothing. Most
checks have no such line.

## Harvest

### 1. Leftovers: find them, then clear only what is safely yours

First list everything this thread created or changed, from tool results, not recollection.
For each repo it touched (not only the one it started in): `git status --short`, unpushed
commits (`git log @{u}.. --oneline`), `git stash list`, `git worktree list`.

| Look for | Notes |
|---|---|
| Uncommitted or unpushed work | Name repo and branch. Separate this thread's changes from what was there before |
| Files changed outside any git repo (skills, `~/.claude` settings, dotfiles) | List each path. There is no diff to fall back on: say whether a copy of the old version exists and where |
| Worktrees and extra checkouts this thread made | Merged and clean → offer removal. Anything else needs a reason to stay |
| Branches and PRs it opened | State of each: merged, open and waiting on what, or abandoned |
| Processes it started (dev servers, watchers, tunnels, builds) | By pid. Say what each is and whether it is still needed |
| Background agents, linked sessions, scheduled tasks, wakeups, monitors | Still running? Writing anything? |
| Test data on staging or anywhere shared (accounts, posts, rows, drafts, uploads) | By the exact ids this thread created |
| Locks, flags and temporary config (staging lock file, kill switches, env overrides, a permission widened "for now") | Put back, or said out loud |
| Scratchpad and `/tmp` files | Anything the owner still needs moves somewhere durable and they get the path |
| Things published (artifacts, docs, drafts in mail or a publishing tool) | They get the link |
| Promises in your own replies ("I'll", "next", "later", "follow-up") | Done, handed to a queue or a card, or listed as open |

Then sort every item into one of three:

- **Clear now, no question**: only what this thread created, that is local, and that can be
  made again: its own scratch files, its own stopped or idle dev process (kill by pid),
  a merged and clean worktree it made itself.
- **Ask first**: anything shared or not trivially remade: test data on staging, branches,
  stashes, open PRs, drafts, anything on another machine or a server, anything another session might be using.
  Show the exact list and wait for a yes.
- **Leave and name**: anything that was there before this thread. One line, no action.

Hard rules, each one from a real incident:

- Delete by the exact ids or paths this thread created, listed first. Never by pattern.
- Stop processes by pid. Never `pkill` or `killall`.
- Never commit, push, stash or discard to make a tree look clean. Report and offer.
- Nothing on production, DNS, nginx, certificates or secrets is "cleanup".
- When unsure whether something is this thread's, it is not.

### 2. Learnings: mine the thread

Go through the whole thread, including the summary if it was compacted, for:

- **Corrections**: every time the owner redirected you, including quiet ones (an answer that
  ignored your framing, a "no, just...", a repeated instruction).
- **Confirmations**: an approach they approved that was not obvious beforehand.
- **Expensive facts**: anything that took several attempts to find or get working: where
  something lives, which command really works, what an error actually meant.
- **Surprises**: a doc, memory or assumption that turned out wrong.
- **Decisions and their reasons**: what they chose, and why, when the reason is not in a PR.
- **Skill friction**: a skill that misled you or lacked a step. Note it here; step 3 handles it.

A learning passes only if it would change what a future session does. A record of what was
done is not a learning: commits, PRs and the work queue already hold that.

Each one goes to exactly one place:

| It is | Goes to | Rule |
|---|---|---|
| How the owner wants Claude to work, or a durable fact the repos do not record | Memory (the directory named in the system prompt) | Save without asking; name each in the report. Update the existing file if there is one. Record the why and how to apply it |
| Logins, access, deploy mechanics | The one file the owner keeps for access notes, if there is one | Put it there, not in memory, so there is one source. Where to find a secret, never the secret |
| A memory or doc this thread proved wrong or out of date | The same file | Fix or delete it now. A wrong note costs more than a missing one |
| A rule for everyone working in a repo, or a doc that was wrong | That repo's `CLAUDE.md` or docs | Propose the exact text and place; write after a yes; it goes in by PR |
| A fix to a skill, or the makings of a new one | Step 3 | Not memory: a memory line about a skill's gap leaves the skill wrong |
| Work still to do | The project's queue (a queue file, an issue, a session card) | Not memory |
| Only mattered here | Nowhere | Say so. Not everything is a learning |

Keep memory usable while you are there: one fact per file, an index line under about 150
characters, status that has gone stale trimmed from the lines you touch. If the index has
grown hard to scan, suggest `consolidate-memory` as a separate pass; do not start it here.

Secrets, keys, mnemonics, passwords and personal identifiers never go into memory, a
handoff or the report. Refer to where they live.

### 3. Skills: one to make, or one to fix?

Look over the same ground once more with a different question: did this thread work out
something that should be a skill, or show that a skill they have is wrong? List what is
installed first (`ls ~/.claude/skills/`, plus the skills listed in the system prompt), so
you do not propose one that exists.

Signs of a **new** skill:

- a procedure of several steps that was worked out by trial and error and that they will
  need again;
- a script written in this thread that would be run again as it is, or nearly;
- a tool or site whose quirks cost real time (what it rejects, what it silently drops,
  the order it needs);
- a rule they stated that only matters during one kind of task, so it would be noise in
  memory the rest of the time.

Signs an **existing** skill needs work:

- it was used here and something in it was wrong, missing or had to be worked around;
- they corrected the approach the skill prescribes;
- a new gotcha was hit while following it.

The bar, all three:

- **It will recur.** They have done this before or said they will again. A one-off, however
  hard, is not a skill.
- **It is more than a memory line can hold.** Steps in order, a script, a table of quirks.
  One fact or one preference goes to memory in step 2.
- **Nothing covers it already.** Not an existing skill (then it is a fix to that skill),
  not memory, not a repo's docs.

"None this time" is the normal answer; most threads have no skill in them. Say it in one
line and move on. A skill proposed at every close stops being read.

For each one that passes, one or two lines to the owner:

> **New: `<name>`**: what it would do. From this thread: the steps, script or quirks it would capture.
> **Fix: `<existing skill>`**: what is wrong or missing, and the change.

If a new skill would go into a shared or public skills repo, say so in the same lines, so
their yes covers that too. Then ask, and build nothing before a yes. This holds for small fixes too, a wrong path or
a missing gotcha included: a skill steers every later session that loads it, and the
harvest runs at the end of a long thread, when a mistaken edit is least likely to be
caught. For a small fix, show the exact before and after so that a yes costs them one word.

After a yes:

- **New skill**: use the `skill-creator` skill if it is there; otherwise write it by hand
  in the shape of their others (plain, short, each rule with its reason, lessons dated). A
  script written in the thread moves into its `scripts/` folder, out of the scratchpad.
- **Where a new skill goes**: if the owner keeps their skills in a git repo (ask once, and
  save the path to memory), into that repo as `<name>/`, on a branch, with a row in its
  README if it has a list, and a pull request; then install the same folder at
  `~/.claude/skills/<name>/` so it works now. A skill that exists only in the installed
  copy is not backed up, not versioned and not shared. With no such repo, it goes in
  `~/.claude/skills/<name>/` only.
  If the repo is public, write it for any reader: no names, accounts, hosts, paths or ids
  of the owner's in the skill; what it needs from the person it asks for on the first run
  and keeps in a settings section or file of its own. If it cannot be made free of
  personal detail, say so and ask whether to keep it installed only.
- **Fix**: edit the skill, and date a new gotcha the way the others are ("2026-11-23: ...").
- **Fixing a shared skill**: if the skill has a folder in the owner's skills repo, the
  installed copy is a separate copy. Make the change in the repo on a branch and open a
  pull request, and update the installed copy to match; never push to its main.
- **Skills that are not theirs** (a symlink into another repo, a clone of someone else's
  skill, anything under `synced/`): do not edit the installed copy, the next update would
  overwrite it. Say where the source is and propose the change there.

If they say not now, and the idea is worth keeping, put it on the project's queue or offer
a session card with what the skill would capture. The detail is in this thread and will
not be anywhere else.

### 4. Handoff, only if the work continues

If something is unfinished, write a brief a fresh session could act on with nothing else:

- the goal, in one sentence;
- what is done **and verified**, and what is done but **not verified**;
- the next step, concretely;
- where things are: repo, branch, PR link, files, ids;
- what was tried and ruled out, so it is not tried again;
- what must not be done without the owner's go.

Offer it as a new-session card when the session tools are there (`start_session`,
initiation `own_initiative`, context `fresh`); otherwise print it in a code block they can
paste. Do not save it as a memory.

### 5. Verdict

First line, bold, one of:

- **Not yet.** A numbered list: what is open, what is lost if the thread closes now, and
  the one action that closes each. After they answer, do them and run the checks again.
- **Safe to close.** One line per check showing it was run, then what was saved and where,
  what was cleared, what was left and named, skill opportunities (or "none"), and the
  handoff if there is one.

"Not yet" whenever: this thread's work is uncommitted or unpushed and they have not said to
leave it; something it started is still running and writes anywhere; shared test data or a
temporary lock or flag is still in place; a promise is neither done nor handed on; a
learning is neither saved nor proposed; a skill opportunity that passed the bar has not
been put to the owner; or a check was not run.

If they want to close anyway, say once exactly what will be lost or left, get a yes to that
list, and stop arguing.

Keep the report short. No recap of the session: the verdict, the lists, the links.

## The hook

`scripts/context_check.py` can run as a `UserPromptSubmit` hook. It reads the session's
transcript, and when the context carried crosses a threshold (default 200k tokens, again
at 350k, and once after each compaction) it adds a one-line `[thread-harvest]` note to the
turn. The note is a prompt to run **check**, not an instruction to stop work. It fires
once per threshold per session, and never in unattended runs (scheduled jobs and scripts,
whose transcripts say `sdk-cli` or another `sdk-` entrypoint). Thresholds: `THREAD_HARVEST_SOFT` and `THREAD_HARVEST_HARD`
(tokens) in the environment.

To turn it on, add this to `~/.claude/settings.json`:

```json
{
  "hooks": {
    "UserPromptSubmit": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "/usr/bin/python3 \"$HOME/.claude/skills/thread-harvest/scripts/context_check.py\"",
            "timeout": 10
          }
        ]
      }
    ]
  }
}
```

The script only reads transcripts under `~/.claude/projects` and writes one small state
file per session in `~/.claude/cache/thread-harvest`. Any error exits 0 silently, so it
never blocks a prompt.

## Credit

The verdict-first close and the "each learning to exactly one place" table follow the
`wrap-up` skill in Vorski-Imagineering/gogogo (MIT).
