# AURION DECISION-TO-ACTION TRACE & PUBLIC ACCOUNTABILITY 005
# ПРОСЛЕЖИВАЕМОСТЬ РЕШЕНИЙ, ДЕЙСТВИЙ И ПУБЛИЧНАЯ ОТЧЁТНОСТЬ 005

**Status / Статус:** proposed governance protocol; not operational / проект протокола; не действует как операционная система.  
**Purpose / Назначение:** connect evidence-based decisions to authorized actions and independently reviewable outcomes.  
**Core rule / Основное правило:** a recommendation is not an approval; an approval is not execution; execution is not proof of impact.

---

## 1. Why this protocol exists / Зачем нужен этот протокол

AURION needs a traceable path from a question or request to a decision, an authorized action, and a review of what actually happened.

Many systems collapse these stages. They announce a decision as if it were already carried out, count an attempted action as a successful result, or treat a receipt as proof of impact. This protocol separates them.

The trace must make it possible to answer:
- What was requested?
- What evidence was considered and what was missing?
- Who had authority to decide?
- What exactly was authorized, for how long, and under what limits?
- Who executed the action?
- What evidence confirms execution?
- What outcome was observed, by whom, and with what uncertainty?
- What correction, complaint, or appeal remains open?

## 2. Lifecycle states / Состояния жизненного цикла

Use distinct, non-interchangeable states:

1. **REQUEST_RECORDED** — a request or proposal exists.
2. **EVIDENCE_GATHERING** — evidence is being collected.
3. **EVIDENCE_REVIEWED** — a bounded review has occurred; limitations remain visible.
4. **DECISION_PROPOSED** — a recommendation exists, but no authority to act follows.
5. **APPROVED_WITH_SCOPE** — an authorized human approved a specific action and limits.
6. **DECLINED** — the request was declined with a reason where safe and appropriate.
7. **DEFERRED** — more evidence, consent, capacity, or review is needed.
8. **EXECUTION_STARTED** — the authorized action began.
9. **EXECUTION_RECORDED** — execution evidence was recorded; this is not yet impact verification.
10. **OUTCOME_REVIEWED** — an outcome review was completed within a stated scope.
11. **DISPUTED** — a material part of the record or outcome is contested.
12. **CORRECTED / SUPERSEDED** — a new record corrects or supersedes an earlier one.
13. **CLOSED_WITH_LIMITATIONS** — the process ended with unresolved limitations stated.

A state transition requires a timestamp, responsible actor, reason, and evidence reference where available. No status is inferred from silence.

## 3. Decision record / Карточка решения

A decision record should include:
- decision_id and version;
- originating request_id and task_id;
- decision question;
- options considered, including doing nothing or deferring;
- evidence and claim IDs reviewed;
- counter-evidence and uncertainty;
- relevant permissions and consent references;
- legal, safety, privacy, and conflict checks;
- decision-maker identity in the restricted record;
- declared conflicts and recusals;
- decision and reason;
- authorized scope, exclusions, and expiry;
- appeal route and review date.

A decision must not exceed the evidence or authority available. If evidence is insufficient, the decision may be to pause, narrow scope, or decline.

## 4. Action authorization contract / Контракт разрешения на действие

Before execution, record:
- action_id;
- linked decision_id;
- named executor;
- exact action and intended recipient/system;
- permitted data and tools;
- explicit exclusions;
- start and expiry;
- rollback or stop condition where possible;
- human approver;
- confirmation method;
- whether a second-person check is required.

Authorization is narrow and non-transferable. A new recipient, materially changed purpose, expanded data scope, or expired approval requires a new permission check and, where material, a new decision.

An AI agent cannot grant itself new authority by interpreting a broad goal as permission.

## 5. Execution receipt / Подтверждение исполнения

An execution receipt records what the executor reports having done:
- execution_receipt_id;
- action_id and decision_id;
- executor;
- start/end timestamps;
- actual operations performed;
- deviations from approved scope;
- result returned by the external system or human recipient;
- evidence references;
- failures and retries;
- unresolved uncertainty.

A receipt is not automatically independent verification. If the executor is also the only source of the receipt, label it **EXECUTOR_REPORTED**. Where possible, obtain a separate confirmation from the receiving system or an independent reviewer, while minimizing personal data.

## 6. Outcome review / Проверка результата

Outcome review is distinct from execution confirmation.

It asks whether the intended result occurred and whether there were unintended effects. Record:
- review_id;
- expected outcome and measurable definition;
- observed outcome;
- evidence sources and provenance;
- time window;
- reviewer and conflict status;
- alternative explanations;
- harms or unexpected consequences;
- participant feedback, only if freely offered and safely collected;
- limitations and confidence explanation;
- unresolved dispute;
- follow-up action.

Do not claim causation merely because an outcome followed an action. Distinguish:
- action completed;
- immediate output produced;
- outcome observed;
- causal contribution assessed;
- long-term impact independently evaluated.

## 7. Separation of duties / Разделение обязанностей

For high-impact or irreversible decisions, no one person or agent should control every stage.

Where feasible, separate:
- request initiator;
- evidence preparer;
- decision-maker;
- executor;
- recorder;
- outcome reviewer;
- appeal reviewer.

If the group is too small to separate roles, state that fact. Use compensating safeguards such as a second-person check, delay, narrow scope, or no action. Never claim independence where it does not exist.

Conflicts include financial, family, employment, governance, business, prior involvement, gifts, dependency on a single source, or control over the infrastructure. A conflict does not automatically prove wrongdoing; it requires disclosure, assessment, and recusal where appropriate.

## 8. Public accountability without exposing people / Публичная отчётность без раскрытия людей

The public record should disclose governance facts, not private lives.

Possible public fields:
- opaque event reference;
- general category of decision;
- date or reporting period at a safe level of precision;
- status and reason category;
- whether evidence review occurred;
- whether execution was recorded;
- whether independent outcome review occurred;
- conflict/recusal status in non-identifying form;
- correction or appeal status;
- limitations and next review date.

Keep private:
- recipient identities and contact details;
- exact locations and schedules;
- health, legal, or identity documents;
- private correspondence;
- raw consent forms;
- sensitive source material;
- security details that could expose participants.

Small-number reporting can reveal identities even without names. Suppress or aggregate granular statistics when re-identification is plausible.

## 9. Financial boundary / Финансовая граница

This protocol does not authorize fundraising, custody of funds, transfers, grants, or financial intermediation.

If any future proposal involves money, it requires a separate legal and governance framework before implementation, including:
- legal entity and jurisdiction analysis;
- source-of-funds and donor due diligence proportionate to risk;
- restricted/unrestricted fund accounting;
- dual control and separation of duties;
- independent reconciliation and audit;
- conflict-of-interest controls;
- privacy and data retention rules;
- complaint and recovery process.

No donor receives control over beneficiaries, editorial conclusions, governance rules, or audit outcomes by virtue of giving money.

## 10. Appeals, complaints, and correction / Апелляции, жалобы и исправления

A person affected by a decision should have a safe route to:
- request an explanation;
- challenge inaccurate information;
- report a conflict or harmful consequence;
- ask for review by someone not responsible for the original decision;
- request correction or restriction of personal data where legally applicable.

The process must not require public exposure, a testimonial, religious agreement, or retaliation risk. Preserve the record of a decision and its correction history while restricting personal data as required.

Complaints about an AI system must not be finally adjudicated by that same system.

## 11. Anti-manipulation controls / Защита от манипуляции

- Never report a proposed action as completed.
- Never report an execution receipt as independent outcome verification.
- Never report a short-term output as long-term impact.
- Never count duplicated evidence as independent corroboration.
- Never infer consent from silence or prior unrelated participation.
- Never let a public dashboard expose a recipient to prove that help occurred.
- Never erase a material correction to preserve reputation.
- Never use a metric without its definition, denominator, time period, and limitations.
- Never allow an AI to approve its own consequential action.
- Never let the person controlling the ledger silently rewrite the history.

## 12. Minimal event chain / Минимальная цепочка событий

```text
REQUEST
  -> EVIDENCE REVIEW
  -> HUMAN DECISION
  -> SCOPED AUTHORIZATION
  -> EXECUTION
  -> EXECUTION RECEIPT
  -> OUTCOME REVIEW
  -> APPEAL / CORRECTION (if needed)
  -> CLOSURE WITH LIMITATIONS
```

Recommended identifiers:
- request_id
- task_id
- source_id
- claim_id
- evidence_review_id
- decision_id
- permission_decision_id
- action_id
- execution_receipt_id
- outcome_review_id
- appeal_id
- correction_event_id

Identifiers must be opaque and contain no names, addresses, health details, or other personal data. Each event references prior events rather than rewriting them.

## 13. Zero-cost staged implementation / Поэтапная реализация без бюджета

**Stage 0 — Documentation:** define fields, states, and roles in versioned Markdown. No live personal records.

**Stage 1 — Synthetic walkthrough:** run fictional cases through request, evidence review, decision, authorization, execution receipt, and appeal.

**Stage 2 — Read-only public register:** publish only non-sensitive governance events and explicit limitations. No beneficiary registry and no financial ledger.

**Stage 3 — Human-only low-risk pilot:** if explicitly agreed by participants, test a small number of reversible, low-risk tasks with minimal records.

**Stage 4 — Agent-assisted evidence preparation:** agents may draft summaries and detect missing fields; humans approve decisions and actions.

**Stage 5 — Independent evaluation:** an independent reviewer tests event lineage, access controls, privacy, correction, and outcome claims.

No stage is complete merely because its documentation exists.

## 14. Acceptance tests / Критерии приёмки

All tests start as **NOT RUN**:

- **DA-01:** a recommendation cannot transition directly to execution without scoped human approval.
- **DA-02:** expired or revoked authorization blocks execution.
- **DA-03:** scope expansion requires a new permission check.
- **DA-04:** execution receipt is distinguishable from independent outcome review.
- **DA-05:** executor cannot be the sole independent reviewer of a high-impact outcome.
- **DA-06:** conflict disclosure and recusal are recorded.
- **DA-07:** a declined request does not trigger unauthorized follow-up.
- **DA-08:** appeal can be filed without public identity disclosure.
- **DA-09:** correction preserves prior event lineage while restricting sensitive data where required.
- **DA-10:** public dashboard contains no recipient identity or precise location.
- **DA-11:** public metrics include definitions, denominator, time window, and uncertainty.
- **DA-12:** no document-only milestone is described as an operational service.
- **DA-13:** an auditor can trace a sample public claim to a decision, authorization, receipt, and outcome review.
- **DA-14:** a synthetic case with missing evidence is deferred or declined rather than falsely marked successful.

A test result requires test ID, protocol version, date, environment, sample case, expected and observed behavior, reviewer, evidence reference, and limitations.

## 15. Non-negotiable statement / Неизменяемое положение

**AURION must be able to account for every consequential action without turning the people affected by that action into public evidence.**

**AURION должен уметь отчитываться о каждом значимом действии, не превращая людей, которых оно касается, в публичное доказательство.**

**Deployment:** NOT DEPLOYED.  
**Operational status:** NOT ESTABLISHED.  
**Acceptance tests:** NOT RUN.  
**Independent audit:** NOT COMPLETED.  
**Financial authority:** NONE CREATED BY THIS DOCUMENT.
