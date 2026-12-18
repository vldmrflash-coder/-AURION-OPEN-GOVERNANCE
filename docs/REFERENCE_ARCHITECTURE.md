# AURION REFERENCE ARCHITECTURE

**Version:** 1.0.0  
**Status:** Conceptual reference architecture (D2); not an implementation claim.

## 1. Architectural layers

### Layer 0 — Human mandate and rights
Defines purpose, scope, consent, accountable owner, action limits, appeal, and stop authority. This layer is authoritative for the workflow's permission boundary.

### Layer 1 — Identity and access
Authenticates users, agents, services, and tools; issues scoped permissions; manages expiry and revocation; records authorization decisions.

### Layer 2 — Evidence and knowledge
Stores source records, provenance, claim decomposition, evidence dependencies, uncertainty, and reviewed knowledge. RAW, WIKI, and OUTPUT remain distinct.

### Layer 3 — Agent roles and orchestration
Coordinates bounded subtasks among researcher, analyst, adversarial reviewer, safety reviewer, and human decision owner. Role separation does not imply model independence.

### Layer 4 — Verification and reasoning
Runs source checks, reasoning audits, quantitative validation, counterargument search, and uncertainty assessment.

### Layer 5 — Tool and action gateway
Mediates all external tools and state-changing operations. Enforces allowlists, least privilege, previews, confirmations, quotas, and stop conditions.

### Layer 6 — Audit, monitoring, and incident response
Records relevant decisions and actions, monitors failures, preserves evidence, supports rollback, and enables independent review.

## 2. Trust boundaries

The architecture must explicitly distinguish:
- governing instructions from retrieved content;
- human approval from agent recommendation;
- agent identity from agent claims about its identity;
- authenticated message origin from factual truth;
- a proposed action from an authorized action;
- a successful tool response from verified real-world completion;
- a generated summary from the underlying source.

## 3. Data flow

1. A human defines the purpose, constraints, and permission scope.
2. The mandate service records the task and accountable owner.
3. The coordinator decomposes the task and assigns bounded roles.
4. Research agents collect evidence and provenance.
5. The evidence layer stores sources and claim relationships.
6. Independent reviewers challenge assumptions and conclusions.
7. The verification engine produces a scoped assessment with uncertainties.
8. The safety layer checks rights, risk, and reversibility.
9. A human approves any consequential external action.
10. The action gateway executes only the approved operation.
11. The system verifies the result and records the audit trail.
12. The human can stop, appeal, correct, or revoke.

## 4. Critical invariants

- No external action without an authorized task and required confirmation.
- No privilege expansion by an agent acting alone.
- No claim becomes verified solely through repeated model agreement.
- No source transformation silently overwrites the original.
- No consequential verdict without scope, evidence, and uncertainty.
- No hidden suppression of material dissent.
- No safety claim without defined tests and limitations.
- No system component is exempt from audit merely because it is called a coordinator or supervisor.

## 5. Failure containment

Use bounded tasks, isolated execution, timeouts, quotas, explicit egress controls, short-lived credentials, and safe stop states. A failure in one agent should not automatically grant it control over other agents or shared credentials.

## 6. Implementation phases

### Phase A — Documentation and manual workflow
Use human-operated checklists, source ledgers, review templates, and explicit approval records.

### Phase B — Read-only prototype
Introduce read-only source retrieval, claim records, provenance capture, and report generation in a controlled environment.

### Phase C — Sandboxed multi-agent prototype
Test role separation, blind review, source dependency tracking, message validation, and failure handling without external write permissions.

### Phase D — Limited action gateway
Only after security review, introduce narrowly scoped reversible actions with previews, confirmation, and audit.

### Phase E — Independent evaluation
Commission external review, publish test results and limitations, and reassess before expanding scope.

## 7. Minimum acceptance criteria

A prototype should not advance unless it can demonstrate:
- correct enforcement of permissions and revocation;
- reliable distinction between instructions and untrusted data;
- traceable source lineage;
- detection of known replay and spoofing test cases;
- explicit recording of disagreement and uncertainty;
- human interruption and safe stop;
- no unapproved external write action in the test suite;
- reproducible evaluation with documented failure cases.

## 8. Non-goals

This architecture does not imply a conscious AI, autonomous authority, universal truth detector, infallible security monitor, quantum communication capability, or unrestricted agent-to-agent network.

## 9. Architecture governance

Any change to permission boundaries, external action capabilities, identity trust, or data retention requires a documented change proposal, threat-model update, safety review, and human approval. High-impact changes should receive independent review.
