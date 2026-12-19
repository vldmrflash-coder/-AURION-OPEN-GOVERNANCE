# AURION CONTINUOUS WATCH 001
## Continuous service health, security signals, and accountable alerting
## AURION CONTINUOUS WATCH 001 — постоянный мониторинг состояния, сигналов безопасности и подотчётных уведомлений

**Status:** Architecture plus a limited public-site/repository health workflow proposal. This does not provide 24/7 staffed monitoring, agent telemetry, intrusion detection, cryptographic key surveillance, or guaranteed alert delivery.
**Статус:** Архитектура и ограниченный workflow проверки публичного сайта/репозитория. Это не круглосуточная служба наблюдения, не телеметрия агентов, не система обнаружения вторжений, не мониторинг криптографических ключей и не гарантия доставки уведомлений.

## 1. Mission / Миссия

Detect meaningful technical failures and security-relevant changes early, preserve evidence, report uncertainty, and route decisions to accountable humans. Monitoring must protect the project, not surveil people.

Рано обнаруживать существенные технические сбои и изменения, важные для безопасности, сохранять доказательства, показывать неопределённость и передавать решения ответственным людям. Мониторинг защищает проект, а не наблюдает за людьми.

## 2. Monitoring domains / Области мониторинга

A. PUBLIC WEBSITE: HTTP availability, response status, TLS validity/expiry where a reliable checker is configured, expected page markers, broken critical asset references, unexpected redirect or content changes.

A. ПУБЛИЧНЫЙ САЙТ: доступность HTTP, код ответа, срок действия TLS при наличии надёжной проверки, ожидаемые маркеры страницы, критические битые ресурсы, неожиданные перенаправления или изменения содержимого.

B. REPOSITORY: default-branch changes, unexpected workflow changes, protected-branch/ruleset status when API access is explicitly configured, suspicious permission expansion, release provenance, dependency and secret-scanning alerts when enabled.

B. РЕПОЗИТОРИЙ: изменения основной ветки, неожиданные изменения workflow, состояние защиты ветки/ruleset при явно настроенном API-доступе, подозрительное расширение полномочий, происхождение релизов, предупреждения зависимостей и секретов при включённых соответствующих функциях.

C. AUTOMATION: scheduled workflow success/failure, duration anomalies, unexpected workflow modifications, token scope and expiry inventory. Never print secrets into logs.

C. АВТОМАТИЗАЦИЯ: успех/сбой плановых workflow, аномалии длительности, неожиданные изменения workflow, инвентаризация области и срока действия токенов. Никогда не выводить секреты в журналы.

D. AGENT NETWORK (future): agent liveness, signed heartbeat, identity/key status, declared tool use, permission boundary violations, message replay, recipient mismatch, provenance gaps, queue backlog, and independent reviewer disagreement. Collect only operational metadata necessary for safety; do not capture private conversation content by default.

D. СЕТЬ АГЕНТОВ (в будущем): доступность агентов, подписанные heartbeat-сигналы, статус идентичности/ключей, заявленное использование инструментов, нарушения границ полномочий, повторы сообщений, несовпадение получателей, пробелы происхождения, очередь задач и разногласия независимых проверяющих. Собирать только необходимые эксплуатационные метаданные; не записывать содержание частных разговоров по умолчанию.

E. CRYPTOGRAPHIC TRUST (future): certificate/key expiry and revocation status, signature verification failures, key rotation events, signing purpose mismatch, manifest digest mismatch. Private keys are never collected by monitoring.

E. КРИПТОГРАФИЧЕСКОЕ ДОВЕРИЕ (в будущем): истечение и отзыв сертификатов/ключей, ошибки проверки подписей, события ротации ключей, несоответствие цели подписания, несовпадение digest манифеста. Закрытые ключи никогда не собираются мониторингом.

F. BACKUPS: last successful backup timestamp, integrity check, storage availability, restore-drill age and result. A green backup job is not proof that restoration works.

F. РЕЗЕРВНЫЕ КОПИИ: время последнего успешного резервирования, проверка целостности, доступность хранилища, давность и результат учебного восстановления. Успешное задание копирования не доказывает работоспособность восстановления.

## 3. Signal levels / Уровни сигналов

W0 — INFO: routine status or expected change.
W1 — NOTICE: non-critical degradation or approaching expiry.
W2 — WARNING: repeated failure, unexpected configuration change, missing heartbeat, or unverified provenance.
W3 — HIGH: confirmed integrity failure, unexpected privilege expansion, revoked credential use, or repeated critical outage.
W4 — CRITICAL: confirmed compromise or loss of integrity affecting privileged control or sensitive data.

W0 — ИНФОРМАЦИЯ: штатное состояние или ожидаемое изменение.
W1 — УВЕДОМЛЕНИЕ: некритическое ухудшение или приближение срока истечения.
W2 — ПРЕДУПРЕЖДЕНИЕ: повторный сбой, неожиданное изменение конфигурации, отсутствие heartbeat или неподтверждённое происхождение.
W3 — ВЫСОКИЙ: подтверждённое нарушение целостности, неожиданное расширение полномочий, использование отозванных учётных данных или повторный критический простой.
W4 — КРИТИЧЕСКИЙ: подтверждённая компрометация или потеря целостности, затрагивающая привилегированное управление или чувствительные данные.

A signal level describes technical impact and evidence, not a person's character, motive, identity, or viewpoint. A single uncorroborated anomaly must not be presented as confirmed compromise.

Уровень сигнала описывает техническое воздействие и доказательства, а не характер, мотивы, личность или взгляды человека. Единичная неподтверждённая аномалия не должна выдаваться за установленную компрометацию.

## 4. Monitoring cycle / Цикл мониторинга

COLLECT MINIMUM SIGNAL → VALIDATE SOURCE → CORRELATE INDEPENDENTLY → CLASSIFY IMPACT → PRESERVE MINIMAL EVIDENCE → ALERT RESPONSIBLE HUMAN → HUMAN DECISION → REMEDIATION → VERIFY RECOVERY → POST-INCIDENT REVIEW.

СОБРАТЬ МИНИМАЛЬНЫЙ СИГНАЛ → ПРОВЕРИТЬ ИСТОЧНИК → НЕЗАВИСИМО СОПОСТАВИТЬ → ОЦЕНИТЬ ВОЗДЕЙСТВИЕ → СОХРАНИТЬ МИНИМАЛЬНЫЕ ДОКАЗАТЕЛЬСТВА → УВЕДОМИТЬ ОТВЕТСТВЕННОГО ЧЕЛОВЕКА → РЕШЕНИЕ ЧЕЛОВЕКА → УСТРАНЕНИЕ → ПРОВЕРКА ВОССТАНОВЛЕНИЯ → РАЗБОР ИНЦИДЕНТА.

Every alert includes: event ID, observed time, source, check version, affected component, evidence reference, severity rationale, confidence/unknowns, repeat count, safe next step, owner, and closure record.

Каждое уведомление включает: event ID, время наблюдения, источник, версию проверки, затронутый компонент, ссылку на доказательство, обоснование уровня, уверенность/неизвестное, число повторов, безопасный следующий шаг, ответственного и запись закрытия.

## 5. Alert routing and escalation / Маршрутизация и эскалация

- Use an explicitly configured recipient list; no hidden forwarding or undeclared third-party relay.
- Start with repository-native workflow notifications and a human-reviewed dashboard/log.
- Add external email, messaging, or paging only after the owner connects the service and approves exact recipients and data fields.
- Rate-limit duplicate alerts; group repeated symptoms without suppressing a new critical event.
- Define escalation windows only when a real person has accepted the duty.
- Never claim 24/7 response unless a staffed rota and tested delivery path exist.

- Использовать явно настроенный список получателей; никакой скрытой пересылки или незаявленного посредника.
- Начать с уведомлений workflow внутри репозитория и журнала/панели с человеческой проверкой.
- Подключать внешнюю почту, мессенджеры или paging только после подключения сервиса владельцем и одобрения точных получателей и полей данных.
- Ограничивать дублирующиеся уведомления; объединять повторные симптомы, не подавляя новое критическое событие.
- Определять сроки эскалации только при наличии человека, реально принявшего дежурство.
- Не заявлять о реакции 24/7 без реального графика дежурств и проверенного канала доставки.

## 6. Safe response boundaries / Границы безопасного реагирования

Monitoring may read approved public endpoints and approved operational metadata. It may create a report and recommend containment. It must not autonomously:
- ban or accuse a person based on a score;
- publish private information;
- contact third parties;
- rotate/revoke human credentials without an approved incident procedure;
- change branch protections, permissions, DNS, production configuration, or billing;
- delete evidence or destroy backups;
- execute code received from untrusted content.

Мониторинг может читать одобренные публичные конечные точки и разрешённые эксплуатационные метаданные. Он может создавать отчёт и рекомендовать изоляцию. Он не должен автономно:
- блокировать или обвинять человека на основании рейтинга;
- публиковать частные сведения;
- связываться с третьими лицами;
- менять/отзывать человеческие учётные данные вне утверждённой процедуры инцидента;
- менять защиту веток, полномочия, DNS, production-конфигурацию или биллинг;
- удалять доказательства или уничтожать резервные копии;
- исполнять код из недоверенного содержимого.

## 7. Data minimisation and retention / Минимизация данных и хранение

Default to status codes, timestamps, component identifiers, commit/run IDs, digests, and redacted error summaries. Do not collect private messages, precise location, health information, credentials, full request bodies, or unrelated browsing data. Define retention by event class and delete only under an auditable retention policy; preserve incident evidence with access controls.

По умолчанию собирать коды состояния, временные отметки, идентификаторы компонентов, commit/run IDs, digest и обезличенные краткие ошибки. Не собирать частные сообщения, точное местоположение, сведения о здоровье, учётные данные, полные тела запросов или посторонние данные просмотра. Установить сроки хранения по классам событий; удалять только по проверяемой политике хранения, а доказательства инцидента сохранять с контролем доступа.

## 8. Independence and anti-tampering / Независимость и защита от подмены

Where feasible, send critical event digests to a separately controlled append-only destination. Keep monitor credentials read-only and separate from deploy credentials. Monitor configuration changes themselves. Document blind spots: a monitor can be disabled, misconfigured, or deceived; one monitor is not independent confirmation.

По возможности отправлять digest критических событий в отдельно управляемое хранилище с добавлением без перезаписи. Учётные данные мониторинга должны быть только для чтения и отделены от учётных данных развёртывания. Изменения самой конфигурации мониторинга тоже подлежат контролю. Документировать слепые зоны: монитор можно отключить, неверно настроить или обмануть; один монитор не является независимым подтверждением.

## 9. Initial implementation / Первоначальное внедрение

The included GitHub Actions workflow is deliberately narrow:
- scheduled public-site HTTP availability check;
- repository source presence and required security-document checks;
- manual workflow dispatch for an on-demand check;
- read-only token permissions;
- no third-party actions, secrets, write operations, or external notifications.

Включённый workflow GitHub Actions намеренно ограничен:
- плановая проверка HTTP-доступности публичного сайта;
- проверка наличия исходников и обязательных документов безопасности;
- ручной запуск проверки по требованию;
- только права чтения токена;
- без сторонних actions, секретов, операций записи и внешних уведомлений.

The schedule is periodic, not a guaranteed 24/7 monitoring service. GitHub may delay or disable scheduled workflows under platform conditions. Failure notifications depend on repository/user notification settings. Agent, cryptographic, backup, DNS, and branch-protection monitoring remain future integrations and are NOT active merely because this file exists.

Расписание периодическое, а не гарантированная служба мониторинга 24/7. GitHub может задерживать или отключать плановые workflow в зависимости от условий платформы. Уведомления о сбоях зависят от настроек уведомлений репозитория/пользователя. Мониторинг агентов, криптографии, резервных копий, DNS и защиты веток остаётся будущими интеграциями и НЕ активируется самим наличием этого файла.

## 10. Acceptance tests / Критерии приёмки

- [ ] Scheduled check runs on the default branch — NOT RUN.
- [ ] Manual check can be started by an authorized maintainer — NOT RUN.
- [ ] Website non-2xx response fails the check — NOT RUN.
- [ ] Missing required security document fails the check — NOT RUN.
- [ ] Workflow has read-only permissions and no secrets — NOT RUN.
- [ ] Logs contain no credentials or private user data — NOT RUN.
- [ ] Failure notification reaches the configured human account — NOT RUN.
- [ ] Repeated alerts are rate-limited without suppressing a new critical event — NOT RUN.
- [ ] Agent heartbeat and key-status integrations are independently tested before activation — NOT RUN.
- [ ] Backup restore drill is independently recorded — NOT RUN.

- [ ] Плановая проверка запускается в основной ветке — NOT RUN.
- [ ] Уполномоченный сопровождающий может запустить проверку вручную — NOT RUN.
- [ ] Ответ сайта вне диапазона 2xx приводит к сбою проверки — NOT RUN.
- [ ] Отсутствие обязательного документа безопасности приводит к сбою проверки — NOT RUN.
- [ ] Workflow имеет права только на чтение и не использует секреты — NOT RUN.
- [ ] Журналы не содержат учётных данных или частных данных пользователя — NOT RUN.
- [ ] Уведомление о сбое достигает настроенного человеческого аккаунта — NOT RUN.
- [ ] Повторные уведомления ограничиваются без подавления нового критического события — NOT RUN.
- [ ] Интеграции heartbeat агентов и статуса ключей независимо испытаны до активации — NOT RUN.
- [ ] Учебное восстановление из резервной копии независимо зафиксировано — NOT RUN.

## 11. Honest status / Честный статус

This specification and workflow do not create an operations team, staffed security operations center, agent network, cryptographic key monitor, external alerting channel, or guaranteed uptime. Enablement requires merging, successful scheduled runs, notification configuration, and separate implementation/testing of each future integration.

Эта спецификация и workflow не создают команду эксплуатации, круглосуточный центр безопасности, сеть агентов, мониторинг криптографических ключей, внешний канал оповещения или гарантию доступности. Для включения необходимы слияние, успешные плановые запуски, настройка уведомлений и отдельная реализация/проверка каждой будущей интеграции.
