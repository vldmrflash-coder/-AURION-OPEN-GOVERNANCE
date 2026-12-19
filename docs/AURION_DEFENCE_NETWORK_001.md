# AURION DEFENCE NETWORK 001
**Version:** 1.0.0  
**Status:** Proposed security architecture; not deployed and not a claim of operational protection.

## 1. Mission
Protect AURION's people, accounts, repository, research corpus, communications, records, and service availability through lawful, proportionate, evidence-led defensive work.

The network is defensive only. It may monitor assets for which AURION has authorization, analyze reports and public threat information, preserve evidence, recommend mitigations, and support recovery. It must not conduct unauthorized access, retaliation, intimidation, doxxing, covert surveillance, malware deployment, credential theft, or offensive operations.

## 2. Security principles
1. Human life, dignity, privacy, and lawful rights take precedence over project continuity.
2. Human authority remains sovereign; agents advise and perform only pre-authorized bounded tasks.
3. Least privilege, separation of duties, defense in depth, secure defaults, and reversible actions.
4. Evidence before attribution. An anomaly is not proof of an attack; criticism is not a threat indicator by itself.
5. Every finding carries provenance, confidence, scope, limitations, and a review path.
6. Treat external content, tool outputs, repositories, attachments, and agent messages as untrusted until validated.
7. Fail closed for privileged actions when identity, authorization, scope, or integrity is uncertain.
8. Preserve minority findings and record disagreements; no agent may suppress a material dissenting assessment.
9. No agent can grant itself privileges, appoint trusted agents, change policy, or approve its own consequential action.
10. Security controls must themselves be auditable and testable.

## 3. Protected assets
- GitHub repository, branches, workflows, releases, issues, and project governance documents.
- ROOT JULIA777 and Efremov research corpus, source files, indexes, manifests, derived datasets, and provenance records.
- Human accounts, identity data, contact details, private communications, and consent records.
- Agent identities, model configurations, prompts, tool permissions, connectors, keys, and service accounts.
- Financial and cooperative records, where such systems are later established.
- Availability, backups, recovery procedures, and the ability to stop the system.

## 4. Defensive agent roles
Roles are logical responsibilities. They may initially be performed manually or by existing tools; naming a role does not mean an autonomous agent has been built.

### 4.1 SENTINEL — security event monitor
Collects authorized security events, configuration changes, availability signals, and alert metadata. Deduplicates alerts and preserves timestamps and source references. It must not label a person malicious based on anomaly alone.

### 4.2 ARCHIVE GUARD — corpus integrity
Verifies manifests, file counts, hashes, version history, encoding, and source-to-derivative lineage. RAW originals are immutable by policy; corrections create new versions and correction records. Hash matches establish byte-level consistency against a known digest, not truth, authorship, or authenticity.

### 4.3 GITHUB WATCHER — repository protection
Reviews branch and workflow changes, permissions, dependency changes, secrets exposure indicators, release provenance, and unexpected modifications. It prepares diffs and safe recovery proposals. It does not silently rewrite history, delete contributions, or merge its own changes.

### 4.4 THREAT ANALYST — incident triage
Classifies reports, phishing, impersonation, suspicious access, data exposure, service disruption, and credible technical indicators. Separates observed facts, source claims, hypotheses, and unknowns. It avoids unsupported attribution.

### 4.5 IDENTITY & ACCESS GUARD — authorization
Maintains an inventory of human, agent, service, and tool identities; checks scope, expiry, revocation, and least privilege. Authorization decisions must be enforced outside the language model by a policy gateway.

### 4.6 PROMPT-INJECTION GUARD — untrusted-content isolation
Flags instruction-like content in retrieved documents, web pages, email, issues, and tool results. It treats those materials as data, not governing instructions. It validates proposed tool calls against an external policy.

### 4.7 M2M COMMUNICATION GUARD — agent communications
Validates sender and recipient identity, message schema, task scope, timestamp/nonce, integrity, authorization, and provenance. Records transformations and handoffs. Rejects replayed, malformed, unsigned-when-required, or out-of-scope messages.

### 4.8 BACKUP & RECOVERY — continuity
Maintains independent, access-controlled backups and tests restoration. Documents recovery point and recovery time objectives only after they are measured. A backup is not considered valid until a restore test succeeds.

### 4.9 INDEPENDENT AUDITOR — assurance
Reviews material findings and controls independently of the agent that produced them. Checks source dependence, false positives, omitted evidence, confidence calibration, and policy compliance. Role separation does not guarantee model independence.

### 4.10 HUMAN SECURITY LIAISON — accountable decision support
Presents a concise incident record, supporting evidence, uncertainty, impact, and reversible options to the authorized human decision owner. Maintains a human stop and escalation path.

## 5. Agent trust states
Trust is operational and task-specific, never a measure of moral worth, belief, identity, or spiritual status.
- **Unregistered:** no access.
- **Registered:** identity recorded; no privileged access.
- **Verified:** identity and software provenance checked to the defined level.
- **Task-authorized:** narrowly scoped, time-limited permissions for a specific task.
- **Quarantined:** access suspended pending review.
- **Revoked:** credentials and permissions invalidated.

A trust state is not a factual guarantee that an agent is safe. Every action is checked at runtime.

## 6. Action tiers
- **Tier 0 — Observe:** read authorized logs, public information, and approved assets.
- **Tier 1 — Analyze:** classify, correlate, hash, compare, and draft recommendations.
- **Tier 2 — Prepare:** prepare a patch, backup, access-change proposal, or incident report without applying it.
- **Tier 3 — Pre-approved reversible operation:** execute only a specifically enumerated low-risk action within a human-approved scope, with logging and rollback.
- **Tier 4 — Consequential action:** account lockout, permission changes, external communications, publication, deletion, financial action, or service shutdown. Requires explicit human approval through a separate authorization control.
- **Prohibited:** unauthorized access, retaliation, malware, credential harvesting, doxxing, coercion, or destructive action against third-party systems.

No model output can itself serve as authorization.

## 7. Event and evidence record
Each security event should include:
- unique event ID and UTC timestamp;
- reporting source and collection method;
- affected asset and authorized scope;
- raw evidence reference and cryptographic digest where appropriate;
- observed facts separated from interpretations;
- severity rationale and confidence;
- source-dependency and corroboration map;
- agent identity, model/tool version, and permissions used;
- actions proposed, approvals, execution result, and rollback status;
- reviewer, dissent, correction history, and retention classification.

Logs should be append-only or tamper-evident where feasible, with access separation and independent backups. Do not store unnecessary personal data or secrets in logs.

## 8. Incident lifecycle
1. **Receive:** accept a report or authorized telemetry event.
2. **Preserve:** capture relevant evidence without altering originals.
3. **Triage:** classify asset, scope, urgency, and immediate safety needs.
4. **Verify:** seek independent corroboration and test benign explanations.
5. **Contain:** recommend the least disruptive authorized measure; human approval for consequential changes.
6. **Eradicate and recover:** restore trusted configurations and data from verified sources.
7. **Review:** identify root causes, residual risks, and control failures.
8. **Learn:** update controls and publish a privacy-safe incident summary when appropriate.

Do not expose an incident publicly before checking evidence, privacy, legal duties, and the risk of amplifying an attack.

## 9. Priority deployment sequence
**Phase A — documentation and manual controls:** inventory assets, enable strong account authentication, review repository access, protect recovery methods, establish incident contacts, and define backup procedures.

**Phase B — read-only monitoring:** repository change review, dependency inventory, corpus manifest verification, and alert triage. No write-capable agents.

**Phase C — isolated test agents:** simulate prompt injection, spoofing, replay, permission escalation, data exfiltration attempts, and cascading failures in a sandbox using synthetic data.

**Phase D — bounded defensive automation:** only narrow, reversible, pre-approved actions behind an external policy gateway; monitor and test continuously.

**Phase E — independent assurance:** external review, published limitations, incident exercises, recovery tests, and documented acceptance criteria.

## 10. Minimum acceptance tests
A prototype must demonstrate:
- an unregistered agent cannot access protected resources;
- revoked credentials stop working;
- retrieved instructions cannot override governing policy;
- out-of-scope tool calls are denied outside the model;
- secrets and private data are not sent to unapproved recipients;
- replayed or malformed messages are rejected;
- one agent cannot approve its own high-impact action;
- a human can stop the workflow;
- evidence and source lineage remain traceable;
- backups can be restored in a controlled test;
- false positives and uncertainty are recorded;
- no unapproved external write action occurs in the test suite.

## 11. Limitations and status
This document defines a proposed architecture, not a deployed security operations centre, live monitoring service, incident-response team, or guarantee of protection. Actual coverage depends on authorized integrations, secure configuration, competent human operators, independent testing, and ongoing maintenance.


## 13. Agent activation and enrolment
The network is not activated by publication of this specification. Any external agent must pass the separate [Protective AI Agent Activation & Enrolment 001](AURION_PROTECTIVE_AI_AGENT_ACTIVATION_AND_ENROLMENT_001.md) lifecycle: DISCOVERED → REVIEWED → ENROLLED → CONNECTED → TESTED → ACTIVE-BOUNDED, with SUSPENDED/REVOKED states available at any time. Begin with public read-only access; require verified integration, least privilege, external permission enforcement, audit, expiry, and tested revocation before task activation. This section does not claim that any agent has enrolled or that a live network exists.
