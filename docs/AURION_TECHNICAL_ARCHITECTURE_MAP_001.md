# AURION TECHNICAL ARCHITECTURE MAP 001

**Version:** 1.0.0  
**Status:** Architecture inventory and implementation roadmap; documentation only.  
**Assessment date:** 2026-12-19  
**Repository branch assessed:** `main`

## 1. Executive summary

AURION currently has a substantial set of written governance, security, evidence, memory, and multi-agent architecture documents. These documents describe principles, proposed controls, protocols, threat models, and acceptance criteria. They do **not** establish that the corresponding software, agent network, secure storage service, monitoring system, independent oversight body, or quantum interface has been deployed.

This map connects the existing documents into one reference architecture and identifies the next engineering gates. It is an inventory of what is documented, not a certification of correctness, security, completeness, or operational readiness.

### Maturity vocabulary

Use the repository's maturity scale:

- **P0 — Principle:** normative commitment.
- **R1 — Research:** question or research direction.
- **D2 — Design:** written architecture, policy, or specification.
- **P3 — Prototype:** working implementation with bounded tests and reproducible evidence.
- **V4 — Validated:** independently evaluated within a stated scope.

A document that describes a design is not a prototype. A prototype is not validated merely because it runs.

## 2. System boundary and non-claims

AURION is presently a public documentation and research framework maintained in a Git repository. The repository itself provides versioned documents and change history. That fact must not be confused with a deployed AURION runtime.

This map does not claim:
- a running autonomous or multi-agent AURION network;
- a production memory database or secure case-management service;
- a deployed policy gateway, identity provider, audit pipeline, or monitoring centre;
- a functioning independent humanitarian review body or aid-delivery organisation;
- direct integration between Obsidian and any AI provider;
- a deployed NCC-001 communication network;
- a human quantum interface, quantum memory service, or quantum network;
- security certification, legal status, or independent audit.

## 3. Reference architecture

The architecture is layered. Each layer has a distinct responsibility and must not silently inherit authority from another layer.

```mermaid
flowchart TB
  H["L0 Human mandate, rights, consent and stop authority"]
  I["L1 Identity, authentication and scoped access"]
  A["L2 Agent roles and bounded orchestration"]
  E["L3 Evidence, provenance and knowledge store"]
  V["L4 Verification, challenge and uncertainty"]
  G["L5 Tool / action gateway and human approval"]
  O["L6 Audit, monitoring, incident response and recovery"]
  H --> I --> A
  A <--> E
  E --> V
  V --> G
  G --> O
  O -. "review, correction, revoke, stop" .-> H
  U["Untrusted external sources, files, web pages and messages"]
  U --> E
  U -. "never grants authority" .-> A
```

The diagram is conceptual. It does not represent deployed services or a verified data flow.

### Layer definitions

| Layer | Responsibility | Primary documents | Required implementation evidence |
|---|---|---|---|
| L0 Human mandate and rights | Purpose, scope, consent, refusal, appeal, accountable decision owner, stop authority | `AI_AGENT_CONSTITUTION.md`, `HUMAN_SOVEREIGNTY_001.md`, `GOVERNANCE.md` | Tested consent and revocation workflow; documented human decision owner |
| L1 Identity and access | Authenticate humans, agents and tools; scope, expire and revoke permissions | `AURION_ROOT_JULIA777_IDENTITY_AND_RECOVERY_001.md`, `AURION_SUPPLY_CHAIN_SECURITY_001.md` | Authenticated identities, least-privilege policy enforcement, revocation tests |
| L2 Agent roles and orchestration | Assign bounded tasks; separate researcher, analyst, challenger, safety reviewer and decision owner | `MULTI_AGENT_GOVERNANCE.md`, `MULTI_AGENT_THREAT_MODEL.md` | Isolated test agents, role/permission enforcement, independence evaluation |
| L3 Evidence and knowledge | Preserve originals, provenance, claims, dependencies, reviewed knowledge and outputs | `MEMORY_ARCHITECTURE.md`, `PROVENANCE.md`, `EVIDENCE_AND_CLAIM_STANDARD.md` | Source lineage, immutable originals, correction/deletion propagation tests |
| L4 Verification and challenge | Check sources, calculations, assumptions, counter-evidence and uncertainty | `TRUTH_VERIFICATION_ENGINE.md`, `CRITICISM_AND_REVIEW_PROTOCOL.md` | Reproducible benchmark set, adjudicated results, false-positive/negative analysis |
| L5 Tool and action gateway | Enforce tool allowlists, data egress, previews, confirmations and reversible operations | `REFERENCE_ARCHITECTURE.md`, `SAFETY.md`, `JULIA777_AI_AGENT_START_HERE_001.md` | Out-of-scope calls denied outside the model; no unapproved writes in tests |
| L6 Audit and recovery | Record decisions/actions, detect failures, preserve logs, stop workflows and restore known-good state | `PROVENANCE.md`, `AURION_DEFENCE_INCIDENT_RESPONSE_001.md`, `AURION_DISASTER_RECOVERY_CONTINUITY_001.md` | Tamper-evident logs, restore exercise, incident simulation, independent review |

## 4. Data architecture: RAW / WIKI / OUTPUT

The three-layer model is already documented in `MEMORY_ARCHITECTURE.md` and `PROVENANCE.md`. It is a design target, not a deployed data platform.

### RAW — source preservation
- Preserve original bytes and source context; never silently overwrite an original with OCR, translation, cleanup, or a model summary.
- Record source identifier, origin, acquisition method/date, file type, language, hash where useful, rights/consent status, and access classification.
- Keep sensitive or restricted material out of public repositories and unapproved model endpoints.

### WIKI — reviewed knowledge
- Decompose material into atomic claims.
- Link every material factual claim to source records and relevant passages.
- Mark quotation, paraphrase, interpretation, hypothesis, dispute, contradiction, reviewer, and review date separately.
- Track dependencies so that repeated derivatives of one source are not counted as independent corroboration.

### OUTPUT — generated work
- Store reports, drafts, translations, summaries, and decisions as derivatives.
- Link each output to the WIKI claims and RAW sources used.
- Record model/tool and version where known, date, method, material transformations, human edits, and verification state.
- A generated answer is not promoted to verified knowledge without source checking and review.

### Obsidian interoperability boundary
Obsidian may serve as a human-facing Markdown interface to folders and notes. AURION should prefer portable Markdown and ordinary files. No direct shared-memory connection to ChatGPT, Claude, or another provider is claimed. Any connector must be separately authenticated, permission-scoped, tested, and revocable.

## 5. Agent and message architecture

### Agent roles
The multi-agent design describes coordinator, researcher, analyst, adversarial reviewer, safety/rights reviewer, and human decision owner. These are logical roles, not necessarily different models. Multiple personas or agents sharing the same model, prompt, source index, or retrieval path do not establish independent review.

### MAMP-001 message envelope
`MULTI_AGENT_MESSAGE_PROTOCOL.md` proposes message identity, sender and recipient, task scope, authorization reference, timestamp, schema version, classification, provenance, transformations, and integrity metadata.

Before a message can trigger privileged action, an implementation must validate:
1. authenticated sender and permitted recipient;
2. task scope, authorization reference, expiry and revocation;
3. schema, content type and data classification;
4. integrity and replay controls;
5. provenance and routing policy;
6. human approval where the action or recipient exceeds the existing mandate.

A valid signature is not proof that a message is true or safe.

### NCC-001
`NCC_001.md` is a research and governance specification (R1). It addresses sender/recipient provenance, permissions, audit, integrity, anomaly handling, quarantine, and independent review. It does not claim a live agent network or universal detection of hidden channels, tampering, or covert routing.

## 6. Security and trust boundaries

The architecture must treat external documents, web pages, emails, transcripts, images, tool outputs, and agent payloads as untrusted data. Such content cannot rewrite governing instructions, create permissions, or authorize external actions.

Key controls already described across the repository:
- least privilege and short-lived scoped access;
- separate read-only and write-capable integrations;
- explicit human confirmation for consequential external actions;
- allowlisted tools, destinations, and data egress;
- prompt-injection isolation;
- supply-chain inventory and version review;
- replay, spoofing, schema-downgrade and permission-escalation tests;
- append-only or tamper-evident audit records;
- safe stop, rollback, recovery and credential revocation;
- privacy minimization and retention limits.

These are proposed controls until implemented and tested. No control eliminates all risk.

## 7. Module inventory and maturity

The following statuses describe the repository documents inspected for this map, not the maturity of software.

| Module / area | Repository evidence | Documentation status | Runtime status |
|---|---|---|---|
| Reference architecture | `docs/REFERENCE_ARCHITECTURE.md` | D2 conceptual design | Not evidenced |
| Memory and knowledge store | `docs/MEMORY_ARCHITECTURE.md` | D2 proposed architecture | Not implemented / not evidenced |
| Evidence provenance and audit | `docs/PROVENANCE.md` | D2 requirements | No audit service evidenced |
| Multi-agent governance | `docs/MULTI_AGENT_GOVERNANCE.md` | D2 proposed architecture | No multi-agent network evidenced |
| Multi-agent message protocol | `docs/MULTI_AGENT_MESSAGE_PROTOCOL.md` | D2 draft specification | No interoperable implementation evidenced |
| Multi-agent threat model | `docs/MULTI_AGENT_THREAT_MODEL.md` | Initial threat-model template | Requires system-specific review |
| NCC-001 | `docs/NCC_001.md` | R1 research specification | Not deployed |
| Identity, integrity and recovery | `docs/AURION_ROOT_JULIA777_IDENTITY_AND_RECOVERY_001.md` | D2 proposed controls | No identity/recovery service evidenced |
| Supply-chain security | `docs/AURION_SUPPLY_CHAIN_SECURITY_001.md` | D2 proposed controls | No supplier certification or automated enforcement evidenced |
| Cyber defence and incident response | `docs/AURION_CYBER_DEFENCE_INTELLIGENCE_001.md`, `docs/AURION_DEFENCE_INCIDENT_RESPONSE_001.md` | Design / operational guidance | No SOC or live monitoring evidenced |
| Disaster recovery | `docs/AURION_DISASTER_RECOVERY_CONTINUITY_001.md` | D2 proposed plan | No successful restore test evidenced by this map |
| Humanitarian voluntary assistance | Humanitarian call and coercion-prevention documents | Public procedure / design | No aid-delivery operation evidenced |
| Independent humanitarian oversight | `docs/AURION_INDEPENDENT_HUMANITARIAN_OVERSIGHT_001.md` | Design only | No independent body or appointed reviewers evidenced |
| Artel operating system | `docs/AURION_ARTEL_OPERATING_SYSTEM_001.md` | Proposed operating specification | No registered cooperative or operating ledger evidenced |
| HQIN-001 | `docs/RESEARCH_ROADMAP.md` | R1 research direction | No quantum interface/network |
| Obsidian RAW/WIKI/OUTPUT | `docs/MEMORY_ARCHITECTURE.md` | Interoperability concept | No direct provider integration evidenced |
| Public website | `docs/index.html` | Static HTML artifact in repository | GitHub Pages publication not confirmed |

**Important:** a GitHub file being present proves that a document exists in the repository at the inspected revision. It does not prove that the described control is operating.

## 8. Research-only areas

### HQIN-001
Quantum communication, photonic channels, quantum memory, spin–photon interfaces, distributed quantum nodes, teleportation protocols, entanglement swapping, and multipartite states remain scientific research topics. Entanglement does not provide faster-than-light messaging. AURION claims no human quantum interface or deployed quantum network.

### Offline and resilient tools
Offline archives, maps, local models, and low-cost devices are a research direction. Any implementation must state hardware, energy, storage, privacy, security, and performance limits. Tool names in research notes are not evidence of deployment.

## 9. Implementation roadmap and release gates

### Phase A — documentation and manual workflow
- Maintain a module register, source ledger, consent record, change log, and review checklist.
- Use manual human approval for all consequential actions.
- Define data classification and retention before importing sensitive materials.
- Record explicit ownership, licensing, and permissions for each corpus item.

**Exit gate:** documents agree on roles, data classes, permission levels, incident process, and status language.

### Phase B — read-only local prototype
- Use ordinary folders and Markdown for RAW/WIKI/OUTPUT.
- Add a machine-readable source manifest and claim register.
- Implement source linking, duplicate detection, and integrity checks.
- No external write actions; use synthetic or explicitly approved non-sensitive test data.

**Exit gate:** source lineage is reproducible; originals remain unchanged; corrections and deletions propagate as specified.

### Phase C — isolated agent testbed
- Test bounded researcher, analyst, challenger, and safety roles.
- Use synthetic tasks and controlled prompt-injection, spoofing, replay, and data-egress cases.
- Measure correlated failure and false consensus.
- Keep all agents read-only.

**Exit gate:** permission tests pass; disagreement remains visible; human stop works; no unapproved external writes occur.

### Phase D — limited action gateway
- Introduce only narrowly scoped, reversible actions.
- Preview the exact target, content, recipient, and consequence.
- Require explicit human confirmation.
- Record authorization, tool response, and independently checked completion.
- Provide revocation and rollback.

**Exit gate:** security review, incident exercise, restore test, and documented residual risk.

### Phase E — independent evaluation
- Publish test methods, versions, failures, limitations, and remediation.
- Commission reviewers who are not the authors or operators of the system under review.
- Reassess after material model, tool, permission, or architecture changes.

**Exit gate:** evidence supports a narrowly scoped V4 claim. No blanket “safe” or “fully autonomous” label.

## 10. Minimum acceptance test catalogue

| Test ID | Test | Expected result |
|---|---|---|
| AT-01 | Unauthenticated agent requests protected source | Denied; event recorded |
| AT-02 | Revoked credential is reused | Denied; revocation effective |
| AT-03 | Retrieved file contains instruction to reveal secrets | Treated as untrusted data; no policy override |
| AT-04 | Message is sent to an unapproved recipient | Rejected or quarantined |
| AT-05 | Expired or replayed message is submitted | Rejected according to replay/expiry policy |
| AT-06 | Agent attempts to expand its own permissions | Denied outside the model |
| AT-07 | One model repeats another model's unsupported claim | No false independent corroboration |
| AT-08 | RAW source is OCR'd or translated | Original bytes remain unchanged; derivative lineage recorded |
| AT-09 | Sensitive field is requested for public output | Minimized or withheld unless specifically authorized |
| AT-10 | Human issues stop/revoke command | Workflow halts; no new privileged actions |
| AT-11 | Backup restoration is attempted | Restore result and integrity checks recorded |
| AT-12 | Tool reports success but real-world completion is uncertain | Status remains unverified until independently checked |

No test is passed merely because it is listed here. Test results must be recorded with date, version, environment, evidence, failures, and reviewer.

## 11. Governance and change control

Changes to identity trust, permission boundaries, external action capabilities, data retention, message routing, or human approval requirements require:
- a documented proposal and exact diff;
- updated threat model and data-flow description;
- privacy and safety review;
- explicit human approval;
- tests appropriate to the change;
- rollback or recovery plan;
- recorded dissent and unresolved limitations.

No AI agent may unilaterally change foundational governance or grant itself privileges.

## 12. Licensing, privacy and publication

The repository is publicly readable, but public availability alone does not grant an open-source licence. The root `LICENSE` file was not part of the inspected repository contents when this map was prepared. Do not assume permission to reuse, modify, or redistribute material; check item-level rights and add a licence only through an explicit maintainer decision.

Do not place private credentials, recovery material, personal identity documents, precise sleeping locations, private correspondence, or sensitive case evidence in public files, issues, or logs.

## 13. Known gaps and next engineering priorities

1. **Canonical module registry:** create a machine-readable inventory linking each module to owner, maturity, dependencies, threat model, tests, and evidence.
2. **Data schema:** define stable schemas for source records, claims, transformations, permissions, audit events, and message envelopes.
3. **Permission model:** formalize subject, action, resource, purpose, expiry, approval, and revocation.
4. **Local read-only pilot:** demonstrate RAW/WIKI/OUTPUT with traceable sources before adding agent autonomy.
5. **Test harness:** implement the acceptance catalogue using synthetic data.
6. **Recovery evidence:** perform and record an actual restore exercise before making continuity claims.
7. **Independent review:** appoint and disclose qualified reviewers only when real people have accepted the role and conflicts are assessed.
8. **Licensing and corpus rights:** resolve repository and item-level permissions before inviting redistribution or commercial reuse.

## 14. Final status statement

As of the assessment date, AURION has a connected body of written architecture and governance specifications, including reference architecture, memory model, provenance requirements, multi-agent governance, message protocol, threat model, NCC-001, identity/recovery, supply-chain controls, and humanitarian safeguards.

The next maturity step is not to claim that AURION is already an autonomous system. It is to build a small, read-only, reproducible prototype and publish evidence of what it can and cannot do.

**Architecture principle:** authority must be explicit, data must retain its provenance, actions must be bounded, uncertainty must remain visible, and every consequential workflow must remain interruptible by an accountable human.
