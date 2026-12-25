# Worked examples

These passages are invented for illustration, and the URLs use example.org. Each shows the breakdown, the choice and the near miss that was rejected.

## 1. One claim, three kinds of agreement

`from` (a local news site, 3 March 2026): "Lead levels in Riverton's tap water exceeded the federal action level of 15 parts per billion in more than a quarter of homes tested last year."

| Target | Breakdown of the target | Relationship |
|---|---|---|
| The same outlet's follow-up, 10 March: "As we reported last week, more than a quarter of Riverton homes tested above 15 ppb." | Same subject and scope. Same source. Basis: its own earlier story. | `isSupportedBy` at most, and arguably only `cites`. It adds no new evidence, so `cites` is the more honest choice. |
| A university study, 20 April: "Our team sampled 412 Riverton homes independently of the city's program; 29% exceeded 15 ppb." | Same subject, same threshold, same period. Different investigators, own sampling. | `isCorroboratedBy`. The passage itself states its independence. |
| The utility's annual compliance report: "2025 monitoring results: 90th percentile 21 ppb; 31 of 112 sites (27.7%) above 15 ppb." | The primary record the claim describes. | `isConfirmedBy`. This is the record itself, so it settles the claim. |

Near miss: calling the university study `isConfirmedBy`. It is strong and independent, but it is not the primary record and not a replication of the city's own testing. Corroboration is the accurate step.

## 2. Contradicts or refutes

`from` (a witness interview, 5 June): "The alarm went off just after 9 pm, and the building was empty by then."

`to` (a second witness, 6 June): "I was still inside on the third floor when the alarm sounded around 9."

Breakdown: same subject (the building at the time of the alarm) and the same period. The first says it was empty; the second says she was inside. They cannot both be true. Neither passage offers evidence beyond the speaker's word.

Choice: `contradicts`. It does not say who is right.

Now suppose `to` is instead the fire department's incident log: "21:04 alarm activation. 21:11 crew entered; two occupants evacuated from floor 3." That passage is a timestamped record showing people inside after the alarm. The choice becomes `isRefutedBy`, because the evidence is in the anchored passage.

## 3. Qualifies

`from` (a health newsletter): "The new vaccine cuts hospitalisations by 60%."

`to` (the trial's published results): "Efficacy against hospitalisation was 61% in participants aged 65 and over; in those under 65 the reduction was 22% and not statistically significant."

Breakdown: same subject. The claim states no age limit; the target shows the 60% figure holds only for the over-65 group.

Choice: `isQualifiedBy`. What survives is "cuts hospitalisations by about 60% in people aged 65 and over". Near miss: `isRefutedBy`. The claim is not false for everyone, only overstated.

## 4. Thinking from the other end

You are reading a dataset release and notice it backs a claim you saw earlier. You think "this dataset supports that claim". Pass `--relationship supports` with the dataset as `--from`. `bridge.py` resolves `supports` to the canonical `isSupportedBy`, swaps the ends, and stores "claim isSupportedBy dataset". Read it aloud to check it.

## 5. Extends

`from` (a 2026 paper): "Building on the reading-trail method of Smith (2019), we add confidence scores to each trail so later readers can weigh them."

`to` (Smith 2019): "We propose that readers leave short trails recording which passages they judged important."

Breakdown: `to` gives a method; `from` takes it as its starting point and adds something. `from` is later.

Choice: `extends`. Near miss: `cites`. `from` does cite Smith, but the more informative relationship is that it builds on the method.

## 6. No bridge

`from`: "Remote work raised productivity at software firms in 2021."

`to`: "Office occupancy in Chicago fell to 40% of pre-pandemic levels in 2021."

Same broad topic, different subjects and different assertions. Neither supports nor contradicts the other without outside reasoning. Make no bridge.
