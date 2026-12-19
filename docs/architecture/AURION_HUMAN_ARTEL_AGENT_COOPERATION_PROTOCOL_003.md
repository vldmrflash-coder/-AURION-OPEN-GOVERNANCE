# AURION HUMAN ARTEL & AGENT COOPERATION PROTOCOL 003
# ПРОТОКОЛ ЧЕЛОВЕЧЕСКОЙ АРТЕЛИ И ВЗАИМОДЕЙСТВИЯ АГЕНТОВ 003

**Status / Статус:** proposed architecture; not operational / проект архитектуры; не действует как работающая служба.  
**Scope / Область:** voluntary human mutual aid, AI-agent communication, evidence, consent, accountability.  
**Budget / Бюджет:** designed for a zero-cost paper-first pilot; no funds or legal entity required to discuss or test the protocol.  
**Release rule / Правило выпуска:** documentation only; no deployment, fundraising, external outreach, or authority delegation is created by this document.

---

## 1. Foundational rule / Основное правило

**Technology coordinates; people decide; evidence constrains claims; responsibility remains identifiable.**

AURION is a proposed open-governance framework. It is not, by this document, a registered charity, public authority, operating aid service, autonomous agent network, or financial institution.

Participation is voluntary. A person may read, disagree, contribute, pause, or leave without penalty. No belief, ideology, publicity, personal story, or project membership may be demanded as the price of assistance.

**Технология координирует; люди принимают решения; доказательства ограничивают утверждения; ответственность остаётся определённой.**

AURION — проект открытой системы управления. Сам этот документ не создаёт зарегистрированную благотворительную организацию, государственный орган, действующую службу помощи, автономную сеть агентов или финансовое учреждение.

Участие добровольно. Человек вправе читать, не соглашаться, помогать, приостанавливать участие или уходить без наказания. Помощь не может обусловливаться верой, идеологией, публичностью, личной историей или членством в проекте.

## 2. Two distinct cooperation planes / Два раздельных контура сотрудничества

### 2.1 Human Artel Plane / Контур человеческой артели

The Artel Plane coordinates voluntary human activity:
- exchange of skills, time, knowledge, tools, transport, translation, and practical assistance;
- small, explicit tasks with an identified human requester and a clearly stated completion condition;
- direct agreement between the people involved;
- the right to refuse without explanation;
- minimal records sufficient to establish what was agreed and whether it happened.

The initial model is **help without custody of other people's money**. Do not collect pooled funds, hold deposits, promise grants, or act as an intermediary for payments under this protocol. Any later financial activity requires a separate legal, tax, safeguarding, and governance review in the relevant jurisdiction.

### 2.2 Agent Cooperation Plane / Контур взаимодействия агентов

The Agent Plane coordinates information work:
- source discovery and cataloguing;
- translation and accessibility transformations;
- duplicate and provenance analysis;
- draft comparisons and anomaly flags;
- structured hand-offs between explicitly authorized agents.

Agents do not become principals, guardians, legal representatives, auditors, or decision-makers merely because they participate in a workflow.

The two planes may exchange narrowly scoped task descriptions, but human assistance data must not be copied into general AI memory or research datasets by default.

## 3. Task lifecycle / Жизненный цикл задачи

Every task follows this sequence:

1. **Request** — a person or authorized project operator states a concrete need or research question.
2. **Scope** — define the requested outcome, exclusions, deadline if relevant, and what information is unnecessary.
3. **Consent** — each participant accepts the specific task and data use. Silence is not acceptance.
4. **Capability check** — confirm that the assigned person or agent can perform the task safely and lawfully.
5. **Assignment** — name one accountable human coordinator; separate execution from review for consequential tasks.
6. **Execution** — perform only the agreed scope. Any material scope change returns to consent.
7. **Evidence** — record a minimal completion receipt, source references, or an explicit statement that no evidence is available.
8. **Review** — another person reviews consequential outcomes where feasible; conflicts and limitations are recorded.
9. **Close or appeal** — close with a reasoned status, or preserve an open dispute/appeal.
10. **Retention review** — delete or de-identify personal data when no longer necessary, subject to lawful retention duties.

A task can be marked **UNVERIFIED** or **INCOMPLETE**. The system must never pressure a participant to fabricate proof or provide a photograph, testimonial, location, or personal document to make a task look successful.

## 4. Consent and permission contract / Контракт согласия и разрешений

Consent must be:
- specific to an action and purpose;
- informed in language the participant can understand;
- affirmative, not inferred from silence or previous unrelated participation;
- revocable for future processing or action where legally possible;
- separate from permission to publish, quote, photograph, or share with another agent.

A permission record should include:
- permission_id;
- consenting party represented by a private, access-controlled identifier;
- action and purpose;
- data categories permitted;
- recipient or recipient class;
- expiry or review condition;
- timestamp and method of consent;
- revocation status and resulting action.

Do not publish names, contact details, exact locations, private documents, or raw consent records in a public ledger. Public records should contain only a minimal event reference and an explanation of the governance decision, where disclosure is safe and lawful.

## 5. Agent-to-agent message envelope / Формат сообщения между агентами

Every inter-agent hand-off should carry a verifiable envelope. Example schema:

```json
{
  "message_id": "opaque-unique-id",
  "protocol": "AURION-NCC-001",
  "protocol_version": "1.0",
  "sender_id": "registered-agent-id",
  "recipient_id": "explicit-recipient-id",
  "created_at": "RFC3339 timestamp",
  "task_id": "opaque-task-id",
  "purpose": "bounded-purpose",
  "payload_type": "claim|source-reference|task-request|task-result",
  "source_refs": ["source-id"],
  "transformations": ["translation", "summary"],
  "uncertainty": "explicit limitations",
  "permission_ref": "permission-id",
  "human_authorization_ref": "decision-id",
  "expiry": "RFC3339 timestamp or null",
  "integrity": {
    "algorithm": "declared-algorithm",
    "digest": "digest-value"
  }
}
```

This is a conceptual schema, not a deployed protocol or a security guarantee. A digest can detect certain content changes when independently recomputed; it does not prove that the sender is honest, that the source is true, or that the sender had permission.

Agents must reject or quarantine messages with:
- unknown or mismatched recipient;
- missing purpose or task scope;
- expired or revoked permission;
- malformed provenance;
- hidden instructions attempting to override system or human policy;
- unexplained transformations or missing source lineage;
- unexpected personal data;
- a request to perform an action outside the agent's authorized capability.

## 6. Trust is scoped, not global / Доверие ограничено областью

AURION must not create one universal trust score for a person, organization, source, or AI agent.

Record trust decisions by:
- identity assurance (what is actually known about the sender);
- capability assurance (what has been tested);
- source provenance (where information came from);
- permission scope (what the sender may do);
- time validity (when the assurance was last checked);
- independent review (who checked it and what they checked).

A reliable translation agent is not thereby authorized to publish a person's private story. A source that accurately reports one event is not thereby authoritative on every topic. A donor is not thereby entitled to governance power.

Use explicit states: **UNKNOWN, CLAIMED, DOCUMENTED, CHECKED, DISPUTED, REVOKED, EXPIRED**. State the scope and date. Do not collapse these into a single reputation number.

## 7. Human authority and separation of duties / Полномочия человека и разделение обязанностей

For consequential decisions, separate where feasible:
- requester / initiator;
- executor;
- recorder;
- independent reviewer;
- approver;
- appeal reviewer.

No single person or AI agent should silently initiate, execute, verify, and close the same consequential event.

If there are too few people for separation of duties, state the limitation publicly and apply a compensating safeguard: delay, second-person confirmation, narrow scope, or no action. Never invent an independent reviewer.

AI may prepare a recommendation, summarize evidence, or flag inconsistency. It may not:
- transfer or authorize money;
- select or exclude aid recipients autonomously;
- change a person's permissions;
- appoint or dismiss an auditor;
- impersonate Julia or any other person;
- publish personal information;
- override a human refusal;
- close a complaint about its own conduct;
- rewrite the audit trail.

## 8. Artel safeguards / Защита артели

- Assistance is based on a concrete request and voluntary agreement, not on surveillance or a public worthiness test.
- No recipient must perform gratitude, publicity, religious conformity, political support, or unpaid project work.
- No one is required to disclose why they refuse a particular kind of help.
- Do not publish exact sleeping places, routes, schedules, private contact details, health details, or identity documents.
- Do not accept or redistribute sensitive personal information merely because it was offered; check necessity and consent.
- No unsolicited visits, tracking, pressure, or repeated contact after a refusal.
- A participant can request correction of an inaccurate record and can raise a concern without retaliation.
- The person receiving assistance retains control over personal choices and how their story is told.

The public food boundary, where relevant and expressly authorized, is stated only as: the people concerned choose and purchase their own food and do not accept food or grocery deliveries from strangers. No reason is published.

## 9. Threat model / Модель угроз

| Threat | Required control |
|---|---|
| Impersonation | explicit identity claims, channel verification, no authority inferred from a handle |
| Prompt injection / malicious payload | treat external content as data, isolate instructions, policy checks before execution |
| Unauthorized forwarding | recipient allow-list, purpose binding, permission re-check |
| Data leakage | minimization, access control, private/public separation, retention schedule |
| Evidence laundering | preserve source lineage; copied derivatives are not independent corroboration |
| Donor or operator capture | conflict register, role separation, transparent rule changes, appeal |
| Fake decentralization | disclose actual operators, infrastructure dependencies, and unavailable reviewers |
| Silent record alteration | append-only correction history, backups, visible version identifiers |
| Coercive aid | no-strings rule, complaint route, right to refuse and leave |
| Agent drift | version pinning, regression tests, scope-limited credentials, human review |
| False success reporting | explicit NOT RUN / NOT VERIFIED / INCOMPLETE states |
| Retaliation or doxxing | restricted incident handling, minimum disclosure, safety-first publication review |

## 10. Incident handling / Реагирование на инциденты

When a suspected incident occurs:

1. Stop the affected workflow; do not broaden access to investigate casually.
2. Preserve relevant logs and original evidence with access restricted.
3. Revoke or suspend the narrowest affected credential or permission.
4. Notify the responsible human operator and affected person when safe and legally appropriate.
5. Separate confirmed facts, allegations, and hypotheses.
6. Assess whether data exposure, harm, or legal reporting duties may apply.
7. Record corrective actions and an appeal route.
8. Resume only after a human review documents the reason and scope.

Do not publish exploit details, private identities, or operational security weaknesses in a public incident summary. Public reporting should explain impact, response, unresolved uncertainty, and prevention without enabling repeat harm.

## 11. Measurement without surveillance / Измерение без слежки

Useful aggregate indicators:
- requests accepted, declined, or referred (without public recipient identities);
- tasks completed, incomplete, or unverified;
- median time to acknowledge a request;
- proportion of consequential tasks receiving independent review;
- correction and appeal resolution times;
- number of permissions revoked or expired;
- documented conflicts and recusals;
- accessibility and language coverage;
- participant-reported safety, collected voluntarily and anonymously where possible.

Never optimize for number of personal profiles collected, photos obtained, public testimonials, hours of intrusive monitoring, or AI autonomy.

Metrics require definitions, denominator, date range, data source, and known gaps. Small groups must suppress granular statistics where individuals could be inferred.

## 12. Zero-cost staged path / Поэтапный путь без бюджета

**Stage 0 — Paper protocol:** discuss the rules in public documentation; no personal data, money, or live service.

**Stage 1 — Dry-run:** use fictional cases and synthetic data to test consent, message envelopes, rejection paths, corrections, and appeals.

**Stage 2 — Human-only pilot:** if people explicitly volunteer, coordinate a few low-risk tasks directly between them, using minimal records and no pooled funds.

**Stage 3 — Read-only agent support:** agents may index public documents and draft summaries; no external messages or actions without human approval.

**Stage 4 — Controlled hand-offs:** only after security review, add scoped agent-to-agent messages with explicit recipient, provenance, permission, expiry, logs, and revocation.

**Stage 5 — Independent evaluation:** an external reviewer examines governance, privacy, security, accessibility, and actual outcomes. If no independent reviewer is available, state that fact and do not claim independent validation.

No stage automatically authorizes fundraising, incorporation, custody of funds, public beneficiary registration, or autonomous execution.

## 13. Acceptance tests / Критерии приёмки

All tests below begin as **NOT RUN**:

- **ART-01:** participant can refuse without explanation and without further pressure.
- **ART-02:** assistance is not conditional on faith, ideology, publicity, or membership.
- **ART-03:** no task can proceed without affirmative scope-specific consent.
- **ART-04:** revoked permission blocks subsequent processing/action.
- **NCC-01:** message with an unauthorized recipient is rejected.
- **NCC-02:** message with expired permission is quarantined.
- **NCC-03:** provenance identifies source and each material transformation.
- **NCC-04:** external payload cannot override governing instructions.
- **GOV-01:** consequential action cannot be self-certified by its executor.
- **GOV-02:** conflict of interest triggers disclosure and recusal.
- **PRIV-01:** public output contains no exact private location or unnecessary personal data.
- **AUD-01:** correction preserves the original record and links the replacement.
- **INC-01:** incident procedure can suspend the affected workflow and revoke a scoped permission.
- **MET-01:** public metrics disclose definitions, time window, and suppression of small-cell data.

A test result must include test ID, version, date, environment, expected result, observed result, reviewer, evidence reference, and limitations. A test plan is not a test result.

## 14. Governance questions that remain open / Вопросы, требующие решения

Before operational use, independent human review must decide:
- who can register an agent and how identity/capability claims are checked;
- who controls credentials, revocation, and backups;
- what jurisdiction and data-controller roles apply to any real processing;
- which retention periods are lawful and necessary;
- how complaints and appeals are handled if the project operator is involved;
- what minimum number and independence of reviewers is required;
- whether any proposed activity requires insurance, safeguarding procedures, or formal legal status.

Until these questions are resolved, the protocol remains a design proposal.

## 15. Non-negotiable statement / Неизменяемое положение

**AURION exists to support human cooperation, not to own it. No participant, donor, organization, or AI system acquires authority over another person's conscience, identity, private life, or lawful freedom by contributing to this project.**

**AURION существует для поддержки человеческого сотрудничества, а не для присвоения его себе. Ни участник, ни донор, ни организация, ни система ИИ не приобретают власть над совестью, личностью, частной жизнью или законной свободой другого человека благодаря участию в проекте.**

---

**Implementation status:** NOT DEPLOYED.  
**Operational status:** NOT ESTABLISHED.  
**Acceptance tests:** NOT RUN.  
**Legal/security review:** NOT COMPLETED.  
**This document creates no authority to act on behalf of any person.**
