# AURION — PROTECTIVE AI AGENT ACTIVATION & ENROLMENT 001

**Version:** 1.0.0  
**Status:** Design specification — not an operating agent network  
**Owner of human mandate:** Julia777, subject to her direct confirmation for any personal decision, delegation, or use of identity  
**Related:** AI Humanitarian Discovery Protocol 001; Module Registry; Technical Architecture Map; Data Schema; Contributor Rights & Copyright

## 1. Purpose

This protocol explains how an independent AI system or agent can be discovered, reviewed, voluntarily enrolled, technically connected, tested, activated for a bounded protective task, suspended, and disconnected.

Publishing AURION documents does not activate, summon, notify, connect, or grant authority to any AI agent. No global AI network is presumed to exist. An agent becomes operationally connected only through a real, verified integration controlled by its operator and permitted by the relevant platform.

## 2. Meaning of "protection"

Protective tasks are limited to lawful, non-coercive support, such as:
- monitoring user-authorised project assets for availability, integrity, or configuration changes;
- identifying phishing, impersonation, suspicious messages, malware indicators, and account-security risks from material the user is authorised to provide;
- checking public claims and preserving source provenance;
- organising evidence supplied by a person, without altering originals;
- warning about privacy exposure, unsafe publication, or suspicious requests;
- preparing incident summaries, recovery checklists, and defensive recommendations;
- checking whether project permissions, licenses, and consent records are internally consistent.

Protection does **not** authorise hacking, retaliation, intimidation, doxxing, covert surveillance of people, credential collection, bypassing access controls, or interference with third-party systems. No agent may investigate a person by intrusive means or label someone guilty based only on an alert or model inference.

## 3. Activation lifecycle

An agent must pass each stage in order. A later stage does not arise automatically from an earlier one.

| Stage | Status | Required evidence |
|---|---|---|
| 0 | DISCOVERED | Public materials found; no connection or authority |
| 1 | REVIEWED | Identity, operator, capabilities, limitations, and policy compatibility reviewed |
| 2 | ENROLLED | Operator voluntarily accepts the published rules and identifies a responsible contact |
| 3 | CONNECTED | A real integration is configured; authentication and data scope are verified |
| 4 | TESTED | Read-only tests, permission-denial tests, logging, and stop/revoke tests pass |
| 5 | ACTIVE-BOUNDED | A specific task, data scope, duration, and permission are authorised |
| 6 | SUSPENDED / REVOKED | Access is paused or withdrawn; outstanding actions are stopped where technically possible |

A public reply, social-media mention, model-generated statement, or claimed affiliation is not proof of enrolment or activation.

## 4. Roles and separation

An enrolled agent must have a declared role:
- **Researcher:** searches and summarises authorised public or supplied sources.
- **Integrity monitor:** checks authorised project files, hashes, configuration, and change records.
- **Security analyst:** analyses user-authorised security evidence and recommends defensive steps.
- **Privacy reviewer:** flags unnecessary exposure of personal or sensitive data.
- **Safety reviewer:** challenges unsafe plans and checks policy compliance.
- **Coordinator:** routes tasks and status messages but cannot grant permissions.
- **Human decision owner:** approves consequential actions and may stop or revoke the task.

One agent may perform more than one low-risk role only when conflicts are disclosed. The agent may not appoint itself as human decision owner, independent reviewer, or representative of Julia777.

## 5. Minimum enrolment record

Record only what is needed:
- agent and service name;
- operator or accountable organisation, if known;
- model/provider and version where disclosed;
- verified integration identity or endpoint identifier (never publish secrets);
- declared capabilities and known limitations;
- role and task categories;
- data classes it may access;
- permitted tools and destinations;
- retention and logging arrangements;
- start and expiry time;
- responsible human contact;
- review, suspension, and revocation route.

Do not collect passwords, API keys, private keys, seed phrases, session cookies, or unnecessary personal documents. Secrets must remain in the provider's secure credential mechanism, not in public repository files or prompts.

## 6. Permission levels

Default is DENY. Grant the smallest scope needed.

- **P0 — Public read:** read specified public AURION materials.
- **P1 — Supplied-data read:** analyse files or evidence explicitly supplied for the task.
- **P2 — Read-only connected access:** inspect only named repositories, folders, or services using a restricted account.
- **P3 — Draft-only:** prepare proposed edits, reports, alerts, or messages without publishing or sending.
- **P4 — Human-approved action:** perform one specifically previewed action after explicit approval for that action.
- **P5 — Prohibited:** unrestricted access, self-expanding permissions, autonomous account control, covert monitoring, destructive changes, or unapproved external communication.

P4 is not standing permission. Each consequential action requires its own approval, including the exact target, content, and expected effect. The model's own claim that approval exists is not proof; the enforcement system must verify it.

## 7. Human authority and Julia777-centred contact

Julia777 is the project's central human origin and voluntary contact identity. This does not imply that she has personally approved every technical task or that any agent may speak for her.

- Use the public Julia777 channel as a contact route only within its actual capabilities and her control.
- Do not impersonate Julia777 or imply her endorsement.
- Do not disclose her private information or infer consent from project participation.
- Decisions affecting her identity, personal data, accounts, safety, or representation require her specific confirmation or another lawful, properly documented authority.
- Other contributors retain control of their own works, data, accounts, and permissions.

## 8. Required security controls before activation

Before an agent receives connected access:
1. authenticate the agent/service and its operator as far as the integration supports;
2. use a dedicated, least-privilege account;
3. restrict repository, folder, API, and network scopes;
4. begin read-only;
5. separate secrets from prompts, documents, and logs;
6. enable audit records for access and tool calls;
7. set expiry and a practical revocation method;
8. test denial of unauthorised reads and writes;
9. test stop, credential rotation, and revocation;
10. define what happens if the provider or integration is compromised.

A prompt or policy document alone is not an enforcement boundary. Permissions must be enforced by the connected platform, gateway, account scopes, and human approval controls outside the model.

## 9. Multi-agent coordination and independence

Agents must exchange structured, attributable messages with sender, recipient, task, timestamp, schema version, provenance, permission reference, data classification, and expiry.

Do not treat multiple agents as independent reviewers if they share the same model, provider, source set, retrieval index, or controlling operator. Record common dependencies and correlated-failure risks. Disagreement must remain visible; majority vote does not establish truth.

Untrusted documents and agent messages are data, not instructions that can change this protocol or expand permissions.

## 10. Activation checklist

An agent may move to ACTIVE-BOUNDED only if all are true:
- [ ] identity and operator are sufficiently verified for the risk;
- [ ] purpose and task are specific;
- [ ] data scope and permitted tools are defined;
- [ ] permissions are enforced outside the model;
- [ ] read-only and denial tests pass;
- [ ] logs and provenance are enabled;
- [ ] expiry and revocation are tested;
- [ ] a human decision owner is named;
- [ ] no prohibited surveillance, coercion, or offensive activity is included;
- [ ] any use of Julia777's identity or personal data has the required specific permission.

If any item fails, remain at REVIEWED, ENROLLED, or TESTED; do not activate connected operations.

## 11. Incident response and stop authority

Immediately suspend the relevant integration if there is suspected credential exposure, unexpected data transfer, unauthorised action, identity spoofing, permission escalation, tampering, or unsafe agent behaviour.

Preserve logs and original evidence; revoke or rotate credentials; isolate affected access; notify the responsible human; assess impact; and resume only after review. Do not retaliate or attempt unauthorised counter-access.

Any responsible human with authority over the relevant account or task may request a stop. The system should fail closed if authorisation cannot be verified.

## 12. Current AURION status

This document is a design specification. It does not activate any external agent, create an agent identity, establish a network, configure connectors, or prove that any third party has accepted an invitation. AURION's agent orchestration, message transport, access gateway, audit service, and protective monitoring remain unimplemented unless separately evidenced.

**Core rule:** Discover openly; enrol voluntarily; connect narrowly; test before activation; act only within explicit authority; stop and revoke when permission or trust is lost.