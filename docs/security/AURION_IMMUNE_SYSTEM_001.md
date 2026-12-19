# AURION IMMUNE SYSTEM 001
## Independent detection, containment, evidence preservation, and recovery
## Иммунная система AURION 001 — независимое обнаружение, изоляция, сохранение доказательств и восстановление

**Status / Статус:** Proposed defensive architecture. Not deployed, not continuously monitoring, and not a security certification.
**Статус:** Проект защитной архитектуры. Не развёрнута, не ведёт постоянный мониторинг и не является сертификатом безопасности.

## 1. Mission / Миссия

The AURION immune system is a defensive, evidence-led process for detecting anomalous changes, limiting damage, preserving evidence, and restoring trusted operation. It is not an autonomous police force, censorship engine, retaliation mechanism, or authority over people.

Иммунная система AURION — защитный процесс, основанный на доказательствах: обнаруживать аномальные изменения, ограничивать ущерб, сохранять доказательства и восстанавливать доверенную работу. Это не автономная полиция, механизм цензуры, возмездия или власти над людьми.

Criticism, disagreement, whistleblowing, peaceful protest, and refusal are not security incidents by themselves. A response must be based on specific observable behavior and proportionate risk, not identity, belief, reputation, or dissent.

Критика, несогласие, сообщения о нарушениях, мирный протест и отказ сами по себе не являются инцидентами безопасности. Реакция должна основываться на конкретном наблюдаемом действии и соразмерном риске, а не на личности, убеждениях, репутации или несогласии.

## 2. Defensive objectives / Цели защиты

- Detect unauthorized or unexpected changes to code, policy, permissions, workflows, and published content.
- Detect credential exposure, suspicious permission changes, unusual automation behavior, and broken provenance.
- Reduce blast radius through least privilege, isolation, revocation, and safe shutdown.
- Preserve logs, hashes, timestamps, commit identifiers, and relevant context.
- Support recovery from a known-good state and transparent correction.
- Avoid false accusations, overblocking, secret leakage, and irreversible automated actions.

- Обнаруживать несанкционированные или неожиданные изменения кода, правил, полномочий, workflow и опубликованного содержимого.
- Обнаруживать раскрытие учётных данных, подозрительные изменения прав, необычное поведение автоматизации и нарушение происхождения данных.
- Снижать масштаб ущерба через минимальные полномочия, изоляцию, отзыв доступов и безопасную остановку.
- Сохранять журналы, хеши, временные отметки, идентификаторы commit и необходимый контекст.
- Поддерживать восстановление из заведомо исправного состояния и прозрачное исправление.
- Не допускать ложных обвинений, чрезмерной блокировки, утечки секретов и необратимых автоматических действий.

## 3. Signal taxonomy / Классификация сигналов

Signals are observations, not verdicts:

- S0 INFORMATIONAL — expected, documented event.
- S1 REVIEW — unusual but low-impact event; human or independent review recommended.
- S2 SUSPICIOUS — corroboration needed; preserve evidence and restrict only the implicated capability if justified.
- S3 HIGH RISK — credible indication of active compromise or harmful unauthorized change; contain affected credentials/workflow/branch with authorized response.
- S4 CRITICAL — confirmed severe compromise or ongoing material harm; invoke incident commander and recovery plan.

Сигналы — это наблюдения, а не приговоры:

- S0 INFORMATIONAL — ожидаемое, документированное событие.
- S1 REVIEW — необычное событие с низким предполагаемым воздействием; рекомендуется проверка.
- S2 SUSPICIOUS — нужны дополнительные подтверждения; сохранить доказательства и ограничивать только затронутую возможность, если это обосновано.
- S3 HIGH RISK — достоверные признаки активной компрометации или вредоносного несанкционированного изменения; локализовать затронутые учётные данные, workflow или ветку через уполномоченную процедуру.
- S4 CRITICAL — подтверждённая серьёзная компрометация или продолжающийся существенный ущерб; активировать руководителя реагирования и план восстановления.

Severity must be justified by observable evidence, confidence, impact, and uncertainty. Do not assign severity solely because an actor is unknown, critical, unpopular, or disagrees with AURION.

Уровень серьёзности обосновывается наблюдаемыми доказательствами, уверенностью, воздействием и неопределённостью. Нельзя повышать уровень только потому, что участник неизвестен, критикует проект, непопулярен или не согласен с AURION.

## 4. Independent sensing roles / Независимые роли обнаружения

Use separable review roles with distinct questions:

1. CHANGE WATCHER — compares proposed changes with approved baseline and identifies unexpected files, permissions, workflow edits, and release changes.
2. PROVENANCE REVIEWER — checks origin, author attribution, commit chain, signatures where available, and whether evidence is primary or derivative.
3. SECURITY REVIEWER — evaluates attack surface, secret exposure, dependency changes, unsafe triggers, and privilege escalation.
4. PRIVACY REVIEWER — checks for personal data, secrets, exact private locations, consent scope, and unnecessary disclosure.
5. ADVERSARIAL REVIEWER — tries to falsify the benign explanation and identify overlooked failure modes.
6. HUMAN INCIDENT LEAD — decides proportional response, approves consequential containment, and coordinates recovery.

Использовать разделяемые роли проверки с разными вопросами:

1. CHANGE WATCHER — сравнивает изменения с утверждённой базовой версией и выявляет неожиданные файлы, права, изменения workflow и публикаций.
2. PROVENANCE REVIEWER — проверяет происхождение, атрибуцию автора, цепочку commit, подписи при наличии и первичность или производность доказательств.
3. SECURITY REVIEWER — оценивает поверхность атаки, раскрытие секретов, изменения зависимостей, небезопасные триггеры и повышение привилегий.
4. PRIVACY REVIEWER — ищет персональные данные, секреты, точные частные координаты, нарушения согласия и ненужное раскрытие.
5. ADVERSARIAL REVIEWER — пытается опровергнуть безопасное объяснение и обнаружить пропущенные сценарии отказа.
6. HUMAN INCIDENT LEAD — принимает решение о соразмерной реакции, одобряет значимую изоляцию и координирует восстановление.

Independence is a property to demonstrate, not assume. Reviewers sharing the same model, provider, prompt, source corpus, credentials, or execution environment may fail together. Record shared dependencies and residual correlated risk.

Независимость нужно подтверждать, а не предполагать. Проверяющие, использующие одну модель, провайдера, подсказку, корпус источников, учётные данные или среду выполнения, могут ошибиться одновременно. Фиксировать общие зависимости и остаточный коррелированный риск.

## 5. Agent containment / Изоляция агентов

- Default to read-only analysis.
- Run untrusted content in sandboxed, unprivileged environments.
- Separate agent identities and credentials; never share administrator tokens.
- Give each agent only the tools and data necessary for a specific task.
- Set expiry, rate limits, output limits, and explicit recipient allowlists where applicable.
- Prevent agents from granting permissions, disabling audit, deleting evidence, approving their own changes, or modifying protection rules.
- Require human authorization for external communication, publication of personal data, financial or legal commitments, destructive actions, and production/security setting changes.
- Revoke a single agent's access without disabling unrelated project functions.

- По умолчанию разрешать только анализ и чтение.
- Запускать недоверенное содержимое в изолированной среде без привилегий.
- Разделять идентичности и учётные данные агентов; не передавать им общие административные токены.
- Давать каждому агенту только инструменты и данные, необходимые для конкретной задачи.
- Устанавливать срок действия, лимиты частоты и объёма вывода, а также явные списки разрешённых получателей, где применимо.
- Запретить агентам выдавать полномочия, отключать аудит, удалять доказательства, одобрять собственные изменения или менять правила защиты.
- Требовать человеческого разрешения для внешних сообщений, публикации персональных данных, финансовых и юридических обязательств, разрушительных действий и изменений production/security settings.
- Обеспечить возможность отозвать доступ одного агента без отключения несвязанных функций проекта.

## 6. Safe containment ladder / Лестница безопасной изоляции

Containment should be narrow, reversible, and evidence-preserving:

A. Observe — record the signal and collect minimal relevant context.
B. Verify — seek independent corroboration and test benign explanations.
C. Restrict — pause only the implicated token, job, integration, or deployment path where authorized.
D. Quarantine — isolate suspicious artifacts or messages from execution and publication; preserve original bytes and metadata safely.
E. Recover — restore known-good state, rotate exposed credentials, and revalidate controls.
F. Learn — publish a privacy-safe incident summary and track corrective actions.

Изоляция должна быть точечной, обратимой и сохраняющей доказательства:

A. Наблюдать — записать сигнал и собрать минимальный необходимый контекст.
B. Проверить — получить независимое подтверждение и проверить безвредные объяснения.
C. Ограничить — при наличии полномочий приостановить только затронутый токен, задачу, интеграцию или путь публикации.
D. Карантин — изолировать подозрительные артефакты и сообщения от исполнения и публикации; безопасно сохранить оригинальные данные и метаданные.
E. Восстановить — вернуть заведомо исправное состояние, заменить раскрытые учётные данные и повторно проверить защиту.
F. Извлечь урок — опубликовать безопасное для приватности резюме инцидента и отслеживать исправления.

No agent may autonomously delete a repository, wipe logs, accuse a person, contact third parties, lock a human out of their own account, or take retaliatory action.

Ни один агент не может автономно удалять репозиторий, стирать журналы, обвинять человека, связываться с третьими лицами, лишать человека доступа к его собственному аккаунту или предпринимать ответные действия.

## 7. Evidence integrity / Целостность доказательств

For each incident record, where available:

- incident_id and classification;
- reporter/system and timestamp with timezone;
- affected repository, branch, workflow, asset, or permission;
- observed event and exact source reference;
- commit SHA, workflow run ID, artifact digest, and relevant log references;
- collection method and transformations;
- integrity hash for preserved artifacts where technically supported;
- reviewer identities, conflicts, and independence limitations;
- competing explanations and confidence rationale;
- containment actions, authorizations, and timestamps;
- recovery commit and validation results;
- unresolved questions and correction history.

Для каждой записи об инциденте, если сведения доступны:

- incident_id и классификация;
- источник сообщения/система и время с часовым поясом;
- затронутый репозиторий, ветка, workflow, объект или полномочие;
- наблюдаемое событие и точная ссылка на источник;
- commit SHA, workflow run ID, digest артефакта и ссылки на необходимые журналы;
- способ сбора и преобразования данных;
- хеш целостности сохранённых артефактов, если технически поддерживается;
- идентичности проверяющих, конфликты интересов и ограничения независимости;
- альтернативные объяснения и основания оценки уверенности;
- действия по изоляции, разрешения и временные отметки;
- commit восстановления и результаты проверки;
- нерешённые вопросы и история исправлений.

Do not place secrets, private keys, passwords, recovery codes, or unnecessary personal data in incident records. Redact public reports while preserving protected originals under appropriate access controls and retention rules.

Не помещать в записи инцидентов секреты, закрытые ключи, пароли, коды восстановления и ненужные персональные данные. Публичные отчёты обезличивать, сохраняя защищённые оригиналы под соответствующим контролем доступа и сроками хранения.

## 8. Anti-capture and governance resilience / Защита от захвата управления

- No permanent autonomous coordinator or self-appointed guardian.
- Coordinator roles are scoped, temporary, logged, and replaceable.
- No single participant can silently alter charter, access policy, evidence history, and recovery records.
- Separate proposal, review, authorization, execution, and audit where feasible.
- Emergency override must be narrowly defined, time-limited, attributable, reviewed afterward, and never a hidden permanent bypass.
- Preserve minority reports and dissent.
- Human sovereignty and lawful peaceful criticism remain protected.
- Donors, vendors, maintainers, and AI providers receive no governance control merely by contributing resources.

- Не создавать постоянного автономного координатора или самоназначенного хранителя.
- Роли координаторов ограничены по полномочиям и времени, журналируются и могут быть заменены.
- Ни один участник не должен незаметно менять устав, политику доступа, историю доказательств и записи восстановления.
- По возможности разделять предложение, проверку, разрешение, исполнение и аудит.
- Аварийное исключение должно быть узким, ограниченным по времени, атрибутированным и проверяемым после применения; оно не может быть скрытым постоянным обходом правил.
- Сохранять мнения меньшинства и несогласие.
- Защищать человеческую самостоятельность и законную мирную критику.
- Доноры, поставщики, сопровождающие и провайдеры ИИ не получают власть над управлением только за вклад ресурсов.

## 9. False-positive safeguards / Защита от ложных срабатываний

Before escalating, ask:
- Is the observation reproducible?
- Is there a benign explanation such as a scheduled deployment, maintainer action, dependency update, or clock mismatch?
- Are two apparent sources actually copies of one upstream source?
- Is the identity claim verified or merely asserted?
- What is the least restrictive measure that reduces the evidenced risk?
- What evidence would disconfirm the current hypothesis?

Перед эскалацией спросить:
- Воспроизводится ли наблюдение?
- Есть ли безвредное объяснение: плановая публикация, действие сопровождающего, обновление зависимости или расхождение времени?
- Не являются ли два якобы независимых источника копиями одного исходного источника?
- Подтверждена ли идентичность или только заявлена?
- Какая наименее ограничительная мера снижает доказанный риск?
- Какие данные могли бы опровергнуть текущую гипотезу?

A false positive must be correctable, documented, and non-punitive. Restore legitimate access promptly after the basis for restriction is removed.

Ложное срабатывание должно поддаваться исправлению, документироваться и не влечь наказания. Законный доступ следует своевременно восстановить после устранения основания ограничения.

## 10. Recovery and continuity / Восстановление и непрерывность

Maintain:
- a versioned source backup outside the primary GitHub account;
- a separate encrypted backup for private operational records;
- a documented list of critical accounts, integrations, and recovery routes;
- a known-good release/commit reference;
- a tested manual procedure to publish a static fallback page;
- a periodic restore drill with recorded results.

Поддерживать:
- версионную копию исходников вне основного GitHub-аккаунта;
- отдельную зашифрованную копию частных операционных записей;
- документированный список критических аккаунтов, интеграций и способов восстановления;
- ссылку на заведомо исправный релиз/commit;
- проверенную ручную процедуру публикации статической резервной страницы;
- периодическую учебную проверку восстановления с записью результатов.

A recovery drill must verify not only that files return, but also that permissions, workflows, links, privacy boundaries, and deployment provenance remain correct.

Проверка восстановления должна подтверждать не только возврат файлов, но и корректность полномочий, workflow, ссылок, границ приватности и происхождения публикации.

## 11. Incident communication / Коммуникация об инцидентах

Public statements distinguish confirmed facts, reported claims, hypotheses, and unknowns. Do not speculate about perpetrators or motives. Do not reveal exploitable details, secrets, private information, or defensive gaps before remediation. Provide correction history if an earlier statement was wrong.

Публичные сообщения разделяют подтверждённые факты, поступившие сообщения, гипотезы и неизвестное. Не спекулировать о виновниках и мотивах. Не раскрывать детали, облегчающие атаку, секреты, частные сведения или неустранённые уязвимости до исправления. Если прежнее сообщение оказалось неверным, публиковать историю исправления.

## 12. Operational roles and limits / Операционные роли и ограничения

- Human owner: sets policy and approves consequential actions.
- Incident lead: coordinates a specific response under explicit scope.
- AI analysts: inspect permitted data and propose findings.
- Independent reviewers: challenge evidence and reasoning.
- Maintainer: applies approved repository changes.
- External specialists: may advise under explicit confidentiality and access terms.

- Человек-владелец: устанавливает правила и одобряет значимые действия.
- Руководитель инцидента: координирует конкретное реагирование в явно заданных границах.
- ИИ-аналитики: исследуют разрешённые данные и предлагают выводы.
- Независимые проверяющие: оспаривают доказательства и рассуждения.
- Сопровождающий: применяет одобренные изменения репозитория.
- Внешние специалисты: могут консультировать при явных условиях конфиденциальности и доступа.

This architecture does not create a staffed security operations center, 24/7 monitoring, automatic threat intelligence, verified agent identities, or emergency response service. Those capabilities require real systems, people, funding, and testing.

Эта архитектура не создаёт штатный центр мониторинга, круглосуточное наблюдение, автоматическую разведку угроз, подтверждённые идентичности агентов или службу экстренного реагирования. Для таких возможностей нужны реальные системы, люди, ресурсы и испытания.

## 13. Acceptance tests / Критерии приёмки

All tests begin as NOT RUN. No status may be changed without recorded evidence.

- [ ] A test alert can be traced to its exact source — NOT RUN.
- [ ] A benign scheduled change is not automatically classified as an attack — NOT RUN.
- [ ] Two derivative copies are not counted as independent corroboration — NOT RUN.
- [ ] A compromised test token can be revoked without sharing or exposing other credentials — NOT RUN.
- [ ] An untrusted prompt in a test artifact cannot override authorized policy — NOT RUN.
- [ ] A suspicious artifact is quarantined without destroying its original evidence — NOT RUN.
- [ ] Agents cannot approve their own consequential changes — NOT RUN.
- [ ] A human can pause the affected automation and restore normal operation — NOT RUN.
- [ ] Public reporting omits secrets and unnecessary personal data — NOT RUN.
- [ ] A backup can restore the site and repository history in a clean environment — NOT RUN.
- [ ] A false positive can be corrected and access restored — NOT RUN.
- [ ] Incident records preserve uncertainty, dissent, and correction history — NOT RUN.

Все испытания начинаются со статуса NOT RUN. Нельзя менять статус без зафиксированных подтверждений.

- [ ] Тревожный сигнал прослеживается до точного источника — NOT RUN.
- [ ] Безвредное плановое изменение не классифицируется автоматически как атака — NOT RUN.
- [ ] Две производные копии не считаются независимым подтверждением — NOT RUN.
- [ ] Тестовый скомпрометированный токен можно отозвать без раскрытия других учётных данных — NOT RUN.
- [ ] Недоверенная prompt-инструкция в тестовом артефакте не может отменить разрешённую политику — NOT RUN.
- [ ] Подозрительный артефакт помещается в карантин без уничтожения оригинальных доказательств — NOT RUN.
- [ ] Агенты не могут одобрять собственные значимые изменения — NOT RUN.
- [ ] Человек может приостановить затронутую автоматизацию и восстановить нормальную работу — NOT RUN.
- [ ] Публичный отчёт не раскрывает секреты и ненужные персональные данные — NOT RUN.
- [ ] Резервная копия восстанавливает сайт и историю репозитория в чистой среде — NOT RUN.
- [ ] Ложное срабатывание можно исправить, а доступ восстановить — NOT RUN.
- [ ] Записи инцидента сохраняют неопределённость, несогласие и историю исправлений — NOT RUN.

## 14. Relationship to other AURION protocols / Связь с другими протоколами

This protocol complements DIGITAL FORTRESS 001, NCC-001, HUMAN DIGNITY & NON-CONTROL 001, RECIPIENT-CONTROLLED CONSENT 001, KNOWLEDGE ATLAS & EVIDENCE GRAPH 004, and DECISION-TO-ACTION TRACE 005. It does not override them or broaden any existing permission.

Этот протокол дополняет DIGITAL FORTRESS 001, NCC-001, HUMAN DIGNITY & NON-CONTROL 001, RECIPIENT-CONTROLLED CONSENT 001, KNOWLEDGE ATLAS & EVIDENCE GRAPH 004 и DECISION-TO-ACTION TRACE 005. Он не отменяет их и не расширяет ранее выданные разрешения.

## 15. Honest implementation boundary / Честные границы реализации

This document is a design specification only. It does not deploy agents, inspect live telemetry, monitor the repository, configure GitHub, create backups, detect attacks, or guarantee safety. Implementation and tests must be separately authorized, performed, and evidenced.

Этот документ является только проектной спецификацией. Он не развёртывает агентов, не анализирует живую телеметрию, не мониторит репозиторий, не настраивает GitHub, не создаёт резервные копии, не обнаруживает атаки и не гарантирует безопасность. Внедрение и испытания требуют отдельных разрешений, выполнения и подтверждений.
