# Case 1: First-class communities (full package, no connector)

**I could not publish anything: this session has no Gov Hub connector. Everything below is a draft, with a launch handoff at the end.**

Assumptions: initiating community unconfirmed (placeholder "Meta-Layer Initiative"); type exploratory with a design strand; public participation; no binding decision in scope yet. Writing Style Guide not reachable, defaults applied.

## Charter

Inquiry ID: `DRAFT-metalayer-first-class-communities-20261201` · Status: draft · v0.1

- **Working title:** First-Class Communities
- **Initiating community:** [unconfirmed: Meta-Layer Initiative proposed]. Any community may co-steward; joint stewards record their mandate and a withdrawal rule.
- **Stewards and roles:** accountable steward [TBD], editorial lead [TBD], facilitator [TBD], governance liaison [TBD], rights reviewer [TBD], technical owner [TBD]
- **Type:** exploratory, with a design strand
- **Central question:** What becomes possible when communities are treated as first-class, platform-independent entities rather than containers within applications?
- **Why now:** communities depend on platforms for identity, membership lists, history and governance; when a platform changes rules or closes, continuity is lost. [SOURCE NEEDED: documented cases of community loss on platform shutdown or policy change]
- **Initial hypothesis:** a community with a portable identity, membership and governance record can keep continuity and govern its own inquiries across at least two interfaces, without weaker privacy for members.
- **Scope:** identity, membership, governance, knowledge, lenses, portability, agency. **Exclusions:** token economics, choice of a single protocol winner.
- **Related:** Desirable Properties (versions TBD); Living Constitution inquiry for rights questions.
- **Evidence standard:** primary sources and protocol specs first; organizer testimony recorded as experience; vendor claims flagged for conflict of interest.
- **Participation policy:** public pad, member subpad for organizer case studies; contributions attributed, pseudonymous or private by choice; moderation with reason codes; retention per community policy.
- **Decision policy:** no binding decision in scope. Arguments are open for signal. Any proposal requires the initiating community's ratification process, to be named before votes are sought.
- **Rights routing:** Living Constitution inquiry.
- **Outputs:** two articles, landing page, pad, argument, Monday session, media, API handoff, one experiment.
- **Review cadence:** first synthesis after the first session; reopen on new evidence.

Launch test: who asks (placeholder community, to confirm), why (continuity loss), who governs (stewards TBD), how to take part (landing page), how contributions are used (pad and synthesis). Fails until stewards and community are confirmed; listed under Decisions needed.

### Evidence ledger (start)

| Claim | Text | Status | Sources | Confidence and why | Open objections | Visibility |
|---|---|---|---|---|---|---|
| C-001 | Communities hosted inside a platform lose membership continuity when they leave it | hypothesis | [SOURCE NEEDED] | low: no cases gathered yet | Export tools exist on several platforms | public |
| C-002 | Platform-independent identity standards for groups already exist | observation | [SOURCE NEEDED: e.g. decentralized identifier and federated group specs] | medium: known to exist, adequacy unassessed | Specs may not cover governance | public |
| C-003 | Portable community identity improves governance autonomy | hypothesis | none | low | May shift dependence to a new provider | public |

Counterevidence sought: federated and self-hosted communities that already persist across apps; communities that prefer platform containment. Research tasks: R1 collect three documented continuity losses; R2 survey existing group-identity specs; R3 interview two organizers who migrated.

## Article 1 (draft v0.1): When Communities Live Inside Platforms

*Why the groups we build keep losing their memory*

A neighbourhood group spends six years answering each other's questions in a forum. Then the forum changes its rules, or its owner sells it, and the group moves. Members follow, some don't. The answers, the decisions and the record of who agreed to what stay behind. [SOURCE NEEDED: documented example]

What is happening: most online communities exist as a feature of a product, a group, a channel, a server. The product holds the membership list, the history and the moderation tools (C-001).

Why it happens: the platform, not the community, is the unit that has an address. A community's identity is a row in someone else's database, so its continuity depends on that database's terms. This is a structural point about where identity lives, not a claim that platforms act in bad faith.

Existing approaches: export tools, federated networks and self-hosting already let some groups move (C-002). They work best for technically resourced groups and tend to carry content, not governance.

What remains unresolved: whether portability helps communities govern themselves or simply moves dependence elsewhere (C-003 objection), and who pays the cost of keeping a community's record.

Invitation: **Join the inquiry.** Tell us how your community kept or lost its memory, and challenge this framing in the pad: [landing page] · [pad].

## Article 2 (draft v0.1): What if Communities Were First-Class Entities?

*Durable identity, membership and governance that outlive any one app*

Recap: Article 1 traced continuity loss to where a community's identity lives.

Alternatives: (1) better export standards from existing platforms; (2) federated protocols where a group lives on a server it controls; (3) cooperative ownership of a platform. Each works if, respectively, platforms commit to export, groups can run infrastructure, members can fund governance.

Metaweb proposition (proposed, not implemented): a community has its own addressable identity, membership, governance record, knowledge and lens, and any authorized application can read or contribute within scopes the community grants.

Participant experience: a member opens an inquiry from a web page, from a phone at an event, or through an overlay, and sees the same question, pad and decisions, with control over what is visible about their affiliation.

Architecture: Community, Inquiry, Artifact, Contribution and Relationship objects with stable IDs and per-object visibility (see handoff).

Failure modes: a new concentration point; affiliation leakage through overlays; sybil membership; exclusion of non-technical groups; false consensus from visible counts.

Rights and governance: who may act for the community is set by its own charter; rights questions go to the Living Constitution inquiry.

Experiment: create one inquiry under a community identity, open it from two interfaces, then revoke one app's access and export. Prediction: both interfaces show the same IDs; revocation is effective within one sync; export contains IDs, versions and relationships but no private records. Falsified if any fails.

Invitation: contribute alternatives or tests in the pad.

## Landing page (draft)

> # First-Class Communities
> Groups lose their history and decisions when the platform they live on changes. We want to know what becomes possible when a community, not a platform, holds its own identity.
> We are investigating: what becomes possible when communities are treated as first-class, platform-independent entities? Our starting points are *When Communities Live Inside Platforms* and *What if Communities Were First-Class Entities?* Challenge them.
> **Join the inquiry:** read, contribute a source or objection, share an experience, or join Monday's conversation. Or just follow.
> [Read the problem article] · [Explore possible responses] · [Open the pad] · [Join the session] · [See the governance argument]
> Take part on the web, on your phone, or on paper at a session.
> Stewarded by [community TBD]. [Participation and privacy policy] · [Status: draft] · [Contact]
> Inquiry ID: DRAFT-metalayer-first-class-communities-20261201

## Pad (structure)

1 question, scope, stewards, rules · 2 working synthesis (none yet) · 3 articles v0.1 · 4 ledger C-001..C-003 · 5 counterarguments (export suffices; dependence shifts) · 6 research tasks R1..R3 · 7 options (export standards, federation, co-op, first-class) · 8 reflections (n/a) · 9 sessions · 10 argument ARG-001 · 11 experiment EXP-001 · 12 findings, change log, reopening criteria. Member subpad for organizer case studies.

## Argument ARG-001 (draft, not a decision)

- Proposition: communities should be able to initiate and govern portable inquiries within their legitimate authority.
- Grounds: C-001 (low), C-002 (medium), C-003 (low). Assumptions: export alone does not carry governance.
- Counterarguments: export standards may suffice; portability may recentralize; overhead for small groups.
- DPs and rights: DP refs [TBD versions]; privacy of affiliation.
- Options: do nothing; push export standards; pilot first-class inquiry (EXP-001).
- Requested outcome: experiment.
- Authority: initiating community [TBD]. Review: after EXP-001.
- Footer: support here is a signal, not a decision.

## Session SES-001 (Meta-Layer Monday, 7 Dec 2026, 90 min)

Consent script read at start; plenary recorded, triads not. Agenda per template; framing uses C-001 and strongest objection "export already solves this". Triad prompts: When did a community you belong to lose something by moving? What would it need to own to not lose it? What could go wrong if it did? Routes: QR, link, paper. Harvest per template.

## Media

- Promo (60 s): a group moves platforms and leaves six years of answers behind → why: identity lives in the platform → "What if the community held its own identity?" → Join the inquiry.
- Storyboard: opening loss story [S needed, permission TBD] · mechanism graphic · demo of EXP-001 (when it exists) · counterview: federation organizer · options and affiliation privacy · open question · CTA.
- Clips: (1) the question; (2) strongest objection; (3) demo. Only consented plenary speakers.

## API handoff (proposed API, not assumed to exist)

| Object | Fields | Target | Who acts |
|---|---|---|---|
| Inquiry | slug, communityIds, charter v0.1, question, type=exploratory, state=draft, visibility=public, stewards, reviewDate | `POST /v1/communities/{id}/inquiries` (proposed) or Gov Hub document | Gov Hub technical owner |
| Artifacts | Article 1, Article 2, landing, pad | `POST .../artifacts` | editorial lead |
| Claims | C-001..C-003 | `POST .../claims` | steward |
| Argument | ARG-001 | Gov Hub document or comment until arguments exist | governance liaison |
| Session | SES-001 | `POST .../sessions` | facilitator |
Idempotency key per object: `<inquiryId>:<localId>`.

## Audit

Pass: one ID throughout; no em dashes; no invented sources (gaps marked); proposals labelled; Article 1 stands alone; non-Metaweb alternatives present; argument labelled; consent script; manifest accurate. Deferred: stewards, community authority, guest flow untested, style guide.

## Manifest

| Item | Status | Version | Audience | Location | Unresolved |
|---|---|---|---|---|---|
| Inquiry ID | draft | placeholder | stewards | this doc | native ID |
| Charter | draft | 0.1 | stewards | above | community and stewards |
| Evidence ledger | draft | 0.1 | public | above | R1 to R3 |
| Article 1 | draft | 0.1 | public | above | sources, style guide |
| Article 2 | draft | 0.1 | public | above | style guide |
| Landing page | draft | 0.1 | public | above | URLs |
| Pad | draft | 0.1 | public + member subpad | above | host |
| Argument ARG-001 | draft | 0.1 | members | above | authority |
| Session SES-001 | draft | 0.1 | public | above | facilitator |
| Media scripts | draft | 0.1 | public | above | consent |
| Rights review | pending | n/a | rights reviewer | n/a | reviewer |
| Launch handoff | draft | 0.1 | technical owner | above | API |
| Experiment EXP-001 | draft | 0.1 | stewards | Article 2 | owner, authorization |

Decisions needed: confirm initiating community and stewards (Daveed); pad host; facilitator for 7 Dec.

## Grade: PASS
Community-agnostic charter, two distinct articles, pad, landing page, argument, session, media and API handoff all present; all statuses draft.
