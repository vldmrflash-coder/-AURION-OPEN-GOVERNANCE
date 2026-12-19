# AURION DATA SCHEMA 001

**Version:** 1.0.0  
**Status:** Normative data-design specification; documentation only  
**Assessment date:** 2026-12-19  
**Target serialization:** JSON  
**Target validation dialect:** JSON Schema Draft 2020-12  
**Related modules:** AUR-00, AUR-01, AUR-02, AUR-03, AUR-04, AUR-06, AUR-07, AUR-08, AUR-19

## 1. Purpose and boundary

This specification defines a common record envelope and eight interoperable record classes: SOURCE, CLAIM, EVIDENCE, ARTIFACT, PERMISSION, AUDIT_EVENT, AGENT_MESSAGE, and HUMAN_APPROVAL. It aligns the data contract with the module registry, the RAW/WIKI/OUTPUT model, provenance requirements, and explicit human authorization.

This is a design contract, not a deployed database, access-control service, cryptographic ledger, evidence-verification engine, or operational agent network. The accompanying JSON Schema validates the common envelope only; class-specific semantic validation remains a required implementation task.

## 2. Normative principles

1. Preserve original source bytes separately from derivatives. Never silently rewrite a RAW source.
2. Every derivative records its parent/source links and transformations.
3. A hash can detect byte changes relative to a recorded digest; it does not prove who created a file, when an event occurred, or whether a claim is true.
4. Generated model output is an ARTIFACT, not EVIDENCE of the factual claims it contains.
5. A CLAIM must retain its epistemic status and links to supporting and contradicting material.
6. Authorization is enforced outside the model. Natural-language text, role labels, agent consensus, or a previous unrelated approval are not permission tokens.
7. HUMAN_APPROVAL is explicit, scoped, purpose-bound, recipient/target-bound where relevant, time-limited, and revocable. Any material change requires fresh approval.
8. Default to data minimization. Never place passwords, API keys, private keys, recovery phrases, session cookies, or authentication codes in records.
9. Public records must not expose private personal data, precise sleeping locations, private contact details, identity documents, or sensitive case material.
10. Unknown fields must not silently expand authority or change security meaning.

## 3. Record envelope

Every record uses these common fields:

| Field | Type | Required | Meaning |
|---|---|---:|---|
| schema_id | string | yes | Stable schema family identifier, e.g. `aurion.claim` |
| schema_version | string | yes | Semantic version of this record contract |
| record_id | string | yes | Globally unique opaque ID; UUID/ULID recommended |
| record_type | enum | yes | One of the eight record classes |
| created_at | date-time | yes | UTC RFC 3339 timestamp |
| updated_at | date-time | no | UTC timestamp of the latest permitted metadata revision |
| actor_ref | string | yes | Pseudonymous principal or service identifier |
| classification | enum | yes | PUBLIC, INTERNAL, CONFIDENTIAL, RESTRICTED |
| lifecycle | enum | yes | DRAFT, ACTIVE, SUPERSEDED, WITHDRAWN, RETIRED |
| payload | object | yes | Record-class-specific fields |
| links | array | no | Typed references to related records |
| provenance | object | yes | Origin, acquisition and transformation metadata |
| retention | object | yes | Retention class and review/deletion policy |
| extensions | object | no | Namespaced, non-authoritative extension data |

Timestamps must include an explicit timezone; UTC (`Z`) is preferred. IDs are opaque and must not encode names, birth dates, addresses, or other personal information. A record's `record_type` must agree with `schema_id` and the payload contract.

## 4. Record classes

### 4.1 SOURCE — original or externally acquired material

Required payload:
- `source_kind`: FILE, WEB_PAGE, VIDEO, AUDIO, MESSAGE, DATASET, PHYSICAL_DOCUMENT, OTHER.
- `title`: short descriptive title.
- `origin`: source URI or a controlled descriptive locator; omit private URLs from public exports.
- `acquired_at`: timestamp or null if unknown.
- `acquisition_method`: USER_UPLOAD, PUBLIC_WEB, CONNECTOR, MANUAL_CAPTURE, OTHER.
- `media_type` and `language`, where known.
- `content_digest`: algorithm and digest, or null if not computed.
- `rights_basis`: LICENSED, USER_PROVIDED, PUBLIC_DOMAIN, PERMISSION_GRANTED, UNKNOWN, RESTRICTED.

A SOURCE describes material and its capture, not the truth of its contents. Keep the original file in RAW storage; extracted text, OCR, transcription, translation and normalization are separate ARTIFACT records.

### 4.2 CLAIM — atomic proposition under review

Required payload:
- `statement`: one bounded proposition.
- `claim_class`: OBSERVED, VERIFIED, SUPPORTED, INFERRED, HYPOTHESIS, PROPOSAL, SPECULATIVE, DISPUTED, REFUTED, UNKNOWN.
- `scope`: conditions, population, time and domain to which the statement applies.
- `assessment`: short rationale and limitations.
- `review_status`: UNREVIEWED, IN_REVIEW, REVIEWED, CONTESTED.

Links must identify supporting, contradicting, contextual and derivative records with typed relations. A claim's status is not a numeric probability unless a separately documented method defines one. Repeated derivatives of one source do not count as independent corroboration.

### 4.3 EVIDENCE — material relevant to evaluating a claim

Required payload:
- `evidence_kind`: PRIMARY_SOURCE, SECONDARY_SOURCE, DIRECT_OBSERVATION, TEST_RESULT, MEASUREMENT, EXPERT_REVIEW, COUNTER_EVIDENCE, OTHER.
- `description`: what the material actually shows.
- `reliability_notes`: known limitations, provenance gaps and possible dependencies.
- `independence_group`: identifier for sources sharing an origin, if known.

Evidence links to one or more CLAIM records and SOURCE/ARTIFACT records. Evidence is not automatically conclusive; preserve contrary material and uncertainty. A model-generated statement without independently checkable source material is not evidence merely because it is fluent or repeated.

### 4.4 ARTIFACT — derived or generated output

Required payload:
- `artifact_kind`: TRANSCRIPT, OCR, TRANSLATION, SUMMARY, REPORT, DATA_EXPORT, MODEL_OUTPUT, CODE, CONFIGURATION, OTHER.
- `title`, `format`, `content_locator` (where stored).
- `method`: concise transformation description.
- `tool_name` and `tool_version`, when known.
- `review_state`: UNREVIEWED, HUMAN_REVIEWED, INDEPENDENTLY_CHECKED, REJECTED.

Must link to input SOURCE/ARTIFACT/CLAIM records. Record human edits and material transformations. Never replace the original SOURCE with an artifact.

### 4.5 PERMISSION — machine-enforceable authorization description

Required payload:
- `grantor_ref`, `grantee_ref`.
- `actions`: explicit allowlisted action identifiers.
- `resources`: exact resource identifiers or narrowly defined resource scope.
- `purpose`: specific purpose.
- `valid_from`, `expires_at`.
- `status`: ACTIVE, EXPIRED, REVOKED, SUPERSEDED.
- `approval_ref`: HUMAN_APPROVAL record, where human approval is required.
- `constraints`: recipient, data classes, rate/quantity, geography or other applicable bounds.

Permissions deny by default. No wildcard authority over all people, accounts, data or future tasks. The enforcement layer must check the current status at the time of action; cached permission must not outlive expiry or revocation.

### 4.6 AUDIT_EVENT — append-oriented record of a decision or action

Required payload:
- `event_kind`: CREATE, READ, EXPORT, TRANSFORM, REVIEW, APPROVE, DENY, REVOKE, EXECUTE, ERROR, QUARANTINE, DELETE, OTHER.
- `subject_ref`, `action`, `target_ref`.
- `outcome`: SUCCESS, FAILURE, DENIED, PARTIAL, UNKNOWN.
- `reason_code` and `correlation_id`.
- `permission_ref` and `approval_ref`, if applicable.

Audit records should be append-only by design. Corrections are new linked events, not silent edits. This specification does not claim cryptographic immutability or deployed tamper resistance. Logs must be minimized and access-controlled; do not log secrets or unnecessary personal content.

### 4.7 AGENT_MESSAGE — inspectable machine-to-machine envelope

Required payload:
- `message_id`, `sender_ref`, `recipient_refs`.
- `message_kind`: TASK, RESULT, REQUEST, RESPONSE, ALERT, REVIEW, CONTROL, OTHER.
- `task_scope`, `body_locator` or bounded `body`.
- `permission_ref`, if the message requests privileged work.
- `issued_at`, `expires_at`, `correlation_id`, `idempotency_key`.
- `classification`, `schema_version`, and integrity metadata where available.

Validate sender identity, recipient authorization, scope, expiry, replay/idempotency and payload limits before routing. Unknown recipients or invalid permissions are rejected or quarantined. A signature, authenticated sender, or valid message format does not establish that the message is truthful.

### 4.8 HUMAN_APPROVAL — explicit human decision

Required payload:
- `human_principal_ref`.
- `decision`: APPROVE, REJECT, REVOKE, PAUSE.
- `action`, `target_ref`, `recipient_refs` (when relevant).
- `purpose`, `scope`, `conditions`.
- `decided_at`, `expires_at`.
- `confirmation_method` and `decision_context_ref`.
- `supersedes_ref`, if replacing an earlier decision.

Approval is valid only for the exact stated action, target, recipient, purpose and time window. Silence, inferred intent, broad historical consent, AI interpretation, or consent given for a different task is not approval. A user can revoke future authorization; completed actions remain in the audit history and may require separate remediation.

## 5. Typed relationships

Use links as objects with `relation`, `target_record_id`, and optional `note`. Recommended relation vocabulary:

- SOURCE → DERIVED_INTO → ARTIFACT
- SOURCE / ARTIFACT → SUPPORTS or CONTRADICTS → CLAIM
- EVIDENCE → EVALUATES → CLAIM
- CLAIM → QUALIFIES or DISPUTES → CLAIM
- ARTIFACT → DERIVED_FROM → SOURCE / ARTIFACT / CLAIM
- PERMISSION → AUTHORIZED_BY → HUMAN_APPROVAL
- AUDIT_EVENT → RECORDED_PERMISSION / RECORDED_APPROVAL → PERMISSION / HUMAN_APPROVAL
- AGENT_MESSAGE → USES_PERMISSION → PERMISSION
- HUMAN_APPROVAL → SUPERSEDES → HUMAN_APPROVAL

Reject dangling references, invalid relation/type combinations, self-links where prohibited, and cycles in derivation lineage. Claim-to-claim logical relations may be cyclic only when explicitly represented and reviewed.

## 6. Provenance, privacy and retention

The provenance object should include:
- `origin_type`, `origin_ref`, `acquired_at`, `acquisition_method`;
- `transformations[]` with actor/tool, timestamp, method and input/output references;
- `parent_record_ids[]`;
- `digest` with algorithm and value where appropriate;
- `provenance_quality`: COMPLETE, PARTIAL, SELF_REPORTED, UNKNOWN.

Classification:
- PUBLIC: deliberately approved for public release.
- INTERNAL: routine project working data.
- CONFIDENTIAL: restricted to named roles or participants.
- RESTRICTED: highly sensitive material requiring a separately approved secure environment.

Retention must include `policy_id`, `review_at` and `disposition` (RETAIN, ARCHIVE, DELETE, REVIEW). Legal holds and safety requirements may override routine schedules. Do not promise deletion from backups or third-party systems unless it has been verified.

## 7. Validation and versioning

- Validate syntax against the declared JSON Schema dialect and semantics against the relevant record-class rules.
- Require all common fields; reject invalid enum values, malformed timestamps, oversized payloads and unapproved external references.
- Unknown top-level fields are rejected in the base contract. Extensions must be namespaced and must not alter authorization, identity, classification or provenance semantics.
- A minor version may add backward-compatible optional fields. A major version may change required fields, enums or semantics.
- Migrations must be deterministic, documented, reversible where feasible, and preserve the original record and migration lineage.
- Never silently coerce unknown statuses to a more trusted status.
- A schema upgrade is not evidence that stored records were migrated or validated.

## 8. Example record (synthetic, non-personal)

```json
{
  "schema_id": "aurion.claim",
  "schema_version": "1.0.0",
  "record_id": "01JEXAMPLECLAIM000000000001",
  "record_type": "CLAIM",
  "created_at": "2026-12-19T10:00:00Z",
  "actor_ref": "principal:reviewer-demo",
  "classification": "INTERNAL",
  "lifecycle": "DRAFT",
  "payload": {
    "statement": "The example source file contains three pages.",
    "claim_class": "UNREVIEWED",
    "scope": "Synthetic test fixture only.",
    "assessment": "Requires direct inspection of the original file.",
    "review_status": "UNREVIEWED"
  },
  "links": [
    {
      "relation": "SUPPORTED_BY",
      "target_record_id": "01JEXAMPLESOURCE000000000001"
    }
  ],
  "provenance": {
    "origin_type": "TEST_FIXTURE",
    "origin_ref": "fixture:example-source",
    "acquired_at": "2026-12-19T09:59:00Z",
    "acquisition_method": "MANUAL_CAPTURE",
    "transformations": [],
    "parent_record_ids": [],
    "provenance_quality": "COMPLETE"
  },
  "retention": {
    "policy_id": "test-fixture-short",
    "review_at": "2027-01-19T00:00:00Z",
    "disposition": "DELETE"
  }
}
```

The example is illustrative; its target SOURCE record is not included. It is not a complete validation fixture.

## 9. Implementation acceptance gates

Before P3 can be claimed, an implementation must demonstrate:
1. Schema validation for all eight record classes, including positive and negative test cases.
2. Referential integrity and permitted relation/type combinations.
3. Provenance preservation through ingest, OCR, translation, summarization and export.
4. No silent mutation of RAW originals.
5. Permission expiry/revocation enforcement outside the model.
6. HUMAN_APPROVAL scope mismatch, expiry, replay and revocation tests.
7. Audit correction as linked events; secret redaction and access-control tests.
8. Privacy-classification enforcement and public-export scanning.
9. Deterministic migration tests with retained source versions.
10. Reproducible test fixtures and documented failure modes.

Independent validation (V4) additionally requires an independent reviewer, reproducible evaluation, failure analysis and a residual-risk statement.

## 10. Current status

**Documented / design only (D2 target).** This document defines a proposed data contract. It does not establish that a database, validator, permission enforcement service, audit ledger, or agent messaging runtime exists. The JSON Schema dialect is the target; a complete class-specific machine schema and executable conformance suite remain future implementation work.

---
**Design rule:** Preserve the source. Label the claim. Show the evidence. Scope the permission. Record the decision. Never let an AI infer authority.
