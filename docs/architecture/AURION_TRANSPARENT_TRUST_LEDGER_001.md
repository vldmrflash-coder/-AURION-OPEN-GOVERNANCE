# AURION TRANSPARENT TRUST LEDGER 001

**Проверяемые записи о ресурсах, решениях, разрешениях и общественной подотчётности**  
**Verifiable records for resources, decisions, permissions, and public accountability**

- Document ID: AURION-TTL-001
- Version: 1.0 — technical and governance proposal
- Status: Draft; no blockchain network, token, wallet, smart contract, or financial service is deployed by this document.
- Relationship: Companion to AURION TRUST & HUMANITARIAN ACCOUNTABILITY 001.
- Design constraint: privacy-first, low-cost, open standards, human-controlled, reversible where legally required.

---

## ЧАСТЬ I — РУССКАЯ ВЕРСИЯ

## 1. Цель

AURION TRANSPARENT TRUST LEDGER 001 описывает систему криптографически проверяемых записей, позволяющую обнаруживать незаметную подмену истории:

- поступлений и передачи ресурсов;
- решений о распределении помощи;
- полномочий и изменений ролей;
- раскрытия конфликтов интересов;
- проверок и исправлений;
- подтверждений выполнения задач;
- версий документов и правил.

**Задача — не сделать людей зависимыми от блокчейна, а сделать власть и движение ресурсов проверяемыми.**

Блокчейн — один из возможных инструментов. Если та же цель достигается проще и безопаснее подписанным журналом, открытым репозиторием, независимыми резервными копиями и криптографическими контрольными суммами, AURION должен предпочесть более простое решение.

## 2. Что блокчейн может и чего не может

Блокчейн / распределённый реестр может обеспечить распределённые копии журнала, обнаружение задним числом внесённых изменений, криптографическое связывание записей, подтверждение времени публикации, согласованный порядок записей и независимую проверку целостности опубликованных данных.

Он сам по себе не доказывает, что исходная запись правдива, пожертвование действительно поступило, получатель реально получил ресурс, решение было справедливым, участники не вступили в сговор, ключи не были украдены, код смарт-контракта не содержит ошибок или организация соблюдает закон.

**Неизменяемость записи не равна истинности её содержания.**

## 3. Архитектура: гибридная, а не тотальная публичность

Рекомендуемая модель — четыре слоя.

### Слой A. Приватные рабочие данные

Защищённая база или зашифрованное хранилище содержит счета, подтверждения, договоры, персональные данные, обращения и внутренние материалы. Доступ предоставляется только уполномоченным людям по принципу минимально необходимых прав. Персональные данные получателей помощи не записываются в публичный блокчейн.

### Слой B. Публичный реестр доказательств

В публичной части размещаются только безопасные минимальные сведения: случайный идентификатор события, тип события, дата или временной интервал, сумма и валюта при законности и безопасности раскрытия, категория ресурса, допустимый псевдонимизированный идентификатор контрагента, криптографический хеш подтверждающего документа, хеш предыдущей записи, подписи уполномоченных лиц, ссылка на публичный отчёт.

Не публикуются имена, адреса, номера документов, банковские реквизиты получателей, сведения о здоровье, точное местоположение уязвимых людей, частная переписка или секреты доступа.

### Слой C. Независимые копии и проверка

Журнал периодически экспортируется в открытом формате и сохраняется несколькими независимыми участниками или хранилищами. Публикуются контрольные суммы и инструкции проверки. Ни один оператор не должен быть единственным хранителем истории. Проверяющие должны иметь возможность проверить экспорт самостоятельно.

### Слой D. Публичная панель отчётности

Пользователь видит сводки поступлений, распределения, нераспределённых остатков, обязательств, решений, проверок и открытых вопросов. Панель не показывает личность получателя, если это не требуется законом и не основано на отдельном безопасном согласии.

## 4. Типы событий в журнале

Каждое событие получает уникальный ID, временную метку, тип, автора записи, полномочие автора, ссылку на основание, хеш доказательства и статус проверки.

| Код | Событие |
|---|---|
| FUNDS_RECEIVED | Поступление средств |
| IN_KIND_RECEIVED | Получение вещей или оборудования |
| RESOURCE_ALLOCATED | Утверждение распределения ресурса |
| RESOURCE_TRANSFERRED | Передача ресурса |
| EXPENSE_RECORDED | Регистрация расхода |
| GRANT_DECIDED | Решение о гранте |
| CONFLICT_DISCLOSED | Раскрытие конфликта интересов |
| RECUSAL_RECORDED | Отвод заинтересованного лица |
| ROLE_GRANTED | Предоставление полномочия |
| ROLE_REVOKED | Отзыв полномочия |
| AUDIT_PUBLISHED | Публикация проверки |
| COMPLAINT_OPENED | Регистрация обращения |
| CORRECTION_APPENDED | Исправление или дополнение записи |
| POLICY_VERSIONED | Новая версия правила |
| TASK_VERIFIED | Подтверждение выполненной задачи |

Запись о поступлении средств не считается подтверждением только потому, что оператор её создал. Требуется независимое подтверждение, сверка с выпиской или иной допустимый документ.

## 5. Исправления вместо стирания истории

Ошибочная запись не переписывается незаметно. Добавляется новая запись CORRECTION_APPENDED с объяснением. Предыдущая запись помечается как superseded или disputed. Чувствительный исходный документ удаляется или ограничивается в соответствии с законом и политикой хранения.

Хеш документа тоже может оставаться персональными данными или позволять связывание сведений в определённых обстоятельствах. Поэтому хеши, временные метки и псевдонимы требуют оценки риска.

## 6. Подписи и разделение полномочий

Критические события требуют нескольких независимых подтверждений:

- обычная запись — уполномоченный оператор;
- подтверждение поступления или расхода — оператор и отдельный проверяющий;
- изменение полномочий — установленный коллегиальный орган;
- крупное распределение ресурса — не менее двух независимых уполномоченных лиц;
- изменение правил реестра — публичная версия предложения, период обсуждения и утверждение по заранее установленной процедуре;
- экстренная приостановка — ограниченная по сроку мера с последующим независимым рассмотрением.

Пороговые суммы и конкретные роли не зашиваются в код навсегда: они публикуются как версионируемая политика.

## 7. Смарт-контракты: только там, где они оправданы

Смарт-контракт может автоматизировать узкую проверяемую процедуру: наличие двух подписей, соблюдение лимита полномочий, формальные условия исполнения, публикацию контрольной суммы отчёта или фиксацию версии утверждённого правила.

Смарт-контракт не должен самостоятельно оценивать человеческую нуждаемость, моральную ценность заявителя, его убеждения, политические взгляды или право на помощь.

Не следует начинать с токена, собственной криптовалюты, NFT, инвестиционной модели или автоматического сбора пожертвований. Это создаёт дополнительные риски, расходы и правовые обязанности, не нужные для базовой подотчётности.

Любой контракт до запуска требует независимого анализа кода, моделирования угроз, тестирования, понятного механизма аварийной остановки и документированной процедуры обновления.

## 8. Управление сетью и защита от захвата

Распределённость узлов сама по себе не гарантирует независимость. Если все узлы принадлежат одной организации или контролируются одной группой, децентрализация номинальна.

Возможные участники: узел AURION, независимый общественный наблюдатель, партнёрская организация, независимый аудитор и публичный читатель. Правила допуска и исключения узлов должны быть опубликованы. Ни донор, ни основатель, ни оператор инфраструктуры не должны единолично менять правила консенсуса или удалять неудобные записи.

Если независимых операторов пока нет, система честно называется **подписанным журналом с резервными копиями**, а не децентрализованным блокчейном.

## 9. Приватность и GDPR

**Никаких персональных данных получателей помощи в публичной неизменяемой цепочке.**

До любой реальной реализации необходимы определение контролёра и обработчиков данных, описание целей и правовых оснований, оценка необходимости и соразмерности, минимизация данных, сроки хранения и удаления, управление доступом и ключами, процедура реализации прав субъектов данных, оценка необходимости DPIA, анализ международной передачи данных и распределения ответственности между операторами.

Для доказательства целостности предпочтительнее хранить на цепочке хеши или корни Merkle, а исходные документы — отдельно, зашифрованно и с ограниченным сроком хранения. Хеширование не гарантирует автоматического исключения данных из-под GDPR: возможность идентификации и связывания должна оцениваться отдельно.

## 10. Угрозы и ограничения

| Угроза | Защита |
|---|---|
| Ложная исходная запись | Независимые подтверждения и проверка первичных документов |
| Сговор операторов | Разделение ролей, независимые узлы, внешний аудит |
| Кража ключа | Аппаратная защита, отзыв ключей, ротация и восстановление |
| Ошибка смарт-контракта | Аудит, тестовая сеть, ограниченные полномочия, аварийная остановка |
| Публикация личных данных | Не помещать персональные данные в публичную цепочку |
| Потеря доступа | Резервное восстановление с участием нескольких доверенных лиц |
| Скрытая централизация | Публичный список операторов, контроль полномочий и независимые копии |
| Подмена результата | Отдельная проверка с минимизацией данных |
| Злоупотребление администратором | Журнал админ-действий и независимая проверка |
| Сбой сети | Экспортируемые подписанные резервные журналы |

## 11. Поэтапное внедрение без бюджета

AURION не должен покупать токен, сервер или блокчейн-инфраструктуру ради красивого названия.

- **Этап 0 — спецификация:** определить схему событий, роли, доступ, исправления, угрозы и правовые основания. Не собирать деньги и не обрабатывать реальные данные получателей.
- **Этап 1 — подписанный журнал:** открытые текстовые/CSV/JSON записи, версионирование в Git, криптографические хеши и подписи. Только безопасные агрегированные сведения.
- **Этап 2 — независимые зеркала:** передавать подписанные снимки независимым добровольным наблюдателям; проверять совпадение копий.
- **Этап 3 — тестовая распределённая сеть:** только при наличии нескольких независимых операторов и реальной потребности; без реальных пожертвований и персональных данных.
- **Этап 4 — ограниченный пилот:** после юридической оценки, независимого аудита архитектуры, тестирования восстановления, защиты ключей, жалоб и удаления персональных данных.
- **Этап 5 — решение о необходимости:** сравнить блокчейн с подписанным журналом и независимыми архивными копиями. Если блокчейн не даёт соразмерной дополнительной ценности, не внедрять его.

## 12. Минимальный формат публичной записи

Пример схемы, не содержащей личных данных:

\`\`\`json
{
  "event_id": "random-public-id",
  "event_type": "EXPENSE_RECORDED",
  "recorded_at": "2026-12-19T00:00:00Z",
  "amount": "0.00",
  "currency": "EUR",
  "category": "public-documentation",
  "authority_role": "two-person-approved",
  "evidence_hash": "sha256:...",
  "previous_record_hash": "sha256:...",
  "verification_status": "pending",
  "policy_version": "AURION-THA-001-v1.0"
}
\`\`\`

Это только пример структуры. Он не означает, что AURION уже ведёт такой журнал, принимает средства или проверяет транзакции.

## 13. Критерии готовности

До заявления о готовности должны быть выполнены и документированы проверки: отсутствие персональных данных в публичной схеме; опубликованные роли и отзыв ключей; воспроизводимая независимая проверка целостности; невозможность незаметной замены записей; формальные статусы исправлений и споров; успешное восстановление после потери ключа; проверка сговора операторов; независимая оценка угроз и правовых рисков; реализация прав субъектов данных и сроков хранения; отсутствие скрытого одностороннего контроля; отсутствие неподтверждённых заявлений о децентрализации.

Каждый тест имеет статус NOT RUN, PASS, FAIL или BLOCKED. До фактического тестирования — **NOT RUN**.

## 14. Итоговый принцип

**Публичный реестр должен делать решения проверяемыми, а не делать людей публичными.**

**Криптография должна защищать доказательства, а не заменять доказательства.**

**Децентрализация должна распределять проверку и ответственность, а не маскировать власть владельца инфраструктуры.**

---

## PART II — ENGLISH VERSION

## 1. Purpose

AURION TRANSPARENT TRUST LEDGER 001 describes cryptographically verifiable records that make silent alteration of history detectable: resource receipts and transfers, allocation decisions, authority changes, conflict disclosures, reviews, corrections, task verification, and policy versions.

**The goal is not to make people dependent on blockchain. It is to make power and resource flows verifiable.**

Blockchain is one possible tool. If the same goal can be achieved more simply and safely with a signed log, an open repository, independent backups, and cryptographic checksums, AURION should prefer the simpler solution.

## 2. Capabilities and limits

A distributed ledger may provide replicated records, detection of retrospective alteration, cryptographic linking, proof of publication time, consistent ordering under defined rules, and independent integrity verification.

It does not prove that an original entry is true, that funds were received, that a recipient received a resource, that a decision was fair, that participants did not collude, that keys were not stolen, that smart-contract code is correct, or that an organisation complies with law.

**An immutable record is not the same as a truthful record.**

## 3. Four-layer architecture

**Layer A — Private operational data.** Encrypted storage for invoices, confirmations, contracts, personal data, complaints, and internal records. Access is limited. Recipient personal data is never written to a public chain.

**Layer B — Public evidence ledger.** Only safe minimum metadata: random event ID, event type, date or time interval, amount and currency where lawful and safe, resource category, permissible pseudonymous counterparty ID, evidence hash, previous-record hash, authorised signatures, and public-report link.

Never publish names, addresses, identity numbers, recipient bank details, health information, precise locations of vulnerable people, private correspondence, or access secrets.

**Layer C — Independent copies.** Periodic open-format exports stored by multiple independent participants. Publish checksums and reproducible verification instructions. No single operator is the sole custodian.

**Layer D — Public accountability dashboard.** Summaries of receipts, allocations, unallocated balances, liabilities, decisions, reviews, and open questions, without identifying recipients.

## 4. Event types

| Code | Event |
|---|---|
| FUNDS_RECEIVED | Funds received |
| IN_KIND_RECEIVED | Goods or equipment received |
| RESOURCE_ALLOCATED | Resource allocation approved |
| RESOURCE_TRANSFERRED | Resource transferred |
| EXPENSE_RECORDED | Expense recorded |
| GRANT_DECIDED | Grant decision |
| CONFLICT_DISCLOSED | Conflict disclosed |
| RECUSAL_RECORDED | Recusal recorded |
| ROLE_GRANTED | Authority granted |
| ROLE_REVOKED | Authority revoked |
| AUDIT_PUBLISHED | Review published |
| COMPLAINT_OPENED | Complaint registered |
| CORRECTION_APPENDED | Correction added |
| POLICY_VERSIONED | Policy version changed |
| TASK_VERIFIED | Task verified |

A FUNDS_RECEIVED record is not proof by itself. Independent confirmation or reconciliation with a reliable source is required.

## 5. Corrections and signatures

Past entries are not silently rewritten. A correction is appended, the earlier entry is marked superseded or disputed, and sensitive source documents are deleted or access-restricted as required by law. Hashes and pseudonyms may themselves create privacy risks and must be assessed.

Critical events require separation of duties: an operator and a separate reviewer for receipts and expenses; a collegial body for authority changes; at least two independent authorised people for major allocations; and a public proposal and defined approval process for rule changes.

## 6. Smart contracts

Smart contracts may enforce narrow formal conditions such as required signatures, authority limits, or publication of report checksums. They must not decide human worth, beliefs, political views, or eligibility for assistance.

Do not begin with a token, cryptocurrency, NFT, investment scheme, or automated fundraising. Any later contract requires independent code review, threat modelling, testing, an emergency stop, and a documented upgrade process.

## 7. Network governance

Distributed nodes do not guarantee independence if one group controls them all. Publish operator admission and removal rules. No donor, founder, or infrastructure operator may unilaterally change consensus rules or remove inconvenient records.

Until multiple independent operators exist, call the system a **signed log with backups**, not a decentralised blockchain.

## 8. GDPR and privacy

**No recipient personal data on a public immutable chain.**

Before implementation, define controller and processor roles, purposes and legal bases, necessity and proportionality, data minimisation, retention and deletion, access and key management, data-subject rights, DPIA requirements, and international-transfer responsibilities.

Hashes or Merkle roots may be used for integrity proofs, while source documents remain separately encrypted. Hashing does not automatically remove information from GDPR scope.

## 9. Threat model

| Threat | Safeguard |
|---|---|
| False original entry | Independent evidence |
| Operator collusion | Separation of duties and external review |
| Stolen key | Protection, revocation, rotation, recovery |
| Contract defect | Audit, testing, limited powers, emergency stop |
| Personal-data exposure | No personal data on public chain |
| Lost access | Multi-person recovery |
| Hidden centralisation | Public operator list and independent mirrors |
| Falsified outcome | Separate verification with data minimisation |
| Administrator abuse | Admin log and independent review |
| Network outage | Exportable signed backups |

## 10. Phased implementation

0. Specify the schema, roles, permissions, corrections, threat model, and legal basis. No real funds or recipient data.
1. Start with signed JSON/CSV/text records, Git versioning, hashes, and authorised signatures.
2. Add independent mirrors and reproducible verification.
3. Test a distributed network only when multiple independent operators and a real need exist.
4. Pilot only after legal review, independent security audit, key-recovery tests, and privacy controls.
5. Compare blockchain with a signed transparency log and independent archives. If blockchain adds no proportionate value, do not deploy it.

## 11. Readiness

Readiness requires a privacy-safe schema, published roles and key-revocation procedures, independent reproducible integrity checks, append-only corrections, successful key-recovery tests, operator-collusion tests, independent legal and security review, data-subject rights, and no hidden unilateral control.

Test statuses: NOT RUN, PASS, FAIL, BLOCKED. Until performed, tests remain **NOT RUN**.

## 12. Final principles

**A public ledger must make decisions verifiable, not make people public.**

**Cryptography must protect evidence, not replace evidence.**

**Decentralisation must distribute verification and accountability, not conceal the power of an infrastructure owner.**

---

## Research and compliance references

1. European Data Protection Board, Guidelines 02/2025 on processing of personal data through blockchain technologies, final version, adopted 7 July 2026: https://www.edpb.europa.eu/documents/guideline/guidelines-022025-on-processing-of-personal-data-through-blockchain_en
2. EDPB guidelines PDF, including recommendations on data minimisation, data-subject rights, and DPIA: https://www.edpb.europa.eu/system/files/2026-07/edpb_guidelines_202502_blockchain_v2_en.pdf

**Compliance note:** EDPB guidance stresses that blockchain is not exempt from GDPR, that personal data should generally not be stored on-chain where this conflicts with data-protection principles, and that organisations should assess architecture, responsibilities, data minimisation, retention, and data-subject rights before implementation. This document is a technical proposal, not legal advice or proof of compliance.
