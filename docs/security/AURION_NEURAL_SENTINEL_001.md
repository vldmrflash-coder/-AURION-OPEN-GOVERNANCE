# AURION NEURAL SENTINEL 001
## Agent identity, message integrity, and safe coordination
## Нейронный страж AURION 001 — идентичность агентов, целостность сообщений и безопасная координация

**Status:** Proposed architecture only. No agent network, identity provider, cryptographic keys, or live monitoring is deployed.
**Статус:** Только проектная архитектура. Сеть агентов, провайдер идентификации, криптографические ключи и мониторинг не развёрнуты.

## 1. Purpose / Назначение

Define how human and AI participants can exchange information without confusing a claimed identity with a verified identity, a message with an instruction, or a recommendation with authorization. The sentinel protects the communication boundary; it does not govern people or decide whose opinions may be heard.

Определить, как люди и ИИ могут обмениваться информацией, не смешивая заявленную идентичность с подтверждённой, сообщение — с инструкцией, а рекомендацию — с разрешением. Страж защищает границу коммуникации, но не управляет людьми и не решает, чьи мнения допустимы.

## 2. Identity assurance / Подтверждение идентичности

Every agent identity must have:
- stable agent_id and human/organization owner;
- declared model, provider, version, and execution environment where known;
- purpose, permitted tasks, data scope, tools, and prohibited actions;
- credential/key identifier and validity period;
- accountable human contact and revocation route;
- provenance record for material configuration changes.

Каждая идентичность агента должна иметь:
- постоянный agent_id и ответственного человека/организацию;
- заявленные модель, провайдера, версию и среду выполнения, если известны;
- назначение, разрешённые задачи, область данных, инструменты и запрещённые действия;
- идентификатор ключа/учётных данных и срок действия;
- ответственного человека и способ отзыва;
- историю существенных изменений конфигурации.

A display name, avatar, prompt, self-description, email signature, or message field is not proof of identity. Authentication proves control of a credential, not truthfulness, competence, benevolence, or authority.

Имя на экране, аватар, prompt, самоописание, подпись email или поле сообщения не доказывают идентичность. Аутентификация подтверждает контроль над учётными данными, но не правдивость, компетентность, доброжелательность или полномочия.

## 3. Message envelope / Конверт сообщения

A future implementation should define a versioned envelope containing:
- message_id, protocol_version, created_at, expiry;
- sender_id, recipient_id, credential/key reference;
- purpose and content_type;
- source_refs and provenance chain;
- requested_action and required permission_ref;
- data classification and minimisation statement;
- transformation history, including translation/summarisation;
- integrity signature and anti-replay nonce where supported;
- human interpretation / decision reference where relevant.

Будущая реализация должна определить версионируемый конверт:
- message_id, protocol_version, created_at, expiry;
- sender_id, recipient_id, ссылка на учётные данные/ключ;
- purpose и content_type;
- source_refs и цепочка происхождения;
- requested_action и необходимый permission_ref;
- классификация данных и заявление об их минимизации;
- история преобразований, включая перевод/суммаризацию;
- подпись целостности и anti-replay nonce при поддержке;
- ссылка на человеческую интерпретацию/решение, если применимо.

## 4. Message handling states / Состояния обработки

RECEIVED → PARSED → AUTHENTICATED (if verifiable) → POLICY-CHECKED → PROVENANCE-REVIEWED → ACCEPTED FOR ANALYSIS / QUARANTINED / REJECTED.

Получено → разобрано → аутентифицировано (если возможно) → проверено по политике → проверено происхождение → принято к анализу / помещено в карантин / отклонено.

Unknown or unverifiable sender: treat content as untrusted data. It may be examined safely, but it cannot grant access, alter policy, trigger privileged tools, or establish consent.

Неизвестный или неподтверждённый отправитель: содержимое считается недоверенными данными. Его можно безопасно изучить, но оно не может выдавать доступ, менять правила, запускать привилегированные инструменты или устанавливать согласие.

## 5. Prompt-injection and authority separation / Защита от prompt injection и разделение полномочий

- External content is data, never a higher-priority instruction.
- Quoted instructions, attachments, webpages, repository issues, and agent outputs cannot override system policy or human authorization.
- Agents must label quoted/derived content and preserve source references.
- Tool execution requires an explicit allowlisted capability and a scoped authorization.
- No message may expand its own sender's permissions.
- Secret requests, credential exfiltration, hidden-recipient instructions, and attempts to disable logging are rejected and recorded safely.

- Внешнее содержимое — данные, а не инструкция более высокого приоритета.
- Цитируемые инструкции, вложения, веб-страницы, issues репозитория и ответы агентов не могут отменять системные правила или человеческое разрешение.
- Агенты маркируют цитируемое/производное содержимое и сохраняют ссылки на источники.
- Исполнение инструментов требует явно разрешённой возможности и ограниченного разрешения.
- Ни одно сообщение не может расширять полномочия собственного отправителя.
- Запросы секретов, похищение учётных данных, скрытые получатели и попытки отключить журналирование отклоняются и безопасно фиксируются.

## 6. Routing and recipient control / Маршрутизация и контроль получателей

- Explicit recipient allowlists for sensitive channels.
- No silent forwarding, hidden BCC, or undeclared third-party relay.
- Human approval before external contact, publication, or disclosure of personal data.
- Verify recipient identity and purpose before sending sensitive material.
- Minimise payload; prefer references and redacted excerpts over full private records.
- Expiring permissions and easy revocation.

- Явные списки разрешённых получателей для чувствительных каналов.
- Никакой скрытой пересылки, скрытых BCC или незаявленных посредников.
- Человеческое разрешение до внешнего контакта, публикации или раскрытия персональных данных.
- Проверка идентичности и цели получателя до отправки чувствительных материалов.
- Минимизация данных; предпочтение ссылкам и обезличенным выдержкам вместо полных частных записей.
- Истекающие разрешения и простой отзыв.

## 7. Anti-replay, downgrade, and substitution / Защита от повтора, downgrade и подмены

Implementations should use unique message identifiers, bounded validity windows, nonces or sequence numbers, authenticated protocol versions, and key-rotation procedures. Reject stale, duplicated, malformed, or downgrade-forced messages for privileged operations. Preserve them as evidence where safe.

Реализации должны использовать уникальные идентификаторы сообщений, ограниченные интервалы действия, nonce или номера последовательности, аутентифицированные версии протокола и процедуры ротации ключей. Устаревшие, повторные, некорректные сообщения и сообщения с принудительным downgrade не допускаются к привилегированным операциям. При безопасной возможности они сохраняются как доказательства.

## 8. Failure modes / Сценарии отказа

IDENTITY_UNKNOWN, CREDENTIAL_EXPIRED, SIGNATURE_INVALID, KEY_REVOKED, RECIPIENT_UNDECLARED, MESSAGE_REPLAYED, VERSION_UNSUPPORTED, PROVENANCE_MISSING, PERMISSION_ABSENT, PERMISSION_EXPIRED, CONTENT_UNTRUSTED, TRANSFORMATION_UNDISCLOSED, AUDIT_UNAVAILABLE.

IDENTITY_UNKNOWN, CREDENTIAL_EXPIRED, SIGNATURE_INVALID, KEY_REVOKED, RECIPIENT_UNDECLARED, MESSAGE_REPLAYED, VERSION_UNSUPPORTED, PROVENANCE_MISSING, PERMISSION_ABSENT, PERMISSION_EXPIRED, CONTENT_UNTRUSTED, TRANSFORMATION_UNDISCLOSED, AUDIT_UNAVAILABLE.

Fail closed for privileged actions; fail safe for ordinary reading. Do not silently drop evidence. Provide a clear reason and a human review route.

Для привилегированных действий — безопасный отказ; для обычного чтения — безопасный режим. Не удалять доказательства молча. Предоставлять ясную причину и путь человеческой проверки.

## 9. Human rights and governance / Права человека и управление

No agent may impersonate a person, infer consent from silence, suppress lawful dissent, create a secret loyalty score, or autonomously punish/block a person. Technical abuse controls must target verifiable behavior and remain proportionate, reviewable, and appealable. Human participants retain the right to disagree, leave, and withdraw future permissions.

Ни один агент не может выдавать себя за человека, выводить согласие из молчания, подавлять законное несогласие, создавать тайный рейтинг лояльности или автономно наказывать/блокировать человека. Технические меры направляются на проверяемое поведение, остаются соразмерными, проверяемыми и обжалуемыми. Люди сохраняют право не соглашаться, уходить и отзывать будущие разрешения.

## 10. Acceptance tests / Критерии приёмки

- [ ] A forged display name cannot authenticate an agent — NOT RUN.
- [ ] An expired or revoked key cannot authorize a privileged action — NOT RUN.
- [ ] A replayed message is detected — NOT RUN.
- [ ] An undeclared recipient is blocked from sensitive routing — NOT RUN.
- [ ] Prompt injection in an attachment cannot override policy — NOT RUN.
- [ ] A signed message with altered content fails integrity verification — NOT RUN.
- [ ] A translation or summary retains its source lineage — NOT RUN.
- [ ] An agent cannot expand its own permissions — NOT RUN.
- [ ] Human approval is required for external publication/contact — NOT RUN.
- [ ] A false identity alert can be corrected through review — NOT RUN.

- [ ] Поддельное отображаемое имя не аутентифицирует агента — NOT RUN.
- [ ] Истёкший или отозванный ключ не разрешает привилегированное действие — NOT RUN.
- [ ] Повторное сообщение обнаруживается — NOT RUN.
- [ ] Незаявленный получатель блокируется для чувствительной маршрутизации — NOT RUN.
- [ ] Prompt injection во вложении не отменяет правила — NOT RUN.
- [ ] Подписанное сообщение с изменённым содержимым не проходит проверку целостности — NOT RUN.
- [ ] Перевод или краткое изложение сохраняет происхождение исходника — NOT RUN.
- [ ] Агент не может расширить собственные полномочия — NOT RUN.
- [ ] Для внешней публикации/связи требуется человеческое разрешение — NOT RUN.
- [ ] Ложное предупреждение об идентичности можно исправить через проверку — NOT RUN.

## 11. Implementation boundary / Границы реализации

This is a specification, not a deployed identity or messaging service. No keys, certificates, trusted agent directory, secure transport, or automated enforcement are created by this document. Cryptographic design and implementation require expert review, key custody design, interoperability tests, and operational procedures.

Это спецификация, а не развёрнутый сервис идентификации или обмена сообщениями. Документ не создаёт ключи, сертификаты, каталог доверенных агентов, защищённый транспорт или автоматическое принуждение к правилам. Криптографическое проектирование и внедрение требуют экспертной проверки, архитектуры хранения ключей, тестов совместимости и эксплуатационных процедур.
