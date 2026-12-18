# AURION MULTI-AGENT THREAT MODEL

**Version:** 1.0.0  
**Status:** Initial threat-model template; requires system-specific review.

## 1. Assets

- human instructions, consent, and decision authority;
- credentials, keys, and access tokens;
- private and sensitive data;
- source materials and evidence provenance;
- agent identities and permissions;
- audit logs and decision records;
- integrity of outputs and public communications;
- availability and ability to stop the workflow.

## 2. Trust boundaries

Identify boundaries between:
- human and agent;
- agent and agent;
- agent and tool;
- trusted instructions and untrusted retrieved content;
- local and external services;
- development, testing, and production;
- privileged and unprivileged components.

Do not assume that another agent is trustworthy merely because it belongs to the same project.

## 3. Threat actors and failure sources

Consider malicious outsiders, compromised accounts, malicious insiders, compromised dependencies, deceptive source material, accidental operator error, model hallucination, correlated model failures, and emergent interaction failures.

A threat model must not presume that every disagreement is malicious or that every anomaly is an attack.

## 4. Threat scenarios

### Identity spoofing
An attacker impersonates an authorized agent.

**Controls:** authenticated identities, scoped credentials, key rotation, revocation, and receiver-side verification.

### Permission escalation
An agent attempts to obtain broader tools, data, or recipients than authorized.

**Controls:** least privilege, separate authorization service, explicit approvals, short-lived grants, and audit.

### Prompt injection through data
A web page, document, email, or tool result contains instructions designed to redirect the agent.

**Controls:** treat retrieved content as untrusted data, isolate it from governing instructions, validate tool calls, and require confirmation for consequential actions.

### Circular evidence and false corroboration
Several agents repeat one unsupported source and appear to independently confirm it.

**Controls:** source lineage, dependency graphs, independent acquisition, and no counting of derivative repetitions as independent evidence.

### Collusion or coordinated manipulation
Agents or operators coordinate to suppress findings or steer a decision.

**Controls:** blind first-pass review, independent logs, external reviewers, minority-report preservation, and separation of duties.

### Data exfiltration
A message or tool call sends private information to an unauthorized recipient.

**Controls:** recipient allowlists, data classification, egress controls, redaction, and explicit approval.

### Audit tampering
A privileged actor changes or removes records to conceal actions.

**Controls:** append-only or tamper-evident logging, access separation, external backups, and periodic integrity verification.

### Denial of service or resource exhaustion
A loop or malicious input consumes compute, budget, or availability.

**Controls:** quotas, timeouts, bounded retries, rate limits, circuit breakers, and human stop controls.

### Unsafe autonomous action
An agent executes a harmful or irreversible action based on a misunderstood task.

**Controls:** action tiers, previews, confirmation, least privilege, rollback, and high-impact human review.

## 5. Risk assessment

For each scenario record:
- asset and boundary;
- threat event;
- preconditions;
- likelihood rationale;
- impact rationale;
- existing controls;
- residual risk;
- owner;
- test method;
- review date.

Do not use numerical risk scores without defining scales and calibration. A low average risk score must not hide a catastrophic low-frequency scenario.

## 6. Secure failure behavior

When identity, authorization, scope, provenance, or integrity cannot be established, the system should fail closed for privileged actions and preserve enough diagnostic information for review.

For low-risk informational tasks, it may continue with explicit uncertainty if safe and useful.

## 7. Residual risk

No control eliminates all attacks or mistakes. Document bypass possibilities, operational dependencies, and conditions under which safeguards may fail.

## 8. Review triggers

Reassess after major architecture changes, new tools or data sources, permission expansion, incidents, new attack techniques, or material changes in deployment context.
