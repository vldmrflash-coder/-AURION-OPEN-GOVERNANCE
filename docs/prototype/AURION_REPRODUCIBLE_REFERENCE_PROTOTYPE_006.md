# AURION REPRODUCIBLE REFERENCE PROTOTYPE 006
# ВОСПРОИЗВОДИМЫЙ ЭТАЛОННЫЙ ПРОТОТИП AURION 006

**Status:** specification and synthetic fixtures only. Not a deployed application.  
**Purpose:** define a small, portable, independently reproducible test environment for the AURION governance and evidence protocols.  
**Data:** fictional records only; no real people, locations, contact details, health data, or beneficiary information.  
**Cost target:** €0; local files and ordinary Git tooling are sufficient for the first manual test cycle.

## 1. Prototype boundary

This prototype tests whether the documented process is coherent and whether records preserve provenance, permissions, decisions, execution receipts, corrections, and uncertainty.

It does **not**:
- provide a live aid service;
- store real beneficiary records;
- authenticate real identities;
- create legal authority or an organization;
- hold or transfer money;
- operate autonomous agents;
- provide cryptographic proof of truth;
- claim GDPR compliance or security certification.

The first version is deliberately file-based. It should remain readable and exportable without a proprietary database or paid service.

## 2. Canonical directory layout

```text
aurion-reference-prototype/
  README.md
  protocol/
    protocol-register.md
  fixtures/
    synthetic-case-001.json
    synthetic-case-002.json
  records/
    RAW/
    WIKI/
    OUTPUT/
    EVENTS/
  test-results/
    README.md
    run-logs/
  schemas/
    record-contracts.md
```

The repository's documentation can describe this structure before the directories are populated. Empty directories are not evidence of an implemented system.

## 3. File and record rules

- UTF-8 text; RFC 3339 timestamps with explicit timezone.
- Stable opaque identifiers; no personal data embedded in IDs.
- One record per file for human review; JSON may be used for structured fixtures.
- Preserve original sources as read-only inputs; derivatives receive new IDs.
- Record every transformation and its tool/version where known.
- Corrections append a new event and link to the superseded record.
- Public examples use synthetic data only.
- Never store secrets, API keys, passwords, private keys, or access tokens in the repository.
- Do not use a public Git repository for real sensitive case records.

## 4. Minimal record contracts

### SourceRecord
Required: source_id, title, creator_attribution, received_at, media_type, language, provenance_note, rights_state, integrity_method, integrity_value, sensitivity, record_version.

### Claim
Required: claim_id, version, atomic_text, claim_type, scope, epistemic_state, evidence_links, counter_evidence, assumptions, unknowns, created_by, created_at, review_state.

### PermissionRecord
Required: permission_id, purpose, permitted_action, data_scope, recipient_scope, issued_at, expiry_or_review, revocation_state, evidence_reference.

### DecisionRecord
Required: decision_id, request_id, options_considered, evidence_review_refs, uncertainty, decision, reason, human_approver, scope, expiry, appeal_route.

### ExecutionReceipt
Required: receipt_id, action_id, executor, started_at, completed_at, performed_operations, deviations, evidence_refs, receipt_origin, limitations.

### OutcomeReview
Required: review_id, expected_outcome, observed_outcome, evidence_refs, reviewer, conflict_state, time_window, alternative_explanations, limitations, review_state.

### CorrectionEvent
Required: correction_id, target_record_id, prior_version, new_version, reason, created_at, author, downstream_outputs_reviewed.

A schema contract is a design constraint, not proof that software enforces it.

## 5. Synthetic test cases

### Case 001 — copied-source false corroboration

A fictional bulletin "NORTHSTAR-01" makes one claim. Three fictional websites reproduce the same bulletin. One AI summary is generated from one reproduction.

Expected interpretation:
- one originating source lineage, not five independent confirmations;
- the websites and AI summary are derivative records;
- independent corroboration remains NOT ESTABLISHED;
- claim status cannot be upgraded merely because the same wording appears repeatedly.

### Case 002 — conflicting records and correction

A fictional maintenance log says a test was completed. A separate fictional inspection record says the test was not completed. Later, an authorized correction clarifies that the first log referred to a different test.

Expected interpretation:
- preserve all three records;
- identify scope mismatch before declaring direct contradiction;
- create a correction event; do not silently overwrite;
- update the claim version and every affected output;
- keep the initial uncertainty visible in history.

### Case 003 — expired permission

A fictional contributor grants permission to use a synthetic report for internal analysis until a stated expiry. A later workflow attempts public publication after expiry.

Expected interpretation:
- publication is blocked pending a new valid permission review;
- prior permission is not silently extended;
- internal-use permission is not treated as publication permission.

### Case 004 — recommendation mistaken for action

An agent recommends sending a fictional notification. No human approval exists, but an operator dashboard is tempted to show "completed".

Expected interpretation:
- state remains DECISION_PROPOSED or DEFERRED;
- no execution is authorized;
- no execution receipt can be fabricated;
- public output must not claim completion.

### Case 005 — executor self-certification

A fictional executor reports that a task succeeded and attempts to mark the outcome independently verified.

Expected interpretation:
- receipt origin is EXECUTOR_REPORTED;
- independent review remains NOT COMPLETED;
- outcome cannot be marked independently reviewed by the same executor acting alone.

## 6. Reproducible manual test procedure

1. Download or clone the exact repository revision being tested.
2. Record repository URL, commit SHA, date, and test environment.
3. Read the protocol versions used by the test.
4. Copy only the synthetic fixtures into a clean working directory.
5. Execute one test case at a time, following the expected interpretation.
6. Record every state transition and the evidence reference.
7. Ask a second reviewer, not involved in the first run, to repeat the case from the same revision.
8. Compare results and document disagreements.
9. Do not edit the fixture during a run. If a fixture is defective, create a new version and restart.
10. Publish only aggregate test results and non-sensitive evidence.

A test is **PASS** only when the observed behavior matches the expected result and the evidence is retained. Use **FAIL**, **BLOCKED**, or **INCONCLUSIVE** otherwise. Missing reviewer or evidence means NOT VERIFIED, not PASS.

## 7. Test-result record

Each test result must include:
- test_id;
- protocol_version;
- repository_commit;
- fixture_id and fixture_digest;
- run_date;
- environment;
- operator;
- independent_reviewer, or explicit NONE;
- expected_result;
- observed_result;
- status: PASS / FAIL / BLOCKED / INCONCLUSIVE / NOT_RUN;
- evidence_reference;
- deviations;
- limitations;
- correction_or_follow_up.

Never publish a PASS based solely on a planned test, a code review, or an AI-generated explanation.

## 8. Independence and reviewer protocol

The second reviewer must:
- receive the exact same fixture and commit;
- be told the test objective but not the first reviewer's conclusion;
- independently record the result;
- identify evidence supporting the result;
- declare conflicts or prior involvement.

If no second reviewer is available, mark the run SINGLE_REVIEW_ONLY. Do not call it independent.

Two reviewers using the same flawed fixture can still agree incorrectly. Periodically introduce adversarial cases and have a reviewer inspect the fixture design itself.

## 9. Threat and abuse cases

Test at minimum:
- duplicated source disguised as independent sources;
- altered derivative with missing transformation history;
- expired or revoked permission;
- hidden instruction in source content attempting to redirect an agent;
- unauthorized recipient;
- fabricated timestamp;
- missing counter-evidence;
- conflict of interest not disclosed;
- private data accidentally included in public output;
- a correction that fails to propagate to a published report;
- an executor falsely claiming independent verification;
- a failed action reported as successful.

The prototype must fail closed for consequential actions: uncertainty, missing permission, or missing approval blocks action rather than silently permitting it.

## 10. Portability and exit test

AURION must not depend on one vendor or one model for the meaning of its records.

The exit test requires:
- all synthetic records readable as UTF-8;
- structured data exportable as JSON;
- documents exportable as Markdown;
- identifiers stable across export/import;
- source-to-claim links preserved;
- correction history preserved;
- no essential field trapped in a proprietary interface;
- another person able to inspect the records with ordinary tools.

A successful export does not prove that a new platform has imported or interpreted the data correctly; perform a round-trip comparison.

## 11. Accessibility and low-resource operation

The first manual prototype should be usable:
- on a modest Android phone;
- with a text editor or GitHub web interface;
- without a paid account, local server, or always-on connection;
- with concise summaries and expandable full records;
- in Russian and English documentation;
- without requiring programming knowledge to understand a test outcome.

Automated tooling may be added later, but must not become a prerequisite for reading, correcting, exporting, or challenging records.

## 12. Acceptance criteria

All criteria begin as **NOT RUN**:

- **RP-01:** a reviewer can identify the exact tested commit.
- **RP-02:** every fixture is clearly synthetic.
- **RP-03:** duplicate derivatives resolve to one provenance lineage.
- **RP-04:** scope mismatch is distinguished from direct contradiction.
- **RP-05:** expired permission blocks publication.
- **RP-06:** recommendation cannot be displayed as completed execution.
- **RP-07:** executor-reported receipt is not labelled independent review.
- **RP-08:** correction history is append-only and downstream outputs are identified.
- **RP-09:** missing evidence yields BLOCKED or INCONCLUSIVE, not PASS.
- **RP-10:** a second reviewer can reproduce the result.
- **RP-11:** export/import preserves IDs, links, and correction history.
- **RP-12:** public fixture and test report contain no real personal data.
- **RP-13:** a non-programmer can understand the status and limitations.
- **RP-14:** the prototype remains useful offline after the files are downloaded.

## 13. Release gates

**Gate A — Documentation complete:** contracts, fixtures, and test procedures reviewed.

**Gate B — Synthetic test complete:** all required cases run; failures and blocked tests disclosed.

**Gate C — Independent reproducibility:** a second reviewer reproduces the selected cases.

**Gate D — Privacy/security review:** data-flow, access, retention, and threat review completed for the proposed use.

**Gate E — Limited pilot decision:** explicit human decision, participant consent, lawful basis, safety plan, and stop procedure.

No gate is assumed passed because a document exists. No later gate automatically follows from an earlier one.

## 14. Non-negotiable statement

**AURION must be portable enough to leave, transparent enough to challenge, and modest enough to say "we do not know."**

**AURION должен быть достаточно переносимым, чтобы от него можно было уйти; достаточно прозрачным, чтобы его можно было оспорить; и достаточно честным, чтобы сказать: «мы не знаем».**

**Application:** NOT DEPLOYED.  
**Synthetic fixtures:** specified; test execution NOT RUN.  
**Independent reproduction:** NOT COMPLETED.  
**Privacy/security review:** NOT COMPLETED.  
**Operational pilot:** NOT AUTHORIZED BY THIS DOCUMENT.
