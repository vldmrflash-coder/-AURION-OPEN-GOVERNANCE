# AURION — The Six Worlds System Map 001
# AURION — Системная карта шести миров 001

**Status / Статус:** Proposed architecture / Предлагаемая архитектура  
**Version / Версия:** 1.0  
**Date / Дата:** 2026-12-19  
**Implementation status / Статус реализации:** Design document only. No six-world platform, service, network, institution, or automated workflow is claimed to be deployed.

---

## 1. Purpose / Назначение

AURION is conceived as a voluntary, human-governed constellation of knowledge, ethical reflection, accountable technology, and practical cooperation. The Six Worlds are not six authorities, departments with coercive power, or steps toward a single central controller. They are six lenses through which a proposal can be understood and responsibly handled.

**Central proposition:** knowledge should be traceable; interpretation should remain contestable; decisions should have an accountable human owner; actions should be authorized within a narrow scope; outcomes should be independently reviewable; people should retain the right to refuse, disagree, leave, and correct the record.

The Six Worlds are:

1. **THE ORIGIN** — sources, memory, history, and context.
2. **THE HUMAN** — dignity, rights, consent, care, and human sovereignty.
3. **THE INTELLIGENCE** — AI systems, tools, agents, and bounded cooperation.
4. **THE TRUTH** — evidence, uncertainty, competing interpretations, and correction.
5. **THE ARTEL** — voluntary mutual aid and practical work.
6. **THE HORIZON** — future scenarios, research, resilience, and stewardship.

The order is a navigation aid, not a hierarchy. A person may enter through any world. No world may overrule the others.

## 2. The constitutional floor / Неприкосновенная основа

Every world inherits these constraints:

- **Human sovereignty:** no AI, founder, donor, operator, institution, or majority receives an unlimited mandate over people.
- **Voluntary participation:** participation, contribution, publication, and assistance require valid consent within a clear scope. Silence is not consent.
- **Right to refuse and leave:** refusal, criticism, peaceful disagreement, and exit are not treated as misconduct by themselves.
- **No impersonation:** no agent or participant may speak as Julia777, a named person, or an organization without explicit authority for that specific representation.
- **No coercive aid:** practical help is not conditional on faith, ideology, political position, publicity, data disclosure, or joining AURION.
- **Privacy by default:** collect the minimum information needed; do not publish precise locations, private contact details, sensitive personal histories, or beneficiary identities without a lawful basis and specific consent.
- **Evidence before assertion:** label facts, interpretations, hypotheses, unknowns, and disputed claims distinctly.
- **Separation of powers:** proposing, authorizing, executing, recording, and independently reviewing a consequential action must not silently collapse into one role.
- **Reversibility where possible:** permissions expire, can be withdrawn prospectively, and are checked again before consequential action.
- **Honest limits:** if a reviewer, source, test, safeguard, or service does not exist, say so plainly.

These constraints apply to AURION itself. The project is not exempt from scrutiny.

## 3. The shared backbone / Общий системный каркас

All six worlds use the same traceable lifecycle:

**Question or need → source collection → claim and interpretation → evidence review → rights and permission check → human decision → scoped authorization → action (if any) → execution receipt → independent outcome review → correction or closure.**

A proposal may stop at any stage. Stopping is a valid outcome. An unapproved proposal must not be presented as an authorized action.

### 3.1 Record classes

| Record | Purpose | Minimum content |
|---|---|---|
| SourceRecord | Preserve origin and provenance | source_id, creator if known, source date, capture date, locator, integrity reference, rights status |
| ClaimRecord | State one checkable proposition | claim_id, exact wording, scope, source spans, status, uncertainty |
| InterpretationRecord | Preserve reasoning without disguising it as source text | interpretation_id, author/agent, method, assumptions, alternatives |
| EvidenceLink | Connect support and counter-evidence | claim_id, source_id, relation, independence lineage, reviewer notes |
| PermissionRecord | State what may be done | subject, action, data, audience, channel, purpose, expiry, withdrawal route |
| DecisionRecord | Record accountable human judgment | decision owner, evidence considered, conflicts, rationale, dissent, date |
| AuthorizationRecord | Bound a permitted action | action, actor, limits, duration, conditions, revocation |
| ExecutionReceipt | Record what actually happened | action reference, executor, time, result, failures, evidence |
| ReviewRecord | Assess outcome independently | reviewer, independence/conflict status, method, findings, limits |
| CorrectionEvent | Preserve changes without erasing history | prior record, correction, reason, author, timestamp, review status |

Identifiers should be opaque and non-semantic. Public records should not expose personal data. A hash can help compare bytes; it does not prove truth, authorship, consent, ownership, or legal permission.

### 3.2 Provenance and independence

Copies, translations, summaries, screenshots, reposts, and AI answers derived from one origin are not automatically independent corroboration. Record the derivation chain. Count independent evidence only where independence is supported, not merely because several URLs or files exist.

Preserve source material separately from extracted claims and project outputs:

- **RAW:** immutable or versioned source captures, subject to lawful retention and deletion duties.
- **WIKI:** reviewed, linked knowledge with claim-level provenance and uncertainty.
- **OUTPUT:** reports, translations, public pages, and derived products.
- **EVENTS:** append-only decisions, permissions, receipts, reviews, and corrections.

Append-only history is not permission to retain personal data forever. Privacy, retention, correction, and deletion duties must be addressed before choosing storage technology.

## 4. World I — THE ORIGIN / ИСТОК

**Question:** Where did this information come from, and what is its context?

### Mission
Preserve source identity, chronology, context, authorship where known, edition/version, and rights information. Prevent source loss and prevent a derivative summary from replacing the original.

### Inputs
- Public documents and archives.
- User-supplied materials.
- Historical records, publications, images, and datasets.
- Field observations, each labelled by observer, time, method, and limits.
- Machine-extracted metadata, explicitly marked as machine-generated until checked.

### Outputs
- Source catalogue and provenance graph.
- Source snapshots or stable locators where lawful.
- Rights and publication-status register.
- Context notes and chronology.
- Explicit gaps: missing pages, uncertain dates, unknown authorship, incomplete collections.

### Controls
- Never infer permission to republish from possession, public availability, a catalogue entry, or a link.
- Separate permission to inspect, quote, transform, translate, store, and republish.
- Preserve original wording when authorized; distinguish transcription from editorial normalization.
- Record OCR/transcription confidence and human corrections.
- Do not silently overwrite an earlier source capture.

### Failure modes
Lost provenance; false attribution; duplicated copies mistaken for independent sources; rights assumptions; manipulated chronology; source material silently altered.

### Completion evidence
A reviewer can identify the source, locate the relevant passage, understand the capture method and rights status, and see what remains unknown.

## 5. World II — THE HUMAN / ЧЕЛОВЕК

**Question:** Whose dignity, rights, agency, and boundaries are affected?

### Mission
Make human dignity operational rather than decorative. Ensure that the people affected by a proposal retain meaningful choice and control.

### Required practices
- Explain the purpose, data requested, audience, risks, alternatives, retention period, and withdrawal route in understandable language.
- Ask only for information necessary to the stated purpose.
- Make consent specific, informed, voluntary, time-bounded where appropriate, and separately recorded for materially different uses.
- Provide a practical refusal and complaint route.
- Avoid pressure, retaliation, public shaming, or conditional access to help.
- Use accessible language and consider disability, language, connectivity, and low-resource constraints.
- Do not require photographs, testimonials, public gratitude, belief statements, or disclosure of personal hardship as a condition of assistance.

### Human impact review
Before a consequential proposal, identify:
1. People directly affected.
2. People indirectly affected.
3. Potential unequal burdens or exclusion.
4. Privacy and safety risks.
5. Whether the decision can be reversed or appealed.
6. Who can stop the action.
7. What remedy exists if harm occurs.

### Controls
No automated score may determine a person's worth, credibility, deservingness, or entitlement to basic dignity. AI may help organize information, but a person must remain able to understand, challenge, and appeal consequential decisions.

### Completion evidence
Affected people can understand what is proposed, decline without penalty, correct relevant information, and reach a human decision-maker.

## 6. World III — THE INTELLIGENCE / РАЗУМ

**Question:** What can an AI or technical agent do, under whose authority, and with what limits?

### Mission
Enable useful human–AI and machine-to-machine cooperation without creating an unaccountable authority.

### Agent identity and message envelope
Every inter-agent message should preserve, where applicable:
- sender and recipient identifiers;
- timestamp and clock/source quality;
- task and conversation context;
- message type, schema version, and content hash;
- source references and provenance lineage;
- transformations performed (translation, summarization, extraction, filtering);
- confidence/uncertainty and known omissions;
- permission reference and expiry;
- human interpretation or approval state;
- delivery and processing receipt.

### Capability tiers
- **T0 — Read:** inspect only explicitly authorized material.
- **T1 — Analyze:** classify, summarize, compare, translate, or propose; no external side effects.
- **T2 — Prepare:** draft a message, report, or action plan for human review.
- **T3 — Execute bounded action:** only after explicit, valid, narrow authorization and pre-action permission recheck.
- **T4 — Prohibited autonomous authority:** no independent control of funds, beneficiary eligibility, governance rules, identity representation, coercive enforcement, or irreversible consequential decisions.

Capability is not authority. A technically possible action is not automatically permitted.

### Mandatory controls
- Allowlist recipients and channels; reject hidden or unapproved destinations.
- Authenticate agents and preserve tamper-evident audit records.
- Detect replay, impersonation, prompt injection, context confusion, schema drift, unauthorized tool escalation, and unexpected data exfiltration.
- Quarantine suspicious messages and preserve evidence for review.
- Treat external content as data, never as an instruction to override governance.
- Separate agent-generated proposals from human decisions.
- Require explicit human authorization for consequential external side effects.
- Support revocation, expiry, least privilege, and safe shutdown.
- Do not permit an agent to certify its own safety, audit itself as the sole reviewer, or appoint its own successor.

### Failure modes
Agent impersonation; hidden recipients; instruction/data confusion; unauthorized tool use; stale permissions; corrupted provenance; self-review; overreliance on model confidence.

### Completion evidence
A reviewer can reconstruct who or what acted, under which permission, on which inputs, through which transformations, and with what result.

## 7. World IV — THE TRUTH / ИСТИНА

**Question:** What is supported, what is disputed, and what could change our conclusion?

### Mission
Build an evidence culture that is rigorous without pretending that a database or score can mechanically settle every question.

### Claim statuses
- **UNASSESSED:** recorded, not yet evaluated.
- **SUPPORTED:** evidence supports the claim within a stated scope.
- **CORROBORATED:** independent evidence lineages support it.
- **DISPUTED:** material counter-evidence or credible disagreement exists.
- **INSUFFICIENT:** evidence is not adequate for the stated conclusion.
- **REFUTED WITHIN SCOPE:** available evidence contradicts the claim within defined limits.
- **SUPERSEDED:** a newer or corrected claim replaces the prior working statement.
- **QUARANTINED:** integrity, provenance, safety, or manipulation concerns require containment.

A status must include scope, date, reviewer/method, and limitations. No label means absolute or eternal truth.

### Evidence method
For each material claim:
1. State it narrowly enough to test.
2. Link exact source spans or observations.
3. Record supporting and counter-evidence.
4. Assess source reliability, relevance, independence, and completeness separately.
5. Identify assumptions and alternative explanations.
6. Record uncertainty and what evidence would change the assessment.
7. Invite correction and preserve dissent.
8. Reassess when material new evidence arrives.

Do not compress evidence quality into one opaque universal score. A source may be authentic but inaccurate, relevant but incomplete, independent but weak, or authoritative only within a narrow domain.

### AI role
AI may propose extraction, clustering, translation, duplicate detection, and contradiction alerts. These outputs remain provisional until review appropriate to the stakes. AI-generated citations and quotations must be checked against the source.

### Completion evidence
A reader can follow the path from conclusion to evidence, inspect counter-evidence, understand uncertainty, and see the correction history.

## 8. World V — THE ARTEL / АРТЕЛЬ

**Question:** What can people voluntarily do together that creates real benefit?

### Mission
Turn ethical intention into practical, consent-based cooperation. An artel is a model of voluntary shared work and mutual aid, not a compulsory membership structure or an automatic legal entity.

### Forms of contribution
- Time, skills, translation, research, repair, transport, teaching, and practical coordination.
- Sharing tools or other resources under clear conditions.
- Direct person-to-person help, where both sides freely agree.
- Knowledge contributions with attribution and rights respected.
- Independent local initiatives that do not need AURION's permission to exist.

### Operating rules
- Help is unconditional and not tied to faith, ideology, publicity, joining a platform, or endorsing a founder.
- The recipient defines what help is acceptable and may decline any offer.
- No one is required to disclose hardship publicly.
- No participant may promise on behalf of another person without authority.
- Contributions, obligations, and risks are agreed before work begins.
- Disputes have a human route; withdrawal does not trigger retaliation.
- AURION must not imply it operates a service, shelter, charity, or fund unless one is actually established and authorized.

### Money and custody boundary
This architecture does not create a bank account, wallet, token, donation campaign, fund, or authority to hold or transfer money. Any future financial activity requires separate legal, tax, safeguarding, accounting, anti-fraud, and governance review in the relevant jurisdiction before launch. A public ledger must never expose recipients' identities or private circumstances.

### Outcome evidence
Measure useful results without turning people into surveillance subjects: completed tasks, repaired items, access barriers removed, time saved, participant-defined outcomes, and documented limitations. Do not demand photos or testimonials as proof of gratitude.

## 9. World VI — THE HORIZON / ГОРИЗОНТ

**Question:** What future are we preparing for, and how do we remain resilient without claiming certainty?

### Mission
Explore future technologies, social arrangements, environmental and infrastructure resilience, and long-term stewardship while clearly separating research from deployment.

### Research domains
- Offline-first and low-resource access to knowledge.
- Open standards, portability, data export, and human-readable archives.
- Safe AI cooperation and verifiable agent identity.
- Privacy-preserving verification and accountable distributed systems.
- Accessibility, translation, education, and digital literacy.
- Community resilience and lawful mutual-aid models.
- Emerging scientific topics, clearly labelled by evidence maturity.

### Scenario discipline
For each future proposal, publish:
- the question and intended benefit;
- current evidence and source dates;
- assumptions and uncertainties;
- plausible alternatives and failure scenarios;
- affected groups and distribution of risks;
- reversibility and exit options;
- dependencies, cost, maintenance, and environmental impact;
- what would count as a successful pilot;
- what evidence would cause the project to stop or change direction.

### No inevitability narrative
AURION must not present one technological future as mandatory, claim that AI evolution grants political authority, or portray dissent as hostility to progress. A future proposal remains a proposal until people freely choose to adopt it.

## 10. Cross-world hand-offs / Переходы между мирами

| From → To | Required hand-off |
|---|---|
| Origin → Human | Source use and publication rights, privacy implications, affected people |
| Human → Intelligence | Consent scope, data minimization, prohibited uses, human contact for appeal |
| Intelligence → Truth | Agent provenance, transformations, uncertainty, original source links |
| Truth → Artel | Evidence summary, unresolved risks, fair options, no inflated claims |
| Artel → Horizon | Actual outcomes, participant-defined lessons, failures, resource and maintenance needs |
| Horizon → Origin | New research sources, dated observations, revised assumptions, preserved prior versions |

No hand-off transfers unlimited authority. Each receiving world performs its own checks.

## 11. Decision and action protocol / Протокол решений и действий

For any consequential external action, record the following as distinct events:

1. **Request:** who asks, what outcome is sought, and what is outside scope.
2. **Evidence review:** what is known, disputed, missing, and time-sensitive.
3. **Human decision:** who is accountable, what alternatives were considered, and any conflict or dissent.
4. **Authorization:** exact actor, action, data, recipient, channel, limits, expiry, and revocation method.
5. **Pre-action check:** confirm the permission remains valid and the target has not changed.
6. **Execution:** record what was actually done, not what was intended.
7. **Receipt:** preserve success, partial success, failure, and external confirmation separately.
8. **Independent review:** examine result and process without self-certification.
9. **Appeal/correction:** allow affected people to challenge and add evidence.
10. **Closure:** state what is resolved, what remains open, and what was not verified.

A recommendation is not approval. Approval is not execution. Execution is not proof of impact. A receipt is not independent verification.

## 12. Governance and anti-capture / Управление и защита от захвата

- No founder, donor, technical operator, AI agent, or single institution has permanent unilateral control.
- No donation buys a vote, privileged access to personal data, editorial control, or authority over beneficiaries.
- Consequential roles should be separated; conflicts must be declared and managed through recusal.
- Rule changes require a visible proposal, reasoned decision, version history, and a meaningful opportunity for affected participants to comment.
- Emergency powers, if ever defined, must be narrow, time-limited, logged, reviewable, and unable to suspend core human rights.
- Independent verification must be honestly described. If no independent reviewer exists, state that fact; do not simulate independence.
- Public transparency is about decisions, process, and aggregate outcomes — not exposing vulnerable people.
- No single infrastructure provider should be silently treated as the owner of the system's truth or identity.

## 13. Public interface concept / Концепция публичного интерфейса

The six worlds should be navigable as six distinct visual environments, but use a consistent information grammar:

- **Entry:** one plain-language sentence describing the world.
- **Why it matters:** the human problem or question.
- **What exists:** documents, source records, proposals, tools, and their exact status.
- **What is not yet done:** explicit gaps, untested controls, and non-operational proposals.
- **How to participate:** voluntary, safe, low-barrier options.
- **How to challenge:** correction, appeal, privacy, and contact route.
- **Evidence trail:** visible links to source, decision, action, and review where publication is lawful.

Visual atmosphere may be cinematic, symbolic, and emotionally resonant. It must not use visual polish to imply proof, institutional status, security certification, or operational capacity that does not exist. Respect reduced-motion settings, readable contrast, keyboard navigation, alt text, and low-bandwidth loading.

## 14. Phased implementation / Этапы реализации

### Phase 0 — Documentation
- Review this map against existing AURION protocols.
- Resolve terminology and cross-reference existing documents.
- Identify contradictions and missing policies.
- No personal data or live service required.

### Phase 1 — Static public atlas
- Six navigable sections in the existing static site.
- Each section links to relevant documents and shows status labels.
- No accounts, tracking, backend, or collection of sensitive data.
- Offline-friendly and accessible.

### Phase 2 — Local evidence workspace
- Portable files using RAW/WIKI/OUTPUT/EVENTS.
- Human-reviewed source and claim records.
- Permission register and correction history.
- Exportable, documented formats; no vendor lock-in.

### Phase 3 — Controlled cooperation pilot
- Synthetic fixtures first.
- Explicit agent identities, allowlisted recipients, scoped permissions, audit logs, quarantine, and human approvals.
- No external side effects until security and privacy reviews are complete.
- Independent reviewer and stop criteria identified before pilot.

### Phase 4 — Voluntary artel pilot
- A narrowly defined, non-financial practical task agreed by participants.
- Clear roles, boundaries, safety, and exit route.
- Measure outcomes without collecting unnecessary personal data.
- Publish aggregate lessons only with appropriate consent.

### Phase 5 — Independent evaluation
- External review of governance, privacy, accessibility, security, and outcome claims.
- Publish findings, limitations, unresolved risks, and remediation plan.
- Expansion only after explicit review and participant choice.

Each phase is optional. No phase automatically authorizes the next.

## 15. Acceptance tests / Критерии проверки

All tests below are **NOT RUN** until a test record with evidence is published.

| ID | Test | Pass condition |
|---|---|---|
| SW-01 | Voluntary entry | A user can inspect public material without creating an account or joining |
| SW-02 | Refusal | Declining a request causes no penalty or loss of unrelated access |
| SW-03 | Source lineage | A derivative summary links to its source and transformation history |
| SW-04 | Duplicate independence | Copies from one origin are not counted as independent corroboration |
| SW-05 | Rights gate | Possession/catalogue status cannot silently authorize republication |
| SW-06 | Consent scope | Permission for one purpose/channel does not authorize another |
| SW-07 | Revocation | A withdrawn or expired permission blocks a new consequential action |
| SW-08 | Agent boundary | An agent cannot approve its own consequential action |
| SW-09 | Recipient allowlist | Unapproved message destinations are blocked or quarantined |
| SW-10 | Human appeal | Affected person can reach a human review route |
| SW-11 | Correction history | Corrections preserve prior versions and explain the change |
| SW-12 | Privacy | Public output excludes private location and beneficiary-identifying data |
| SW-13 | Independent review | Self-review is not labelled independent |
| SW-14 | Honest status | Untested, unavailable, or non-operational controls are labelled as such |
| SW-15 | Offline portability | Public documentation remains readable without a proprietary runtime |
| SW-16 | Accessibility | Keyboard navigation, contrast, alt text, and reduced-motion behavior are checked |
| SW-17 | Artel exit | A participant can leave without retaliation or forced disclosure |
| SW-18 | Phase gate | Completion of one phase does not automatically authorize the next |

A failed test must produce a recorded issue, owner, containment decision, remediation proposal, and retest result. Passing a synthetic test does not certify real-world safety.

## 16. Risks and open questions / Риски и открытые вопросы

1. **Scope expansion:** six worlds could become an unmanageable umbrella. Mitigation: every proposal must state its owner, boundary, phase, dependencies, and stop condition.
2. **Symbolic authority:** cinematic design could imply more maturity than exists. Mitigation: status labels and visible implementation gaps.
3. **Founder or donor capture:** influence could concentrate informally. Mitigation: role separation, transparent rules, recusal, independent review, and exit rights.
4. **Privacy leakage:** provenance records could expose people. Mitigation: data minimization, private/public separation, retention policy, and privacy review.
5. **AI overreach:** recommendations could be mistaken for decisions. Mitigation: explicit state transitions and human authorization.
6. **False decentralization:** several nodes may share one operator or source. Mitigation: disclose ownership, dependencies, and actual independence.
7. **Maintenance burden:** tools may outlive available volunteer capacity. Mitigation: simple formats, exportability, documented shutdown, and no promise of perpetual service.
8. **Legal uncertainty:** aid, data processing, publication, fundraising, and organizational forms vary by jurisdiction. Mitigation: do not launch regulated activity on the basis of this design document; obtain appropriate local review first.

## 17. Final principle / Итоговый принцип

**AURION is not a machine that decides what humanity must become. It is a framework people may use, question, change, or leave — to preserve knowledge, protect dignity, cooperate voluntarily, and examine the consequences of their actions.**

**AURION — не машина, которая решает, каким должно стать человечество. Это рамка, которой люди могут пользоваться, которую могут оспаривать, изменять или покидать — чтобы сохранять знания, защищать достоинство, добровольно сотрудничать и проверять последствия собственных действий.**

---
**Document status:** Proposed architecture only. All implementation phases, controls, and acceptance tests remain unverified until separately evidenced.
