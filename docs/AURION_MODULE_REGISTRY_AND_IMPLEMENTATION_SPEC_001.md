# AURION MODULE REGISTRY & IMPLEMENTATION SPECIFICATION 001

**Version:** 1.0.0  
**Status:** Normative project-planning document; documentation only.  
**Assessment date:** 2026-12-19  
**Branch:** `main`

## 1. Purpose

This registry turns AURION's written architecture into a traceable engineering backlog. It identifies module boundaries, inputs, outputs, dependencies, maturity, risks, and evidence required for acceptance.

It does not assert that any listed module is implemented. A document, a design, a prototype, and an independently validated service are different things.

## 2. Maturity and evidence rules

The project maturity scale is defined in `RESEARCH_ROADMAP.md`:

- **P0 — Principle:** normative commitment.
- **R1 — Research:** research question or direction.
- **D2 — Design:** documented architecture, policy, or specification.
- **P3 — Prototype:** working implementation with bounded, reproducible tests.
- **V4 — Validated:** independently evaluated within a declared scope.

Promotion requires evidence attached to a specific version:
- P0 → R1: a scoped research question and method.
- R1 → D2: documented requirements, alternatives, assumptions, threat model, and acceptance criteria.
- D2 → P3: source code or configured system, reproducible setup, test data, test results, and known limitations.
- P3 → V4: independent review, reproducible evaluation, failure analysis, and residual-risk statement.

**No P3 or V4 implementation is confirmed by this registry.** The current repository evidence is primarily principles, research notes, and design documents.

## 3. Registry fields

Each module entry defines:
- **ID:** stable module identifier.
- **Purpose:** bounded responsibility.
- **Inputs / outputs:** data and artifacts handled.
- **Dependencies:** modules or controls required first.
- **Maturity:** current documented state, not an aspiration.
- **Acceptance evidence:** what must be demonstrated before promotion.
- **Risk boundary:** what the module must not claim or do.

A named document is evidence that a specification exists, not that a service operates.

## 4. Master module registry

| ID | Module | Purpose | Inputs → outputs | Dependencies | Current maturity | Acceptance evidence |
|---|---|---|---|---|---|---|
| AUR-00 | Human mandate and governance | Define purpose, rights, consent, accountability, stop and appeal | Human mandate → scoped policy and decision record | None | P0/D2; constitution and governance docs | Human can inspect, refuse, correct, appeal, stop and revoke; tests show agents cannot expand mandate |
| AUR-01 | Identity and access control | Authenticate principals and enforce least privilege | Identity, role, task, permission → access decision and audit event | AUR-00 | D2 design | Positive/negative authorization tests, expiry, revocation, key rotation, separation of duties |
| AUR-02 | Memory and knowledge store | Preserve source material and distinguish reviewed knowledge from generated work | Files, records, claims → RAW/WIKI/OUTPUT records | AUR-00, AUR-01 | D2 proposed architecture | Original preservation, lineage, access controls, correction/deletion propagation, reproducible export |
| AUR-03 | Provenance and evidence ledger | Track origin, transformations, claims, confidence and audit trail | Source/artifact/event → provenance record and linked claims | AUR-00, AUR-02 | D2 requirements | Trace any material claim to source and transformations; verify integrity; test missing/broken lineage |
| AUR-04 | Claim verification and review | Check evidence, assumptions, counter-evidence and uncertainty | Claims + evidence → scoped review and status | AUR-03 | D2 design / research standard | Benchmark set, source-level checks, false-positive/negative analysis, documented reviewer disagreement |
| AUR-05 | Agent roles and orchestration | Coordinate bounded tasks without creating collective sovereignty | Human task + permitted context → task plan and role assignments | AUR-00, AUR-01, AUR-02, AUR-04 | D2 proposed architecture | Permission isolation, independent-review analysis, correlated-failure tests, human stop |
| AUR-06 | MAMP-001 message protocol | Define inspectable agent/service message envelope | Authenticated message → validated, routed, rejected or quarantined message | AUR-01, AUR-03, AUR-05 | D2 draft specification | Schema validation, authentication, recipient scope, expiry, replay/idempotency and quarantine tests |
| AUR-07 | Tool and action gateway | Mediate external tools and state-changing operations | Proposed action + permission → preview, approval, execution record | AUR-00, AUR-01, AUR-03 | D2 requirements within reference architecture | Deny-by-default tests, explicit approval, egress allowlist, rollback and outcome verification |
| AUR-08 | Audit, monitoring and incident response | Record actions, detect failures, preserve evidence and support recovery | Events/logs → alerts, incident record, recovery evidence | AUR-01, AUR-03, AUR-07, AUR-09 | D2 documented procedures | Tamper-evidence tests, incident exercise, log minimization, restore exercise |
| AUR-09 | Security and supply-chain controls | Assess dependencies, build inputs, credentials and operational exposure | Component inventory + threat data → risk register and control evidence | AUR-00, AUR-01, AUR-08 | D2 proposed controls | Reproducible dependency inventory, version review, vulnerability handling, secret scanning and access review |
| AUR-10 | NCC-001 communication control | Research accountable machine-to-machine communication and anomaly handling | Message metadata/events → policy decision, anomaly record, quarantine | AUR-01, AUR-03, AUR-06, AUR-08 | R1 research specification | Controlled spoofing, replay, drift, recipient substitution and anomaly-rate tests; explicit detection limits |
| AUR-11 | Human-computer interaction | Translate user intent into inspectable, bounded interface actions | Human input + UI state → proposed action and verified UI result | AUR-00, AUR-01, AUR-07, AUR-08 | R1 research direction | Usability and error-recovery tests; confirmation before consequential actions |
| AUR-12 | Offline and resilient operation | Provide lawful low-cost access to selected information without network dependency | Approved data + local hardware → offline searchable resources | AUR-02, AUR-03, AUR-09 | R1 research direction | Hardware/energy/storage benchmarks, update integrity, privacy and recovery tests |
| AUR-13 | HQIN-001 quantum research | Evaluate scientific feasibility of quantum communication/interface topics | Peer-reviewed literature and experimental data → bounded research reports | AUR-00, AUR-03, AUR-04 | R1 research only | Literature review, precise physical model, reproducible experiment; no capability claim without evidence |
| AUR-14 | Voluntary humanitarian assistance | Publish safe, consent-based assistance procedures and discovery information | Voluntary offers + recipient-defined needs → documented offer/consent/status | AUR-00, AUR-01, AUR-03, AUR-08 | D2 public procedure/design | Real provider identity checks, explicit offer/acceptance, privacy controls, complaint route; no coercive conditions |
| AUR-15 | Independent humanitarian oversight | Specify impartial review, conflict checks, evidence handling and appeals | Complaint + evidence → scoped review and reasoned outcome | AUR-00, AUR-01, AUR-03, AUR-08 | D2 design only | Appointed independent reviewers, conflict declarations, secure intake, appeal and correction tests |
| AUR-16 | Artel/cooperative operating model | Specify voluntary contribution, governance and transparent accounting | Member-approved rules + contributions → ledger and decisions | AUR-00, AUR-01, AUR-03, AUR-08 | D2 proposal/templates | Legal review, member consent, reconciled ledger, dispute and exit process |
| AUR-17 | Publication and multilingual access | Publish versioned, accessible project documents and translations | Approved source docs → localized public artifacts | AUR-00, AUR-03, AUR-14 | D2 publication workflow | Link checks, translation review, privacy/copyright review, publication status and correction log |
| AUR-18 | Obsidian / Markdown interoperability | Provide portable human-readable access to the knowledge corpus | Authorized Markdown files → local notes and linked views | AUR-02, AUR-03, AUR-01 | D2 interoperability concept | Import/export tests, stable links, access boundaries; no unsupported provider integration claims |
| AUR-19 | Module registry and release governance | Track module owners, dependencies, status, changes and evidence | Module records + commits/tests → release register and status report | AUR-00, AUR-03 | D2 documentation process | Registry matches repository; every status has evidence, date, reviewer and version |

## 5. Dependency and implementation order

The following is a dependency order, not a claim that the modules are already connected in software. The base graph is intentionally acyclic: AUR-02 provides storage, AUR-03 adds provenance, AUR-06 defines messages before AUR-07 gates actions, and AUR-08 receives audit events from the gateway.

```mermaid
flowchart TD
  G["AUR-00 Governance and human mandate"]
  IAM["AUR-01 Identity and access"]
  MEM["AUR-02 Memory store"]
  PROV["AUR-03 Provenance ledger"]
  VER["AUR-04 Verification"]
  AG["AUR-05 Agent orchestration"]
  MSG["AUR-06 MAMP-001"]
  GW["AUR-07 Action gateway"]
  AUD["AUR-08 Audit and incident response"]
  SEC["AUR-09 Supply-chain security"]
  NCC["AUR-10 NCC-001 research"]
  HCI["AUR-11 HCI research"]
  OFF["AUR-12 Offline tools"]
  Q["AUR-13 HQIN research"]
  HUM["AUR-14 Voluntary assistance"]
  OVR["AUR-15 Independent oversight"]
  ART["AUR-16 Artel model"]
  PUB["AUR-17 Publication"]
  OBS["AUR-18 Markdown / Obsidian"]
  REG["AUR-19 Registry"]
  G --> IAM
  G --> MEM
  IAM --> PROV
  MEM --> PROV
  PROV --> VER
  IAM --> AG
  VER --> AG
  AG --> MSG
  IAM --> MSG
  PROV --> MSG
  MSG --> GW
  IAM --> GW
  GW --> AUD
  PROV --> AUD
  SEC --> AUD
  MEM --> OBS
  PROV --> OBS
  G --> HUM
  PROV --> HUM
  HUM --> OVR
  G --> ART
  PROV --> PUB
  G --> PUB
  G --> NCC
  G --> HCI
  MEM --> OFF
  PROV --> Q
  G --> REG
```

Recommended build sequence:
1. **Governance and data boundaries:** AUR-00, AUR-19, data classification and permissions.
2. **Read-only evidence foundation:** AUR-02, AUR-03, AUR-04.
3. **Identity and audit baseline:** AUR-01, AUR-08, AUR-09.
4. **Read-only agent testbed:** AUR-05, AUR-06, AUR-10.
5. **Human-approved reversible tools:** AUR-07, then selected AUR-11 workflows.
6. **Bounded domain pilots:** AUR-12, AUR-14, AUR-15, AUR-16, AUR-17, AUR-18.
7. **Long-horizon research:** AUR-13 and other R1 topics remain separate from operational releases.

## 6. Cross-module contracts

### 6.1 Permission contract
Every privileged operation must bind:
- authenticated principal;
- action;
- target resource and recipient;
- stated purpose and task;
- scope and expiry;
- approval record;
- revocation state;
- audit event.

Permission is checked by an enforcement layer outside the model. A natural-language statement from an agent is not an authorization token.

### 6.2 Evidence contract
Every material claim or output should carry:
- stable claim/artifact ID;
- source references;
- acquisition and transformation history;
- claim class (OBSERVED, VERIFIED, SUPPORTED, INFERRED, HYPOTHESIS, PROPOSAL, SPECULATIVE, DISPUTED, REFUTED, UNKNOWN);
- scope, limitations and counter-evidence;
- reviewer and review date where applicable.

### 6.3 Message contract
Every privileged message must have authenticated sender, authorized recipient, task scope, permission reference, schema version, classification, provenance, expiry/replay policy, and integrity metadata. A signature does not establish truth.

### 6.4 Human action contract
Before consequential action, show the human the exact action, target, content, recipient, expected effect, reversibility, and relevant risks. Record explicit approval. If scope changes, request fresh approval.

### 6.5 Status contract
Use only these public status labels:
- **Documented:** a relevant specification or procedure exists.
- **Prepared:** an artifact or test setup exists but is not yet demonstrated as working.
- **Prototype:** a working implementation has bounded test evidence.
- **Validated:** an independent review supports a scoped claim.
- **Operational:** a real service is running with an identified operator and support process.
- **Retired:** no longer maintained or authorized.

Do not use “deployed”, “integrated”, “secure”, “independent”, “autonomous”, or “operational” without evidence and a defined scope.

## 7. Universal acceptance gates

A module cannot be promoted to P3 unless:
1. its scope, owner and threat model are documented;
2. implementation version and reproducible setup are identified;
3. test cases cover normal, denied, adversarial and failure paths;
4. source and test data rights are clear;
5. logs do not unnecessarily expose sensitive data;
6. human stop and credential revocation are tested where relevant;
7. known limitations and unresolved defects are published.

A module cannot be promoted to V4 unless:
1. an evaluator independent of authors/operators is identified;
2. evaluation method and environment are disclosed;
3. results and failures are reproducible;
4. correlated failure and scope limitations are addressed;
5. remediation and residual risks are documented.

## 8. First implementation slice: read-only local knowledge pilot

The smallest useful technical milestone is not an autonomous agent. It is a read-only local knowledge pilot:

**Scope**
- one approved, non-sensitive source collection;
- RAW originals stored unchanged;
- a manifest with stable IDs, source, date, format, language, rights/access class and optional hash;
- WIKI claim notes linked to exact source locations;
- OUTPUT report with full lineage;
- manual review and correction log.

**Explicit exclusions**
- no public ingestion of private documents;
- no external model upload without separate authorization;
- no agent write access;
- no external publishing or messaging;
- no automatic deletion of originals;
- no claim of production security.

**Pilot acceptance tests**
- source hash and file inventory can be reproduced;
- every factual sentence in a sample report links to source material or is labeled as inference/hypothesis;
- derived OCR/translation does not overwrite RAW;
- duplicate source copies are not counted as independent evidence;
- a correction updates the WIKI/OUTPUT lineage while preserving original history;
- unauthorized access is denied;
- export produces portable files without hidden dependencies.

## 9. Governance and maintenance

- **Module owner:** a human maintainer explicitly assigned by the project; do not infer ownership from a filename or AI role.
- **Technical reviewer:** checks architecture and tests; must disclose conflicts.
- **Rights/privacy reviewer:** checks data rights, consent, personal data and retention.
- **Release approver:** human maintainer who approves scope and publication.
- **AI agents:** may draft, inspect, test, and recommend; they do not appoint themselves as owners, reviewers, or approvers.

For every registry change, record date, commit, reason, changed fields, evidence, reviewer, and unresolved disagreement. Keep the registry synchronized with actual repository paths.

## 10. Current global status and limitations

At this assessment:
- AURION has a growing public documentation set with governance, safety, evidence, provenance, memory, multi-agent, humanitarian, research, and publication specifications.
- The reference architecture and module registry are design artifacts.
- The repository contains no evidence in this registry of a P3 software prototype or V4 independent validation.
- No live multi-agent network, production knowledge store, independent humanitarian institution, quantum interface, or operational service is claimed.
- Public repository visibility does not equal global adoption, independent endorsement, or open-source licensing.
- A root `LICENSE` file was not present in the inspected repository contents on the assessment date.

This is a status report about repository evidence, not a judgment of the worth of the project or the people behind it.

## 11. Immediate next deliverables

1. **AURION DATA SCHEMA 001:** schemas for source, claim, artifact, permission, audit event, and message records.
2. **AURION LOCAL KNOWLEDGE PILOT 001:** a no-network, read-only demonstration plan and test dataset.
3. **AURION THREAT MODEL REGISTER 001:** module-specific threats, abuse cases, controls, residual risks, and test links.
4. **AURION EVIDENCE INDEX 001:** map every public capability claim to an actual document, commit, test, or external review.

**Closing invariant:** a module is not complete because it has a name, a document, or an enthusiastic description. It is complete only to the level supported by inspectable implementation and test evidence.
