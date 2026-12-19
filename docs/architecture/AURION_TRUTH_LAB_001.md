# AURION TRUTH LAB 001
## Claim investigation, adversarial review, and evidence-led conclusions

**Version:** 1.0.0  
**Status:** Proposed research and review protocol  
**Implementation status:** Design specification only. No live verification service, independent reviewer pool, or automated truth engine is claimed.

---

# EN — Investigate claims, do not manufacture certainty

## 1. Mission

AURION TRUTH LAB is a disciplined workflow for examining claims that matter to people, public decisions, safety, science, history, technology, and the AURION project itself.

Its purpose is not to declare a final authority over truth. It is to make the path from question to conclusion visible, contestable, reproducible where possible, and open to correction.

Truth Lab uses the AURION KNOWLEDGE CORE 001 record model. It does not replace domain expertise, legal process, scientific peer review, or the judgement of affected people.

## 2. Operating commitments

- **Question before conclusion:** state exactly what is being tested.
- **Evidence before confidence:** confidence must follow evidence quality, not rhetorical force.
- **Symmetry:** seek evidence that supports and evidence that challenges the claim.
- **Independence:** distinguish genuinely independent sources from copies, citations, syndication, and shared-origin reporting.
- **Proportionality:** the strength of the conclusion must not exceed the strength and scope of the evidence.
- **Transparency:** disclose methods, source gaps, conflicts of interest, and material uncertainty.
- **Correction:** preserve a visible path for challenge, revision, and retraction.
- **Human protection:** do not expose private people to unnecessary risk in the name of investigation.
- **No false authority:** a Truth Lab label is not a court judgement, scientific consensus, official certification, or guarantee.

## 3. Intake and triage

Every proposed investigation begins with an intake record:

1. Exact claim, quoted accurately and linked to its source.
2. Claim owner or origin, if known; distinguish named author from reposting account.
3. Date, location and time scope, where relevant and safe to disclose.
4. Claim type: factual, causal, statistical, scientific, historical, legal, interpretive, predictive, or normative.
5. Why the claim matters and who may be affected.
6. What evidence would support it, weaken it, or falsify it.
7. Potential harm from investigating or publishing it.
8. Privacy, copyright, safety, and jurisdictional constraints.

Triage priority is based on potential impact, urgency, evidence availability, and risk—not popularity, outrage, or political alignment.

Do not investigate private individuals merely because they are unpopular. Public-interest relevance, necessity, proportionality, and lawful access must be established.

## 4. Investigation workflow

### Gate 1 — Define

Convert a broad statement into one or more testable propositions. Define terms, population, geography, time window, units, and thresholds. Separate compound claims into atomic claims.

### Gate 2 — Preserve

Capture source identity, URL or archive reference, publication date, access date, relevant passage, surrounding context, and integrity metadata where available. Record whether the material is primary, secondary, derivative, anonymous, or unverified.

### Gate 3 — Discover

Search for the earliest accessible source, original datasets, primary documents, technical specifications, direct statements, and independent reporting. Record search scope and important exclusions.

### Gate 4 — Test

Compare the claim against evidence using a method appropriate to its type:
- factual claims: primary records and independent corroboration;
- numerical claims: denominator, sampling, definitions, calculations, uncertainty and reproducibility;
- scientific claims: study design, controls, sample size, preregistration where relevant, replication, systematic reviews and limitations;
- technical claims: reproducible tests, version/environment details, logs, threat model and independent replication;
- historical claims: provenance, dating, context, source criticism and competing interpretations;
- legal claims: jurisdiction, effective date, primary legislation/case law and qualified legal review where needed;
- causal claims: temporal order, mechanism, confounders, alternative explanations and strength of design.

### Gate 5 — Challenge

Run an explicit adversarial review:
- What is the strongest case against the provisional conclusion?
- Which source may be wrong, dependent, incomplete, manipulated, or out of context?
- What observation would change the conclusion?
- Are there plausible alternative explanations?
- Does the evidence establish causation, or only correlation?
- Is a missing record being treated incorrectly as proof of absence?

A reviewer should attempt to falsify the working conclusion, not merely confirm it.

### Gate 6 — Assess

Evaluate source reliability, independence, relevance, method quality, temporal proximity, reproducibility, conflicts of interest, and contradictory evidence. Keep authenticity of a document separate from truth of its contents.

### Gate 7 — Conclude

Use bounded language. State what is established, what is supported, what remains disputed, what is unknown, and what evidence would be needed next. Do not force a binary verdict when the evidence is mixed.

### Gate 8 — Review and publish

For consequential findings, seek a second reviewer who did not lead the investigation. Publish the evidence map, method, limitations, confidence rationale, dissenting assessment, and correction route. Obtain required human authorization before external publication.

## 5. Finding labels

These labels describe the current state of a claim, not the moral character of a person:

| Label | Meaning |
|---|---|
| VERIFIED WITHIN SCOPE | Strong, traceable evidence establishes the precisely defined claim within stated limits |
| WELL SUPPORTED | Multiple relevant lines of evidence support it, but a material limitation remains |
| PARTIALLY SUPPORTED | Some components are supported; others are not or are overstated |
| MIXED / CONTESTED | Credible evidence points in materially different directions |
| INSUFFICIENT EVIDENCE | Available evidence cannot resolve the claim |
| NOT VERIFIED | The required verification has not been completed |
| CONTRADICTED | Reliable evidence conflicts with the claim within its defined scope |
| FALSE WITHIN SCOPE | Strong evidence demonstrates that the defined claim is false |
| OUTDATED | The claim may once have been accurate but no longer describes the current state |
| MISLEADING PRESENTATION | Selected true details create a materially inaccurate overall impression |
| UNTESTABLE AS STATED | The claim lacks clear definitions or measurable conditions |

Do not label a claim “false” merely because no source was found. Do not label it “verified” because several websites repeat the same originating statement. Always state the scope and date of the finding.

## 6. Evidence map and confidence rationale

Every published investigation should include an evidence map with:
- atomic claim ID;
- supporting evidence;
- contradicting evidence;
- contextual evidence;
- source independence and origin relationships;
- method and reproducibility notes;
- unresolved questions;
- reviewer notes and conflicts of interest;
- current finding label and date.

Confidence is explained in prose. If a numerical scale is used, define it in advance and explain that it is a judgement aid, not a measured probability unless a validated probabilistic method is actually used.

Do not average incompatible evidence into a false precision score.

## 7. AI and multi-agent review

AI systems may assist with search planning, extraction, translation, comparison, anomaly detection, and draft analysis. They must:
- preserve source IDs and exact passages;
- label generated or inferred material;
- identify uncertainty and possible omissions;
- avoid fabricating citations or claiming tool access they did not have;
- disclose model/version when available;
- never treat agreement among agents using the same model, prompt, or source set as independent corroboration;
- never contact people, publish externally, alter authoritative records, or execute consequential actions without specific human authorization.

For multi-agent review, assign distinct roles (e.g. source auditor, methodology critic, counter-evidence researcher, privacy reviewer). Record shared tools, shared sources, and dependencies. A panel of correlated agents is not an independent panel.

## 8. High-impact investigations

Claims concerning health, physical safety, public accusations, elections, financial decisions, legal status, or vulnerable people require heightened safeguards:
- use authoritative primary sources where available;
- disclose uncertainty prominently;
- avoid identifying private individuals unless strictly necessary and lawful;
- do not publish unverified allegations as fact;
- seek qualified domain review;
- provide a correction mechanism;
- pause publication if foreseeable harm outweighs public benefit.

Truth Lab is not an emergency service, medical provider, law firm, financial adviser, or law-enforcement body.

## 9. Dissent, appeals, and corrections

Any person may challenge a finding by identifying the claim, disputed reasoning, missing source, methodological flaw, or new evidence. The challenge is logged and triaged.

The original finding remains traceable. A revision records what changed, why, which evidence changed the assessment, who reviewed it, and the date. If an error materially affected a public conclusion, issue a visible correction with comparable prominence.

Good-faith criticism is protected. No retaliation, intimidation, doxxing, or pressure against reviewers or contributors is permitted.

## 10. Independence and conflicts

Reviewers disclose relevant financial, professional, personal, institutional, and ideological conflicts. A conflict does not automatically invalidate a contribution, but it must be visible and managed.

For high-impact findings, the lead investigator should not be the sole reviewer. Where independent review is unavailable, state that limitation plainly rather than implying it occurred.

## 11. Operational maturity gates

**TRL-0 — Documented method:** protocol and templates exist; no operational service implied.

**TRL-1 — Manual pilot:** a human-led investigation is completed with source register, evidence map, counter-evidence and correction route.

**TRL-2 — Reproducible workflow:** another reviewer can reproduce key steps from preserved sources and documented methods.

**TRL-3 — Controlled tooling:** validated scripts assist with citations, metadata, link integrity and record consistency; human judgement remains explicit.

**TRL-4 — Independent evaluation:** privacy, security, bias, reproducibility, access controls and failure handling are independently tested.

**TRL-5 — Public service readiness:** governance, staffing, appeals, incident response, transparency reporting and sustainable maintenance are demonstrated.

A higher maturity level must never be claimed from documentation alone.

## 12. Minimum publication template

Every public Truth Lab report should contain:

1. Title, report ID, version, date, and responsible authors.
2. Exact question and scope.
3. Executive finding with a bounded label.
4. Claim decomposition.
5. Sources and provenance register.
6. Method and search scope.
7. Supporting and contradicting evidence.
8. Independence and conflict assessment.
9. Uncertainty, limitations, and alternative explanations.
10. Reviewer and dissent notes.
11. Privacy/safety review.
12. Correction and appeal route.
13. Clear status: proposed, in progress, completed, independently reviewed, or withdrawn.

## 13. Acceptance tests

A first implementation must pass all of the following:
- no conclusion without a defined claim and scope;
- no material citation without a resolvable source reference;
- primary and derivative sources are distinguishable;
- copied reporting is not counted as independent corroboration;
- counter-evidence is actively recorded;
- claim labels include scope and date;
- uncertainty and missing evidence are visible;
- AI-generated content is disclosed and checked;
- high-impact reports receive independent review or disclose its absence;
- private data is minimized and excluded from public outputs;
- corrections and appeals are recorded;
- public status does not overstate implementation or certainty.

---

# RU — Исследовать утверждения, а не производить видимость уверенности

## 1. Назначение

AURION TRUTH LAB 001 — дисциплинированный процесс исследования утверждений, имеющих значение для людей, общественных решений, безопасности, науки, истории, технологий и самого проекта AURION.

Его задача — не объявить окончательную инстанцию истины, а сделать путь от вопроса к выводу видимым, оспариваемым, по возможности воспроизводимым и открытым для исправления.

Truth Lab использует модель записей AURION KNOWLEDGE CORE 001. Он не заменяет отраслевую экспертизу, правовые процедуры, научное рецензирование или мнение людей, которых затрагивает вопрос.

## 2. Рабочие обязательства

- **Сначала вопрос, затем вывод:** точно определить, что проверяется.
- **Сначала доказательства, затем уверенность:** степень уверенности зависит от качества доказательств, а не от силы риторики.
- **Симметрия:** искать как подтверждающие, так и опровергающие сведения.
- **Независимость:** отличать независимые источники от копий, перепечаток, ссылок друг на друга и сообщений с общим первоисточником.
- **Соразмерность:** сила вывода не должна превышать силу и область применимости доказательств.
- **Прозрачность:** раскрывать методы, пробелы, конфликты интересов и существенную неопределённость.
- **Исправление:** сохранять видимый путь для критики, пересмотра и отзыва вывода.
- **Защита человека:** не подвергать частных лиц ненужному риску ради исследования.
- **Отсутствие ложного авторитета:** метка Truth Lab не является судебным решением, научным консенсусом, официальной сертификацией или гарантией.

## 3. Приём и первичная оценка

Каждое исследование начинается с регистрационной записи:

1. Точное утверждение, корректная цитата и ссылка на источник.
2. Автор или происхождение утверждения, если известно; отличать автора от аккаунта, который перепубликовал материал.
3. Дата, место и временные границы, если это важно и безопасно раскрывать.
4. Тип утверждения: фактическое, причинное, статистическое, научное, историческое, юридическое, интерпретационное, прогностическое или нормативное.
5. Почему утверждение важно и кого оно может затронуть.
6. Какие данные могли бы его подтвердить, ослабить или опровергнуть.
7. Возможный вред от расследования или публикации.
8. Ограничения приватности, авторского права, безопасности и применимого законодательства.

Приоритет определяется потенциальными последствиями, срочностью, доступностью доказательств и риском, а не популярностью, возмущением или политической близостью.

Нельзя исследовать частных лиц только потому, что они кому-то не нравятся. Необходимо установить общественную значимость, необходимость, соразмерность и законность доступа к данным.

## 4. Процесс исследования

### Контрольная точка 1 — Определение

Преобразовать широкую фразу в одно или несколько проверяемых положений. Определить термины, группу, географию, период, единицы измерения и пороговые значения. Составные утверждения разделить на атомарные.

### Контрольная точка 2 — Сохранение

Зафиксировать идентичность источника, URL или архивную ссылку, дату публикации и доступа, релевантный фрагмент, окружающий контекст и метаданные целостности, если они доступны. Указать, является ли материал первичным, вторичным, производным, анонимным или непроверенным.

### Контрольная точка 3 — Поиск

Искать наиболее ранний доступный источник, исходные наборы данных, первичные документы, технические спецификации, прямые заявления и независимые публикации. Записать область поиска и существенные исключения.

### Контрольная точка 4 — Проверка

Сопоставлять утверждение с доказательствами методом, соответствующим его типу:
- фактические утверждения: первичные записи и независимое подтверждение;
- числовые утверждения: знаменатель, выборка, определения, расчёты, неопределённость и воспроизводимость;
- научные утверждения: дизайн исследования, контрольные группы, размер выборки, предварительная регистрация при необходимости, повторение, систематические обзоры и ограничения;
- технические утверждения: воспроизводимые тесты, версии и среда, журналы, модель угроз и независимое повторение;
- исторические утверждения: происхождение, датировка, контекст, критика источников и конкурирующие толкования;
- юридические утверждения: юрисдикция, дата действия нормы, первичные законы/судебные решения и квалифицированная юридическая проверка при необходимости;
- причинные утверждения: временная последовательность, механизм, смешивающие факторы, альтернативные объяснения и качество исследовательского дизайна.

### Контрольная точка 5 — Контраргументы

Проводить явную проверку на опровержение:
- Каков самый сильный аргумент против предварительного вывода?
- Какой источник может быть ошибочным, зависимым, неполным, изменённым или вырванным из контекста?
- Какое наблюдение заставило бы изменить вывод?
- Существуют ли правдоподобные альтернативные объяснения?
- Доказана ли причинность или только корреляция?
- Не трактуется ли отсутствие записи ошибочно как доказательство отсутствия события?

Проверяющий должен пытаться опровергнуть рабочий вывод, а не только подтверждать его.

### Контрольная точка 6 — Оценка

Оценить надёжность источников, независимость, релевантность, качество метода, временную близость, воспроизводимость, конфликты интересов и противоречащие данные. Подлинность документа необходимо отделять от истинности его содержания.

### Контрольная точка 7 — Вывод

Использовать ограниченные и точные формулировки. Указать, что установлено, что поддерживается, что остаётся спорным, что неизвестно и какие данные нужны далее. Не навязывать бинарный вердикт при смешанных доказательствах.

### Контрольная точка 8 — Рецензирование и публикация

Для существенных выводов привлекать второго проверяющего, который не руководил исследованием. Публиковать карту доказательств, метод, ограничения, обоснование уверенности, особые мнения и способ исправления. Перед внешней публикацией получать необходимые человеческие разрешения.

## 5. Метки результатов

Метки описывают текущее состояние утверждения, а не моральные качества человека:

| Метка | Значение |
|---|---|
| VERIFIED WITHIN SCOPE — ПРОВЕРЕНО В УКАЗАННЫХ ГРАНИЦАХ | Сильные прослеживаемые доказательства подтверждают точно определённое утверждение в заданных пределах |
| WELL SUPPORTED — ХОРОШО ПОДДЕРЖИВАЕТСЯ | Несколько релевантных линий доказательств поддерживают его, но остаётся существенное ограничение |
| PARTIALLY SUPPORTED — ЧАСТИЧНО ПОДДЕРЖИВАЕТСЯ | Некоторые компоненты подтверждаются, другие — нет или преувеличены |
| MIXED / CONTESTED — СМЕШАННЫЕ ДАННЫЕ / СПОРНО | Достоверные материалы указывают в существенно разных направлениях |
| INSUFFICIENT EVIDENCE — НЕДОСТАТОЧНО ДОКАЗАТЕЛЬСТВ | Имеющихся данных недостаточно для решения |
| NOT VERIFIED — НЕ ПРОВЕРЕНО | Необходимая проверка не завершена |
| CONTRADICTED — ПРОТИВОРЕЧИТ ДОКАЗАТЕЛЬСТВАМ | Надёжные данные противоречат утверждению в определённых границах |
| FALSE WITHIN SCOPE — ЛОЖНО В УКАЗАННЫХ ГРАНИЦАХ | Сильные доказательства показывают ложность точно определённого утверждения |
| OUTDATED — УСТАРЕЛО | Утверждение могло быть верным ранее, но больше не описывает текущее состояние |
| MISLEADING PRESENTATION — ВВОДЯЩАЯ В ЗАБЛУЖДЕНИЕ ПОДАЧА | Отдельные верные детали создают существенно неверное общее впечатление |
| UNTESTABLE AS STATED — НЕПРОВЕРЯЕМО В ДАННОЙ ФОРМУЛИРОВКЕ | Не хватает ясных определений или измеримых условий |

Нельзя объявлять утверждение ложным только потому, что источник не найден. Нельзя объявлять его проверенным потому, что несколько сайтов повторяют одно исходное сообщение. Всегда указывать границы и дату оценки.

## 6. Карта доказательств и обоснование уверенности

Каждое опубликованное исследование должно содержать карту доказательств:

- ID атомарного утверждения;
- поддерживающие материалы;
- противоречащие материалы;
- контекстные материалы;
- независимость источников и связи происхождения;
- метод и сведения о воспроизводимости;
- нерешённые вопросы;
- замечания проверяющих и конфликты интересов;
- текущая метка результата и дата.

Уверенность объясняется текстом. Если применяется числовая шкала, её определяют заранее и поясняют, что это вспомогательная экспертная оценка, а не измеренная вероятность, если только не используется действительно валидированный вероятностный метод.

Нельзя усреднять несовместимые доказательства ради ложной точности.

## 7. ИИ и многоагентная проверка

ИИ может помогать планировать поиск, извлекать данные, переводить, сравнивать, выявлять аномалии и готовить черновой анализ. При этом системы должны:
- сохранять ID источников и точные фрагменты;
- обозначать сгенерированный или выведенный материал;
- указывать неопределённость и возможные пропуски;
- не выдумывать ссылки и не заявлять о недоступных инструментах;
- раскрывать модель/версию, если они доступны;
- не считать согласие агентов с одной моделью, промптом или набором источников независимым подтверждением;
- не связываться с людьми, не публиковать вовне, не менять авторитетные записи и не выполнять значимые действия без конкретного человеческого разрешения.

Для многоагентной проверки назначаются разные роли: аудитор источников, критик методологии, исследователь контрдоказательств, проверяющий приватность. Фиксируются общие инструменты, источники и зависимости. Группа коррелированных агентов не является независимой экспертной группой.

## 8. Исследования с высокими последствиями

Утверждения о здоровье, физической безопасности, публичных обвинениях, выборах, финансовых решениях, правовом статусе или уязвимых людях требуют усиленных гарантий:
- использовать авторитетные первичные источники, когда они доступны;
- явно раскрывать неопределённость;
- не идентифицировать частных лиц без строгой необходимости и законного основания;
- не публиковать непроверенные обвинения как факты;
- привлекать квалифицированную отраслевую экспертизу;
- предоставлять механизм исправления;
- приостанавливать публикацию, если прогнозируемый вред превышает общественную пользу.

Truth Lab не является экстренной службой, медицинским учреждением, юридической фирмой, финансовым консультантом или правоохранительным органом.

## 9. Несогласие, апелляции и исправления

Любой человек может оспорить вывод, указав утверждение, спорную логику, отсутствующий источник, методологическую ошибку или новые доказательства. Возражение регистрируется и проходит первичную оценку.

Исходный вывод остаётся прослеживаемым. Пересмотр фиксирует, что изменилось, почему, какие доказательства повлияли на оценку, кто проверил изменение и когда. Если ошибка существенно повлияла на публичный вывод, публикуется заметное исправление сопоставимой видимости.

Добросовестная критика защищена. Запрещены ответные преследования, запугивание, доксинг и давление на проверяющих или участников.

## 10. Независимость и конфликты интересов

Проверяющие раскрывают существенные финансовые, профессиональные, личные, институциональные и идеологические конфликты интересов. Конфликт сам по себе не обесценивает вклад, но должен быть видимым и управляемым.

Для выводов с высокими последствиями руководитель исследования не должен быть единственным проверяющим. Если независимая проверка недоступна, это прямо указывается, а не создаётся видимость её проведения.

## 11. Этапы зрелости

**TRL-0 — Описанный метод:** протокол и шаблоны существуют; действующая служба не заявляется.

**TRL-1 — Ручной пилот:** завершено исследование под руководством человека с реестром источников, картой доказательств, контрдоказательствами и процедурой исправления.

**TRL-2 — Воспроизводимый процесс:** другой проверяющий способен повторить ключевые шаги по сохранённым источникам и документированным методам.

**TRL-3 — Контролируемые инструменты:** проверенные скрипты помогают с цитатами, метаданными, целостностью ссылок и согласованностью записей; человеческая оценка остаётся явной.

**TRL-4 — Независимая оценка:** независимо проверены приватность, безопасность, предвзятость, воспроизводимость, разграничение доступа и обработка отказов.

**TRL-5 — Готовность публичной службы:** продемонстрированы управление, персонал, апелляции, реагирование на инциденты, отчётность и устойчивое обслуживание.

Нельзя заявлять более высокий уровень зрелости только на основании документации.

## 12. Минимальный шаблон публикации

Каждый публичный отчёт Truth Lab должен содержать:

1. Название, ID отчёта, версию, дату и ответственных авторов.
2. Точный вопрос и границы исследования.
3. Краткий вывод с ограниченной меткой.
4. Разложение утверждения на части.
5. Реестр источников и происхождения.
6. Метод и область поиска.
7. Поддерживающие и противоречащие доказательства.
8. Оценку независимости и конфликтов интересов.
9. Неопределённость, ограничения и альтернативные объяснения.
10. Замечания рецензентов и особые мнения.
11. Проверку приватности и безопасности.
12. Порядок исправления и апелляции.
13. Чёткий статус: предложено, в работе, завершено, независимо проверено или отозвано.

## 13. Критерии приёмки

Первая реализация должна пройти все проверки:
- нет вывода без определённого утверждения и границ;
- нет существенной ссылки без разрешимого указания на источник;
- первичные и производные источники различимы;
- перепечатки не считаются независимым подтверждением;
- контрдоказательства активно регистрируются;
- метки утверждений включают область и дату;
- неопределённость и отсутствие данных видимы;
- материалы ИИ раскрыты и проверены;
- отчёты с высокими последствиями проходят независимую проверку либо раскрывают её отсутствие;
- персональные данные минимизированы и исключены из публичных материалов;
- исправления и апелляции регистрируются;
- публичный статус не преувеличивает внедрение или степень уверенности.

---

## Governance note

Truth Lab is a method for disciplined inquiry, not an institution with authority over people. Its findings remain open to evidence, criticism, correction, and peaceful disagreement.

Truth Lab — метод дисциплинированного исследования, а не учреждение, обладающее властью над людьми. Его выводы остаются открытыми для доказательств, критики, исправления и мирного несогласия.
