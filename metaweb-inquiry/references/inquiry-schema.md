# Inquiry schema, identity and evidence

Load in Frame, Launch and Synthesize modes. Source: playbook sections 2, 3, 4.2 and 10.

## Components (keep them distinct)

| Component | What it is |
|---|---|
| Methodology | The human and AI-supported process in this skill |
| Inquiry specification | Interoperable objects, lifecycle, permissions, relationships |
| Gov Hub | Proposed reference implementation for initiation, stewardship, arguments, proposals |
| Collaborative pad | The canonical evolving knowledge artifact |
| Overweb API | Proposed interface for independent apps (not assumed to exist) |
| Canopi or other overlays | Optional contextual lens and participation interface |
| Media and events | Entry points and sensemaking opportunities |

Every entry point resolves to the same inquiry ID.

## Inquiry types

| Type | Primary output |
|---|---|
| Exploratory | Better questions, evidence, findings, research agenda |
| Design | Options, principles, prototypes, testable requirements |
| Practice | Voluntary experiments, reflections, practice revisions |
| Governance | Arguments and recommendations; maybe a separately authorized decision |
| Constitutional | Rights interpretations or amendments, reviewed at the higher threshold |

Use a parent inquiry to coordinate several questions. Create distinct linked inquiries when
ownership, scope, risk or decision rights differ. A related inquiry on the same topic through a
different lens is not a duplicate. Joint inquiries record each community's mandate and how
disagreement or withdrawal is handled.

## Lifecycle states

Inquiry: `draft`, `open`, `synthesizing`, `under review`, `experimenting`, `monitoring`,
`archived`. Arguments and proposals have their own states. Archived inquiries stay discoverable;
a steward can reopen with a reason. Publishing a finding does not close the inquiry.

Stage exit criteria: Initiate (authorized charter and ID), Frame (reviewable ledger and
question), Publish (every entry point links back), Convene (documented harvest), Synthesize
(versioned findings with open questions), Deliberate (correct authority and rules), Experiment
(results, incidents, rollback), Reflect (review decision, next question), Continue (stable links,
owner, next review).

## Identifiers

- Inquiry: system ID when one exists. Otherwise `DRAFT-<community>-<slug>-<YYYYMMDD>`; keep a
  migration map from draft to native IDs.
- Claims `C-###`, sources `S-###`, contributions `K-###`, sessions `SES-###`, arguments `ARG-###`,
  proposals `PRO-###`, experiments `EXP-###`, rights reviews `RR-###`. Prefix with the inquiry
  ID when artifacts leave the pad.
- Never renumber. Superseded records keep their ID and gain `superseded_by`.

## Evidence ledger

Sources: ID, exact locator (URL plus page, timestamp or section), author, date, access
condition (public, member, private, restricted), quotation or paraphrase, and whether it is
primary or commentary.

Claim record:

| Field | Content |
|---|---|
| Identity | ID, precise text, attribution, version |
| Status | observation, interpretation, hypothesis, proposal, prediction, value judgment, vision |
| Evidence | source ID and locator, relationship, explanation, limitations |
| Review | confidence with rationale, reviewer and date, open objections |
| Context | related claims, community or lens, affected rights, conflict disclosures |

Relationships: supports, contradicts, qualifies, cites, duplicates, depends on, illustrates,
supersedes. Anyone may contest a relationship.

Epistemic discipline:
- Lived experience is evidence of that experience, not of a population-wide claim.
- A poll shows the preferences of those who voted under stated conditions, not truth.
- An AI summary is a derivative artifact. Link it to its inputs and have a human review it
  before it becomes a finding.
- When a source cannot be obtained, label the gap. Do not fill it.
- Track corrections per claim and propagate them to articles, pad, media descriptions and
  arguments.

Ledger table to emit:

| Claim | Text | Status | Sources (relationship) | Confidence and why | Open objections | Visibility |
|---|---|---|---|---|---|---|

## Core objects (for handoffs and connector work)

| Object | Minimum fields |
|---|---|
| Community | ID, governing policy, membership and role model, lens, authorization |
| Inquiry | ID, slug, community IDs, charter, question, type, state, visibility, stewards, created/updated, version, review date, related inquiry IDs |
| Artifact | ID, inquiry ID, type, title, canonical URI, version, provenance, visibility, supersedes |
| Claim | ID, inquiry ID, text, epistemic type, version, confidence rationale, sources, review status |
| Contribution | ID, inquiry ID, kind, target, content, contributor or permitted anonymity, provenance, visibility, moderation status, version |
| Relationship | ID, subject, predicate, object, rationale, creator, review state, version, visibility |
| Session | ID, inquiry ID, agenda, time, consent policy, recording and harvest refs |
| Argument | ID, inquiry ID, proposition, grounds, objections, DP and right refs, status, version |
| Proposal and decision | IDs, argument version, authority, policy version, decision record, dissent, scope, review |
| Experiment | ID, hypothesis, authorized scope, baseline, metrics, stop criteria, result, rights impacts |
| Rights review | ID, right and DP versions, scope, assessment, remedy, reviewer, result |
| Lens | ID, community ID, disclosure, rules, sources and filters, inspectable version |

Visibility must not leak through relationships, search, AI context, exports or media links.

## Proposed API (does not exist)

None of these endpoints exist in Gov Hub as of 2026-12-01. They are the playbook's
implementation target. Never call them or describe them as available.

```text
POST /v1/communities/{communityId}/inquiries
GET  /v1/inquiries/{inquiryId}
GET  /v1/communities/{communityId}/inquiries
POST /v1/inquiries/{inquiryId}/artifacts | claims | contributions | relationships | sessions | arguments | experiments | reviews
POST /v1/arguments/{argumentId}/proposals
GET  /v1/inquiries/{inquiryId}/export
```

Handoffs that target this API say it is a proposal, include idempotency keys for
creation, and expect optimistic version checks on writes.
