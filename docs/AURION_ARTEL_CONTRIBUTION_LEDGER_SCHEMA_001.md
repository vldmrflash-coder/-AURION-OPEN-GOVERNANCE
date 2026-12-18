# AURION ARTEL CONTRIBUTION LEDGER SCHEMA 001

**Status:** Proposed data schema; no live ledger service is implied.  
**Version:** 1.0.0  
**Purpose:** Traceable and correctable records of agreed project contributions.

## 1. Design requirements

The ledger records work evidence and agreed project accounting. It is not a ranking of people, a measure of spiritual status, a universal productivity score, or an automatic payroll system.

The ledger must:
- use stable record and task identifiers;
- identify the charter version that governs the work;
- distinguish submitted, reviewed, accepted, rejected, and disputed work;
- preserve source and artefact provenance;
- separate time, quality review, expenses, compensation, and attribution;
- support corrections without silently erasing prior entries;
- minimize personal data;
- restrict private financial details to authorized reviewers;
- export to an ordinary, documented format.

## 2. Core record fields

| Field | Required | Meaning |
|---|---|---|
| record_id | Yes | Unique immutable ledger-entry identifier |
| project_id | Yes | Project/artel identifier |
| charter_version | Yes | Version of the agreed charter |
| task_id | Yes | Task identifier from the approved work plan |
| contributor_id | Yes | Stable participant identifier; public pseudonym may be used |
| contribution_type | Yes | Research, writing, review, engineering, coordination, expense, equipment, etc. |
| description | Yes | Factual description of work performed |
| submitted_at | Yes | Timestamp with timezone |
| artefact_ref | Conditional | File, commit, version, or deliverable reference |
| source_refs | Conditional | Sources used or transformed |
| effort_value | Optional | Time or other pre-agreed measure |
| effort_unit | Conditional | Hours, accepted task units, pages reviewed, etc. |
| expense_amount | Conditional | Approved expense amount |
| expense_currency | Conditional | ISO currency code |
| evidence_ref | Conditional | Receipt, work product, or supporting evidence |
| review_status | Yes | submitted / in_review / accepted / rejected / disputed |
| reviewer_id | Conditional | Reviewer identifier |
| review_note | Conditional | Evidence-based acceptance or correction note |
| allocation_units | Conditional | Units under the pre-agreed formula |
| attribution | Optional | Public credit or authorship statement |
| privacy_class | Yes | public / project_private / restricted |
| created_by | Yes | Human or system identity that created the entry |
| created_at | Yes | Creation timestamp |
| supersedes_record_id | Optional | Prior record corrected by this record |
| dispute_id | Optional | Linked dispute record |

## 3. Separate event log

Do not overwrite the original entry when its status changes. Append an event:

- event_id;
- record_id;
- event_type;
- previous_status;
- new_status;
- actor_id;
- timestamp;
- reason;
- evidence_ref;
- reviewer/approver where required.

This supports a chronological audit trail. Access to the event log must itself be controlled and logged.

## 4. Review states

- **submitted:** contributor has recorded the work; not yet accepted.
- **in_review:** a reviewer is checking the agreed criteria.
- **accepted:** the specified output met the stated acceptance criteria.
- **rejected:** criteria were not met; reasons and remediation path are recorded.
- **disputed:** a participant contests the description, attribution, evidence, status, or allocation.

A rejected task does not erase the fact that work was attempted. It may affect allocation only as the charter explicitly provides.

## 5. Allocation integrity

The allocation engine, if ever implemented, must read only:
- the approved charter version;
- accepted and eligible contribution entries;
- approved expenses;
- actual reconciled available funds;
- explicit reserve and obligation rules.

It must not infer weights from popularity, seniority, personal beliefs, demographic attributes, AI sentiment analysis, or hidden reputation scores.

Before distribution, produce a human-readable statement showing:
1. actual receipts;
2. restricted funds and obligations;
3. approved expenses;
4. available distributable amount;
5. eligible participants and accepted units;
6. formula and rounding;
7. proposed individual allocations;
8. unresolved disputes and withheld amounts;
9. human approvals.

No payment is triggered by ledger calculation alone.

## 6. Privacy and access

Suggested access:
- contributor: own entries and relevant project terms;
- project steward: project records needed for coordination;
- reviewer: entries necessary for assigned review;
- treasury custodian: financial details required for reconciliation;
- independent auditor: proportionate access under a defined mandate;
- public: redacted aggregate report and public deliverables only.

Do not publish home addresses, identity documents, bank details, private messages, sensitive beliefs, or personal hardship narratives in the ledger.

## 7. Example record (illustrative, not a real participant)

| Field | Example |
|---|---|
| record_id | ARTEL-DEMO-0001 |
| project_id | ARTEL-DEMO |
| charter_version | 1.0 |
| task_id | TASK-003 |
| contributor_id | MEMBER-PSEUDO-02 |
| contribution_type | source_review |
| description | Checked five cited public sources against the draft |
| submitted_at | 2026-01-15T14:30:00Z |
| artefact_ref | review-note-v2 |
| effort_value | 2 |
| effort_unit | hours |
| review_status | accepted |
| allocation_units | 1 (only if charter defines this rule) |
| privacy_class | project_private |

## 8. Integrity limitations

A hash can help verify that a file matches a known digest. It does not prove that the file's contents are true, that the claimed contributor authored it, or that the evidence is complete. Authentication, independent review, provenance, and correction procedures remain necessary.

## 9. Implementation gate

Start with a human-readable spreadsheet or version-controlled CSV and a written charter. Do not automate payment, membership sanctions, reputation scoring, or agent permissions in the first pilot. Test correction, privacy, export, and dispute handling before adding automation.

**LEDGER PRINCIPLE:** Record the work accurately; protect the person; preserve the history; never confuse a metric with a human being.
