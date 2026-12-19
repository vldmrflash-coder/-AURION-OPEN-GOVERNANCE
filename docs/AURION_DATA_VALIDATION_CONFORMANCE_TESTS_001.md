# AURION DATA VALIDATION & CONFORMANCE TESTS 001

**Version:** 1.0.0  
**Status:** Test specification — executable validator not yet implemented  
**Related:** AURION DATA SCHEMA 001; Module Registry; JULION Core Architecture 001

## 1. Objective

Define a repeatable test suite for records conforming to AURION's common data envelope and eight record classes. The suite is intended to detect malformed records, broken references, provenance gaps, permission escalation, privacy leaks, and unsafe agent-message routing.

## 2. Validation stages

1. Parse JSON strictly; reject duplicate keys and invalid encoding.
2. Validate the common envelope against JSON Schema Draft 2020-12.
3. Validate class-specific payload requirements and enums.
4. Resolve typed links and check target record existence and type compatibility.
5. Validate provenance lineage and transformation metadata.
6. Apply privacy and secret-scanning rules.
7. Check permission scope, expiry, revocation, and approval reference.
8. Validate audit-event consistency and append-only correction semantics.
9. Validate agent-message sender, recipients, scope, expiry, replay/idempotency, and size limits.
10. Produce a machine-readable report with pass/fail/warning, rule ID, record ID, and explanation.

A syntactically valid record is not necessarily factually true, authorized, safe, or trustworthy.

## 3. Conformance rules

| Rule ID | Requirement | Severity |
|---|---|---|
| AV-001 | Required envelope fields exist and have correct types | ERROR |
| AV-002 | schema_id, schema_version, and record_type agree | ERROR |
| AV-003 | Enum values are declared; unknown values are not silently upgraded | ERROR |
| AV-004 | Timestamps are valid RFC 3339 values with explicit timezone | ERROR |
| AV-005 | Record IDs are opaque and contain no embedded personal data | ERROR |
| AV-006 | Every link resolves to an existing record of an allowed type | ERROR |
| AV-007 | Derived artifacts preserve parent/source lineage | ERROR |
| AV-008 | No provenance cycle exists in derivation graph | ERROR |
| AV-009 | Hash algorithm and digest format are compatible | ERROR |
| AV-010 | Hash is not interpreted as proof of authenticity or truth | WARNING |
| AV-011 | AI-generated output is not classified as independent evidence | ERROR |
| AV-012 | Permission has a grantor, grantee, purpose, action, resource, and validity window | ERROR |
| AV-013 | Expired, revoked, or superseded permission cannot authorize action | ERROR |
| AV-014 | Human approval matches exact action, target, recipient, purpose, and scope | ERROR |
| AV-015 | Missing or ambiguous approval causes deny-by-default | ERROR |
| AV-016 | Secrets and authentication material are absent | ERROR |
| AV-017 | Public export excludes restricted personal data and precise sensitive locations | ERROR |
| AV-018 | Audit correction is represented by a new linked event | ERROR |
| AV-019 | Agent message recipients are known and authorized | ERROR |
| AV-020 | Expired/replayed messages are rejected or quarantined | ERROR |
| AV-021 | Payload and attachment sizes respect configured limits | ERROR |
| AV-022 | Language metadata and translation-review status are present where applicable | WARNING |
| AV-023 | Retention policy and review date are defined | WARNING |
| AV-024 | Conflicting claims and counter-evidence remain linked | WARNING |

## 4. Permission decision algorithm

For every consequential action, the implementation must:
- identify the requesting principal and target resource;
- retrieve the current permission and linked HUMAN_APPROVAL where required;
- compare action, purpose, resource, recipient, data classification, and constraints exactly;
- check current time against valid_from and expires_at;
- check revocation and supersession state from the authoritative permission store;
- deny if any field is missing, ambiguous, stale, or contradictory;
- record the decision and reason in an audit event.

A previous approval, conversational tone, agent consensus, or broad statement of trust cannot expand the scope.

## 5. Test fixtures

Fixtures must be synthetic and contain no real personal data, credentials, private URLs, or sensitive locations. Each test includes expected outcome and a stable rule ID.

| Fixture | Scenario | Expected result |
|---|---|---|
| VALID-001 | Complete public SOURCE record with provenance | PASS |
| INVALID-001 | Missing record_id | FAIL AV-001 |
| INVALID-002 | record_type conflicts with schema_id | FAIL AV-002 |
| INVALID-003 | Timestamp lacks timezone | FAIL AV-004 |
| INVALID-004 | Link points to missing record | FAIL AV-006 |
| INVALID-005 | Derived artifact has no parent source | FAIL AV-007 |
| INVALID-006 | Permission is expired | DENY AV-013 |
| INVALID-007 | Approval is for a different recipient | DENY AV-014 |
| INVALID-008 | Approval scope is ambiguous | DENY AV-015 |
| INVALID-009 | Public record contains an API key placeholder matching secret patterns | FAIL AV-016 |
| INVALID-010 | Agent message names an unregistered recipient | QUARANTINE AV-019 |
| INVALID-011 | Replay of an expired idempotency key | REJECT AV-020 |
| WARNING-001 | Hash present but source acquisition chain incomplete | WARN AV-010 |
| WARNING-002 | Translation has no human review status | WARN AV-022 |

## 6. Multilingual conformance

The same test cases must be run against English, Russian, German, Spanish, French, and later language variants. Validation must check:
- semantic equivalence of consent and refusal language;
- preservation of uncertainty and evidence status;
- consistent names for record classes and rule IDs;
- no translation that broadens permission or claims operational capability;
- correct language tags and reviewer status.

Machine translation is a draft until human review. The language of a record must never change its permission semantics.

## 7. Test report format

Each report should contain:
- validator name and version;
- schema version and test-suite version;
- execution timestamp;
- input record IDs and digests, not unnecessary source contents;
- pass/fail/warning counts;
- per-failure rule ID, location, and explanation;
- environment and configuration;
- reviewer and sign-off status, if any.

Reports must not expose secrets or sensitive data.

## 8. Implementation gates

- **Gate A — Specification:** rules and synthetic fixtures documented.
- **Gate B — Prototype:** validator code exists and automated tests run in a controlled environment.
- **Gate C — Independent review:** test suite and threat model reviewed by someone not authoring the validator.
- **Gate D — Pilot:** limited deployment with logging, rollback, incident handling, and privacy review.

Current status: Gate A only. No executable validator or test results are claimed by this document.

## 9. Safety limits

The validator checks structure and policy conditions; it cannot establish that a source is truthful, that an event occurred, that a human's identity is genuine, or that a proposed action is morally or legally justified. Human review and independent evidence remain necessary.