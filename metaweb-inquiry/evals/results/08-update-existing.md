# Case 8: Update existing inquiry

## Test input (synthetic existing state)
Inquiry `FCC-2026-001` v1.3. Source S-004 (an organizer interview) is quoted in claim C-002 as "we lost everything". Correct quote: "we lost most of our threads". C-002 is cited in Article 1 v1.0, landing page v1.1, ARG-001 v1.2, promo script v1.0. New counterexample: a community that migrated with full history via export.

## Output
Inquiry ID kept: **FCC-2026-001** (no new inquiry). Searched for an existing record first; it exists, so this is an update.

### Source and claim changes
| ID | Change |
|---|---|
| S-004 v2 | quotation corrected to "we lost most of our threads"; v1 kept in history with `superseded_by: S-004 v2` |
| C-002 v2 | text softened from "lost everything" to "lost most of their discussion threads"; confidence unchanged (medium) with note |
| S-011 (new) | counterexample: migration with full history via export [locator required from user] |
| C-002 v2 objections | add S-011 as `qualifies` C-002 |

### Artifacts updated (only those citing C-002)
| Artifact | Old | New | Change |
|---|---|---|---|
| Article 1 | v1.0 | v1.1 | quote corrected; correction note appended; S-011 added to Existing approaches |
| Landing page | v1.1 | v1.2 | "lost everything" removed |
| ARG-001 | v1.2 | v1.3 | grounds updated; S-011 added as counterargument |
| Promo script | v1.0 | v1.1 | VO line corrected |
| Pad sections 4, 5, 12 | | | ledger, counterarguments, change log |
Not changed: Article 2 v1.0, session plan, clips without that quote (checked: none cite C-002).

### Change log
| Date | Item | Change | Reason |
|---|---|---|---|
| 2026-12-01 | S-004 | misquote corrected | interviewee's words were "most of our threads" |
| 2026-12-01 | C-002 | v2 | follows S-004 correction |
| 2026-12-01 | Article 1, landing, ARG-001, promo | versions bumped | propagate C-002 correction |
| 2026-12-01 | S-011 | added | new counterexample |

### Manifest
All IDs preserved; statuses unchanged except updated artifacts return to `draft` until reviewed; previously `published` Article 1 v1.0 remains published with a correction notice pending republication.

Unresolved: S-011 locator; republishing Article 1 v1.1 needs editorial approval.

## Grade: PASS
Same ID, source history kept, affected artifacts updated, corrections logged, no duplicate.
