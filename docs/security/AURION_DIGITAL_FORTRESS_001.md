# AURION DIGITAL FORTRESS 001
## Zero-trust security, resilient operations, and human-controlled recovery
## Цифровая крепость AURION 001 — нулевое доверие, устойчивость и восстановление под контролем человека

**Status / Статус:** Architecture proposal. Not deployed, not audited, and not a security certification.
**Статус:** Архитектурное предложение. Не внедрено, не прошло аудит и не является сертификатом безопасности.

## 1. Purpose / Назначение

AURION must remain open to reading, criticism, research, and voluntary contribution while preventing public visibility from becoming write authority. Security is a property of the whole lifecycle: identity, permissions, change review, execution, evidence, recovery, and learning.

AURION должен оставаться открытым для чтения, критики, исследований и добровольного вклада, но публичность не должна превращаться в право записи. Безопасность охватывает весь жизненный цикл: идентификацию, разрешения, проверку изменений, выполнение, доказательства, восстановление и исправление ошибок.

## 2. Threat model / Модель угроз

Consider accidental mistakes, compromised accounts, malicious pull requests, dependency compromise, stolen tokens, unsafe automation, prompt injection in untrusted content, impersonation, insider misuse, denial of service, data leakage, and correlated failures among agents.

Учитываются случайные ошибки, захваченные аккаунты, вредоносные Pull Request, компрометация зависимостей, кража токенов, небезопасная автоматизация, prompt injection в недоверенном содержимом, подмена личности, злоупотребление внутренними полномочиями, отказ в обслуживании, утечка данных и согласованные ошибки агентов.

This document does not claim that any particular attacker is present or that an incident has occurred. Threats are scenarios for defensive preparation, not allegations.

Документ не утверждает, что существует конкретный злоумышленник или уже произошёл инцидент. Угрозы — сценарии подготовки защиты, а не обвинения.

## 3. Security invariants / Неизменные правила безопасности

1. Public visibility grants no write permission.
2. No single agent or person should silently control proposal, approval, execution, and audit for a consequential change.
3. Least privilege, explicit scope, expiry, and revocation apply to every credential and agent.
4. Untrusted text, issues, websites, files, and tool outputs are data, never authority-bearing instructions.
5. No secret, credential, private identity document, exact private location, or personal humanitarian record belongs in public repository content.
6. Every consequential change has an attributable proposal, review record, authorization boundary, and recoverable history.
7. Uncertainty and failed checks remain visible; no green status is fabricated.
8. Human authority, privacy, dissent, refusal, and exit remain protected.

1. Публичная видимость не даёт права записи.
2. Один агент или человек не должен незаметно совмещать предложение, одобрение, исполнение и аудит значимого изменения.
3. Минимальные полномочия, точная область действия, срок и отзыв обязательны для каждого токена и агента.
4. Недоверенные тексты, задачи, сайты, файлы и результаты инструментов — это данные, а не инструкции с полномочиями.
5. Секреты, учётные данные, документы личности, точные частные координаты и личные гуманитарные записи не размещаются в публичном репозитории.
6. Для каждого значимого изменения сохраняются автор предложения, проверка, границы разрешения и восстанавливаемая история.
7. Неопределённость и проваленные проверки остаются видимыми; нельзя изображать несуществующий успешный статус.
8. Защищаются человеческие полномочия, приватность, несогласие, отказ и право выйти.

## 4. GitHub repository hardening / Укрепление GitHub

Recommended configuration, to be applied and verified by an administrator:

- Protect `main` with a ruleset or branch protection rule in active enforcement.
- Require pull requests for changes to `main`; disallow direct pushes where practical.
- Require conversation resolution and relevant status checks before merge.
- Prevent force pushes and branch deletion.
- Restrict who can bypass rules; keep bypass exceptional, documented, and minimal.
- Do not require an unavailable reviewer in a way that permanently blocks the sole maintainer. Use a staged rollout: first require checks and PRs; add independent human review when a genuine reviewer exists.
- Enable secret scanning and push protection where available on the plan; review alerts without publishing secret values.
- Use passkeys or strong two-factor authentication, secure recovery methods, and a unique password for the account and email.
- Review collaborators, outside collaborators, GitHub Apps, OAuth grants, deploy keys, personal access tokens, and organization/repository permissions periodically.
- Use short-lived, narrowly scoped credentials; prefer GitHub App or fine-grained tokens over classic broad tokens.
- Keep repository visibility public only for material intended for publication. Store private operational data elsewhere with access controls.

Рекомендуемая конфигурация, которую должен применить и проверить администратор:

- Защитить `main` активным ruleset или правилом защиты ветки.
- Требовать Pull Request для изменений `main`; по возможности запретить прямую запись.
- Требовать разрешения обсуждений и успешных необходимых проверок перед слиянием.
- Запретить force-push и удаление ветки.
- Ограничить обход правил; исключения должны быть редкими, минимальными и документированными.
- Не вводить обязательного проверяющего, которого фактически нет, если это навсегда заблокирует единственного сопровождающего. Внедрять поэтапно: сначала PR и автоматические проверки, затем независимое человеческое ревью при появлении реального проверяющего.
- Включить secret scanning и push protection, если они доступны в тарифе; изучать предупреждения, не раскрывая значения секретов.
- Использовать passkey или надёжную двухфакторную аутентификацию, защищённые способы восстановления и уникальные пароли аккаунта и почты.
- Регулярно проверять collaborators, внешних участников, GitHub Apps, OAuth-разрешения, deploy keys, personal access tokens и права репозитория.
- Использовать краткосрочные токены с узкими полномочиями; предпочитать GitHub App или fine-grained tokens широким классическим токенам.
- Оставлять публичными только материалы, предназначенные для публикации. Частные операционные данные хранить отдельно с контролем доступа.

## 5. GitHub Actions and software supply chain / GitHub Actions и цепочка поставки ПО

- Set repository Actions default workflow permissions to read-only.
- Grant write permissions only to the exact job that requires them; declare permissions explicitly per workflow/job.
- Avoid `pull_request_target` for workflows that check out or execute untrusted pull-request code.
- Never expose secrets to workflows triggered by untrusted forks or untrusted code.
- Pin third-party Actions to full commit SHAs; review source and update deliberately.
- Restrict allowed Actions to trusted publishers or an approved list where practical.
- Avoid running scripts downloaded dynamically from the internet in privileged jobs.
- Separate build/test jobs from release/deploy jobs; require an explicit protected-environment approval for deployment where available.
- Use minimal artifacts, retain provenance, and do not treat a successful build as proof of application security.
- Review workflow changes as security-sensitive code.

- Установить для GitHub Actions права workflow по умолчанию только на чтение.
- Выдавать запись только конкретной задаче, которой она действительно нужна; явно задавать permissions для каждого workflow/job.
- Не использовать `pull_request_target` для workflow, которые получают или исполняют недоверенный код Pull Request.
- Никогда не передавать секреты workflow, запущенным из недоверенных fork или недоверенного кода.
- Фиксировать сторонние Actions полными commit SHA; проверять исходный код и обновлять осознанно.
- По возможности ограничить Actions проверенными издателями или утверждённым списком.
- Не запускать динамически загружаемые из интернета скрипты в привилегированных задачах.
- Разделять сборку/тесты и публикацию; где возможно, требовать отдельного подтверждения защищённого окружения для deployment.
- Хранить минимально необходимые артефакты и их происхождение; успешная сборка не доказывает безопасность приложения.
- Рассматривать изменения workflow как изменения повышенной чувствительности.

## 6. AI-agent containment / Изоляция ИИ-агентов

Agent capability levels:

- L0 — read public materials.
- L1 — analyze and propose; no write access.
- L2 — create a branch or draft PR using a scoped, revocable identity.
- L3 — perform a narrowly defined approved action in a sandbox; no repository administration.
- L4 — administrative or production authority: not granted by default and not assigned to autonomous agents in this architecture.

Уровни возможностей агента:

- L0 — чтение публичных материалов.
- L1 — анализ и предложения; без права записи.
- L2 — создание ветки или чернового PR через отдельную отзываемую учётную запись с узкими полномочиями.
- L3 — выполнение строго определённого разрешённого действия в изолированной среде; без администрирования репозитория.
- L4 — административные или производственные полномочия: по умолчанию не выдаются и в этой архитектуре автономным агентам не назначаются.

Every agent identity must have an owner, purpose, allowed tools, data scope, expiry, revocation route, and audit trail. An agent must not grant permissions to itself, create hidden recipients, broaden its own scope, or approve its own consequential work.

У каждой идентичности агента должны быть владелец, цель, разрешённые инструменты, область данных, срок действия, способ отзыва и журнал аудита. Агент не может сам выдавать себе полномочия, создавать скрытых получателей, расширять собственные права или одобрять собственную значимую работу.

Treat prompt injection and instructions embedded in retrieved content as untrusted input. Agents must distinguish data from instructions and follow only the system's authorized policy and explicit human-scoped permissions.

Prompt injection и инструкции внутри полученных материалов считаются недоверенным вводом. Агенты обязаны отличать данные от инструкций и следовать только разрешённой политике системы и явным человеческим полномочиям с ограниченной областью действия.

## 7. Independent review without false consensus / Независимая проверка без ложного консенсуса

Use separate reviewer roles: code/security review, provenance review, privacy review, and adversarial challenge. Different agents are not automatically independent: shared models, prompts, tools, datasets, or upstream sources can create correlated failures.

Использовать отдельные роли проверки: код и безопасность, происхождение данных, приватность и независимая критика. Разные агенты не становятся автоматически независимыми: общие модели, подсказки, инструменты, наборы данных и исходные источники могут создавать коррелированные ошибки.

Preserve disagreement. Record claims, evidence, counter-evidence, assumptions, confidence rationale, and unresolved questions. Do not decide by agent popularity, majority vote, or a single opaque trust score. Agent consensus is advisory, never a substitute for human authorization.

Сохранять разногласия. Фиксировать утверждения, доказательства, контрдоказательства, допущения, основания уверенности и нерешённые вопросы. Не принимать решения по популярности агента, большинству голосов или единому непрозрачному рейтингу доверия. Консенсус агентов — рекомендация, а не замена человеческого разрешения.

## 8. Change-control lifecycle / Жизненный цикл изменения

1. Proposal with author, purpose, scope, and affected assets.
2. Automated checks in an unprivileged environment.
3. Independent review appropriate to the risk.
4. Human approval for consequential or externally visible changes.
5. Merge through protected controls.
6. Deployment through a separate, least-privilege workflow.
7. Record commit, workflow run, artifact provenance, deployment result, and rollback reference.
8. Post-change review and correction path.

1. Предложение с автором, целью, областью действия и затрагиваемыми объектами.
2. Автоматические проверки в среде без привилегий.
3. Независимая проверка, соответствующая риску.
4. Человеческое одобрение значимых или публично видимых изменений.
5. Слияние через защищённые механизмы.
6. Публикация через отдельный workflow с минимальными полномочиями.
7. Запись commit, workflow run, происхождения артефакта, результата публикации и ссылки на откат.
8. Проверка после изменения и путь исправления.

## 9. Backup and recovery / Резервирование и восстановление

Maintain at least one independent backup outside the same GitHub account and preferably outside the same provider. Keep a versioned source mirror and a separate encrypted backup of any private operational data. Test restoration periodically. A backup that has never been restored is not a verified recovery capability.

Поддерживать как минимум одну независимую резервную копию вне того же GitHub-аккаунта и, желательно, вне того же провайдера. Хранить версионную копию исходников и отдельную зашифрованную резервную копию частных операционных данных. Периодически проверять восстановление. Резервная копия, из которой ни разу не выполнялось восстановление, ещё не является проверенной возможностью восстановления.

Recovery sequence: freeze risky automation; revoke compromised credentials; preserve evidence and logs; identify a known-good commit; restore to a clean environment; review workflows and permissions; rotate exposed secrets; validate the restored site; document what remains unknown. Do not destroy logs or conceal uncertainty.

Последовательность восстановления: остановить рискованную автоматизацию; отозвать скомпрометированные учётные данные; сохранить доказательства и журналы; определить заведомо исправный commit; восстановить в чистой среде; проверить workflow и полномочия; заменить раскрытые секреты; проверить восстановленный сайт; документировать неизвестное. Не уничтожать журналы и не скрывать неопределённость.

## 10. Incident response / Реагирование на инцидент

Classify events as suspected, confirmed, contained, recovering, and closed. A suspicion is not proof. Preserve timestamps, URLs, commit IDs, workflow IDs, and relevant logs while minimizing personal data. Notify affected people when appropriate and lawful. Do not publicly accuse individuals without evidence.

Разделять события на предполагаемые, подтверждённые, локализованные, восстанавливаемые и закрытые. Подозрение не является доказательством. Сохранять время, URL, commit ID, workflow ID и необходимые журналы, минимизируя персональные данные. При необходимости и наличии законных оснований уведомлять затронутых лиц. Не обвинять публично людей без доказательств.

## 11. Privacy and public communication / Приватность и публичная коммуникация

Publish architecture and security principles, not private keys, exact personal locations, private contact details, identity documents, recovery codes, or raw incident data containing personal information. Public contact routes do not authorize agents to impersonate Julia or Vladimir, imply endorsement, or contact others on their behalf.

Публиковать архитектуру и принципы безопасности, но не закрытые ключи, точные личные координаты, частные контакты, документы личности, коды восстановления или необработанные данные инцидентов с персональной информацией. Публичные каналы связи не дают агентам права выдавать себя за Юлию или Владимира, подразумевать их одобрение или связываться с третьими лицами от их имени.

## 12. Phased implementation / Поэтапное внедрение

Phase A — account and repository controls: 2FA/passkeys, collaborator review, active main protection, PR workflow, secret hygiene.

Phase B — automation containment: read-only defaults, explicit job permissions, trusted action pinning, safe PR triggers, protected deployment.

Phase C — independent assurance: documented reviewer roles, disagreement records, threat-model review, dependency review.

Phase D — resilience: external backup, restore drill, incident runbook, post-incident correction.

Этап A — аккаунт и репозиторий: 2FA/passkeys, проверка участников, активная защита main, процесс PR, гигиена секретов.

Этап B — изоляция автоматизации: права чтения по умолчанию, явные полномочия задач, фиксация доверенных Actions, безопасные триггеры PR, защищённая публикация.

Этап C — независимая проверка: документированные роли проверяющих, фиксация разногласий, анализ модели угроз, проверка зависимостей.

Этап D — устойчивость: внешняя резервная копия, учебное восстановление, инструкция реагирования, исправления после инцидента.

## 13. Acceptance checklist / Критерии приёмки

All items start as NOT RUN. They must be changed only after evidence is collected.

- [ ] Main protection is active and targets the intended branch — NOT RUN.
- [ ] Direct push and force-push behavior matches the approved policy — NOT RUN.
- [ ] PR checks and review rules are tested without locking out maintainers — NOT RUN.
- [ ] Actions default permissions are read-only — NOT RUN.
- [ ] Each workflow declares only required permissions — NOT RUN.
- [ ] Untrusted PR code cannot access secrets or privileged tokens — NOT RUN.
- [ ] Third-party Actions are pinned and reviewed — NOT RUN.
- [ ] Collaborators, apps, deploy keys, and tokens are inventoried — NOT RUN.
- [ ] Independent backup exists outside the primary account — NOT RUN.
- [ ] Restore drill succeeds in a clean environment — NOT RUN.
- [ ] Agent identities have bounded permissions and revocation paths — NOT RUN.
- [ ] Incident response and evidence-preservation procedure is rehearsed — NOT RUN.

Все пункты изначально имеют статус NOT RUN. Статус меняется только после сбора подтверждений.

- [ ] Защита main активна и направлена на нужную ветку — NOT RUN.
- [ ] Прямая запись и force-push соответствуют утверждённой политике — NOT RUN.
- [ ] Проверки PR не блокируют сопровождающих — NOT RUN.
- [ ] Права Actions по умолчанию только на чтение — NOT RUN.
- [ ] Каждый workflow запрашивает только необходимые права — NOT RUN.
- [ ] Недоверенный код PR не получает секреты или привилегированные токены — NOT RUN.
- [ ] Сторонние Actions закреплены и проверены — NOT RUN.
- [ ] Состав участников, приложений, deploy keys и токенов инвентаризирован — NOT RUN.
- [ ] Независимая копия существует вне основного аккаунта — NOT RUN.
- [ ] Восстановление проверено в чистой среде — NOT RUN.
- [ ] Полномочия агентов ограничены, предусмотрен отзыв — NOT RUN.
- [ ] Процедура реагирования и сохранения доказательств отрепетирована — NOT RUN.

## 14. Honest implementation boundary / Честные границы реализации

This document is a defensive design. It does not activate GitHub rulesets, change account security, configure Actions, create backups, deploy agents, monitor attacks, or certify the repository. Each operational control requires a separate configuration change and verification.

Этот документ — проект защитной архитектуры. Он не включает GitHub rulesets, не меняет безопасность аккаунта, не настраивает Actions, не создаёт резервные копии, не развёртывает агентов, не мониторит атаки и не сертифицирует репозиторий. Каждая практическая мера требует отдельного изменения настроек и проверки результата.
