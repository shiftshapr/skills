# The nine relationships, with their tests

Each relationship below is written in canonical form, read as "`from` *relationship* `to`". The definition comes from the BRC-222 vocabulary (version 2.1.0). The test is the relationship argument in your proof; the field names in each entry's `proofTemplate` in `vocabulary.json` follow it line by line, and every argument also states the shared `subject`. If you cannot fill in every line from the two passages and their dates, the relationship does not hold and you should step down to a weaker one or make no bridge.

The relationships sit on two ladders. On the positive ladder, `isSupportedBy` means evidence for, `isCorroboratedBy` adds that the evidence is independent, and `isConfirmedBy` adds that it is conclusive. Independence and conclusiveness are different things: one primary record can confirm without being independent, and two blogs can corroborate each other without settling anything. On the negative ladder, `contradicts` means the two cannot both be true, and `isRefutedBy` adds that the target shows which one is false, with evidence. `isQualifiedBy` sits between the ladders: the claim survives, but smaller.

---

## cites (inverse: isCitedBy)

**Definition.** The source quotes or references the target.

**Test.**
1. The words in `from` that quote, name or link to the target.
2. Which passage in `to` they point at.

**Use it when** the reference itself is what you want on the record, for example to show how far a claim has travelled. Counting `isCitedBy` bridges on a passage is how spread is measured.

**Not to be confused with** agreement. A passage can cite another in order to attack it. When the passage's stance toward what it cites is the point, bridge the stance (`isSupportedBy`, `contradicts` and so on), and add `cites` as a second bridge only if the citation matters too.

---

## isSupportedBy (inverse: supports)

**Definition.** The target gives evidence or argument in favour of the source, which is typically a claim. The target need not be independent of it.

**Test.**
1. The claim in `from`.
2. The evidence or argument in `to`.
3. Why that evidence makes the claim more likely, in one sentence.

**Use it when** the target backs the claim but you cannot show it is independent, or it is an argument rather than a result. This is the safe default for agreement.

**Not to be confused with** `isCorroboratedBy`. If the target comes from the same author, outlet, dataset or press release as the claim, it supports; it does not corroborate.

---

## isCorroboratedBy (inverse: corroborates)

**Definition.** The target independently confirms the source: a separate account, dataset or investigation reaching the same result.

**Test.**
1. The claim in `from`.
2. The result in `to`, and that it matches the claim in subject and scope.
3. What makes `to` independent: a different author, a different dataset, or its own investigation. The passage must show this (for example "our own sampling found"), or the page's byline and source must.

**Not to be confused with** `isConfirmedBy`. Corroboration adds weight; it does not settle. Two independent surveys that agree corroborate each other. Neither is the primary record.

**Watch for** syndication. Wire copy republished by ten outlets is one source, not ten.

---

## isConfirmedBy (inverse: confirms)

**Definition.** The target settles the source as true: a primary record, a replication or a decisive check. It is conclusive, which supports and corroborates are not.

**Test.**
1. The claim in `from`.
2. What kind of decisive evidence `to` is: the primary record itself (an official filing, a court judgment, the dataset, the recording), a replication, or a check that leaves no room for doubt.
3. That it covers the same subject, scope and period as the claim.

**Not to be confused with** an authority saying the same thing. A senior official repeating a claim supports it. The official record that the claim describes confirms it.

---

## contradicts (symmetric)

**Definition.** The source and the target are in tension, or inconsistent with each other. It does not say which of the two is right. It reads the same from either end.

**Test.**
1. The shared subject.
2. The assertion in each passage.
3. Why both cannot be true at once, given their scopes and dates.

**Use it when** two passages conflict and the passages alone do not show who is right, for example two eyewitness accounts, two estimates, or a person's statement then and now.

**Watch for** false conflicts. Check scope and date before you call it. "Unemployment fell in March" and "unemployment rose in 2023" may both be true. Different scope or period usually means `isQualifiedBy` or no bridge at all.

---

## isRefutedBy (inverse: refutes)

**Definition.** The target shows the source to be false, with evidence.

**Test.**
1. The claim in `from`.
2. The evidence in `to`, quoted or described as the passage gives it.
3. Why that evidence makes the claim false, not just doubtful.
4. The dates: the evidence must cover the time the claim is about. An earlier record can refute a later claim about the past. Evidence from before an event cannot refute a claim about that event.

**Not to be confused with** `contradicts`. If `to` merely asserts the opposite, with no evidence in the passage, use `contradicts`. Refutation needs the evidence to be in the anchored passage.

---

## isQualifiedBy (inverse: qualifies)

**Definition.** The target limits, conditions or distinguishes the source: it holds, but not as broadly or as simply as stated.

**Test.**
1. The claim in `from`, with its stated scope.
2. The limit, condition or exception in `to`.
3. What survives: the narrower form of the claim that both passages allow.

**Use it when** the claim is overstated rather than wrong: "drug X cuts risk by 40%" against "the 40% reduction was seen only in patients over 65". If nothing survives, it is `isRefutedBy` or `contradicts`.

---

## extends (inverse: isExtendedBy)

**Definition.** The source builds on the target, taking its idea, method or finding further.

**Test.**
1. The idea, method or finding in `to`.
2. What `from` adds to it.
3. That `from` is later than `to`, by date.

**Not to be confused with** `cites`. Mentioning earlier work is citation. Extension means the source takes the earlier work as its starting point and goes beyond it.

---

## isMemberOf (inverse: hasMember)

**Definition.** The source belongs to the collection, series, set or group the target describes.

**Test.**
1. The item in `from`.
2. The collection, series or set in `to`, and its membership rule if the passage states one.
3. Why the item meets it.

**Use it when** the link is structural: an episode and its series, a paper and the special issue, a claim and the list of claims it appears in. It says nothing about truth, so it is rarely the most useful bridge between two arguments.

---

## No bridge

Make no bridge when the subjects differ, when the link depends on facts outside the two passages, or when the only honest relationship is "these are about the same topic". Topic similarity is what search engines are for. A bridge earns its place by saying something a verifier can check.
