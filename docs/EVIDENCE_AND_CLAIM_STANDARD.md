# AURION EVIDENCE AND CLAIM STANDARD

**Version:** 1.0.0  
**Status:** Research integrity standard

## 1. Why this standard exists

AURION documents may contain scientific facts, technical proposals, interpretations, forecasts, and speculative ideas. Readers must be able to tell which is which.

## 2. Claim classes

- **OBSERVED:** directly recorded under stated conditions.
- **VERIFIED:** independently checked against reliable evidence or reproducible tests.
- **SUPPORTED:** backed by credible sources, but not independently reproduced by the project.
- **INFERRED:** follows from stated premises and reasoning; premises may still require testing.
- **HYPOTHESIS:** testable explanation or prediction not yet established.
- **PROPOSAL:** suggested design, policy, or future work.
- **SPECULATIVE:** conceivable but currently lacking adequate evidence or a clear validation path.
- **DISPUTED:** credible sources or reviewers materially disagree.
- **REFUTED:** contradicted by strong evidence within a defined scope.
- **UNKNOWN:** available information does not justify a conclusion.

These labels are not a universal numerical ranking. A claim's status depends on its domain, methods, evidence quality, and scope.

## 3. Minimum claim record

For every consequential factual or technical claim, provide where possible:
1. exact claim and scope;
2. source or dataset;
3. source date and access date;
4. method of observation or analysis;
5. assumptions and definitions;
6. uncertainty and limitations;
7. relevant counter-evidence;
8. verification status;
9. responsible author or reviewer;
10. date of last review.

## 4. Source evaluation

Consider:
- proximity to the original event, measurement, or document;
- method transparency;
- expertise relevant to the specific question;
- independence and conflicts of interest;
- corroboration by independent sources;
- correction history;
- reproducibility and data availability.

No source type is automatically infallible. Primary sources can be incomplete or misleading; secondary sources can provide valuable synthesis. Evaluate each source in context.

## 5. Scientific and technical claims

A paper, preprint, simulation, benchmark, demonstration, or product announcement supports different kinds of conclusions. Do not treat them as interchangeable.

Report:
- experimental or computational setup;
- sample size and selection;
- controls and baselines;
- metrics and uncertainty;
- failure cases;
- replication status;
- limits on generalization.

A successful demonstration does not prove reliability in all environments or safety at scale.

## 6. Confidence language

Prefer qualitative, explained confidence over unsupported percentages. If a numerical probability is used, state the model, assumptions, calibration basis, and uncertainty.

## 7. Corrections

When a claim is materially wrong:
- correct it in the document;
- explain what changed and why;
- link to the supporting evidence;
- preserve version history;
- notify affected readers where practical.

## 8. No evidence laundering

Do not cite an AI-generated summary as if it were the original source. Trace claims to the underlying source. AI output may help discover questions, but it is not independent corroboration of itself.
