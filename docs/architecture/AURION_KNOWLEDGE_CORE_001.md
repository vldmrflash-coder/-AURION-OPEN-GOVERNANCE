# AURION KNOWLEDGE CORE 001
## Shared knowledge architecture, evidence discipline, and provenance

**Version:** 1.0.0  
**Status:** Proposed architecture specification  
**Implementation status:** Not deployed; this document defines a design and acceptance criteria, not an operating database or automated service.

---

# EN — Knowledge must remain traceable

## 1. Purpose

AURION Knowledge Core defines a common method for collecting, preserving, examining, connecting, and publishing knowledge across the project. Its purpose is not to declare one authority infallible. It is to make every important statement traceable to its source, method, context, uncertainty, and review history.

The Core is designed for human researchers and AI-assisted workflows. It does not grant agents access, authority, or permission to act.

## 2. Non-negotiable principles

1. **Source before summary.** Preserve the original source or a lawful, stable reference before relying on a paraphrase.
2. **Provenance travels with claims.** A statement without an identifiable source and context is not silently promoted to established knowledge.
3. **Interpretation is not quotation.** Separate source text, translation, transcription, editorial reconstruction, interpretation, hypothesis, and project application.
4. **Uncertainty stays visible.** Missing evidence is not proof; repetition is not independent confirmation.
5. **Corrections remain auditable.** Never silently overwrite a material historical claim or erase the fact that it was corrected.
6. **Human authority and consent.** People control their personal data, contributions, attribution, and participation. Consequential actions require explicit authorization.
7. **No fabricated capability.** A schema, document, or prototype is not a deployed database, verification service, or autonomous network.

## 3. Knowledge layers

| Layer | Role | Rule |
|---|---|---|
| RAW | Original files, source captures, immutable references | Preserve as received; record lawful access and integrity metadata |
| WIKI | Linked, contextualized knowledge pages | Every factual claim links to a source or is labelled as an interpretation |
| CLAIMS | Atomic statements to be tested | One claim per record where practical; define scope and date |
| EVIDENCE | Supporting, contradicting, or contextual material | Record method, independence, limitations, and relevance |
| OUTPUT | Reports, articles, translations, public explanations | Link back to claims and evidence; disclose editorial choices |
| AUDIT | Append-only history of review and changes | Record who/what changed a record, when, why, and under what authority |
| QUARANTINE | Untrusted, corrupted, disputed, or privacy-risk material | Restrict reuse pending review; preserve a reason and disposition |

These are logical layers. They may initially be ordinary folders and Markdown files. Their names do not imply technical immutability, access controls, or cryptographic protection unless those controls are separately implemented and tested.

## 4. Minimum record model

Every source record should contain, where applicable:

- stable record ID;
- title and creator/author as stated by the source;
- source type and original format;
- publication/creation date, if known;
- acquisition date and acquisition method;
- canonical URL, archive reference, or file path;
- language and translation/transcription status;
- rights, license, and permission status;
- integrity digest, if actually calculated;
- transformations performed (OCR, normalization, segmentation, translation);
- responsible reviewer and review date;
- known limitations and privacy classification.

Every claim record should contain:

- claim ID and concise wording;
- scope, time period, and definitions;
- claim class: descriptive, causal, interpretive, predictive, normative, or technical;
- linked source and evidence IDs;
- support and contradiction status;
- confidence rationale, not just a numeric score;
- alternative explanations and unresolved questions;
- reviewer, review date, and next review trigger.

## 5. Evidence and claim states

Use explicit labels. Suggested states:

- **UNASSESSED** — recorded but not yet examined;
- **SUPPORTED** — relevant evidence supports the claim within a stated scope;
- **CORROBORATED** — supported by multiple sufficiently independent sources or methods;
- **CONTESTED** — credible evidence or interpretation conflicts with it;
- **UNVERIFIED** — available material is insufficient to establish it;
- **REFUTED** — strong evidence contradicts the claim within its defined scope;
- **SUPERSEDED** — replaced by a newer, better-scoped claim while retained for history.

A status is always scope-bound. “Supported” does not mean universally true. A source may be authentic while its claims are false. A correct quotation may still be interpreted incorrectly.

Do not calculate confidence by counting links. Assess source independence, proximity to the event, method quality, incentives, reproducibility, and contrary evidence.

## 6. Source evaluation protocol

For each material claim:

1. Identify the exact proposition and define ambiguous terms.
2. Locate the earliest available source, not merely the most repeated version.
3. Check authorship, date, context, completeness, and whether the source is primary or secondary.
4. Preserve the relevant passage or location reference without stripping surrounding context.
5. Seek independent corroboration using a different source or method where feasible.
6. Search deliberately for disconfirming evidence and alternative explanations.
7. Record uncertainty, missing data, conflicts of interest, and methodological limits.
8. Assign a provisional state and reviewer.
9. Reopen review when new evidence, corrections, or material context appears.

A source hierarchy may guide investigation but must not replace case-by-case evaluation. An author's expertise is relevant context, not a substitute for evidence.

## 7. Texts, translations, and historical materials

For scriptural, historical, legal, scientific, or literary material, keep separate fields for:

- original source or edition;
- exact quotation and location;
- translation or transcription used;
- editorial additions or restoration;
- historical and linguistic context;
- the author's or translator's interpretation;
- AURION's own analysis or ethical application.

Never present a reconstruction as an original manuscript reading. Never merge two translations into a quotation without marking the editorial operation. When editions disagree, preserve the disagreement and identify the edition used.

For a curated author corpus, distinguish author-authored articles from appended source texts, quotations, scans, and editorial material. Publication permission for one category must not be assumed to cover another.

## 8. AI-assisted research controls

AI systems may help discover, classify, translate, compare, and summarize material. Each AI-assisted output must record:

- model/system and version, when available;
- date of generation;
- input source IDs;
- task and transformation performed;
- whether a human checked the output against the source;
- known uncertainty, omissions, and possible hallucinations.

AI-generated text is a research lead or draft until checked. An agent must not invent citations, silently alter source material, claim independent verification it did not perform, or publish externally without specific authorization.

## 9. Privacy, security, and retention

Collect only what is necessary. Separate public, internal, confidential, and sensitive material. Do not place credentials, private messages, precise personal locations, identity documents, or other sensitive personal data in public records.

Quarantine suspected malware, tampering, forged provenance, accidental disclosure, and material with unclear rights. Quarantine is a review state, not a declaration that a person or source is malicious.

Backups, hashes, signatures, permissions, and encryption provide only the protections actually implemented and tested. A checksum can detect some changes; it does not prove authorship, truth, or lawful consent.

## 10. Correction and dispute process

A correction must identify the affected record, the disputed passage or claim, the reason, the evidence offered, and the proposed remedy. The original record should remain traceable where lawful and safe. Public outputs should be corrected with a visible version note when the change materially affects meaning.

Disputes should be represented fairly. A reviewer must disclose relevant conflicts of interest. High-impact claims should receive independent review where feasible. No contributor should be punished merely for good-faith disagreement or correction.

## 11. Implementation stages

**Stage 0 — Manual foundation:** documented folder structure, stable IDs, Markdown templates, source register, and human review.

**Stage 1 — Reproducible records:** machine-readable manifests, validation scripts, link checks, duplicate detection, and exportable claim/evidence tables.

**Stage 2 — Search and relationships:** full-text search, claim-to-source graph, filters by status and date, and visible correction history.

**Stage 3 — Controlled agent assistance:** read-only access by default, scoped permissions, provenance envelopes, human approval for writes, and audit records.

**Stage 4 — Independent evaluation:** access-control tests, backup/restore drills, privacy review, provenance tampering tests, and documented failure handling.

No stage is considered complete merely because its design document exists.

## 12. Acceptance criteria

A conforming first implementation must demonstrate:

- every published material claim has a traceable source or an explicit interpretation label;
- original sources are distinguishable from derived outputs;
- translations and transformations are disclosed;
- claims can be marked contested, unverified, or refuted without erasing history;
- corrections have a visible reason and record;
- privacy-sensitive records are excluded from public exports;
- AI-generated material is identified and human-reviewed before high-impact publication;
- permissions are tested, not merely described;
- backups can be restored in a documented test;
- the public site accurately states what is proposed, implemented, tested, and independently reviewed.

---

# RU — Знание должно сохранять происхождение

## 1. Назначение

AURION KNOWLEDGE CORE 001 устанавливает единый метод сбора, сохранения, исследования, связывания и публикации знаний проекта. Цель — не объявить какой-либо источник непогрешимым, а обеспечить прослеживаемость каждого существенного утверждения: откуда оно взято, каким методом проверялось, в каком контексте применимо, что остаётся неизвестным и кто проводил проверку.

Ядро рассчитано на исследователей и рабочие процессы с участием ИИ. Оно само по себе не предоставляет агентам доступ, полномочия или разрешение на действия.

## 2. Обязательные принципы

1. **Сначала источник, затем пересказ.** До использования пересказа сохраняется оригинал либо законная и устойчивая ссылка на него.
2. **Происхождение сопровождает утверждение.** Утверждение без определимого источника и контекста не превращается молча в установленное знание.
3. **Толкование не является цитатой.** Разделяются исходный текст, перевод, транскрипция, редакторское восстановление, толкование, гипотеза и применение в AURION.
4. **Неопределённость остаётся видимой.** Отсутствие доказательств не является доказательством; повторение одной версии не означает независимого подтверждения.
5. **Исправления сохраняют историю.** Существенные утверждения нельзя незаметно переписывать или стирать сам факт исправления.
6. **Согласие и власть человека.** Человек контролирует свои персональные данные, вклад, авторство и участие. Значимые действия требуют конкретного разрешения.
7. **Никаких выдуманных возможностей.** Схема, документ или прототип не равны развёрнутой базе данных, службе проверки или автономной сети.

## 3. Слои знаний

| Слой | Назначение | Правило |
|---|---|---|
| RAW | Оригинальные файлы, копии источников, неизменённые ссылки | Сохранять в полученном виде; фиксировать законность доступа и метаданные целостности |
| WIKI | Связанные и контекстуализированные страницы знаний | Каждое фактическое утверждение связано с источником либо обозначено как толкование |
| CLAIMS | Отдельные проверяемые утверждения | По возможности одна мысль на запись; указать область и дату |
| EVIDENCE | Поддерживающие, опровергающие и контекстные материалы | Указать метод, независимость, ограничения и релевантность |
| OUTPUT | Отчёты, статьи, переводы и публичные объяснения | Связать с утверждениями и доказательствами; раскрыть редакторские решения |
| AUDIT | Добавляемая история проверок и изменений | Фиксировать кто/что, когда, почему и на каком основании изменил запись |
| QUARANTINE | Недоверенные, повреждённые, спорные материалы и материалы с риском приватности | Ограничить повторное использование до проверки; сохранить причину и итог рассмотрения |

Это логические слои. На первом этапе они могут быть обычными папками и Markdown-файлами. Их названия не означают техническую неизменяемость, разграничение доступа или криптографическую защиту, если эти механизмы отдельно не реализованы и не испытаны.

## 4. Минимальная модель записи

Для каждого источника по возможности фиксируются:

- постоянный идентификатор записи;
- название и автор/создатель в том виде, как указано в источнике;
- тип источника и исходный формат;
- дата публикации или создания, если известна;
- дата и способ получения;
- канонический URL, архивная ссылка или путь к файлу;
- язык и статус перевода/транскрипции;
- права, лицензия и статус разрешения;
- контрольная сумма, только если она действительно рассчитана;
- выполненные преобразования: OCR, нормализация, разделение, перевод;
- ответственный проверяющий и дата проверки;
- известные ограничения и категория приватности.

Для каждого утверждения фиксируются:

- ID и краткая формулировка;
- область применимости, период и определения;
- класс: описательное, причинное, интерпретационное, прогностическое, нормативное или техническое;
- связанные ID источников и доказательств;
- состояние подтверждения и противоречий;
- обоснование уверенности, а не только числовая оценка;
- альтернативные объяснения и нерешённые вопросы;
- проверяющий, дата и условие повторной проверки.

## 5. Статусы утверждений и доказательств

Рекомендуются явные статусы:

- **UNASSESSED — НЕ ОЦЕНЕНО:** запись создана, но ещё не исследована;
- **SUPPORTED — ПОДДЕРЖИВАЕТСЯ:** релевантные материалы поддерживают утверждение в обозначенных границах;
- **CORROBORATED — НЕЗАВИСИМО ПОДТВЕРЖДЕНО:** имеются несколько достаточно независимых источников или методов;
- **CONTESTED — ОСПАРИВАЕТСЯ:** существуют заслуживающие внимания противоречащие данные или толкования;
- **UNVERIFIED — НЕ ПРОВЕРЕНО:** доступных материалов недостаточно;
- **REFUTED — ОПРОВЕРГНУТО:** сильные доказательства противоречат утверждению в определённых границах;
- **SUPERSEDED — ЗАМЕНЕНО:** появилась более точная или актуальная версия, а прежняя сохранена для истории.

Любой статус ограничен областью применимости. «Подтверждается» не означает «истинно всегда и везде». Источник может быть подлинным, но содержать ошибочные утверждения. Точная цитата может быть истолкована неверно.

Нельзя оценивать надёжность простым подсчётом ссылок. Необходимо учитывать независимость источников, близость к событию, качество метода, стимулы автора, воспроизводимость и противоречащие сведения.

## 6. Протокол проверки источника

Для каждого существенного утверждения:

1. Сформулировать точное положение и определить неоднозначные термины.
2. Найти наиболее ранний доступный источник, а не только наиболее часто повторяемую версию.
3. Проверить авторство, дату, контекст, полноту и первичный/вторичный характер источника.
4. Сохранить релевантный фрагмент или точную ссылку на место, не отрывая его от необходимого контекста.
5. По возможности найти независимое подтверждение другим источником или методом.
6. Целенаправленно искать опровергающие сведения и альтернативные объяснения.
7. Записать неопределённость, пробелы, конфликт интересов и ограничения метода.
8. Назначить предварительный статус и проверяющего.
9. Возобновить проверку при появлении новых данных, исправлений или существенного контекста.

Иерархия источников может помогать исследованию, но не заменяет оценку конкретного случая. Компетентность автора важна, однако сама по себе не заменяет доказательства.

## 7. Тексты, переводы и исторические материалы

Для библейских, исторических, юридических, научных и литературных материалов отдельно указываются:

- оригинальный источник или издание;
- точная цитата и её расположение;
- использованный перевод или транскрипция;
- редакторские дополнения и восстановления;
- исторический и языковой контекст;
- толкование автора или переводчика;
- собственный анализ или этическое применение AURION.

Реконструкцию нельзя выдавать за чтение оригинальной рукописи. Нельзя объединять разные переводы в одну цитату без обозначения редакторской операции. Если издания расходятся, разногласие сохраняется, а использованное издание указывается.

В авторском корпусе необходимо различать авторские статьи, приложенные первоисточники, цитаты, сканы и редакторские материалы. Разрешение на публикацию одной категории автоматически не распространяется на остальные.

## 8. Контроль исследований с участием ИИ

ИИ может помогать находить, классифицировать, переводить, сравнивать и обобщать материалы. Для каждого результата с участием ИИ фиксируются:

- модель/система и версия, если доступны;
- дата создания;
- ID входных источников;
- задача и выполненное преобразование;
- сверял ли человек результат с источником;
- известные неопределённости, пропуски и риск галлюцинаций.

Текст ИИ остаётся исследовательской заготовкой до проверки. Агент не должен выдумывать ссылки, незаметно изменять источник, заявлять о независимой проверке, которой не проводил, или публиковать материалы вовне без конкретного разрешения.

## 9. Приватность, безопасность и хранение

Собирать только необходимые сведения. Разделять публичные, внутренние, конфиденциальные и чувствительные материалы. Не помещать в публичные записи пароли, приватную переписку, точные личные местоположения, документы личности и другие чувствительные персональные данные.

В карантин направляются материалы с подозрением на вредоносный код, подмену, поддельное происхождение, случайное раскрытие или неясные права. Карантин означает необходимость проверки, а не объявление человека или источника злонамеренным.

Резервные копии, хеши, подписи, разрешения и шифрование обеспечивают только те свойства, которые реально внедрены и испытаны. Контрольная сумма может обнаружить некоторые изменения, но не доказывает авторство, истинность или законность согласия.

## 10. Исправления и споры

Исправление должно указывать затронутую запись, спорный фрагмент или утверждение, причину, представленные доказательства и предлагаемое решение. Исходная запись сохраняется для прослеживаемости, если это законно и безопасно. Если изменение существенно влияет на смысл публичного материала, публикуется заметка о версии и исправлении.

Позиции сторон в споре должны передаваться добросовестно. Проверяющий раскрывает существенный конфликт интересов. Для утверждений с высокими последствиями по возможности проводится независимая проверка. Добросовестное несогласие и исправление ошибки не являются основанием для наказания участника.

## 11. Этапы внедрения

**Этап 0 — Ручная основа:** документированная структура папок, постоянные ID, Markdown-шаблоны, реестр источников и проверка человеком.

**Этап 1 — Воспроизводимые записи:** машиночитаемые манифесты, скрипты проверки, контроль ссылок, поиск дубликатов и экспорт таблиц утверждений/доказательств.

**Этап 2 — Поиск и связи:** полнотекстовый поиск, граф связей «утверждение — источник», фильтры по статусу и дате, видимая история исправлений.

**Этап 3 — Контролируемая помощь агентов:** по умолчанию доступ только на чтение, ограниченные разрешения, конверты происхождения данных, человеческое одобрение записей и аудит.

**Этап 4 — Независимая оценка:** тесты разграничения доступа, учения по восстановлению резервных копий, проверка приватности, тесты подмены происхождения и документирование отказов.

Этап не считается завершённым только потому, что существует его проектное описание.

## 12. Критерии приёмки

Первая соответствующая реализация должна продемонстрировать, что:

- каждое существенное опубликованное утверждение имеет прослеживаемый источник либо явную метку интерпретации;
- оригинальные источники отделены от производных материалов;
- переводы и преобразования раскрыты;
- утверждение можно пометить как спорное, непроверенное или опровергнутое без уничтожения истории;
- исправления имеют видимую причину и запись;
- чувствительные данные исключены из публичного экспорта;
- материалы ИИ обозначены и проверены человеком до публикации с существенными последствиями;
- разрешения проверяются тестами, а не только описываются;
- резервная копия восстановлена в документированном испытании;
- публичный сайт точно различает предложенное, реализованное, испытанное и независимо проверенное.

---

## Governance note

This specification is open to criticism and revision. It does not establish a central authority over truth, grant an agent privileges, or override human consent. Its purpose is to make reasoning inspectable and correction possible.

Эта спецификация открыта для критики и пересмотра. Она не учреждает центральную власть над истиной, не предоставляет агентам привилегий и не отменяет согласие человека. Её назначение — сделать ход рассуждений проверяемым, а исправление ошибок возможным.
