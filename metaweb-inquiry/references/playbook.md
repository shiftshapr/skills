# Metaweb Inquiry Playbook

> Source copy of the Metaweb Inquiry Playbook v1.0 (29 November 2026), kept as the skill's reference. Links that pointed into the author's private library (*The Metaweb* book and the Metaweb Writing Style Guide) are marked **[library file, not included]**: see `style-guide-access.md` for how to reach them. Section 13 is implemented by this skill package.

**Version 1.0 | Proposed operating methodology | 29 November 2026**

A Metaweb Inquiry is a community-owned, continuing investigation into a question that matters. It brings research, publication, conversation, collective sensemaking, governance, experimentation, and revision into a single addressable body of work. Rather than publishing an article and watching the conversation fragment across the Web, we give the conversation a place to grow and connect its discoveries to decisions and actions.

This playbook is for any first-class community, whether it is a research group, a local community, a professional association, a regenerative network, or a governance body. It defines a common methodology and a proposed interoperable inquiry primitive. Gov Hub is the proposed reference implementation; independent applications could participate through the Overweb API. The methodology does not depend on a particular publisher, video platform, AI model, or browser extension.

**Purpose:** Build reliable collective knowledge, improve understanding, and make wiser choices while protecting the cognitive freedom and digital rights of participants. A successful inquiry leaves behind an evolving knowledge artifact that others can inspect, challenge, extend, and act upon.

# 1. Why an inquiry rather than a publication campaign

Consider someone who reads an article about a consequential problem. They find a related paper, watch a video, and discuss the subject with three different groups. One conversation contains a useful objection, another a compelling example, and a third a potential solution. By the time the author writes a follow-up, much of that collective work is scattered among comments, messages, recordings, and private notes. Information was produced, but little of the resulting understanding was assembled in a form that the next person can build upon.

In *The Metaweb*, Chapter 11 describes bridges between specific ideas, not just destinations. The relationships themselves can carry meaning: support, contradiction, citation, or another explicitly described connection. Chapter 14 extends this idea to a lens through which contextual information and interactions become visible around content. Chapter 16 proposes WisdomTech, including tools that preserve provenance, convene evidence-based dialogue, and improve collective choice-making. A Metaweb Inquiry applies those ideas at the scale of a community's investigation. See *The Metaweb, Chapters 11, 14 and 16* **[library file, not included]**, printed pp. 187–189, 237–238, 275–278.

The inquiry is a home for a question, not a container for a predetermined answer. Two articles may give the inquiry its initial shape, but neither is the final word. Participants may discover that the problem was framed incorrectly, that the proposed solution already exists in another form, or that the right next step is to investigate a different question. The ability to recognize and respond to such discoveries is a feature, not a failure.

## 1.1 Design principles

- **Continuity:** Give the question, claims, contributions, findings, and decisions persistent identities. Preserve meaningful versions and relationships over time.

- **Context:** Connect evidence and objections to the particular ideas they address. Keep provenance and the reasoning behind connections.

- **Plurality:** Welcome independent thinking and competing explanations. Do not turn community consensus into an assertion of truth.

- **Cognitive freedom:** Let participants inspect, compare, change, and deactivate lenses. Make disagreement visible without coercion.

- **Agency:** Give the community authority over its own inquiry, within its legitimate scope and the rights of affected people.

- **Reciprocity:** Return the value of participation to contributors and the community. Attribute work with consent; avoid extracting or commodifying private reflections.

- **Reflexivity:** Observe what happens when proposals are implemented and return those observations to the inquiry.

- **Portability:** Maintain exportable, documented objects and links so the inquiry can outlive any particular interface.

A community does not need a fully implemented universal graph to begin. Stable identifiers, a canonical pad, explicit relationships, versioned findings, and transparent participation rules are enough for a pilot. Richer primitives can progressively make those relationships discoverable at the points where they matter.

# 2. First-class communities and the inquiry primitive

Today’s Web usually locates a community inside a platform: a group, channel, forum, mailing list, or server. A first-class community is conceived as a durable collective entity with its own addressable identity, membership, relationships, governance, collective knowledge, permissions, resources, presence, agency, and continuity across applications. Its members can authorize AI agents to act within defined roles without making those agents the ultimate authority.

An inquiry belongs to such a community rather than to a particular webpage or account. Any authorized community should be able to initiate one in Gov Hub or through a compatible API, appoint stewards, invite others, choose its participation and decision policies, publish findings, and reopen the investigation. Multiple communities should be able to co-steward or relate inquiries without being required to merge their identities or governance.

A **community** is the enduring collective entity. Its **lens** is a view through which its knowledge, relationships, values, and intentions become perceptible and actionable. A **field** is the context in which that presence is experienced, whether around a webpage, an event, a shared question, or another digital or physical place. **Agency** is the collective capacity to act. An inquiry is one of the mechanisms through which these elements can work together.

## 2.1 Distinguish the components

| Component | Function |
| - | - |
| Metaweb Inquiry methodology | Human and AI-supported process for conducting investigations |
| Inquiry specification | Interoperable objects, lifecycle, permissions, relationships, and interfaces |
| Gov Hub | Proposed reference implementation for initiation, stewardship, arguments, proposals, and governance |
| Collaborative pad | Canonical evolving knowledge artifact and contribution surface |
| Overweb API | Proposed interface for independent applications to read and contribute within authorized scopes |
| Canopi or other overlay clients | Optional contextual inquiry lens and participation interface |
| Media and events | Entry points, demonstrations, and opportunities for sensemaking |
| Execution tools and partners | Coordinate work, experiments, and commitments; MitoLabs is a candidate, not a required dependency |

No single interface should be the only way into an inquiry. A person might discover an argument in an article, join a Monday session, contribute through a mobile page at a workshop, or see a relevant claim through an overlay. Each route leads to the same inquiry and retains the context of the contribution.

## 2.2 Inquiry types and relationships

| Type | Primary output |
| - | - |
| Exploratory inquiry | Better-framed questions, evidence, findings, and research agenda |
| Design inquiry | Options, design principles, prototypes, and testable requirements |
| Practice inquiry | Voluntary experiments, reflections, practice revisions, and observations |
| Governance inquiry | Arguments and recommendations; possibly a separately authorized decision |
| Constitutional inquiry | Rights interpretations or proposed amendments, reviewed at the appropriate higher threshold |

Use a parent inquiry when several related questions need coordination; create distinct linked inquiries when ownership, scope, risks, or decision rights differ. Joint inquiries should record each participating community's mandate and how disagreements or withdrawal are handled. A related inquiry is not a duplicate simply because it examines the same topic from a different lens.

# 3. The inquiry lifecycle

The editorial package creates the initial invitation; the collaborative pad becomes the continuing place of inquiry; Gov Hub connects knowledge to legitimate governance; and experiments allow the inquiry to learn from the world. We propose the following lifecycle as a default rather than a rigid sequence.

```mermaid
flowchart TD
  A[Community initiates inquiry] --> B[Frame question and research]
  B --> C[Problem article]
  C --> D[Solution article and alternatives]
  B --> E[Canonical inquiry pad]
  C --> E
  D --> E
  E --> F[Landing pages and invitations]
  F --> G[Contributions and live sessions]
  G --> H[Synthesis and review]
  H --> I{Action warranted?}
  I -->|No or uncertain| E
  I -->|Yes| J[Gov Hub argument and proposal]
  J --> K[Authorized decision or experiment]
  K --> L[Observe effects and rights impacts]
  L --> H
  H --> M[Publish versioned findings]
  M --> E
```

The initial Gov Hub argument may be created when an inquiry launches and revised as evidence accumulates. A formal proposal or decision is a separate object. Articles, media, and sessions can be repeated at any point. Publishing a finding does not close the inquiry.

## 3.1 Stages and exit criteria

| Stage | Work | Evidence of readiness |
| - | - | - |
| Initiate | Identify community, sponsor, stewards, scope, question, rights risks, participation rules | Authorized charter and canonical ID |
| Frame | Research sources, map known claims, alternatives, uncertainty and affected groups | Reviewable evidence ledger and question |
| Publish | Prepare problem and solution articles, landing pages, pad and initial Gov Hub argument | Every entry point links back to the inquiry |
| Convene | Publish invitations, facilitate sessions, collect diverse contributions | Accessible participation and a documented harvest |
| Synthesize | Cluster contributions, link evidence and rebuttals, distinguish confidence and disagreement | Versioned findings with unresolved questions |
| Deliberate | Present options and rights impact; develop a formal proposal when warranted | Correct authority, notice, review and decision rules |
| Experiment | Implement within an authorized scope; establish baseline and stop conditions | Recorded results, incident reporting, rollback path |
| Reflect | Compare outcomes with expectations, revise knowledge or recommendations | Review decision and next question |
| Continue | Preserve the artifact, steward updates, reopen or archive deliberately | Stable links, status, ownership and next review |

States such as draft, open, synthesizing, under review, experimenting, monitoring, and archived describe the inquiry's current operation. Individual arguments and proposals have their own state. Archived inquiries remain discoverable subject to rights and retention obligations; an authorized steward can reopen them with a reason.

# 4. Initiation and research

## 4.1 Reusable inquiry charter

Copy and complete this template before publication.

- **Working title and short slug:** [Name; canonical inquiry ID assigned by system]

- **Initiating community:** [Identity, charter or mandate, authorized initiator]

- **Stewards and roles:** [Accountable steward, research/editorial lead, facilitator, governance liaison, rights reviewer, technical owner]

- **Inquiry type and central question:** [One open, answerable question; type]

- **Why now:** [Observed condition and stakes]

- **Initial hypothesis:** [Provisional, falsifiable where feasible]

- **Scope and exclusions:** [Boundaries; affected groups; what is not being investigated]

- **Related inquiries, DPs and rights:** [Versioned references, not assumed endorsement]

- **Evidence standard:** [Acceptable sources, treatment of testimony, conflicts of interest, uncertainty]

- **Participation policy:** [Public/member/private modes, moderation, consent, attribution, accessibility, data retention]

- **Decision policy:** [Who can recommend, vote or ratify; authority and quorum if applicable; appeals]

- **Outputs and milestones:** [Articles, pad, session, media, findings, possible proposal or experiment]

- **Review cadence:** [Next synthesis/review date; archive or reopen policy]

**Launch test:** A reader should be able to explain who is asking the question, why it matters, who governs the inquiry, how to participate, and how their contribution will be used. If a decision is potentially in scope, identify the authority before seeking votes.

## 4.2 Research ledger and epistemic discipline

Start with primary sources when available, distinguish them from commentary, and seek the strongest plausible counterarguments. Create a ledger of source IDs, exact locations, authors, dates, access conditions, and relevant quotations or paraphrases. Attach each consequential claim to supporting or contradictory sources. Use relationships such as supports, contradicts, qualifies, cites, duplicates, depends on, illustrates, and supersedes; allow others to contest those relationships.

| Claim record | Required content |
| - | - |
| Identity | Stable claim ID; precise text; author or attribution; version |
| Status | Observation, interpretation, hypothesis, proposal, prediction, value judgment, or vision |
| Evidence | Source and locator; relationship; explanation; limitations |
| Review | Confidence with rationale; reviewer and date; open objections |
| Context | Related claims, community/lens, affected rights, conflict disclosures |

A contribution about lived experience may be important evidence of that person's experience without establishing a population-wide claim. A poll reveals the preferences of participating voters under specified conditions, not whether an empirical proposition is true. An AI summary is a derivative artifact; link it to the underlying contributions and review it before treating it as a finding.

When a source cannot be obtained, label the gap and avoid inventing supporting details. Track corrections at the claim level and propagate them to the articles, pad, media descriptions, and downstream governance arguments.

# 5. The editorial and publication package

## 5.1 Article 1: Establish the problem

The first article helps readers see the problem independently of the proposed Metaweb solution. Begin with a familiar experience, explain the mechanism that produces the limitation, show who is affected, and establish why existing responses do or do not suffice. A reader who never encounters Article 2 should still learn something useful.

**Copyable article brief**

- Title: [Provocative but defensible problem frame]

- Subtitle: [Specific promise to the reader]

- Opening: [Concrete observed experience or documented story]

- What is happening: [Facts, scope, source links]

- Why it happens: [Mechanism; distinguish correlation from causation]

- Existing approaches: [Steelman alternatives and counterevidence]

- What remains unresolved: [Costs, uncertainty, affected interests]

- Wider implications: [Earned through examples and evidence]

- Invitation: [Central inquiry question, canonical landing page and pad]

Suggested length: 1,200–2,500 words when warranted, shorter for a narrow question. The call to action is to investigate, contribute sources, and challenge the framing. Avoid presenting the second article's architecture as inevitable.

## 5.2 Article 2: Explore solutions and the Meta-Layer lens

The second article returns to the mechanism established in Article 1. It explores what becomes possible when we reorganize information, context, relationships, or decision rights. It should examine more than one approach, including non-Metaweb approaches, and make clear what would have to be true for each to work.

**Copyable article brief**

- Title and subtitle: [Specific design opportunity]

- Recap: [Link to Article 1; summarize mechanism without rearguing it]

- Alternatives: [Existing efforts and competing approaches]

- Metaweb proposition: [Capability or arrangement; how it addresses the mechanism]

- Concrete participant experience: [What someone sees, does, controls, and learns]

- Architecture: [Objects, relationships, ownership, permissions, interoperability]

- Failure modes: [Abuse, exclusion, concentration, privacy, security, false consensus]

- Rights and governance: [Who may act; who is affected; how decisions can be contested]

- Experiments: [Predictions, falsification tests, measurements]

- Invitation: [Contribute alternatives, evidence, or tests in the pad]

Use the two articles as versioned editorial artifacts. Cite stable sources, distinguish proposals from implemented capabilities, and record substantial corrections rather than quietly replacing earlier claims.

## 5.3 Landing pages and entry points

Provide one canonical inquiry landing page. A community's inquiry directory should list open, related, and archived inquiries with status, central question, stewards, next session, and links to findings. Article-specific or event-specific landing pages may offer tailored introductions and prompts, but they should resolve to the same inquiry identity.

**Reusable landing page copy**

> # [Inquiry title]
>
> [A concrete observation and why it matters, in two or three short paragraphs.]
>
> We are investigating [central question]. Our initial exploration appears in [problem article] and [solution article]. These are starting points, and we invite you to challenge them.
>
> **Join the inquiry:** Read the articles, contribute a source or objection, share a relevant experience, or join the next community conversation. You can also follow the inquiry without contributing.
>
> [Read the problem article] · [Explore possible responses] · [Open the pad] · [Join the session] · [See the governance argument]
>
> Stewarded by [community]. [Participation and privacy policy] · [Current findings and status] · [How to contact the stewards]

A landing page should communicate what participants can actually do rather than require them to understand the entire architecture. Make the primary invitation unambiguous: **Join the inquiry**.

# 6. The collaborative pad

The pad is the inquiry's living knowledge artifact. It should be easy to begin contributing and increasingly useful as the contributions accumulate. A participant who reads a synthesis should be able to trace it back to the underlying ideas, sources, objections, and decisions where access permits. A person who returns months later should be able to see what changed and why.

**Copyable pad structure**

1. Central question, scope, stewards, and participation rules

2. Current working synthesis and last review date

3. Problem article and solution article, including version history

4. Claims and evidence, with explicit relationships and source locators

5. Perspectives and counterarguments, including minority positions

6. Open questions, missing evidence, and research tasks

7. Options and proposed desirable properties

8. Community reflections and practice observations, where applicable

9. Session recordings, transcripts, summaries, and participant-approved excerpts

10. Gov Hub arguments, proposals, decisions, and implementation links

11. Experiments, evaluation, rights impacts, and incidents

12. Findings, change log, next milestones, related inquiries, and reopening criteria

Use one canonical pad per inquiry by default; link subpads for large workstreams or sensitive scopes. A public pad must not contain private deliberation or personal reflection merely because it was captured in the same session. Protect access at the object level, not only at the page level.

## 6.1 Contribution template and moderation

Provide simple, typed contributions with optional advanced fields. A new participant can choose a contribution kind and write a sentence without learning the full knowledge schema.

| Contribution kind | Prompt |
| - | - |
| Evidence | What source supports, contradicts, or qualifies which claim? |
| Question | What do we need to understand better? |
| Perspective | What relevant experience or interpretation is missing? |
| Objection | What is wrong or incomplete, and why? |
| Proposal | What could the community try? |
| Experiment result | What happened, under what conditions, and what did we learn? |
| Reflection | What did you notice, and what are you comfortable sharing? |

Each record should have an ID, target if applicable, contribution kind, author or pseudonym where consent permits, creation/version information, visibility, provenance, review status, and relationships. Use a clear moderation queue and reason codes; distinguish removal for safety or privacy from rejection of a viewpoint. Allow correction, appeal, and withdrawal subject to narrowly explained audit or legal obligations. Where personal content is deleted, preserve non-identifying audit metadata only as necessary.

Recognize useful work, including evidence gathering, bridging, thoughtful objections, synthesis, facilitation, and testing. Badges such as Pearls may be an optional acknowledgment if supported, but popularity and rewards must not determine epistemic authority.

## 6.2 Mobile and event participation

The Living the Story workshop suggests a useful participation gateway. Someone in a room can scan a QR code, see the current prompt, and contribute without installing an extension or creating a password. The system may offer a private reflection, a pseudonymous or anonymous public contribution where policy permits, or an attributed contribution. Clearly explain what each visibility choice means, including what authorized operators may see.

For a guest who wants to save or publish, use an expiring confirmation link sent by email, with an explicit preview and confirmation. For a configured Twilio SMS number, a participant can text an inquiry-specific keyword and receive a short link to the mobile form. Do not invite intimate stories via SMS by default. Phone numbers and email addresses are identifiers, not public contributions. Verify sender authorization, rate-limit requests, avoid logging message content unnecessarily, and honor opt-outs. No claim of anonymity should exceed the actual protections of the system.

**Example gateway:** A triad discusses what beautiful possibility might emerge through disruption. A participant privately records a reflection and separately elects to share a generalized insight with the pad. The group's discussion is not recorded or published without consent. Provide paper or verbal participation as an equivalent option, and obtain approval before transcribing someone else's words.

A minimal pilot can use a mobile form and manually moderated import. The richer gateway is an implementation proposal; test authentication, visibility, deletion, email deliverability, mobile accessibility, and SMS compliance before enabling it.

# 7. Governance arguments and decisions

## 7.1 The inquiry argument

Every inquiry should have a linked Gov Hub argument when a community wants to deliberate about its significance, design implications, or possible action. The argument is a durable place to examine reasoning and its relation to evidence, DPs, rights, and alternatives. It may begin as a draft before the solution article is published and remain contested thereafter.

**Reusable Gov Hub argument template**

- Argument title and inquiry ID: [Specific proposition and canonical link]

- Proposition: [The claim or recommended direction under examination]

- Context: [Problem, scope, stakeholders, why now]

- Grounds: [Linked claim IDs, evidence, assumptions, confidence]

- Reasoning: [Why the grounds support the proposition]

- Counterarguments: [Strongest alternatives, objections, rebuttals, unresolved issues]

- Relevant DPs and rights: [Versioned links; trade-offs, impacts, conflicts]

- Options and consequences: [Including doing nothing; benefits, costs, risks, feasibility]

- Requested outcome: [Further inquiry, endorsement, experiment, policy proposal, or no action]

- Decision authority and process: [Community or body with mandate; conflict disclosures; eligibility]

- Review and revision: [Owner, milestones, evidence that would change the argument]

An argument is not itself a binding decision. Participants may support, oppose, qualify, or request evidence. A popularity signal must not become a substitute for a rights review, a valid decision process, or evidence.

## 7.2 Separate proposals and ratification

When a governance decision becomes appropriate, create a proposal referencing the inquiry and argument version. State the precise action, responsible authority, affected people, resources, obligations, success criteria, reversibility, and review date. Surface conflicts of interest, give adequate notice, and apply the community's legitimate voting eligibility, quorum, thresholds, delegation, and appeal rules. The thresholds are community-specific, not universal constants.

A vote on a finding should be explicitly marked as a sentiment or prioritization signal. A binding decision requires the appropriate decision authority and process. Record the final decision, rationale, dissent, applicable versions, time, and implementation owner. For rights-affecting changes, require a rights-impact assessment and the review route specified by the governing constitution. If authority is absent or contested, publish a recommendation rather than claiming ratification.

# 8. Reflexive governance and the Living Constitution

A community may adopt a desirable property, implement a system that is intended to realize it, and then discover a consequence that the original designers did not foresee. For example, an overlay introduced to make evidence more visible might also make a person's community affiliation visible when they intended to keep it private. The resulting observation should lead somewhere: to a report, a review of the implementation, possibly a revision of the relevant DP, and, when necessary, constitutional interpretation or amendment.

Reflexive governance describes this capacity to learn from the effects of our own governance. Desirable Properties express qualities we seek; Gov Hub provides the proposed deliberation and decision infrastructure; the Overweb and applications operationalize authorized decisions; evaluation and continuing inquiries feed knowledge back into revision. The reflexive governance conversation proposed treating this as a cross-DP operating model, with DP3 as a candidate anchor rather than placing every aspect of governance inside one DP.

```mermaid
flowchart TD
  R[Rights and constitutional commitments] --> D[Desirable Properties]
  D --> G[Gov Hub deliberation and decisions]
  G --> O[Implementation in Overweb and apps]
  O --> E[Observe consequences and rights impacts]
  E --> Q[Community inquiry and evidence]
  Q --> G
  Q --> D
  Q -->|Interpretation or amendment proposal| R
```

The feedback loops operate at different levels and timescales. A community may adjust its own participation practices promptly within its mandate. An architectural DP may require technical evidence and broader coordination. Constitutional rights deserve greater stability and the highest applicable amendment threshold. Subsidiarity means resolving matters at the appropriate level without allowing local rules to override protections owed to individuals or other communities.

## 8.1 Digital rights by design

The Living Constitution inquiry explores the rights, responsibilities, and foundational commitments that should govern the Overweb. Maintain a separate Living Constitution pad and a workstream coordination page: the inquiry develops understanding and proposed rights, while the workstream coordinates implementation, review, and governance. Do not duplicate the overarching inquiry merely to coordinate its work.

The following are **proposed safeguards for inquiries**, not a declaration of already-ratified rights:

| Right or protection | Inquiry behavior |
| - | - |
| Cognitive freedom | Inspect, compare, disable lenses; see why content is surfaced; access competing views |
| Privacy and data sovereignty | Choose visibility, control reuse, correct/export/delete personal records as appropriate |
| Participation and accessibility | Accessible interfaces, guest entry where appropriate, accommodations, no compulsory public disclosure |
| Expression and contestation | Contribute disagreement; receive reasons for moderation; appeal decisions |
| Identity and attribution | Choose authorized attribution; prohibit impersonation; disclose AI-generated contributions |
| Due process and legitimate authority | Know who can decide, how rules apply, and how to contest or exit |
| Human agency and bounded AI | Explicit, revocable delegation; human approval for binding or rights-affecting decisions |
| Portability and continuity | Export authorized knowledge and relationships; retain continuity across applications without exposing private data |

Maintain a **Rights Register** with stable right IDs, text and version, scope, relevant DPs, interpretation, accountable authority, complaint route, and implementation or test references. A rights-impact review should identify affected groups, data flows, risks, safeguards, residual risks, and appeal or remedy. Where a conflict remains unresolved, do not quietly treat it as an ordinary preference vote. Refer it to the appropriate rights or constitutional authority.

The reflexive loop is itself accountable to rights. Log material changes and reasons, limit access to sensitive audit records, and verify whether corrective action improves outcomes. The constitutional framework can learn without making basic rights dependent on the latest majority opinion.

# 9. Community sessions and media

The live session is where people test the question against one another's experience and reasoning. We can use Meta-Layer Monday as a recurring convening point for Overweb inquiries, while any community can schedule an equivalent session suited to its participants. The event is part of the inquiry, not a separate conversation that must later be reconstructed from memory.

## 9.1 Reusable Monday session agenda

| Time | Activity |
| - | - |
| 0–10 min | Welcome, question, scope, consent for recording, participation options |
| 10–20 min | Opening statement, problem framing, key claims and strongest objection |
| 20–30 min | Solution options or concrete demonstration |
| 30–50 min | Triads: storyteller or contributor, witness or listener, questioner or possibility holder; rotate roles |
| 50–65 min | Harvest evidence, objections, questions and alternatives into the pad |
| 65–80 min | Collective sensemaking; identify agreement, disagreement, and missing knowledge |
| 80–90 min | Next experiments, stewards, invitation, review date and optional commitment |

Adapt this to a 60-minute workshop by shortening opening remarks and preserving participation. In a practice inquiry, include optional 3-2-1 reflection or Best Thing Ever only when relevant and appropriate to the community; invite manageable examples and never require personal disclosure.

Appoint a **fragmentation monitor** to notice when substantive discussion is moving into unconnected channels, identify missed contributions, and help link authorized records back to the pad. Do not record breakout rooms by default. Announce what is recorded and how it will be reused, offer non-recorded routes, and invite participants to review attributed quotations.

## 9.2 Session harvest template

- Session ID, date, convening community and facilitator

- Inquiry question and article or argument version discussed

- Attendance count and consent boundaries, without unnecessary personal identifiers

- New claims, sources and objections with contribution IDs

- Points of convergence and unresolved disagreements

- Proposed experiments or decisions, with owners and scope

- Participant-approved quotations and recording timestamps

- Follow-up questions, next review and links to the recording and transcript

Publish a short, reviewed harvest to the canonical pad. Keep transcripts, summaries, and edited clips connected by timestamps and versioned references. Participants should be able to correct a misrepresentation or ask that a personal contribution be removed in accordance with the participation policy.

## 9.3 Media production package

The media should help people enter the inquiry at different levels of commitment. A short clip invites curiosity; the long-form conversation develops the mechanism and gives competing perspectives room; the landing page leads to the evidence and participation surface.

| Asset | Purpose and default |
| - | - |
| Promo video | 45–90 seconds; one concrete tension, question, invitation |
| Long-form video | 12–30 minute authored investigation or edited session; context, evidence, alternative views, invitation |
| Session recording | Full consented plenary, with chapters, captions and source links |
| Short-form clips | 15–90 seconds each; one question, insight, objection or demonstration |
| Social posts | Channel-appropriate invitation with canonical inquiry link |
| Transcript and notes | Accessible, searchable, version-linked knowledge artifact |

**Reusable promo script:** Open with [observable problem]. Show [concrete example]. Explain [why the mechanism matters]. Ask [central question]. Invite the viewer to [canonical inquiry landing page] to read, contribute, or join the next session.

**Reusable long-form storyboard:** opening experience; problem mechanism; source or demonstration; competing interpretation; proposed options and rights implications; unresolved question; invitation. For every segment, specify narration, visual, source ID, permission status, duration, and call to action. Prepare 16:9 long-form and 9:16 short-form versions with captions and readable graphics. Export clean footage, captions, title/description, thumbnail text, and source notes. Do not clip a statement in a way that changes its meaning. Link corrections back to the relevant video description, transcript, and pad.

The success metric is the quality and continuity of participation, not views alone. Track how many people discover the inquiry through each asset, how many make useful contributions, and whether the media leads to new evidence or improved questions.

# 10. Interoperable Gov Hub specification

The following is a proposed logical model and implementation target. It does not presume that the current Gov Hub, Overweb SDK, or APIs already expose these endpoints.

## 10.1 Core objects

| Object | Minimum fields and relationships |
| - | - |
| Community | Stable ID, governing policy reference, membership/role model, lens, authorization |
| Inquiry | ID, slug, community IDs, charter, central question, type, state, visibility, stewards, created/updated, version, review date, related inquiry IDs |
| Artifact | ID, inquiry ID, type, title, canonical URI, version, author/provenance, visibility, supersedes |
| Claim | ID, inquiry ID, text, epistemic type, version, confidence rationale, sources, review status |
| Contribution | ID, inquiry ID, kind, target, content, contributor reference or permitted anonymity, provenance, visibility, moderation status, version |
| Relationship | ID, subject ID, predicate, object ID, rationale, creator, review state, version, visibility |
| Session | ID, inquiry ID, agenda, time, consent policy, recording and harvest references |
| Argument | ID, inquiry ID, proposition, grounds, objections, DP/right references, status, version |
| Proposal and decision | IDs, argument version, authority, policy version, decision record, dissent, effective scope, review |
| Experiment | ID, hypothesis, authorized scope, baseline, metrics, stop criteria, result, rights impacts |
| Rights impact and review | ID, relevant right/DP versions, affected scope, assessment, remedy, reviewer, result |
| Lens | ID, community ID, disclosure, rules, source and filter configuration, inspectable version |

Every public object needs a canonical URI or resolvable identifier. Preserve object IDs across edits; record new versions and explicit supersession. Different visibility scopes must not leak through relationship traversal, search indexes, AI context, exports, or media links. Use least privilege, not a single community-wide write token.

## 10.2 Proposed API surface and lifecycle operations

Illustrative versioned interface. Names and authentication are to be agreed with implementers.

```text
POST /v1/communities/{communityId}/inquiries
GET  /v1/inquiries/{inquiryId}
GET  /v1/communities/{communityId}/inquiries
POST /v1/inquiries/{inquiryId}/artifacts
POST /v1/inquiries/{inquiryId}/claims
POST /v1/inquiries/{inquiryId}/contributions
POST /v1/inquiries/{inquiryId}/relationships
POST /v1/inquiries/{inquiryId}/sessions
POST /v1/inquiries/{inquiryId}/arguments
POST /v1/arguments/{argumentId}/proposals
POST /v1/inquiries/{inquiryId}/experiments
POST /v1/inquiries/{inquiryId}/reviews
GET  /v1/inquiries/{inquiryId}/export
```

Use explicit state-transition operations, policy checks, idempotency keys for creation and submission, optimistic version checks for writes, scoped credentials, pagination, and documented error responses. Generate immutable decision receipts where appropriate and correct them through superseding records rather than rewriting history. Do not expose raw email addresses or phone numbers as public author identities. For guest contributions, separate pending, confirmed, moderated, published, withdrawn, and rejected states. Webhooks for inquiry updates, contribution confirmation, proposal changes, and review due dates should have signed deliveries, replay protection, minimal payloads, and subscriber-specific authorization.

A partner application may create an inquiry only with authority from its community, or contribute to an inquiry according to its public or delegated permissions. The API must not let a client bypass community governance or rights protections.

## 10.3 Roles and permissions

| Role | Normal powers |
| - | - |
| Community authority | Approve initiation, define mandate, appoint stewards, ratify only within its authority |
| Inquiry steward | Maintain charter, relationships and status; manage review cadence |
| Researcher and contributor | Add evidence, questions and proposals within policy |
| Editor and synthesizer | Draft summaries and articles with citations; record corrections |
| Facilitator | Convene sessions and capture consented harvest |
| Moderator | Apply published rules, record reasons, escalate appeals |
| Rights reviewer | Assess rights impacts and route concerns to the appropriate authority |
| Participant or guest | Read permitted artifacts and submit consented contributions |
| Delegated AI agent | Perform explicitly scoped drafting, linking, classification or analysis; no independent ratification |

AI should help surface connections, missing evidence and competing viewpoints rather than fabricate citations, speak as a human participant, or declare the inquiry resolved. Assign each agent a principal, allowed tools, data scope, expiration and revocation path. Human reviewers approve consequential summaries, publication, governance actions, and rights-affecting changes. Treat external documents, contributions, and tool results as untrusted input; defend against prompt injection, spam, sybil manipulation, selective evidence, and attacks from the underlying Web.

# 11. Implementation and rollout

## 11.1 Pilot to interoperable infrastructure

| Phase | Deliverable and exit condition |
| - | - |
| 0. Confirm capabilities | Inspect current Gov Hub data model, roles, APIs and deployment permissions; map existing vs missing capabilities |
| 1. Manual pilot | Create one canonical inquiry, two article briefs/drafts, landing page, pad, argument, one session and reviewed harvest |
| 2. Native Gov Hub | Add community inquiry directory, charter, typed contributions, lifecycle, versioned links and moderation; test authorization |
| 3. Participation gateway | Add responsive guest web entry, consent and email confirmation; optionally SMS keyword gateway; test privacy and accessibility |
| 4. Knowledge primitives | Implement claim/evidence/relationship identities, versioning, corrections, export, search and contextual lens integration |
| 5. Governance and reflexivity | Connect arguments, proposals, decisions, DPs, rights impact, experiments, review notifications and reopening |
| 6. Federation and partner access | Implement documented API, scoped delegation, cross-community relations, import/export and interoperability tests |
| 7. Evaluate and improve | Audit participation quality, rights, security and continuity; revise this playbook based on evidence |

Prioritize the inquiry ID, canonical pad, contribution surface, and stewardship before advanced graph or federation work. For an immediate pilot, manual curation is preferable to a polished front end that loses provenance. Keep a migration map from manually assigned IDs to native IDs and test link continuity before migrating.

A suggested first sprint: name a steward and technical owner, confirm current Gov Hub features, choose one inquiry, prepare the two editorial briefs, publish its landing page and pad, prepare the argument draft and Monday agenda, and conduct the first harvest. A second sprint can implement and test the native inquiry object and guest contribution flow. Actual scheduling depends on the team and the existing system.

## 11.2 Acceptance criteria and evaluation

- Authorized communities can create and govern separate inquiries; unauthorized requests fail without leaking information.

- Every article, landing page, video, session, pad and governance argument resolves to the same canonical inquiry or a documented related inquiry.

- A source can be attached to a particular claim with a meaningful relationship, and later corrections can be traced.

- A new guest can contribute with clear consent and appropriate visibility without installing an app; private data does not appear in public artifacts.

- A session produces an accessible harvest with evidence and disagreement, not simply a recording.

- A poll cannot ratify a proposal unless eligibility, mandate and the applicable governance process are satisfied.

- Rights-impact review and appeal routes are visible; a rights issue can pause or constrain implementation.

- An experiment records baseline, predictions, results and review; an inquiry can reopen in light of new evidence.

- A permitted export includes stable IDs, versions, relationships and sources while excluding unauthorized information.

- The system resists duplicate submissions, cross-community privilege escalation, prompt injection and exposure of private data in AI summaries.

Measure more than participation volume. Track the proportion of consequential claims with sources, useful counterarguments addressed, unresolved questions made explicit, time from discovery to correction, contributor diversity without intrusive tracking, accessibility failures, rights incidents and time to remedy, experiment outcomes, and continued contributions after initial publication. Report denominators and limitations. Metrics guide inquiry improvement; do not rank people by agreement with the steward.

# 12. Worked examples and reusable variations

## 12.1 First-class communities

**Question:** What becomes possible when communities are treated as first-class, platform-independent entities rather than containers within applications?

- Problem article: *When Communities Live Inside Platforms*, tracing identity fragmentation, lost continuity, and governance dependence.

- Solution article: *What if Communities Were First-Class Entities?*, examining durable identity, membership, governance, knowledge, lenses, portability, and agency alongside existing approaches.

- Landing page and pad: invite community organizers, protocol builders, and affected participants to contribute examples and standards.

- Gov Hub argument: communities should be able to initiate and govern portable inquiries within legitimate authority; test against alternative models and rights risks.

- Experiment: create one inquiry under a community identity and access its authorized artifacts from two interfaces; verify revocation and export.

This is a useful infrastructure pilot because the inquiry demonstrates the capability it is examining.

## 12.2 Reflexive governance and digital rights

**Question:** How can a community-governed system learn from the consequences of its decisions without weakening the rights that constrain it?

Develop the problem article around static governance and unanticipated effects; develop the solution article around nested feedback loops, DPs, the Living Constitution, and legitimate authority. Link the reflexive governance inquiry to the separate Living Constitution inquiry and its workstream. Invite Gael and other contributors to examine the relationship to *The Teilhard Test*, including points of divergence.

An illustrative experiment: adopt a reversible lens-disclosure rule, test whether participants can understand and deactivate the lens, gather accessibility and privacy observations, and return the results to the argument. If the rule implicates a fundamental right, refer interpretation or amendment to the constitutional process rather than deciding it through a routine poll.

See [Gael's article, Governing AGI: The Next Institutional Handshake](https://medium.com/@stroombank/governing-agi-the-next-institutional-handshake-7475d39fd7da) and [The Teilhard Test](https://teilhardtest.com/) as related research leads. The conversation's proposed governance loop is a synthesis, not a quotation or claim of endorsement by either author.

## 12.3 Living the Story practice inquiry

**Question:** How can we become more conscious participants in the unfolding of our personal and collective stories?

Use the personal journey from the Web of Silos, through the regenerative web, to safe human-AI coexistence and human digital rights as an illustrative story. Create a landing page and practice pad with optional prompts for narrative compass, Inner Masonry, 3-2-1, Best Thing Ever, and Blissipline. Facilitate triads in which participants may pass, choose what to disclose, listen without unsolicited interpretation, and explore a possible action. The Best Thing Ever practice invites people to consider what beautiful possibility might come through the cracks of disruption, without requiring them to celebrate suffering.

The mobile gateway is especially useful in this example. Offer a private route and a separately consented public insight. Review aggregated observations, explore practice variations, and report limits. The practice inquiry can connect to a broader rights inquiry on narrative agency without turning personal reflections into governance evidence by default.

## 12.4 Superintelligence and knowledge infrastructure

**Question:** If superintelligence recognizes that the architecture of human knowledge is dysfunctional, will it improve that architecture for humanity or simply overcome its limitations for itself?

Problem article: *Superintelligently Wrong*, examining the fragmented, manipulable knowledge environment independently of a product pitch. Solution article: *Preparing the World for Superintelligence*, exploring knowledge primitives, collective knowledge-building work, and the Meta-Layer as possible responses. A video hook might ask what we are overlooking about superintelligence without claiming literally everyone has overlooked it.

This example connects to the Bridgit origin hypothesis: the availability of information does not necessarily provide the understanding or collective wherewithal needed for wise action. The inquiry should investigate existing knowledge-building professions and systems, avoid claiming none exist, and identify where Today's Web does or does not support sustained collective knowledge formation. Test proposed alternatives rather than assuming the problem is solved by more powerful AI.

# 13. Specification for the Metaweb Inquiry skill

The skill translates the playbook into repeatable AI-assisted work. It supports the community in framing, researching, producing, facilitating, reviewing, and continuing an inquiry. It does not replace community authority or the interoperable inquiry specification. The following is a skill design ready for implementation, not an installed skill.

## 13.1 Entrypoint and triggers

Proposed `SKILL.md` frontmatter:

```yaml
name: metaweb-inquiry
description: >
  Plan, launch, extend, and audit community-owned Metaweb Inquiries.
  Use when a user requests an inquiry, problem and solution articles,
  a canonical landing page and collaborative pad, a Gov Hub argument,
  community sessions, media production, or reflexive governance review
  for a continuing investigation. Support any first-class community,
  including joint inquiries, practice inquiries, DPs, and constitutional
  questions. Produce reusable, linked, evidence-grounded artifacts and
  distinguish draft content from authorized platform actions.
```

**Input contract:** topic or source material; initiating community and authority if known; central question or provisional frame; audience; inquiry type; scope and constraints; available sources; related inquiries or DPs/rights; desired output mode; participation and decision policy; approved destinations and connector permissions. Ask only for missing details that prevent meaningful work or safe action. Otherwise state assumptions, create a useful draft, and mark unverified items.

**Modes:** Frame (charter and research questions); Produce (editorial and media package); Launch (authorized creation in Gov Hub or handoff); Facilitate (agenda, triads, prompts and consented harvest); Synthesize (claim/evidence map and findings); Govern (argument, proposal and rights review); Review (experiment, reflexive loop, reopening); Audit (consistency and provenance across all artifacts). Support a complete inquiry package or a single requested component.

## 13.2 Core skill workflow

1. Determine the community's mandate, inquiry type, question, scope, intended outputs and destination. Locate any existing inquiry before creating a duplicate.

2. Retrieve the user's Metaweb Writing Style Guide when accessible, relevant community policies, existing sources and artifacts, and rights or DP versions. Distinguish source facts from hypotheses and implementation proposals.

3. Establish the canonical inquiry ID or draft placeholder. Create a charter and evidence ledger; seek meaningful counterevidence and affected perspectives.

4. Draft Article 1 to establish the problem independently; draft Article 2 to explore responses and the Meta-Layer implications. Maintain source and version links.

5. Generate a canonical landing page, pad structure and initial Gov Hub argument. Provide mobile participation, consent, moderation, and accessibility requirements as applicable.

6. Produce the session plan, facilitation prompts, harvest template, promo script, long-form storyboard and short-form clip plan. Mark consent and recording boundaries.

7. When authorized, use verified connectors or Gov Hub interfaces to create or update specific records. Respect access controls, idempotency and existing IDs. If unavailable, deliver an implementation-ready handoff and clearly report the gap.

8. Synthesize evidence, objections, uncertainty and minority positions without manufacturing consensus. Develop a separate proposal only when warranted.

9. Specify experiment measures, rights impacts, review dates and reopening criteria. Route constitutional issues to the correct authority.

10. Audit every artifact for consistent inquiry identity, links, source accuracy, privacy, rights, accessibility, governance authority and style. Report unresolved decisions and actual deployment state.

Use imperative instructions in the skill body. Never describe an artifact, SMS flow, integration, vote or publication as deployed unless a verified action confirms it. Never expose private contributions, execute binding governance actions independently, fabricate citations or suppress evidence because it conflicts with the initial thesis.

## 13.3 Proposed skill package and output manifest

```text
metaweb-inquiry/
  SKILL.md
  agents/openai.yaml
  references/playbook.md
  references/inquiry-schema.md
  references/governance-and-rights.md
  references/editorial-and-media.md
  references/participation-and-facilitation.md
  references/style-guide-access.md
  assets/charter-template.md
  assets/article-briefs.md
  assets/landing-and-pad.md
  assets/argument-and-proposal.md
  assets/session-and-harvest.md
  assets/experiment-and-review.md
  assets/audit-checklist.md
```

Keep the entrypoint concise and load references only for the selected mode. Link the original style guide rather than embedding a stale copy unless a portable package requires an authorized snapshot. The skill must be usable without a Gov Hub connector, with connector actions added only when their capabilities and permissions are verified.

For a complete inquiry, return an output manifest containing inquiry ID or draft status, charter, evidence ledger, article drafts, landing page, pad, argument, session plan, media scripts, rights review, implementation plan, proposed experiments, owners, and links. For every item identify draft, reviewed, published, or pending status; version; intended audience; and unresolved dependencies. Preserve original IDs when updating an inquiry.

## 13.4 Skill acceptance tests

| Test case | Pass condition |
| - | - |
| First-class communities request | Generates community-agnostic charter and two distinct articles, pad, landing page, argument, session, media and API handoff |
| Reflexive governance request | Connects DPs, Gov Hub, implementation and evaluation; routes rights issues to the separate constitutional inquiry |
| Living the Story workshop | Provides voluntary triads, practice reflection and mobile guest participation without publishing personal material by default |
| Superintelligence inquiry | Identifies testable hypotheses, existing alternatives and counterevidence; distinguishes knowledge infrastructure from AI reasoning capability |
| Restricted private evidence | Does not place private material in public landing pages, clips, or AI summaries |
| Missing connector | Returns draft artifacts with accurate status and no invented deployment |
| Disputed claim and vote | Preserves minority view, cites evidence, distinguishes vote from truth and binding decision |
| Update existing inquiry | Retains ID and source history, updates affected artifacts, logs corrections, avoids duplicate inquiry |

The skill should pass representative cases before deployment and be revised through experience. Its own operation is an instance of reflexive governance: evaluate whether it improves inquiry quality and protects participant agency, then update it based on those observations.

# 14. Reusable launch and audit checklist

- [ ] Authorized community, steward, question, scope and decision policy identified

- [ ] Canonical inquiry ID or draft placeholder; related inquiries checked

- [ ] Evidence ledger, source locators, alternatives, conflicts and uncertainties recorded

- [ ] Problem article establishes problem without predetermining solution

- [ ] Solution article explains mechanism, alternatives, risks and testable proposition

- [ ] Landing page and directory entry link to canonical pad and participation route

- [ ] Pad includes explicit evidence relationships, contribution types, findings and change log

- [ ] Gov Hub argument linked; binding proposals use separate authority and rights review

- [ ] Guest participation, consent, moderation, appeal, export and privacy tested

- [ ] Monday or equivalent session scheduled, with triads and harvest plan

- [ ] Promo, long-form and short-form media have source, consent, captions and inquiry CTA

- [ ] Experiment owner, baseline, measures, safeguards, stop conditions and review date defined where applicable

- [ ] Feedback loops, rights register, DP versions and reopening policy connected

- [ ] Claims and quotations verified; em dashes removed; style and accessibility reviewed

- [ ] Actual launch status, blockers and next owners documented

**Ready for pilot:** The first twelve relevant items can be satisfied through a manual, consented workflow even before all native infrastructure exists. A native release additionally requires the implementation and security acceptance criteria in Section 11. Treat an unchecked item as work to investigate or intentionally defer, not as a reason to claim a capability exists.

# 15. Sources and stewardship

The intellectual foundation is *The Metaweb: The Next Level of the Internet* **[library file, not included]**, particularly Chapter 5 on cognitive freedom, Chapter 11 on the link and bridge (pp. 185–189), Chapter 14 on the lens and context (pp. 237–238), and Chapter 16 on WisdomTech and collective intelligence (pp. 275–278). The book's closing call to live the story we want to tell connects collective cognitive capabilities to our responsibility for the future. The book establishes the conceptual direction; the inquiry lifecycle, Gov Hub data model, guest gateway and API contracts are contemporary proposals.

The immediate design inputs are the November 2026 conversations *Top 7 Integrations* (first-class communities, lenses, community-agnostic inquiry, Gov Hub and APIs), *Compare Article And Paper* (reflexive governance, DPs, rights and the Living Constitution), and *Workshop Copy Writing* (Living the Story, triads, practice pads and low-friction event participation). The recent superintelligence inquiry provides an additional worked example. Editorial guidance: *Metaweb Writing Style Guide v1.0* **[library file, not included]**.

Related public references for further exploration: [Gov Hub](https://govhub.live/), [Desirable Properties](https://book.desirableproperties.org/), [The Teilhard Test](https://teilhardtest.com/), and [Living the Story](https://livethestory.substack.com/). These are destinations and research leads; proposed implementation details require verification against the current systems.

Review this playbook after the first two or three pilots. Invite stewards, implementers, contributors, rights reviewers, and communities using independent interfaces to identify what is missing. Publish versioned changes with reasons, and maintain a small set of reusable templates alongside the evolving methodology.

The point of an inquiry is not to make everyone think alike. It is to create conditions in which we can learn together, recognize where we disagree, and improve our capacity to act wisely.
