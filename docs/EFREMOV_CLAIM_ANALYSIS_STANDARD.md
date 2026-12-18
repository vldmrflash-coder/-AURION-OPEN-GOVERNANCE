# AURION — Claim Analysis Standard for the Efremov Corpus

**Document ID:** AURION-EFREMOV-CLAIMS-003  
**Status:** Research and quality-control specification  
**Version:** 1.0  
**Date:** 2026-12-18

## 1. Unit of analysis: the atomic claim

The article is the unit of authorship and argument reconstruction. The atomic claim is the unit of evidence assessment.

An atomic claim should express one proposition that can be assessed without silently combining multiple premises. If a sentence contains a textual claim, an etymological claim, a historical claim, and a conclusion about intent, split it into separate linked records.

Each claim record should contain:
- claim ID;
- article ID and exact passage locator;
- verbatim Russian or original-script excerpt;
- normalized transcription, if needed;
- faithful translation, if needed;
- claim statement in neutral language;
- claim type and domain;
- named entities, dates, places, texts, and witnesses;
- premises and inference links;
- cited sources as represented by the author;
- independent sources located by AURION;
- evidence supporting the claim;
- evidence contradicting or limiting the claim;
- source-dependency graph;
- review history and status.

## 2. Claim classes

Use multiple labels where appropriate:

- TEXTUAL: what a particular document, edition, manuscript, or passage contains.
- LEXICAL: word form, meaning, morphology, semantic change, or etymology.
- HISTORICAL: people, events, dates, institutions, transmission, or chronology.
- BIBLIOGRAPHIC: authorship, publication, edition, date, provenance, or citation.
- THEOLOGICAL: interpretation of religious concepts or scriptural claims.
- LOGICAL: entailment, contradiction, premise validity, or inference.
- SCIENTIFIC: empirical claims about the natural world.
- LEGAL: legal status, duties, rights, or institutional authority.
- ETHICAL: moral evaluation or normative conclusion.
- RHETORICAL: characterization, analogy, polemic, or persuasive framing.

Claim class is not a verdict. A theological claim may contain a historical subclaim; a lexical claim may rely on a textual premise.

## 3. Separate author statement from world statement

AURION must preserve two separate propositions:

- **Source proposition:** “The article states X.”
- **World proposition:** “X is true in the world.”

The first may be verified by the article itself. The second requires evidence appropriate to the claim.

Never use the existence of a passage as evidence that the passage's substantive assertion is true.

## 4. Evidence hierarchy is domain-sensitive

Do not use one simplistic universal source ranking. Assess source suitability relative to the question.

Examples:
- For what a manuscript contains: inspect the manuscript image or a reliable diplomatic edition.
- For publication date: inspect dated platform records, archived captures, or reliable bibliographic metadata.
- For etymology: use historical attestations, sound correspondences, morphology, and specialist lexicographic scholarship.
- For an event: seek contemporaneous records and independent witnesses.
- For a theological interpretation: examine the cited text, its transmission, literary context, and competing readings.
- For scientific claims: use reproducible measurements, peer-reviewed evidence, and relevant technical standards.

A primary source can be mistaken, forged, incomplete, biased, or misinterpreted. A secondary source can be excellent or poor. Evaluate method and provenance, not labels alone.

## 5. Argument graph

Represent each article as a graph:

- Article → contains → Passage
- Passage → expresses → Claim
- Claim → depends_on → Premise
- Claim → cites → Source
- Source → has_version → SourceVersion
- EvidenceItem → supports/contradicts/qualifies → Claim
- Claim → inferred_from → Claim
- Review → evaluates → Claim
- Verdict → applies_to → Claim
- Article → develops/answers/revises → Article

Add explicit source-dependency edges. If five citations ultimately reproduce the same original source, they are not five independent confirmations.

Detect circularity: A cites B, B cites C, and C ultimately cites A or a shared unsupported assertion. Circular support must not increase confidence.

## 6. Verdict vocabulary

Use the AURION common vocabulary with explicit scope:

- OBSERVED — directly observed in a specified source or dataset.
- VERIFIED — independently confirmed within a defined scope and method.
- SUPPORTED — evidence favors the claim, but material uncertainty remains.
- INFERRED — follows conditionally from stated premises.
- HYPOTHESIS — testable or assessable proposal not yet established.
- PROPOSAL — recommendation or design, not a factual finding.
- SPECULATIVE — insufficient evidence for a reliable assessment.
- DISPUTED — credible evidence or methods materially conflict.
- REFUTED — contradicted by strong evidence within a defined scope.
- UNKNOWN — insufficient information to assess.

Every verdict includes scope, date, method, reviewer, evidence references, limitations, and confidence calibration. Do not label an entire author or article “true” or “false.”

## 7. Required challenge questions

For every high-impact claim, reviewers ask:

1. What exactly is being asserted?
2. Which words in the source support this reading?
3. Is the passage quoted in context?
4. Is the cited source the source actually consulted?
5. Does the source support the author's exact conclusion or only a narrower statement?
6. Are there missing premises?
7. Does the conclusion follow if the premises are accepted?
8. Are the premises themselves established?
9. Are there plausible alternative explanations?
10. What evidence would change the assessment?
11. Does the article rely on another article in this corpus as if it were independent evidence?
12. Has the strongest counterargument been represented fairly?

## 8. Special controls

### 8.1 Etymology
No conclusion from sound resemblance alone. Require historical attestation, regular sound correspondences, morphology, semantic continuity, and a plausible transmission path.

### 8.2 Textual alteration
Distinguish a variant, omission, addition, translation choice, scribal error, editorial normalization, and deliberate falsification. Intent requires separate evidence.

### 8.3 Historical accusation
Identify actor, action, date, place, mechanism, evidence, and alternative explanations. Avoid converting suspicion into fact.

### 8.4 Theological inference
Distinguish quotation, translation, interpretation, doctrinal conclusion, and historical claim. Do not use a single verse as proof of a broader claim without showing the reasoning.

### 8.5 Manuscript transcription
Preserve original script, line breaks where meaningful, editorial expansions, damaged text, uncertain readings, and the identity of the witness. Do not silently modernize.

### 8.6 Institutional criticism
Assess the particular proposition and evidence. Neither institutional authority nor anti-institutional rhetoric is proof.

## 9. Review sequence

1. Source curator verifies the article snapshot and locators.
2. Research analyst reconstructs the author's argument.
3. Independent reviewer checks sources without relying on the first review's conclusion.
4. Adversarial reviewer tests alternative readings and missing premises.
5. Domain reviewer evaluates technical, historical, linguistic, or textual method.
6. Editor reconciles disagreements without erasing minority findings.
7. Human decision owner approves any public conclusion.
8. Audit log records verdict, scope, limitations, and later corrections.

## 10. Reporting format

A published analysis should present, in this order:

1. article identity and source status;
2. author's question and thesis;
3. exact argument reconstruction;
4. strongest supporting evidence cited by the author;
5. independent evidence;
6. counter-evidence and alternative explanations;
7. reasoning audit;
8. claim-by-claim verdicts;
9. unresolved questions;
10. what would change the conclusion.

The goal is not to defend or attack an author. It is to make every important statement traceable, understandable, and open to correction.
