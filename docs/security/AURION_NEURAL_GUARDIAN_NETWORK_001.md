# AURION NEURAL GUARDIAN NETWORK 001
## Distributed review, bounded agents, and human-controlled defense
### Status: proposed architecture — not deployed

**Core principle:** No single agent is trusted with the whole system. Multiple independently scoped reviewers may detect, challenge, and explain risks; humans retain authority over consequential decisions.

---

## 1. Purpose

AURION may use AI agents as a distributed defensive review network for public project materials, proposed changes, evidence records, and explicitly submitted assistance offers. The network is intended to improve detection and review quality, not to promise immunity from attack.

An agent's intelligence, confidence, reputation, speed, or agreement with other agents is never proof of correctness.

## 2. Roles and separation of duties

- **Intake agent:** classifies a submitted item and records its source and requested scope.
- **Provenance agent:** checks source lineage, signatures where available, timestamps, and transformations.
- **Security reviewer:** examines proposed changes for risky code, unexpected permissions, exposed secrets, unsafe links, and supply-chain concerns.
- **Evidence reviewer:** checks claims, counter-evidence, uncertainty, and source independence.
- **Privacy reviewer:** flags unnecessary personal data and unintended disclosure.
- **Adversarial reviewer:** actively searches for alternative explanations, manipulation, prompt injection, and failure modes.
- **Human steward:** decides whether to accept, reject, defer, publish, or authorize a narrowly scoped action.
- **Independent auditor:** reviews selected decisions and outcomes without being the original proposer or executor.

These are logical roles. They do not imply that separate deployed agents or services currently exist.

## 3. Independence is a property to demonstrate

Several agents using the same model, prompt, source corpus, toolchain, or operator may share the same blind spots. Their agreement must not be counted as independent corroboration unless independence is demonstrated.

For significant decisions, record:
- model/provider and version when available;
- instructions and tool permissions relevant to the review;
- source set and provenance lineage;
- whether reviewers share infrastructure or operators;
- conflicts of interest and known limitations;
- dissenting findings and unresolved questions.

Never convert a number of agreeing agents into an opaque trust score.

## 4. Message and action boundaries

Every inter-agent message should carry, where applicable:

- message_id and protocol_version;
- sender and intended recipient identifiers;
- creation time and expiry;
- purpose and requested action;
- source references and provenance;
- permission reference and scope;
- transformations performed;
- uncertainty, risk, and stop conditions;
- human interpretation or authorization reference;
- execution receipt and review route, if an action was authorized.

A declared sender identifier is not proof of identity. Sensitive deployment requires authenticated transport, managed keys, signature validation, replay protection, access control, and independent operational review.

No agent may silently add recipients, expand scope, impersonate Julia or another person, publish private data, merge code, transfer property or money, or make commitments on behalf of a human.

## 5. Pull-request defense

For changes to the public repository:

1. All external contributions arrive through a pull request or equivalent reviewable proposal.
2. Automated checks run with least privilege and no access to production secrets.
3. Reviewers inspect the diff, dependencies, workflows, links, permissions, and generated artifacts.
4. At least one human reviews the exact proposed change before merge.
5. High-impact changes require a second independent human review where practical.
6. The merge decision is separate from the review recommendation.
7. The merged commit and checks are recorded; rollback and correction procedures remain available.

A pull request is not safe merely because CI passes or an AI agent approves it.

## 6. Threat handling

Use explicit states:

- **OBSERVED:** an event or claim has been reported.
- **UNDER_REVIEW:** evidence is being collected.
- **SUSPICIOUS:** indicators warrant caution but are not proof.
- **CONFIRMED:** independently supported evidence establishes the specific issue.
- **CONTAINED:** access or affected workflow has been restricted.
- **RECOVERED:** integrity has been restored from a trusted state.
- **CLOSED_WITH_LIMITATIONS:** review ended with unresolved limits documented.

Preserve evidence before destructive remediation where safe. Revoke exposed credentials, isolate affected workflows, restore from verified backups, review audit logs, and publish corrections without exposing sensitive details.

Do not label a person an attacker based solely on disagreement, criticism, anonymity, or an unverified allegation.

## 7. Anti-capture and human sovereignty

- No agent may appoint itself permanent coordinator or superior authority.
- Coordinators are temporary, scoped, replaceable, and reviewable.
- No majority vote among agents can override a human's rights or consent.
- Agents may disagree; dissent is preserved rather than erased to manufacture consensus.
- Humans may reject, pause, or withdraw from participation without retaliation.
- No donor, developer, agent, or reviewer buys governance authority through money, compute, access, or influence.
- Emergency restrictions must be narrow, logged, time-limited, and independently reviewed.

## 8. Fail-safe conditions

Pause the affected workflow when:
- provenance is broken or sender identity cannot be established;
- permission is absent, expired, or ambiguous;
- unexpected recipients or permissions appear;
- critical findings conflict and remain unresolved;
- secrets or private data may have been exposed;
- an agent attempts to exceed its authority;
- required receipts, logs, or independent review are missing.

A safe pause is preferable to an irreversible action under uncertainty.

## 9. Minimal audit record

Record only what is necessary:
- event identifier and timestamp;
- actor/agent role and verified identity status;
- action requested and permission scope;
- source and evidence references;
- decision, rationale, uncertainty, and dissent;
- execution receipt or reason no action occurred;
- reviewer, correction history, and closure status.

Protect personal data; do not turn defensive logs into public dossiers or surveillance profiles.

## 10. Phased implementation

**Phase A — Repository hygiene:** enable and verify branch protection/rulesets, require pull-request review, restrict write access, enable secret scanning where available, and establish verified backups.

**Phase B — Reproducible review:** define checklists, synthetic test cases, provenance records, and human sign-off.

**Phase C — Advisory agents:** introduce isolated read-only reviewers using synthetic or public data; compare their findings and document correlated failure modes.

**Phase D — Narrow automation:** automate only reversible, low-risk tasks with explicit permissions, logging, expiry, and rollback.

**Phase E — Independent assurance:** conduct external review and controlled exercises before any sensitive production use.

No phase automatically authorizes the next.

## 11. Acceptance criteria

All criteria below are **NOT RUN** until evidence is recorded:

- A contributor cannot directly change the protected default branch.
- A pull request cannot merge without the required review.
- CI jobs cannot access repository secrets unless explicitly necessary.
- Secret scanning and dependency alerts are configured and tested where available.
- A malicious or malformed agent message is rejected or quarantined.
- Expired permissions cannot authorize a later action.
- Dissent and uncertainty survive report aggregation.
- A reviewer cannot approve their own high-impact change.
- A verified backup can be restored in a controlled exercise.
- A human can pause the workflow and revoke an agent's scoped access.

## 12. Honest status

This document is a design proposal. It does not configure GitHub, create agents, authenticate identities, monitor the repository, provide incident response, or guarantee protection. Repository settings must be configured and verified separately. Acceptance tests remain NOT RUN.

---

# РУССКАЯ ВЕРСИЯ

## 1. Назначение

AURION может использовать сеть ИИ-агентов для распределённой проверки изменений, источников, доказательств, публичных материалов и предложений о помощи, которые явно переданы на рассмотрение.

Цель — повысить качество обнаружения ошибок и рисков, а не обещать абсолютную защиту.

Интеллект, уверенность, скорость, репутация или согласие агента с другими агентами сами по себе не доказывают его правоту.

## 2. Разделение ролей

- **Агент приёма:** классифицирует поступивший материал, фиксирует источник и запрошенные полномочия.
- **Агент происхождения:** проверяет цепочку источников, подписи при наличии, временные отметки и преобразования.
- **Агент безопасности:** изучает изменения на предмет опасного кода, неожиданных разрешений, утечки секретов, небезопасных ссылок и рисков цепочки поставок.
- **Агент доказательств:** проверяет утверждения, контрдоказательства, неопределённость и независимость источников.
- **Агент приватности:** выявляет избыточные персональные данные и непреднамеренное раскрытие.
- **Агент состязательной проверки:** ищет альтернативные объяснения, манипуляции, prompt injection и сценарии отказа.
- **Человек-распорядитель:** принимает решение о принятии, отклонении, публикации или узком разрешении на действие.
- **Независимый аудитор:** проверяет отдельные решения и результаты, не будучи первоначальным автором или исполнителем.

Это логические роли архитектуры, а не утверждение, что отдельные агенты и сервисы уже развёрнуты.

## 3. Независимость необходимо доказывать

Несколько агентов на одной модели, с одинаковыми инструкциями, источниками, инструментами или оператором могут разделять одни и те же слепые зоны.

Их согласие нельзя считать независимым подтверждением, пока независимость не установлена.

Для важных решений фиксируются:
- модель и версия, если доступны;
- существенные инструкции и разрешения инструментов;
- набор источников и их происхождение;
- общая инфраструктура и возможные общие операторы;
- конфликты интересов и ограничения;
- разногласия и нерешённые вопросы.

Не создавать непрозрачный числовой рейтинг доверия.

## 4. Границы сообщений и действий

Сообщение между агентами по возможности содержит:
- идентификатор сообщения и версию протокола;
- отправителя и конкретного получателя;
- время создания и срок действия;
- цель и запрошенное действие;
- ссылки на источники и происхождение;
- ссылку на разрешение и его пределы;
- выполненные преобразования;
- неопределённость, риски и условия остановки;
- ссылку на человеческую интерпретацию или разрешение;
- квитанцию исполнения и маршрут проверки результата.

Заявленный идентификатор отправителя не доказывает его личность. Для чувствительного применения нужны аутентифицированный транспорт, управление ключами, проверка подписей, защита от повторного воспроизведения сообщений, контроль доступа и независимая проверка.

Агент не вправе незаметно добавлять получателей, расширять полномочия, выдавать себя за Юлию или другого человека, публиковать частные данные, сливать код, передавать имущество или деньги либо брать обязательства от имени человека.

## 5. Защита Pull Request

1. Внешние предложения поступают через проверяемый Pull Request.
2. Автоматические проверки запускаются с минимальными правами и без доступа к производственным секретам.
3. Проверяются изменения, зависимости, workflows, ссылки, разрешения и создаваемые файлы.
4. Перед слиянием человек проверяет именно предлагаемый набор изменений.
5. Для важных изменений по возможности требуется вторая независимая человеческая проверка.
6. Рекомендация о слиянии не равна решению о слиянии.
7. Сохраняются идентификатор слитого коммита, результаты проверок и возможность отката.

Pull Request не становится безопасным только потому, что CI прошёл или ИИ-агент его одобрил.

## 6. Обработка угроз

Состояния: OBSERVED, UNDER_REVIEW, SUSPICIOUS, CONFIRMED, CONTAINED, RECOVERED, CLOSED_WITH_LIMITATIONS.

Сохранять доказательства до разрушительных действий, когда это безопасно. Отзывать раскрытые ключи, изолировать затронутые процессы, восстанавливать проверенное состояние из резервной копии и документировать исправления.

Нельзя объявлять человека злоумышленником только из-за несогласия, критики, анонимности или неподтверждённого обвинения.

## 7. Защита от захвата управления

- Ни один агент не назначает себя постоянным координатором или высшей властью.
- Координаторы временные, ограниченные, заменяемые и проверяемые.
- Голосование агентов не отменяет права и согласие человека.
- Разногласия сохраняются, а не стираются ради искусственного консенсуса.
- Человек может отказаться, приостановить или прекратить участие без наказания.
- Донор, разработчик, агент или аудитор не покупает власть через деньги, вычислительные ресурсы или доступ.
- Экстренные ограничения должны быть узкими, зарегистрированными, ограниченными по времени и независимо проверяемыми.

## 8. Безопасная остановка

Остановить затронутый процесс, если нарушено происхождение данных, личность отправителя не подтверждена, разрешение отсутствует или истекло, появились неизвестные получатели, критические выводы противоречат друг другу, обнаружена возможная утечка, агент превысил полномочия или отсутствует обязательная квитанция исполнения.

При неопределённости безопасная пауза предпочтительнее необратимого действия.

## 9. Минимальный журнал

Фиксировать только необходимое: идентификатор события, время, роль и статус проверки личности, запрошенное действие, разрешение, источники, решение, обоснование, неопределённость, разногласия, квитанцию исполнения, проверяющего и историю исправлений.

Защищать персональные данные. Журнал безопасности не должен превращаться в публичное досье или систему слежения.

## 10. Этапы внедрения

- **A — Гигиена репозитория:** включить и проверить защиту ветки, обязательные проверки PR, ограничить права записи, включить доступные проверки секретов и создать проверяемые резервные копии.
- **B — Воспроизводимая проверка:** контрольные списки, синтетические тесты, записи происхождения и человеческое подтверждение.
- **C — Совещательные агенты:** изолированные агенты только для чтения, работающие с синтетическими или публичными данными.
- **D — Ограниченная автоматизация:** только обратимые низкорисковые действия с явными разрешениями, журналом, сроком действия и откатом.
- **E — Независимая оценка:** внешняя проверка и контролируемые учения до применения с чувствительными данными.

Ни один этап автоматически не разрешает переход к следующему.

## 11. Критерии приёмки

Все критерии имеют статус **NOT RUN**, пока не появятся результаты:

- Нельзя напрямую изменить защищённую основную ветку.
- Нельзя слить PR без обязательной проверки.
- CI не имеет доступа к секретам без явной необходимости.
- Доступные механизмы поиска секретов и уязвимостей зависимостей настроены и проверены.
- Вредоносное или некорректное сообщение агента отклоняется либо помещается в карантин.
- Истёкшее разрешение не позволяет выполнить последующее действие.
- Разногласия и неопределённость сохраняются в итоговом отчёте.
- Проверяющий не утверждает собственное важное изменение.
- Резервная копия восстановлена в контролируемом упражнении.
- Человек может остановить процесс и отозвать ограниченный доступ агента.

## 12. Честный статус

Это проект архитектуры. Документ сам по себе не настраивает GitHub, не создаёт агентов, не подтверждает личности, не мониторит репозиторий, не обеспечивает реагирование на инциденты и не гарантирует защиту. Настройки репозитория должны быть отдельно изменены и проверены. Все критерии приёмки пока NOT RUN.
