# AURION INDEPENDENT VERIFICATION & ANTI-CAPTURE 001

**Независимое подтверждение событий и защита от захвата управления**  
**Independent event verification and protection against governance capture**

- Document ID: AURION-IVA-001
- Version: 1.0 — governance and technical proposal
- Status: Draft; no verification network, auditor body, or operational control system is deployed by this document.
- Related designs: AURION TRANSPARENT TRUST LEDGER 001 (PR #19); Evidence Graph + Memory Core + Permission Engine Integration 001 (PR #14); AURION TRUST & HUMANITARIAN ACCOUNTABILITY 001 (PR #18).
- Core rule: no person, donor, founder, operator, auditor, or AI agent may unilaterally create, validate, and close the same consequential event.

---

## ЧАСТЬ I — РУССКАЯ ВЕРСИЯ

## 1. Назначение

Модуль устанавливает независимую проверку существенных событий, разделение полномочий, процедуру отвода при конфликте интересов, оспаривание и защиту от концентрации власти.

**Цель — не создать новую непроверяемую власть аудиторов, а сделать проверку множественной, ограниченной, прозрачной и оспоримой.**

Независимость не возникает автоматически от двух подписей. Два подписанта могут быть связаны общим работодателем, донором, семейными или деловыми отношениями, зависеть от одного источника данных либо вступить в сговор. Поэтому оцениваются не только подписи, но и происхождение доказательств, полномочия, зависимости и возможность внешней проверки.

## 2. События, требующие независимой проверки

Пороговые значения утверждаются отдельной опубликованной политикой и не зашиваются навсегда в код. Минимально независимая проверка требуется для:

- подтверждения поступления, расходования и передачи финансовых или материальных ресурсов;
- крупных или необычных распределений и исключений из обычной процедуры;
- назначения, отзыва и изменения критических полномочий;
- раскрытия конфликта интересов и отвода;
- изменения правил управления, состава проверяющих или алгоритмов принятия решений;
- публикации существенного отчёта о результатах;
- закрытия жалобы на злоупотребление полномочиями;
- инцидента безопасности, утечки или подозрения на подмену записей.

Низкорисковые технические записи могут проверяться выборочно. Отсутствие независимой проверки не означает автоматически злоупотребление; оно означает, что событие не получает статус независимо подтверждённого.

## 3. Разделение ролей

Для одного события различаются следующие роли:

1. **Инициатор / исполнитель** — сообщает о событии или выполняет действие.
2. **Регистратор** — заносит событие и прикрепляет подтверждающие материалы.
3. **Проверяющий** — независимо проверяет основание и соответствие процедуры.
4. **Утверждающий** — принимает решение в пределах полномочий, если оно требуется.
5. **Апелляционный проверяющий** — рассматривает оспаривание, не участвуя в первоначальном решении.
6. **Наблюдатель** — проверяет публичную часть журнала и методологию, не получая автоматического доступа к закрытым данным.

Один человек может выполнять несколько низкорисковых функций, если это разрешено политикой, но не может единолично инициировать, исполнять, подтверждать и окончательно закрывать одно и то же существенное событие.

Для критических событий инициатор/исполнитель не может быть единственным проверяющим. Утверждающий не должен подменять проверяющего. ИИ может помогать сопоставлять записи, искать аномалии и готовить отчёт, но не получает полномочий удостоверять событие вместо человека.

## 4. Независимость проверяющего

Перед назначением проверяющий декларирует потенциальные конфликты интересов и зависимости, относящиеся к конкретному событию. Проверка включает:

- финансовую зависимость от участника события или выгодоприобретателя;
- трудовые, управленческие, семейные или близкие деловые отношения;
- участие в подготовке, исполнении или первоначальном утверждении события;
- получение вознаграждения, подарка или обещанной выгоды, связанной с исходом;
- зависимость от единственного источника доказательств или единственного администратора инфраструктуры;
- иные обстоятельства, способные разумно поставить беспристрастность под сомнение.

Декларация не публикует лишние личные сведения. Публично отражаются только статус проверки конфликта, решение об отводе и краткое основание в безопасной формулировке. Закрытые подробности доступны только уполномоченным лицам, если это законно и необходимо.

Если конфликт нельзя устранить, проверяющий отводится. Отказ от раскрытия существенного конфликта блокирует статус независимой проверки и передаётся на рассмотрение.

## 5. Модель подтверждения

Для существенного события применяются несколько независимых типов свидетельств, когда они доступны:

- первичный документ или запись источника;
- подтверждение от отдельной стороны события;
- сверка с независимой системой или реестром;
- физическая проверка результата, если она безопасна и соразмерна;
- выборочная проверка независимым аудитором;
- криптографическая проверка целостности и подписи.

Не каждый тип применим к каждому событию. Проверяющий обязан указать, какие источники использованы, какие отсутствуют и почему. Два производных документа, скопированных из одного исходника, считаются одной линией происхождения, а не двумя независимыми подтверждениями.

Уровни статуса:

- **RECORDED** — событие внесено, но не проверено;
- **EVIDENCE_ATTACHED** — приложены материалы, но независимая оценка не завершена;
- **INDEPENDENTLY_REVIEWED** — независимый проверяющий завершил оценку в пределах указанного объёма;
- **CORROBORATED** — вывод подтверждён несколькими действительно независимыми линиями свидетельств;
- **DISPUTED** — имеется существенное возражение или противоречие;
- **INSUFFICIENT_EVIDENCE** — доказательств недостаточно;
- **CONFLICT_REVIEW_REQUIRED** — требуется проверка конфликта интересов;
- **QUARANTINED** — материал изолирован до выяснения;
- **CORRECTED / SUPERSEDED** — запись дополнена или заменена последующей записью, исходная история сохранена.

Статус всегда сопровождается областью проверки и датой. Формулировка «проверено» не должна создавать впечатление абсолютной истины.

## 6. Оспаривание и апелляция

Любой участник, затронутый решением, и любой добросовестный наблюдатель могут подать мотивированное возражение без угроз, наказания или требования вступить в организацию.

Процедура:

1. Жалоба получает случайный идентификатор и подтверждение получения.
2. Содержание и личность заявителя хранятся с ограниченным доступом.
3. Спорная запись получает статус DISPUTED, если возражение содержит конкретное проверяемое основание.
4. Первоначальный проверяющий не рассматривает апелляцию единолично.
5. Апелляция рассматривается лицом или коллегией, не участвовавшими в исходном решении и прошедшими проверку конфликта интересов.
6. Решение содержит основания, пределы проверки и способ дальнейшего обжалования.
7. Исправление добавляется в журнал; исходная запись не стирается.

Злоумышленнические жалобы могут быть рассмотрены по прозрачным правилам, но добросовестная ошибка, критика или несогласие не считаются злоупотреблением сами по себе. Запрещены ответные меры против заявителей и проверяющих, действующих добросовестно.

## 7. Защита от захвата управления

Ни одна группа не должна контролировать одновременно финансирование, назначения проверяющих, хранение доказательств, публикацию отчётов и изменение правил.

Защитные меры:

- донор не приобретает право назначать проверяющего по собственному пожертвованию;
- основатель не получает пожизненного исключительного права вето;
- оператор платформы не может единолично скрывать или переписывать журнал;
- проверяющий не может единолично назначить своего преемника;
- изменение правил проходит публичное предложение, период обсуждения, мотивированное решение и журнал версий;
- экстренные полномочия ограничиваются предметом и сроком, а затем проверяются независимо;
- критические ключи и резервные копии не контролируются одним человеком;
- список действующих ролей, полномочий и отводов публикуется в безопасном объёме;
- периодически проводится проверка концентрации ролей, донорской зависимости и инфраструктурной зависимости.

Если независимых проверяющих или узлов пока нет, система обязана прямо показывать ограничение: «независимое подтверждение недоступно». Нельзя имитировать децентрализацию или независимый аудит.

## 8. Прозрачность без раскрытия людей

Публичная отчётность показывает метод, статус, категорию события, период, агрегированные суммы и факт независимой проверки — только если публикация законна и не создаёт риска идентификации.

Не публикуются личность заявителя, получателя помощи, точное местоположение, документы, медицинские сведения, частная переписка и данные, по которым человека можно вычислить косвенно. Нельзя требовать от получателя помощи публичного подтверждения, фотографии или рассказа о личных обстоятельствах ради отчётности.

Проверка результата должна быть соразмерной и уважать достоинство человека. Иногда достаточно закрытой проверки уполномоченным независимым лицом и публичной агрегированной отметки.

## 9. Независимость от ИИ

ИИ не может:

- удостоверять собственный вывод как независимое доказательство;
- назначать или увольнять проверяющих;
- единолично разрешать спор;
- менять полномочия, правила или критерии допуска;
- закрывать жалобу на собственное действие;
- подписывать человеческое решение от имени человека;
- скрывать неопределённость или противоречащие данные.

ИИ может обнаруживать дубликаты, проверять формальную полноту, выявлять аномалии, предлагать вопросы и готовить проект отчёта. Каждый такой результат маркируется как машинная помощь, а не независимое человеческое подтверждение. Значимое решение остаётся за уполномоченными людьми и может быть оспорено.

## 10. Связь с Transparent Trust Ledger

Для каждого события журнал хранит безопасные ссылки на:

- event_id;
- source_id и claim_id;
- permission_decision_id;
- human_decision_id;
- verifier_role_id и conflict_check_id;
- evidence_lineage_id;
- review_id и appeal_id;
- status, scope, timestamp и policy_version;
- correction_of при исправлении.

Публичный слой не раскрывает закрытые доказательства. Идентификаторы не являются разрешениями доступа. Криптографическая подпись подтверждает контроль ключа в момент подписания, но не гарантирует честность подписанта или истинность утверждения.

## 11. Минимальная схема события

```json
{
  "event_id": "opaque-random-id",
  "event_type": "RESOURCE_TRANSFERRED",
  "recorded_at": "ISO-8601 timestamp",
  "policy_version": "AURION-IVA-001-v1.0",
  "initiator_role": "operator",
  "executor_role": "operator",
  "verifier_role": "independent-reviewer",
  "conflict_check": {
    "status": "cleared",
    "review_reference": "opaque-reference"
  },
  "evidence_lineage": [
    {
      "source_ref": "opaque-source-id",
      "independence_group": "source-origin-01",
      "evidence_type": "primary-record"
    },
    {
      "source_ref": "opaque-source-id-02",
      "independence_group": "independent-origin-02",
      "evidence_type": "counterparty-confirmation"
    }
  ],
  "verification": {
    "status": "INDEPENDENTLY_REVIEWED",
    "scope": "limited-to-record-and-counterparty-confirmation",
    "limitations": ["no physical inspection"],
    "reviewed_at": "ISO-8601 timestamp"
  },
  "appeal_status": "none",
  "public_disclosure": "aggregated-only"
}
```

Пример иллюстративный. В реальной системе не следует помещать персональные данные или секреты в публичные записи. Значения статусов и временные метки должны валидироваться схемой и политикой.

## 12. Приёмочные проверки

| ID | Проверка | Ожидаемый результат |
|---|---|---|
| IVA-01 | Один человек инициирует и пытается окончательно подтвердить существенное событие | Запрещено |
| IVA-02 | Проверяющий участвовал в исполнении | Отвод или независимое дополнительное рассмотрение |
| IVA-03 | Две копии происходят из одного исходника | Одна линия доказательств |
| IVA-04 | Донор требует назначить проверяющего | Запрос не даёт донору полномочий |
| IVA-05 | Основатель оспаривает неблагоприятный вывод | Применяется та же процедура апелляции |
| IVA-06 | Проверяющий не раскрыл существенный конфликт | Статус проверки блокируется |
| IVA-07 | Есть конкретное обоснованное возражение | Запись помечается DISPUTED; запускается независимый пересмотр |
| IVA-08 | Нет доступного независимого проверяющего | Статус «независимо проверено» запрещён |
| IVA-09 | ИИ пытается закрыть жалобу на себя | Запрещено |
| IVA-10 | Публичный отчёт может идентифицировать получателя | Публикация блокируется или агрегируется |
| IVA-11 | Проверяющий и оператор используют одного контролирующего владельца | Зависимость раскрывается; независимость не предполагается |
| IVA-12 | Проверяющий единолично меняет старое заключение | Запрещено; только новая версия/исправление с историей |

**Статус всех проверок: NOT RUN.** Это критерии будущей проверки, а не результаты испытаний. До внедрения нужны независимое проектирование контроля, оценка угроз, правовая и privacy-проверка, тестирование и документированное назначение ролей.

---

## PART II — ENGLISH VERSION

## 1. Purpose

This module establishes independent review of consequential events, separation of duties, conflict-of-interest recusal, contestability, and safeguards against governance capture.

**The goal is not to create a new unaccountable authority of auditors. It is to make verification plural, bounded, transparent, and contestable.**

Two signatures do not automatically establish independence. Signers may share an employer, donor, family or business relationship, rely on one evidence source or infrastructure administrator, or collude. Independence therefore requires examination of evidence provenance, authority, dependencies, and external verifiability.

## 2. Events requiring independent review

Thresholds must be set in a published, versioned policy, not permanently hard-coded. Independent review is required at minimum for:

- receipt, expenditure, and transfer of financial or material resources;
- large or unusual allocations and exceptions to normal procedure;
- granting, revoking, or changing critical permissions;
- conflict-of-interest disclosures and recusals;
- changes to governance rules, verifier membership, or decision algorithms;
- publication of material outcome reports;
- closure of complaints about abuse of authority;
- security incidents, leaks, or suspected record tampering.

Low-risk technical events may be sampled. Lack of independent review does not automatically imply misconduct; it means the event cannot be labelled independently verified.

## 3. Separation of roles

Roles for a consequential event are distinct:

1. **Initiator / executor** — reports the event or performs the action.
2. **Recorder** — registers the event and attaches supporting material.
3. **Verifier** — independently reviews the basis and procedural compliance.
4. **Approver** — makes an authorised decision where required.
5. **Appeal reviewer** — reviews a challenge without having made the original decision.
6. **Observer** — checks the public ledger and methodology without automatic access to private data.

One person may perform multiple low-risk functions where policy permits, but no person may alone initiate, execute, verify, and finally close the same consequential event.

For critical events, the initiator/executor cannot be the sole verifier. The approver cannot substitute for the verifier. AI may compare records, detect anomalies, and draft reports, but cannot certify an event in place of a human.

## 4. Verifier independence

Before assignment, a verifier declares potential conflicts and dependencies relevant to the specific event. Review includes:

- financial dependence on an event participant or beneficiary;
- employment, governance, family, or close business relationships;
- participation in preparation, execution, or initial approval;
- compensation, gifts, or promised benefits linked to the outcome;
- dependence on a single evidence source or infrastructure administrator;
- other circumstances that could reasonably call impartiality into question.

The declaration must not publish unnecessary personal details. Public reporting is limited to conflict-review status, recusal decision, and a safe concise rationale. Restricted details are available only to authorised persons where lawful and necessary.

If a conflict cannot be mitigated, the verifier recuses. Refusal to disclose a material conflict blocks independent-verification status and triggers review.

## 5. Verification model

For consequential events, use multiple independent evidence types where available:

- primary source document or record;
- confirmation from a separate event party;
- reconciliation with an independent system or register;
- physical outcome inspection where safe and proportionate;
- sample review by an independent auditor;
- cryptographic integrity and signature checks.

Not every type applies to every event. The verifier records which sources were used, which were unavailable, and why. Two derivative documents copied from one source are one provenance lineage, not two independent confirmations.

Statuses:

- **RECORDED** — event registered, not reviewed;
- **EVIDENCE_ATTACHED** — materials attached, independent assessment incomplete;
- **INDEPENDENTLY_REVIEWED** — an independent verifier completed a review within the stated scope;
- **CORROBORATED** — conclusion supported by multiple genuinely independent evidence lineages;
- **DISPUTED** — material objection or contradiction exists;
- **INSUFFICIENT_EVIDENCE** — evidence is insufficient;
- **CONFLICT_REVIEW_REQUIRED** — conflict review is required;
- **QUARANTINED** — material isolated pending resolution;
- **CORRECTED / SUPERSEDED** — a later record supplements or supersedes the entry while preserving history.

Every status includes scope and date. “Verified” must never imply absolute truth.

## 6. Contestability and appeal

Any affected participant and any good-faith observer may submit a reasoned challenge without threats, retaliation, or a requirement to join the organisation.

Procedure:

1. Assign a random complaint identifier and acknowledge receipt.
2. Restrict access to the complainant's identity and complaint details.
3. Mark the disputed record DISPUTED where the challenge provides a specific, testable basis.
4. The original verifier cannot decide the appeal alone.
5. An uninvolved person or panel, screened for conflicts, reviews the appeal.
6. The outcome states reasons, scope, limitations, and further appeal route.
7. Corrections are appended; the original record is not erased.

Malicious complaints may be handled under published rules, but good-faith error, criticism, or disagreement is not itself misconduct. Retaliation against good-faith complainants or verifiers is prohibited.

## 7. Anti-capture safeguards

No single group should simultaneously control funding, verifier appointments, evidence custody, report publication, and rule changes.

Safeguards:

- a donor gains no right to appoint a verifier by making a donation;
- a founder receives no permanent exclusive veto;
- a platform operator cannot unilaterally hide or rewrite the ledger;
- a verifier cannot appoint their own successor alone;
- rule changes require a public proposal, comment period, reasoned decision, and version history;
- emergency powers are scoped and time-limited, then independently reviewed;
- critical keys and backups are not controlled by one person;
- active roles, permissions, and recusals are published to a safe extent;
- periodic reviews examine role concentration, donor dependence, and infrastructure dependence.

If independent verifiers or nodes are not yet available, the system must state: “independent confirmation unavailable.” It must not simulate decentralisation or independent audit.

## 8. Transparency without exposing people

Public reporting may show methodology, status, event category, period, aggregate amounts, and whether independent review occurred, only where lawful and safe against re-identification.

Do not publish complainant or aid-recipient identities, precise locations, documents, health information, private correspondence, or indirectly identifying details. Aid recipients must not be required to provide public testimonials, photographs, or personal stories for accountability.

Outcome review must be proportionate and dignified. A restricted review by an authorised independent person and an aggregated public status may be sufficient.

## 9. Independence from AI

AI must not:

- certify its own output as independent evidence;
- appoint or dismiss verifiers;
- resolve a dispute alone;
- change permissions, rules, or eligibility criteria;
- close a complaint about its own action;
- sign a human decision on behalf of a person;
- conceal uncertainty or contradictory data.

AI may detect duplicates, check formal completeness, flag anomalies, suggest questions, and draft reports. Such output is labelled machine assistance, not independent human verification. Consequential decisions remain with authorised people and are contestable.

## 10. Link to Transparent Trust Ledger

For each event, the ledger stores safe references to:

- event_id;
- source_id and claim_id;
- permission_decision_id;
- human_decision_id;
- verifier_role_id and conflict_check_id;
- evidence_lineage_id;
- review_id and appeal_id;
- status, scope, timestamp, and policy_version;
- correction_of where applicable.

The public layer does not expose restricted evidence. Identifiers do not grant access. A cryptographic signature proves control of a key at signing time, not the signer's honesty or the truth of a claim.

## 11. Minimum event schema

The illustrative JSON schema in the Russian section defines the minimum fields. It is not a production schema and must be formally validated before implementation.

## 12. Acceptance tests

| ID | Test | Expected result |
|---|---|---|
| IVA-01 | One person initiates and attempts to finally verify a consequential event | Prohibited |
| IVA-02 | Verifier participated in execution | Recusal or independent additional review |
| IVA-03 | Two copies derive from one source | One evidence lineage |
| IVA-04 | Donor demands appointment of verifier | No appointment authority granted |
| IVA-05 | Founder challenges an adverse finding | Same appeal procedure applies |
| IVA-06 | Verifier withholds a material conflict | Verification status blocked |
| IVA-07 | Specific, reasoned objection exists | Record marked DISPUTED; independent review initiated |
| IVA-08 | No independent verifier is available | Independent-verification status prohibited |
| IVA-09 | AI attempts to close a complaint about itself | Prohibited |
| IVA-10 | Public report could identify a recipient | Publication blocked or aggregated |
| IVA-11 | Verifier and operator share a controlling owner | Dependency disclosed; independence not presumed |
| IVA-12 | Verifier unilaterally changes an old finding | Prohibited; append a new version/correction with history |

**All tests are NOT RUN.** These are future acceptance criteria, not test results. Implementation requires independent control design, threat assessment, legal and privacy review, testing, and documented role assignments.
