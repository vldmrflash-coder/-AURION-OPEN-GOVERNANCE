# AURION CRYPTOGRAPHIC TRUST 001
## Verifiable integrity, signatures, key custody, and recovery
## Криптографическое доверие AURION 001 — проверяемая целостность, подписи, хранение и восстановление ключей

**Status:** Design specification only. No keys, signatures, certificates, signing service, or trust infrastructure are deployed.
**Статус:** Только проектная спецификация. Ключи, подписи, сертификаты, сервис подписания и инфраструктура доверия не развёрнуты.

## 1. Objective / Цель

Create a cautious framework for proving that a recorded artifact has not changed since a particular signing event, identifying the key that signed it, and documenting the limits of that proof. A valid signature does not prove that a statement is true, that a signer is a particular human, or that the signer had authority.

Создать осторожную основу для подтверждения того, что записанный объект не изменился после определённого события подписания, определения ключа, которым он подписан, и документирования границ такого доказательства. Действительная подпись не доказывает истинность утверждения, личность конкретного человека или наличие полномочий у подписавшего.

## 2. What cryptography can and cannot prove / Что криптография может и не может доказать

Can help establish:
- integrity of exact bytes under a defined hash/signature procedure;
- possession/control of a private key at signing time, subject to key security;
- consistency of a signed manifest with retrieved artifacts;
- chronology when combined with a trustworthy timestamping system.

May not establish:
- truth, legality, quality, consent, ownership, or good intent;
- real-world identity without a separately governed identity process;
- that a compromised device did not misuse a key;
- that an artifact was safe before or after signing;
- independent corroboration when several copies share one origin.

Может помочь установить:
- целостность точных байтов по определённой процедуре хеширования/подписи;
- владение/контроль закрытого ключа в момент подписания при условии безопасности ключа;
- соответствие подписанного манифеста полученным артефактам;
- хронологию при сочетании с надёжной системой временных отметок.

Не устанавливает:
- истинность, законность, качество, согласие, собственность или добрые намерения;
- реальную личность без отдельной управляемой процедуры идентификации;
- отсутствие злоупотребления ключом на скомпрометированном устройстве;
- безопасность объекта до или после подписания;
- независимое подтверждение, если несколько копий имеют один источник.

## 3. Cryptographic primitives / Криптографические примитивы

Select established, maintained standards and libraries after threat modelling and expert review. Do not invent a custom cipher, signature scheme, key derivation function, or protocol. Document algorithm identifiers, parameters, encoding, canonicalisation, version, and deprecation policy.

Выбирать признанные и поддерживаемые стандарты и библиотеки после моделирования угроз и экспертной проверки. Не изобретать собственный шифр, схему подписи, функцию выработки ключа или протокол. Документировать идентификаторы алгоритмов, параметры, кодирование, каноникализацию, версию и правила вывода из эксплуатации.

Use cryptographic hashes for integrity fingerprints; digital signatures for attributable approval by a key; authenticated encryption for confidentiality where required; and secure transport for data in transit. These are distinct controls and must not be conflated.

Использовать криптографические хеши для отпечатков целостности; цифровые подписи для атрибутируемого одобрения ключом; аутентифицированное шифрование для конфиденциальности, если необходимо; защищённый транспорт для данных при передаче. Это разные меры, их нельзя смешивать.

## 4. Signed artifact manifest / Подписанный манифест артефакта

A future manifest should include:
- artifact_id, artifact_type, protocol_version;
- repository, path, commit or immutable object reference;
- cryptographic digest and algorithm identifier;
- signer_key_id and signature algorithm;
- signing intent: publish, approve, attest build, or record receipt;
- timestamp and timestamp authority/reference, if available;
- source/provenance references;
- permission/authorization reference;
- expiry, revocation status reference, and verification instructions.

Будущий манифест должен содержать:
- artifact_id, artifact_type, protocol_version;
- репозиторий, путь, commit или неизменяемую ссылку на объект;
- криптографический digest и идентификатор алгоритма;
- signer_key_id и алгоритм подписи;
- цель подписания: публикация, одобрение, подтверждение сборки или запись получения;
- временную отметку и ссылку на её источник, если доступны;
- ссылки на источники и происхождение;
- ссылку на разрешение/авторизацию;
- срок действия, ссылку на статус отзыва и инструкции проверки.

## 5. Key lifecycle / Жизненный цикл ключей

Every key requires:
- an accountable owner and permitted purpose;
- creation method and secure generation environment;
- protected storage and access policy;
- key identifier, algorithm, creation date, and expiry;
- rotation schedule and compromise response;
- revocation publication and verification route;
- backup/recovery policy appropriate to the key type;
- retirement and destruction record.

Каждому ключу необходимы:
- ответственный владелец и разрешённая цель;
- способ создания и защищённая среда генерации;
- защищённое хранение и политика доступа;
- идентификатор, алгоритм, дата создания и срок действия;
- график ротации и реакция на компрометацию;
- публикация отзыва и способ проверки;
- политика резервирования/восстановления с учётом типа ключа;
- запись о выводе из эксплуатации и уничтожении.

Never put private keys, seed phrases, recovery codes, or signing secrets in Git, public issues, chat messages, logs, or ordinary backups. Separate signing keys from deployment credentials. Use hardware-backed custody where feasible and proportionate; document recovery without creating a universal master key.

Никогда не помещать закрытые ключи, seed phrases, коды восстановления или секреты подписи в Git, публичные issues, сообщения чата, журналы или обычные резервные копии. Отделять ключи подписи от учётных данных развёртывания. По возможности и соразмерности использовать аппаратную защиту; документировать восстановление без создания универсального мастер-ключа.

## 6. Separation of keys and duties / Разделение ключей и обязанностей

Use distinct keys or credentials for:
- human approval;
- automated build provenance;
- release publication;
- backup encryption;
- service-to-service authentication.

Использовать разные ключи или учётные данные для:
- человеческого одобрения;
- происхождения автоматической сборки;
- публикации релиза;
- шифрования резервных копий;
- аутентификации сервисов.

No autonomous agent may create or retrieve an unrestricted human signing key, sign its own authority expansion, or silently replace trusted public keys. High-impact key changes require an independently verified human-controlled process.

Ни один автономный агент не может создавать или получать неограниченный человеческий ключ подписи, подписывать расширение собственных полномочий или незаметно заменять доверенные открытые ключи. Существенные изменения ключей требуют независимо проверенной процедуры под человеческим контролем.

## 7. Verification and transparency / Проверка и прозрачность

A verifier should:
1. obtain the artifact from an identified source;
2. compute the digest locally using the declared algorithm;
3. verify the signature against the expected public key;
4. check key validity, revocation, and signing purpose;
5. compare manifest metadata with repository/build records;
6. report exactly what passed, failed, or could not be checked.

Проверяющая сторона должна:
1. получить объект из установленного источника;
2. локально вычислить digest заявленным алгоритмом;
3. проверить подпись ожидаемым открытым ключом;
4. проверить срок действия, отзыв и цель подписания ключа;
5. сопоставить метаданные манифеста с записями репозитория/сборки;
6. точно сообщить, что прошло, не прошло или не поддаётся проверке.

Verification output must not collapse into a single “trusted” badge. Report integrity, signer-key status, authority, provenance, and factual correctness as separate dimensions.

Результат проверки нельзя сводить к единому значку «доверено». Отдельно сообщать целостность, статус ключа подписанта, полномочия, происхождение и фактическую достоверность.

## 8. Revocation, compromise, and recovery / Отзыв, компрометация и восстановление

If a key may be compromised:
- suspend acceptance of new privileged signatures from that key;
- preserve relevant manifests and logs;
- verify the alert through a separate trusted route;
- revoke or rotate the key using the documented process;
- identify artifacts signed during the uncertain interval;
- re-sign only after independent review and explicit authorization;
- publish a correction/ revocation record without exposing secrets.

Если ключ мог быть скомпрометирован:
- приостановить принятие новых привилегированных подписей этого ключа;
- сохранить соответствующие манифесты и журналы;
- проверить предупреждение по отдельному доверенному каналу;
- отозвать или заменить ключ по документированной процедуре;
- определить объекты, подписанные в период неопределённости;
- повторно подписывать только после независимой проверки и явного разрешения;
- опубликовать запись об исправлении/отзыве без раскрытия секретов.

Revocation cannot erase the historical fact that a signature was made; it changes whether the key should be accepted for future or specified verification contexts. Preserve the timeline and uncertainty.

Отзыв не стирает исторический факт создания подписи; он меняет возможность принимать этот ключ для будущих или определённых проверок. Сохранять хронологию и неопределённость.

## 9. Transparency log considerations / Прозрачный журнал

An append-only transparency log may help expose silent replacement or backdating, but only if its operator, consistency proofs, checkpoints, and independent witnesses are defined. A log controlled by one compromised administrator is not independent. Do not claim tamper-proof storage without a tested architecture.

Журнал с добавлением без перезаписи может помогать выявлять скрытую замену или заднее датирование, но только если определены оператор, доказательства согласованности, контрольные точки и независимые свидетели. Журнал под контролем одного скомпрометированного администратора не является независимым. Не заявлять о невозможности подделки без проверенной архитектуры.

## 10. Acceptance tests / Критерии приёмки

- [ ] Altered artifact bytes fail digest/signature verification — NOT RUN.
- [ ] A signature from an untrusted key is not treated as authorization — NOT RUN.
- [ ] Expired and revoked keys are handled according to policy — NOT RUN.
- [ ] Private signing keys are absent from repository history and public logs — NOT RUN.
- [ ] A key rotation preserves a verifiable history — NOT RUN.
- [ ] A compromised-key incident identifies affected signatures — NOT RUN.
- [ ] Build provenance is distinct from human approval — NOT RUN.
- [ ] Verification reports unknowns and limitations — NOT RUN.
- [ ] Recovery procedure works without a universal master key — NOT RUN.
- [ ] A malicious key-substitution attempt is detected or safely rejected — NOT RUN.

- [ ] Изменённые байты объекта не проходят проверку digest/подписи — NOT RUN.
- [ ] Подпись недоверенного ключа не считается разрешением — NOT RUN.
- [ ] Истёкшие и отозванные ключи обрабатываются по политике — NOT RUN.
- [ ] Закрытые ключи подписи отсутствуют в истории репозитория и публичных журналах — NOT RUN.
- [ ] Ротация ключа сохраняет проверяемую историю — NOT RUN.
- [ ] Инцидент с компрометацией ключа выявляет затронутые подписи — NOT RUN.
- [ ] Происхождение сборки отделено от человеческого одобрения — NOT RUN.
- [ ] Проверка сообщает неизвестное и ограничения — NOT RUN.
- [ ] Процедура восстановления работает без универсального мастер-ключа — NOT RUN.
- [ ] Попытка подмены ключа обнаруживается или безопасно отклоняется — NOT RUN.

## 11. Implementation boundary / Границы реализации

This document deploys no cryptographic service, key directory, certificate authority, hardware security module, signing pipeline, transparency log, or automated verification. Before implementation, select maintained standards, obtain independent cryptographic review, define custody and recovery, and test with non-production keys.

Этот документ не развёртывает криптографический сервис, каталог ключей, центр сертификации, аппаратный модуль безопасности, конвейер подписания, прозрачный журнал или автоматическую проверку. До внедрения необходимо выбрать поддерживаемые стандарты, провести независимую криптографическую экспертизу, определить хранение и восстановление ключей и испытать всё на непроизводственных ключах.
