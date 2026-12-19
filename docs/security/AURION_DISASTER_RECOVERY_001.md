# AURION DISASTER RECOVERY 001
## Offline continuity, independent backups, and tested restoration
## Аварийное восстановление AURION 001 — автономная непрерывность, независимые копии и проверенное восстановление

**Status:** Proposed operational design. No backup jobs, external storage, restore tests, or failover service are configured by this document.
**Статус:** Проект эксплуатационной архитектуры. Документ не настраивает резервные задания, внешнее хранилище, тесты восстановления или резервный сервис.

## 1. Objective / Цель

Keep the public knowledge project recoverable after account loss, repository corruption, accidental deletion, provider outage, compromised automation, or loss of network access. Recovery must preserve provenance, privacy, and human control.

Сохранить возможность восстановления публичного проекта знаний после потери аккаунта, повреждения репозитория, случайного удаления, сбоя провайдера, компрометации автоматизации или потери доступа к сети. Восстановление должно сохранять происхождение данных, приватность и человеческий контроль.

## 2. Recovery domains / Области восстановления

Separate four domains:

1. PUBLIC SOURCE — website source, SVG/assets, public protocols, documentation, release metadata.
2. PRIVATE OPERATIONS — non-public notes, access inventory, incident records, recovery instructions; minimise and encrypt.
3. CREDENTIALS — account recovery methods, tokens, signing keys; never store raw secrets with ordinary source backups.
4. EXTERNAL DEPENDENCIES — domain/DNS, hosting, identity provider, integrations, package/action dependencies.

Разделять четыре области:

1. PUBLIC SOURCE — исходники сайта, SVG/ресурсы, публичные протоколы, документация, метаданные релизов.
2. PRIVATE OPERATIONS — непубличные заметки, перечень доступов, записи инцидентов и инструкции восстановления; минимизировать и шифровать.
3. CREDENTIALS — способы восстановления аккаунтов, токены, ключи подписи; никогда не хранить открытые секреты вместе с обычными копиями исходников.
4. EXTERNAL DEPENDENCIES — домен/DNS, хостинг, провайдер идентификации, интеграции, зависимости пакетов/actions.

## 3. Backup principles / Принципы резервирования

- At least one copy must be outside the primary GitHub account and preferably outside the same provider.
- Keep version history and immutable or append-only snapshots where feasible.
- Encrypt private operational backups; protect encryption keys separately.
- Apply least privilege and separate backup write credentials from repository administration.
- Maintain a simple human-readable inventory and restoration guide.
- Record backup date, source commit, tool/version, integrity digest, and result.
- Do not back up secrets or unnecessary personal data.
- A backup is not trusted until restoration is tested.

- Как минимум одна копия должна находиться вне основного GitHub-аккаунта, желательно вне того же провайдера.
- Сохранять историю версий и, где возможно, неизменяемые или append-only снимки.
- Шифровать частные операционные копии; ключи шифрования хранить отдельно.
- Применять минимальные полномочия и отделять учётные данные резервирования от администрирования репозитория.
- Поддерживать простую понятную человеку опись и руководство восстановления.
- Записывать дату копии, исходный commit, инструмент/версию, digest целостности и результат.
- Не копировать секреты и ненужные персональные данные.
- Резервная копия не считается надёжной, пока восстановление не проверено.

## 4. Recovery tiers / Уровни восстановления

TIER 0 — READABLE PLAN: a printed or offline copy of critical recovery steps and public contact route.
TIER 1 — SOURCE RECOVERY: restore repository files and history from an independent copy.
TIER 2 — STATIC SITE RECOVERY: publish a minimal verified static page from known-good source.
TIER 3 — GOVERNANCE RECOVERY: restore protocol index, version history, and permission records without inventing missing approvals.
TIER 4 — SERVICE RECOVERY: restore integrations and automation only after credentials, workflows, and permissions are independently reviewed.

УРОВЕНЬ 0 — ПОНЯТНЫЙ ПЛАН: бумажная или автономная копия критических шагов восстановления и публичного канала связи.
УРОВЕНЬ 1 — ВОССТАНОВЛЕНИЕ ИСХОДНИКОВ: возврат файлов и истории репозитория из независимой копии.
УРОВЕНЬ 2 — ВОССТАНОВЛЕНИЕ СТАТИЧЕСКОГО САЙТА: публикация минимальной проверенной статической страницы из заведомо исправных исходников.
УРОВЕНЬ 3 — ВОССТАНОВЛЕНИЕ УПРАВЛЕНИЯ: возврат индекса протоколов, истории версий и записей разрешений без выдумывания отсутствующих одобрений.
УРОВЕНЬ 4 — ВОССТАНОВЛЕНИЕ СЕРВИСОВ: возврат интеграций и автоматизации только после независимой проверки учётных данных, workflow и полномочий.

## 5. Recovery runbook / Порядок восстановления

1. Declare the incident and identify the affected recovery domain.
2. Stop only the compromised or unsafe automation path; preserve evidence.
3. Secure account recovery and revoke exposed credentials through the provider's official process.
4. Select a known-good backup and verify its integrity digest and provenance.
5. Restore into an isolated environment first.
6. Compare restored source with the last known-good commit and review unexpected differences.
7. Rebuild the static site without secrets or unreviewed external dependencies.
8. Verify links, language versions, privacy boundaries, and contact route.
9. Publish only after explicit human approval.
10. Record the recovery commit, evidence, limitations, and follow-up actions.

1. Объявить инцидент и определить затронутую область восстановления.
2. Остановить только скомпрометированный или небезопасный путь автоматизации; сохранить доказательства.
3. Защитить восстановление аккаунта и отозвать раскрытые учётные данные через официальный процесс провайдера.
4. Выбрать заведомо исправную копию и проверить её digest целостности и происхождение.
5. Сначала восстановить в изолированной среде.
6. Сравнить восстановленные исходники с последним известным исправным commit и проверить неожиданные различия.
7. Собрать статический сайт без секретов и непроверенных внешних зависимостей.
8. Проверить ссылки, языковые версии, границы приватности и канал связи.
9. Публиковать только после явного человеческого разрешения.
10. Записать recovery commit, доказательства, ограничения и последующие действия.

## 6. Offline continuity / Автономная непрерывность

Maintain a compact offline recovery pack containing:
- latest public source archive and checksum;
- last known-good commit and release notes;
- protocol index and plain-language recovery steps;
- list of critical service names and official recovery URLs;
- encrypted private records only if strictly necessary;
- date of last successful restore drill.

Поддерживать компактный автономный пакет:
- последний архив публичных исходников и контрольную сумму;
- последний заведомо исправный commit и release notes;
- индекс протоколов и понятные инструкции восстановления;
- список критических сервисов и официальных адресов восстановления;
- зашифрованные частные записи только при строгой необходимости;
- дату последней успешной проверки восстановления.

Do not place passwords, one-time codes, seed phrases, private keys, exact private locations, or sensitive personal records in a printed or ordinary offline pack. Store recovery secrets separately with an explicit custody plan.

Не помещать пароли, одноразовые коды, seed phrases, закрытые ключи, точные частные координаты или чувствительные персональные записи в печатный или обычный автономный пакет. Секреты восстановления хранить отдельно по явному плану ответственного хранения.

## 7. Backup independence / Независимость копий

Two copies are not independent if they share the same account, administrator, provider, encryption key, automation credential, or physical failure domain. Record these dependencies. Prefer a simple offline copy under human custody plus a separate provider/account copy, subject to the user's capacity and privacy needs.

Две копии не независимы, если используют один аккаунт, администратора, провайдера, ключ шифрования, учётные данные автоматизации или физическую зону риска. Записывать эти зависимости. По возможности использовать простую автономную копию под человеческим контролем и отдельную копию у другого провайдера/аккаунта с учётом возможностей пользователя и приватности.

## 8. Recovery objectives / Цели восстановления

Set realistic recovery point and recovery time objectives only after measuring actual backup frequency, storage, upload speed, and human availability. Do not promise zero data loss or instant restoration. Document which changes may be lost between snapshots.

Устанавливать реалистичные целевые точки и сроки восстановления только после измерения частоты копирования, хранилища, скорости загрузки и доступности людей. Не обещать нулевую потерю данных или мгновенное восстановление. Документировать, какие изменения могут быть потеряны между снимками.

## 9. Privacy and consent / Приватность и согласие

Public website recovery must not accidentally publish private operational records. Keep public and private backup sets separate. Before restoring private data, verify purpose, access scope, retention, and consent. Never use humanitarian contact records as a public recovery test dataset.

Восстановление публичного сайта не должно случайно публиковать частные операционные записи. Хранить публичные и частные наборы копий отдельно. До восстановления частных данных проверять цель, объём доступа, срок хранения и согласие. Никогда не использовать записи гуманитарных обращений как публичный тестовый набор восстановления.

## 10. Acceptance tests / Критерии приёмки

- [ ] A source backup exists outside the primary GitHub account — NOT RUN.
- [ ] Backup integrity can be checked independently — NOT RUN.
- [ ] A clean restore reproduces the intended source tree — NOT RUN.
- [ ] Static fallback page can be built without secrets — NOT RUN.
- [ ] Public and private backup sets cannot be confused — NOT RUN.
- [ ] Recovery credentials are stored separately from source backups — NOT RUN.
- [ ] A simulated account-loss procedure is documented — NOT RUN.
- [ ] A restore drill records duration, errors, and data gaps — NOT RUN.
- [ ] Restored publication requires human approval — NOT RUN.
- [ ] Recovery history and corrections are auditable — NOT RUN.

- [ ] Резервная копия исходников существует вне основного GitHub-аккаунта — NOT RUN.
- [ ] Целостность копии можно проверить независимо — NOT RUN.
- [ ] Чистое восстановление воспроизводит ожидаемую структуру исходников — NOT RUN.
- [ ] Резервную статическую страницу можно собрать без секретов — NOT RUN.
- [ ] Публичные и частные копии невозможно перепутать — NOT RUN.
- [ ] Учётные данные восстановления хранятся отдельно от исходников — NOT RUN.
- [ ] Документирована имитация потери аккаунта — NOT RUN.
- [ ] Учебное восстановление фиксирует длительность, ошибки и пробелы данных — NOT RUN.
- [ ] Повторная публикация после восстановления требует человеческого разрешения — NOT RUN.
- [ ] История восстановления и исправлений поддаётся аудиту — NOT RUN.

## 11. Implementation boundary / Границы реализации

This document creates no backup, external account, storage bucket, offline media, scheduled job, failover host, or restore guarantee. Actual implementation requires selecting accessible storage, confirming account ownership and privacy, creating copies, and completing a witnessed restore drill.

Этот документ не создаёт резервную копию, внешний аккаунт, хранилище, автономный носитель, расписание, резервный хост или гарантию восстановления. Реальное внедрение требует выбрать доступное хранилище, подтвердить владение аккаунтами и приватность, создать копии и провести проверяемую учебную процедуру восстановления.
