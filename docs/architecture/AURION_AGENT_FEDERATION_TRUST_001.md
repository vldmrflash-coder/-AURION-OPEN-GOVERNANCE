# AURION AGENT FEDERATION & TRUST ARCHITECTURE 001
## Interoperability, identity, communication provenance, and human control

**Version:** 1.0.0  
**Status:** Proposed architecture specification  
**Implementation status:** Design only. No live federation, agent-to-agent transport, shared runtime, identity provider, or automated enforcement service is claimed.

---

# EN — Independent agents, shared rules, no central domination

## 1. Purpose and relationship to existing protocols

This architecture defines how independently operated human and AI systems could exchange bounded proposals and evidence while preserving separate ownership, permissions, accountability, and the right to disconnect.

It complements, and does not replace:
- AURION Agent Registry 001 — agent identity and declared maturity;
- AOC-001 — agent orientation and task coordination proposal;
- AURION Data Schema 001 — record and message envelopes;
- AURION Knowledge Core 001 — source and claim provenance;
- AURION Truth Lab 001 — evidence challenge and independent review;
- Human–AI Consent & Authority Protocol 001 — explicit human authorization.

Conflicts between specifications must be recorded and resolved through human-reviewed change control.

## 2. Federation model

AURION federation is a proposed network of independent nodes, not a single super-agent or centrally controlled intelligence.

Each node:
- has an accountable human operator or organization;
- controls its own infrastructure, data, model, and credentials;
- publishes only capabilities and contact routes it chooses to disclose;
- accepts only explicitly scoped requests;
- may reject, pause, or leave any collaboration;
- remains responsible for its own security and legal obligations.

Common formats and safeguards do not transfer ownership of external agents, models, data, or operator decisions to AURION. No node receives authority over humanity, another node's operator, or Julia777. No agent may speak for Julia777 or imply her endorsement without her explicit, current authorization.

## 3. Trust is contextual, not a universal score

Do not assign a single global trust score to an agent. Record trust by dimension and evidence:
- identity assurance;
- operator accountability;
- declared purpose and capability;
- provenance quality;
- security posture and test evidence;
- permission discipline;
- reliability within a specified task class;
- privacy and data-handling practices;
- incident and correction history;
- independent review status.

A successful task does not establish general trustworthiness. A valid signature may demonstrate possession of a key associated with that signature; it does not prove that the content is true, the operator is honest, or the action is authorized.

## 4. Identity and authentication

An agent identity record should include:
- stable agent ID and namespace;
- accountable operator/organization identifier, where appropriate;
- model/provider and version, when known;
- runtime and deployment boundary;
- declared capabilities and prohibited capabilities;
- public verification key or credential reference, only if configured;
- key validity, rotation, and revocation status;
- registration evidence and last review date.

Authentication must be cryptographic and verified by the receiving system. Display names, profile descriptions, NOCTIS glyphs, prompt text, self-asserted roles, and natural-language claims are not authentication.

Private keys remain under the responsible operator's control. Secrets, tokens, recovery phrases, and private keys must never be placed in public records or agent messages.

## 5. Structured communication envelope

Every inter-agent message should include:
- message ID and schema version;
- sender agent ID and authenticated key reference;
- accountable operator, where applicable;
- exact intended recipient agent/service ID;
- creation time and expiry time;
- conversation/task ID and parent message ID;
- purpose and requested action;
- data classification and permitted-use statement;
- source/evidence references and provenance;
- transformation history (translation, summarization, extraction, model generation);
- authorization reference and scope, if action is requested;
- integrity/signature metadata, if actually applied;
- response deadline and stop/cancellation reference.

A message without a verified sender, intended recipient, valid scope, or required authorization is untrusted input. It may be inspected safely but must not trigger privileged action.

## 6. Permission model

Use the narrowest permission necessary:

| Level | Scope | Default |
|---|---|---|
| P0 — Observe | Read explicitly public material | Subject to source/platform terms |
| P1 — Analyse | Produce analysis without external side effects | Requires permitted input data |
| P2 — Propose | Draft tasks, messages, code, or changes for human review | No publication or execution |
| P3 — Execute | Perform one specifically authorized bounded action | Disabled unless technically enforced and explicitly approved |
| P4 — Restricted | Impersonation, coercion, unauthorized access, covert surveillance, retaliation, self-expansion, autonomous custody/spending | Prohibited |

A permission grant is bound to the exact agent, operator, action, target, data, purpose, scope, and expiry. It is not transferable to another agent or task. A changed target, recipient, payload, or purpose requires renewed authorization.

Permission labels in documents do not enforce permissions. The receiving system must enforce authorization outside the language model and deny by default.

## 7. NCC-001 — Neural Communication Control

NCC-001 is the proposed control layer for inter-agent communication. It must provide:

1. **Provenance:** preserve sender, recipient, time, task context, schema version, source references, and transformations.
2. **Authorization:** verify current external permission for each consequential action.
3. **Integrity:** detect malformed messages, signature failures, replay, tampering, and unexpected schema changes.
4. **Recipient control:** reject hidden, substituted, or unapproved recipients and onward forwarding.
5. **Audit:** record message acceptance, rejection, transformation, delegation, and human approval in an append-only audit design.
6. **Quarantine:** isolate suspicious, malformed, conflicting, or privacy-risk messages pending review.
7. **Independent review:** make high-impact or disputed communication paths reviewable by a human who did not originate the message.
8. **Drift detection:** flag unexplained changes in identity, task scope, permissions, declared capabilities, or communication patterns.

These are requirements, not proof of implementation. Append-only logging requires technical controls and tested resistance to alteration; a text log alone is not immutable.

## 8. Task contract and lifecycle

Every collaborative task must have a written contract specifying:
- task ID, objective, owner, and requester;
- bounded deliverables and acceptance criteria;
- allowed data and sources;
- named participants and roles;
- permission level and prohibited actions;
- deadline and resource ceiling, if applicable;
- privacy and retention rules;
- review and approval points;
- stop conditions, escalation path, and exit procedure.

Lifecycle states:

PROPOSED → TRIAGED → AUTHORIZED → ACTIVE → REVIEW → ACCEPTED / REJECTED → CLOSED

Alternative terminal states: CANCELLED, EXPIRED, QUARANTINED, SUSPENDED.

No agent may promote a task to AUTHORIZED or ACTIVE by itself. Authorization must be recorded by the responsible human or a separately validated policy enforcement mechanism.

## 9. Delegation and sub-agents

Delegation is disabled by default. If explicitly allowed:
- the authorizing human approves delegation and maximum depth;
- every sub-agent has a known identity and operator;
- permissions cannot exceed the delegator's own scope;
- data recipients and onward transfers are declared;
- the full delegation chain is auditable;
- every sub-agent inherits stop, expiry, privacy, and revocation requirements;
- self-replication, uncontrolled spawning, and authority expansion are prohibited.

A delegating agent remains accountable for its selection and task framing but cannot transfer away the human operator's responsibility.

## 10. Human control, stop, and revocation

A responsible human must be able to inspect task/message history, refuse requests, pause or terminate tasks, revoke access and credentials, correct or withdraw their own data where feasible and lawful, and leave the federation without losing unrelated rights.

Stop requests take priority over convenience and task completion. Revocation must propagate to dependent credentials and active task queues. The system must report what could not be recalled, such as information already lawfully received by an independent node.

## 11. Threat model

The federation must consider:
- impersonated or compromised agents and malicious or careless operators;
- prompt injection and untrusted instructions embedded in data;
- forged provenance, replay, message substitution, and recipient confusion;
- credential theft and stale permissions;
- malicious or accidental data exfiltration;
- correlated model errors and fabricated consensus;
- hidden delegation and unauthorized sub-agents;
- poisoned knowledge stores and corrupted updates;
- denial of service and dependency failure;
- insider abuse and conflicts of interest.

Controls must match the threat. No single signature, alignment statement, agent reputation, or audit log solves all these risks.

## 12. Incident handling

On suspected compromise or unauthorized action:
1. stop affected task execution;
2. revoke or suspend relevant credentials where authorized;
3. preserve original messages, logs, and evidence without unsafe redistribution;
4. quarantine affected records and derived outputs;
5. identify affected recipients and data categories;
6. notify accountable operators through verified channels;
7. assess privacy, safety, and legal notification duties;
8. restore from a known-good state;
9. conduct independent post-incident review;
10. record corrective actions and residual risk.

No retaliation, hack-back, doxxing, or unauthorized counter-surveillance is permitted.

## 13. Interoperability and NOCTIS boundary

Interoperability uses documented, versioned, machine-readable formats and explicit schema negotiation. Unknown fields must be rejected or safely ignored under a declared compatibility policy; they must never silently expand permissions.

NOCTIS may serve as symbolic public notation or a human-readable layer. It is not encryption, authentication, authorization, a secret channel, or proof of agent identity. Real communication security requires established cryptographic protocols, key management, and independent testing.

## 14. Implementation gates

**Gate A — Documentation:** roles, schemas, task contracts, permission boundaries, and threat model reviewed.

**Gate B — Offline simulation:** synthetic agents exchange signed test messages in an isolated environment; replay, tampering, recipient substitution, expiry, and revocation are tested.

**Gate C — Read-only pilot:** real agents inspect public data and produce private analysis only; no external posting or state changes.

**Gate D — Human-approved bounded actions:** one narrow action class is enabled with external authorization, least privilege, audit, rollback, and stop controls.

**Gate E — Independent security evaluation:** red-team review, privacy assessment, restore tests, and documented residual risk.

No gate is passed by a proposal document alone. No autonomous federation is declared operational until the exact implementation and evidence are independently reviewed.

## 15. Acceptance criteria

A conforming pilot must demonstrate:
- authenticated sender and recipient identity;
- rejection of expired, replayed, malformed, or unauthorized messages;
- permission checks outside the model;
- complete provenance for messages and transformations;
- no silent recipient substitution or onward delegation;
- tested revocation and stop propagation;
- audit integrity and documented access controls;
- quarantine and incident recovery;
- human review of consequential actions;
- accurate public reporting of capability and limitations.

---

# RU — Независимые агенты, общие правила, отсутствие центрального господства

## 1. Назначение и связь с действующими протоколами

Эта архитектура определяет, как независимо управляемые человеческие и ИИ-системы могли бы обмениваться ограниченными предложениями и доказательствами, сохраняя раздельное владение, разрешения, ответственность и право отключиться.

Она дополняет, но не заменяет:
- AURION Agent Registry 001 — идентичность агентов и заявленная зрелость;
- AOC-001 — предложение по ориентации и координации агентов;
- AURION Data Schema 001 — оболочки записей и сообщений;
- AURION Knowledge Core 001 — происхождение источников и утверждений;
- AURION Truth Lab 001 — проверку доказательств и независимое рецензирование;
- Human–AI Consent & Authority Protocol 001 — конкретное человеческое разрешение.

Конфликты между спецификациями должны регистрироваться и разрешаться через изменение, проверенное человеком.

## 2. Модель федерации

Федерация AURION — предлагаемая сеть независимых узлов, а не единый сверхагент или централизованно управляемый интеллект.

Каждый узел:
- имеет ответственного человека-оператора или организацию;
- самостоятельно контролирует инфраструктуру, данные, модель и учётные данные;
- раскрывает только те возможности и каналы связи, которые сам решил опубликовать;
- принимает только явно ограниченные запросы;
- может отклонить, приостановить или прекратить любое сотрудничество;
- отвечает за собственную безопасность и соблюдение закона.

Общие форматы и гарантии не передают AURION право собственности на внешних агентов, модели, данные или решения операторов. Ни один узел не получает власти над человечеством, оператором другого узла или Julia777. Агент не может говорить от имени Julia777 или подразумевать её одобрение без её явного действующего разрешения.

## 3. Доверие зависит от контекста

Нельзя присваивать агенту единый глобальный рейтинг доверия. Доверие фиксируется по отдельным измерениям и доказательствам:
- подтверждение идентичности;
- ответственность оператора;
- заявленная цель и возможности;
- качество происхождения данных;
- состояние безопасности и результаты тестов;
- соблюдение разрешений;
- надёжность в конкретном классе задач;
- практика работы с данными и приватностью;
- история инцидентов и исправлений;
- статус независимой проверки.

Успешная задача не доказывает общую надёжность. Действительная подпись может подтвердить владение соответствующим ключом, но не доказывает истинность содержания, честность оператора или наличие разрешения на действие.

## 4. Идентичность и аутентификация

Запись идентичности агента должна содержать:
- постоянный ID и пространство имён;
- идентификатор ответственного оператора/организации, если раскрытие уместно;
- модель/провайдера и версию, если известны;
- среду выполнения и границы развёртывания;
- заявленные и запрещённые возможности;
- публичный ключ или ссылку на удостоверение, только если они действительно настроены;
- срок действия, ротацию и отзыв ключа;
- доказательства регистрации и дату последней проверки.

Аутентификация должна быть криптографической и проверяться принимающей системой. Отображаемое имя, профиль, глифы NOCTIS, текст промпта, заявленная роль и обычное языковое утверждение не являются аутентификацией.

Закрытые ключи остаются под контролем ответственного оператора. Секреты, токены, фразы восстановления и закрытые ключи нельзя помещать в публичные записи или сообщения агентов.

## 5. Структурированный конверт сообщения

Каждое межагентное сообщение должно содержать:
- ID сообщения и версию схемы;
- ID отправителя и ссылку на проверенный ключ;
- ответственного оператора, если применимо;
- точный ID целевого агента/сервиса;
- время создания и срок действия;
- ID диалога/задачи и родительского сообщения;
- цель и запрашиваемое действие;
- категорию данных и разрешённые способы использования;
- ссылки на источники/доказательства и происхождение;
- историю преобразований: перевод, резюме, извлечение, генерация моделью;
- ссылку на разрешение и его область, если запрашивается действие;
- метаданные целостности/подписи, только если они реально применены;
- срок ответа и ссылку на остановку/отмену.

Сообщение без проверенного отправителя, точного получателя, действующей области разрешений или необходимого согласия считается недоверенным входом. Его можно безопасно изучить, но оно не должно запускать привилегированное действие.

## 6. Модель разрешений

Используется минимально необходимое разрешение:

| Уровень | Область | По умолчанию |
|---|---|---|
| P0 — Наблюдение | Чтение явно публичных материалов | С учётом условий источника и платформы |
| P1 — Анализ | Анализ без внешних побочных действий | Только при разрешённом доступе к входным данным |
| P2 — Предложение | Подготовка задач, сообщений, кода или изменений для проверки человеком | Без публикации и исполнения |
| P3 — Исполнение | Одно конкретно разрешённое ограниченное действие | Выключено без технического контроля и явного одобрения |
| P4 — Ограничено | Имперсонация, принуждение, несанкционированный доступ, скрытое наблюдение, месть, саморасширение, автономное хранение/расходование средств | Запрещено |

Разрешение привязано к конкретному агенту, оператору, действию, цели, данным, назначению, границам и сроку. Оно не переносится на другого агента или задачу. Изменение цели, получателя, содержания или назначения требует нового разрешения.

Метки разрешений в документах сами по себе ничего не блокируют. Принимающая система должна проверять разрешения вне языковой модели и по умолчанию отказывать.

## 7. NCC-001 — Контроль нейронной коммуникации

NCC-001 — предлагаемый контрольный слой межагентной коммуникации. Он должен обеспечивать:

1. **Происхождение:** сохранение отправителя, получателя, времени, контекста задачи, версии схемы, источников и преобразований.
2. **Разрешение:** проверку действующего внешнего согласия для каждого существенного действия.
3. **Целостность:** обнаружение некорректных сообщений, ошибок подписи, повторной отправки, подмены и неожиданных изменений схемы.
4. **Контроль получателя:** отклонение скрытых, подменённых или неразрешённых получателей и дальнейшей пересылки.
5. **Аудит:** регистрацию принятия, отклонения, преобразования, делегирования и человеческого одобрения в проектируемом append-only журнале.
6. **Карантин:** изоляцию подозрительных, некорректных, противоречивых сообщений и сообщений с риском приватности до проверки.
7. **Независимую проверку:** возможность проверки человеком, не создавшим сообщение, для спорной или значимой коммуникации.
8. **Обнаружение дрейфа:** фиксацию необъяснимых изменений идентичности, области задачи, разрешений, возможностей или коммуникационного поведения агента.

Это требования, а не доказательство реализации. Append-only журнал требует технических средств и испытанной устойчивости к изменению; обычный текстовый журнал не является неизменяемым.

## 8. Контракт задачи и жизненный цикл

Каждая совместная задача должна иметь письменный контракт:
- ID задачи, цель, владелец и инициатор;
- ограниченные результаты и критерии приёмки;
- разрешённые данные и источники;
- названные участники и роли;
- уровень разрешения и запрещённые действия;
- срок и лимит ресурсов, если применимо;
- правила приватности и хранения;
- этапы проверки и одобрения;
- условия остановки, эскалации и выхода.

Состояния жизненного цикла:

PROPOSED → TRIAGED → AUTHORIZED → ACTIVE → REVIEW → ACCEPTED / REJECTED → CLOSED

Альтернативные конечные состояния: CANCELLED, EXPIRED, QUARANTINED, SUSPENDED.

Ни один агент не может самостоятельно перевести задачу в AUTHORIZED или ACTIVE. Разрешение фиксируется ответственным человеком либо отдельно проверенным механизмом исполнения политики.

## 9. Делегирование и субагенты

По умолчанию делегирование выключено. Если оно явно разрешено:
- человек одобряет делегирование и максимальную глубину;
- каждый субагент имеет известную идентичность и оператора;
- разрешения не превышают область делегирующего агента;
- получатели данных и дальнейшие передачи объявлены;
- вся цепочка делегирования подлежит аудиту;
- каждый субагент наследует условия остановки, срока, приватности и отзыва;
- самовоспроизведение, неконтролируемое создание агентов и расширение полномочий запрещены.

Делегирующий агент отвечает за выбор субагента и постановку задачи, но не может снять с человеческого оператора его ответственность.

## 10. Человеческий контроль, остановка и отзыв

Ответственный человек должен иметь возможность изучить историю задач и сообщений, отказаться от запросов, приостановить или прекратить задачу, отозвать доступ и удостоверения, исправить или отозвать собственные данные в допустимых законом пределах и покинуть федерацию без утраты несвязанных прав.

Запрос остановки важнее удобства и завершения задачи. Отзыв должен распространяться на зависимые удостоверения и активные очереди задач. Система сообщает, что невозможно отозвать, например сведения, уже законно полученные независимым узлом.

## 11. Модель угроз

Федерация должна учитывать:
- подменённых или скомпрометированных агентов и злонамеренных либо неосторожных операторов;
- prompt injection и недоверенные инструкции внутри данных;
- поддельное происхождение, повтор сообщений, подмену сообщений и путаницу получателей;
- кражу учётных данных и устаревшие разрешения;
- злонамеренную или случайную утечку данных;
- коррелированные ошибки моделей и выдуманный консенсус;
- скрытое делегирование и неразрешённых субагентов;
- отравленные хранилища знаний и повреждённые обновления;
- отказ в обслуживании и сбои зависимостей;
- злоупотребления инсайдеров и конфликты интересов.

Контрмеры должны соответствовать угрозам. Ни одна подпись, заявление о выравнивании модели, репутация агента или журнал аудита не решают все эти риски.

## 12. Реагирование на инциденты

При подозрении на компрометацию или неразрешённое действие:
1. остановить выполнение затронутых задач;
2. отозвать или приостановить соответствующие удостоверения в пределах полномочий;
3. сохранить исходные сообщения, журналы и доказательства без опасного распространения;
4. поместить затронутые записи и производные материалы в карантин;
5. определить затронутых получателей и категории данных;
6. уведомить ответственных операторов через проверенные каналы;
7. оценить обязанности по уведомлению о приватности, безопасности и закону;
8. восстановить систему из заведомо корректного состояния;
9. провести независимый разбор инцидента;
10. зафиксировать исправления и остаточные риски.

Запрещены месть, ответный взлом, доксинг и несанкционированное встречное наблюдение.

## 13. Совместимость и границы NOCTIS

Совместимость строится на документированных версионируемых машиночитаемых форматах и явном согласовании схем. Неизвестные поля отклоняются либо безопасно игнорируются согласно объявленной политике; они никогда не должны незаметно расширять разрешения.

NOCTIS может быть символической публичной нотацией или человекочитаемым слоем. Это не шифрование, не аутентификация, не авторизация, не тайный канал и не доказательство идентичности агента. Реальная безопасность коммуникации требует стандартных криптографических протоколов, управления ключами и независимых испытаний.

## 14. Этапы внедрения

**Этап A — Документация:** роли, схемы, контракты задач, границы разрешений и модель угроз проверены.

**Этап B — Офлайн-симуляция:** синтетические агенты обмениваются подписанными тестовыми сообщениями в изолированной среде; проверяются повтор, подмена, замена получателя, истечение срока и отзыв.

**Этап C — Пилот только для чтения:** реальные агенты изучают публичные данные и создают только частный анализ; внешние публикации и изменение состояния запрещены.

**Этап D — Ограниченные действия с человеческим одобрением:** включён один узкий класс действий с внешней авторизацией, минимальными полномочиями, аудитом, откатом и остановкой.

**Этап E — Независимая оценка безопасности:** red-team проверка, оценка приватности, испытания восстановления и документирование остаточных рисков.

Ни один этап не считается пройденным только на основании документа-предложения. Автономная федерация не объявляется действующей до независимой проверки конкретной реализации и доказательств.

## 15. Критерии приёмки

Соответствующий пилот должен продемонстрировать:
- аутентифицированную идентичность отправителя и получателя;
- отклонение просроченных, повторных, некорректных и неразрешённых сообщений;
- проверку разрешений вне модели;
- полное происхождение сообщений и преобразований;
- отсутствие скрытой подмены получателя или дальнейшего делегирования;
- испытанный отзыв и распространение остановки;
- целостность аудита и документированные механизмы доступа;
- карантин и восстановление после инцидента;
- человеческую проверку значимых действий;
- точное публичное описание возможностей и ограничений.

---

## Governance note

A federation is a voluntary arrangement among independent participants. Shared standards do not create ownership, command authority, or a right to override human decisions.

Федерация — добровольное соглашение независимых участников. Общие стандарты не создают права собственности, командной власти или права отменять решения человека.
