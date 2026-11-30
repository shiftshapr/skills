---
name: metaweb-topic
description: Explore one metaweb topic (gates, bridges, filters, identity, presence, anything) as a series of community listening sessions, and carry it through to a shared book of principles. Phase A researches the topic against a knowledge base of principles (such as the Meta-Layer Desirable Properties) and against what your own products really do today, then drafts a read-aloud opening statement and slide text in a fixed shape (origin, the digital turn, everyday examples, "who sets yours?", a small grid of kinds, what lies inside, agency first, the dark side, the way through, the design rule, the principles check, a call to build, discussion questions), plus a topic brief with the actors, value flows, threats and a gap analysis. Owner gate. Phase B prepares the session (deck, run sheet for a live assistant, consent) and, after it, harvests the room's answers into proposals, a feature pad or a candidate new principle, and records the topic in the series index. Use when the owner says "explore X as a metaweb topic", "do what we did for gates for X", "opening statement on X", "next topic is X", "gates-style deck for X", "does X deserve its own property", or types /metaweb-topic <topic>.
---

# Metaweb topic exploration

One topic at a time, the same steps every time. Gates was the first one (see `references/gates-example.md`). The point is a shared, plain-language understanding of one building block of the layered web that a community can test against its principles, and then change the book where it falls short.

Two phases and two gates:

- **Phase A, Explore and draft** (always): research, the topic brief, the opening statement and slide text, the discussion questions. Writes only to the topic folder.
- **GATE 1:** the owner reads the statement and the brief and says what to change. Nothing goes into a deck, a pad or any product before this.
- **Phase B, Session and harvest:** deck, run sheet and consent script; after the session, the room's answers become proposals, pad items or a candidate principle.
- **GATE 2:** the owner approves anything public (a pad leaving draft, a proposal submitted, a post, a video).

## Settings

Read `settings.local.md` in this skill's folder first. It holds the owner's details and is never shared. If it is missing, ask once and write it with these sections:

- **Folders:** the topics folder (default `~/metaweb-topics/`, with `INDEX.md`), the principles knowledge base and where its principles, short canon and community submissions live, any earlier writing on these topics.
- **Products:** the repos and services to search for "in practice", and where code, specs and plans live in each (server, client, migrations, spec folders, branches).
- **Language rules:** words to use or avoid, and names that must never appear (stealth projects).
- **Session:** the series name, the live assistant (if any) and its rules, where the transcript comes from, where proposals and pads go, related skills.
- **Topic notes:** the owner's frame for upcoming topics.

## 0. Before starting

1. List the topics folder and read its `INDEX.md`. If the topic was done, open its folder and continue; don't start over.
2. Read `references/gates-example.md`: it sets the shape, the length (about 8 minutes read aloud, 15 slides of statement) and the voice.
3. Read the owner's own words on the topic, from this conversation or the settings' topic notes, and quote them in the brief's "Owner frame" section. The owner's framing leads; research supports it.
4. Apply the language rules from the settings.

## Phase A: Explore and draft

### A1. Research (read, don't recall)
Use the principles knowledge base named in the settings (pull it first):

| Source | Use it for |
|---|---|
| The principles themselves | Every principle the topic touches: read its threats and minimum requirements, cite by section (for example `DP4 §13.9`) |
| The short canon and glossary | Core primitives and terms |
| Community submissions | Ideas that already address the topic; quote them |
| Earlier writing | Earlier thinking on the topic |

Then your own work on the topic: grep the product repos and memory for it. Note what is built, what is staging-only, what is only an idea. Never claim something is live without checking.

### A1b. In practice (your products as the test bed)
For every cell of the grid (A2.3), find what each product does today **and what is planned**. One row per cell in `in-practice.md`:

| Cell | What we have | Who sets it (person / community / host / platform / agent) | Status (prod / staging / branch / spec / planned / not found), with file, branch or PR | Meets the design rule? |

**Search rules** (learned on Gates, when "a person has no mute or filter" turned out wrong):
- Search four places before writing a cell: the main integration branch's code (server, client and migrations, including any older client code); **every remote branch** (`git branch -r`, then `git grep` per branch, run in the background, it is slow); specs and plans (spec folders, docs, open and draft PRs via `gh pr list --state all --search`); and memory (parked features, roadmaps).
- Search by behavior, not one word: for content-in gates look for mute, block, hide, filter, smart filter, report, lens, visibility, notification preferences; for exit look for export, delete, portability, did:key.
- Check both halves: an API and table can exist with no UI, or a UI with no enforcement in a given feed. Say which half exists and in which surfaces it is enforced.
- Never write "no X" or "has no". Write "not found in <where searched>" and put it in the owner questions. **Ask the owner what is planned** before calling anything a gap; planned features go in the table as planned.
- A lens or view that decides what reaches you on a page is itself a content gate. Include it.
- **A number from a subagent or an API is a claim until you re-read it yourself** (learned on Bridges, when a subagent's count was quoted after the URL it used returned 404). Take the API route from the repo's code (router prefix plus route), not a guess: a wrong path or the site root returns 404 or a redirect that looks like "down". Page to the end, count by a named field, and write the URL, the field and the date next to the number. A CDN may block a script's default user agent; retry with `curl` before calling the API unreachable.

Then three lists: **gaps** (cells with nothing, or only a policy sentence), **who-sets-it skew** (where the person has no say), and **agents** (how each cell treats an AI agent). This is the most useful part for the room and for the backlog: name the gaps plainly and give a fix or options with trade-offs and a leaning for each. Put one or two "in practice" slides into the statement after the design rule only if the owner wants them; never claim staging work is live.

Then outside history and examples with web search: the physical origin, the moment it went digital, and three everyday examples people already know. Verify every date and name you put in the statement; list sources in the brief.

### A2. The topic brief (`brief.md`)
Sections, in order:

1. **Owner frame**: the owner's words, quoted.
2. **Definition**: one sentence, "In this series, when I say X, I mean …".
3. **Kinds**: the smallest grid that covers the topic, usually two axes. Gates was direction (in / out) × object (who / what). Try several axes and keep the one where every cell is a question an ordinary person has asked (for example what is joined × direction, or public ↔ private × human ↔ agent).
4. **What lies inside**: the next layer down, named but not expanded (gates: what you can do with others, what you can exchange).
5. **Actors and roles**: who builds, maintains, verifies, uses, and is affected by it, human and agent. Who sets it today, and who should.
6. **Value flows**: who pays, who earns, for what, and what is measured (use, verification, upkeep). Where attribution and signatures come in. Mark anything about tokens, prices or payouts as idea, not offer.
7. **Agency first**: the control a person needs over it for themselves, before any group control.
8. **The dark side**: the one tension that matters most (gates: safety vs surveillance).
9. **The way through**: the design rule in one line (gates: "check a claim, not a person").
10. **Principles check**: a table, one row per principle touched, with the requirements it meets, misses or strains, and the related submissions. End with a plain verdict: covered / gaps (named) / deserves its own principle. If it may deserve one, sketch it in two lines (title, one-line promise).
11. **In practice**: summary of `in-practice.md` (A1b): the gaps and the who-sets-it skew.
12. **Agents**: every cell again with an AI agent as the actor (agent passing through, agent setting it for a person, agent as builder or verifier).
13. **Time**: how it is revoked, expires or is renewed, and what happens to history when it is.
14. **Who sets the setter**: the governance of the thing itself (who can change it, and how a person contests it).
15. **How we'd know it's right**: two or three observable measures.
16. **Link to the series**: how this topic connects to the previous ones (every bridge has a gate at each end).
17. **Glossary**: the terms the book should use, one line each.
18. **Sources.**

### A3. The opening statement (`statement.md`)
Slide by slide, heading `Topic • Slide title`, slide number, then the words read aloud. Keep the gates arc:

| # | Beat | Gates did |
|---|---|---|
| 1 | Where it began (physical) | a gap in a wall, someone deciding who passes |
| 2 | The digital foundation | Shannon 1937, the transistor, billions of gates |
| 3 | We meet it everywhere | video games, logins, paywalls, feeds |
| 4 | Who sets yours? (definition, ownership) | built by someone else, for their purposes |
| 5 | The grid | four gates |
| 6–7 | One slide per row of the grid | entrance/exit; content in/data out |
| 8 | What lies inside | more gates past the entrance |
| 9 | Agency first | self-control |
| 10 | The dark side | safety vs surveillance |
| 11 | The way through | prove without revealing |
| 12 | The design rule, said plainly | build for privacy |
| 13 | Did we get it right? (principles named in words, not numbers) | does gating deserve its own property? |
| 14 | Call to build | add your perspective and sign it; build good, do it now |
| 15 | Questions and reactions | your experience / the book / consent before recording stops |

Rules: three short paragraphs at most per slide, read-aloud sentences, no jargon a newcomer would stumble on, every fact from the brief's sources. Add session framing slides (agenda, mics off, consent) only if the owner asks.

### A4. Discussion questions (`questions.md`)
Three groups, as on gates slide 18: **your experience** (which X gives you control, which takes it away), **the book** (what is missing from our treatment of X), **build** (what would you build or verify). Plus the property question.

### A5. Report and stop
Show the owner the brief's grid, the design rule, the principles verdict, the in-practice table, the statement and the open questions, including "is anything here planned that I didn't find?" for every not-found cell. For every choice put to the owner (grid, design rule, wording), say in the same question what it is, why it was chosen, two alternatives with trade-offs, and a leaning. For every "how is this planned?" question, bring options with a leaning, not a bare question. Ask what to change. **GATE 1.** When the owner corrects a fact, fix the file and add the lesson to the search rules in A1b.

## Phase B: Session and harvest

### B1. Prepare (after the owner's go)
- **Deck**: if the owner shares a slides link, update that deck; otherwise give slide text the owner pastes in. Never create a public deck.
- **Run sheet** for the live assistant, if the settings name one: when it may speak, how it greets latecomers, and that it must capture answers to each closing question.
- **Consent line**: ask before using anyone's reaction in a video; confirm before the recording stops.
- Optionally the related skills named in the settings (speaking prep, a feature pad).
- **Check the live assistant's own wording for the last topic** (learned on the second topic: the assistant's presenting-mode welcome still named the first topic). Grep its code for the previous topic's name before the session; a fix on a production box waits for the owner's go.
- **Start the assistant before anyone joins** (on the first topic it joined late and missed the statement and first reactions), and after each closing question ask it to sum up that question so the answer lands in its log with a timestamp.

### B2. After the session
1. Get the full transcript (from the source named in the settings); live summaries miss what the assistant didn't hear. Process the recording into video only if wanted.
2. `harvest.md`: for each closing question, what people said, quoted with name and timestamp, and only from people who consented.
3. Turn it into, as the owner chooses: proposals against named sections of the principles (as drafts), items on the topic's pad (draft), or a candidate new principle brief. Name each contributor so the idea stays theirs.
4. Gaps from `in-practice.md` the room confirmed become backlog items (spec PR or pad requirement), each with a fix or options and a leaning; never built without the owner's go.
5. Reuse, on the owner's pick: an article, clips, the book chapter edit.
6. Update `brief.md` (verdict) and the topics `INDEX.md` (topic, date, session, verdict, next step). **GATE 2** before anything public.

## Close
Record the topic where future sessions will find it (memory, or the index): slug, folder, session date, verdict, and what waits on each gate.
