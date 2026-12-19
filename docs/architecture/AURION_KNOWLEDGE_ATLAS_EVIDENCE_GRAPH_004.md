# AURION KNOWLEDGE ATLAS & EVIDENCE GRAPH 004
# АТЛАС ЗНАНИЙ И ГРАФ ДОКАЗАТЕЛЬСТВ AURION 004

**Status / Статус:** proposed architecture; not deployed / проект архитектуры; не развёрнут.  
**Purpose / Назначение:** preserve sources, trace claims, expose uncertainty and disagreement, and make research reproducible.  
**Operating principle / Принцип:** no claim without provenance; no confidence without a stated basis; no conclusion without limitations.  
**Tests / Тесты:** all acceptance tests NOT RUN until independently executed and recorded.

---

## 1. Mission / Миссия

AURION KNOWLEDGE ATLAS is a proposed knowledge system for connecting original sources, extracted passages, claims, interpretations, counter-evidence, human decisions, and published outputs.

It is not a machine that declares universal truth. It is a structured way to show:
- what a source actually says;
- who created or transmitted it, when known;
- which exact passage supports a claim;
- what transformations occurred;
- which evidence contradicts or limits the claim;
- what remains unknown;
- who reviewed a conclusion and within what scope;
- how a published statement can be corrected.

**Атлас знаний AURION** — проект системы, связывающей первичные источники, извлечённые фрагменты, утверждения, толкования, контрдоказательства, человеческие решения и опубликованные результаты.

Это не машина, объявляющая универсальную истину. Это структурированный способ показать:
- что именно говорит источник;
- кто его создал или передал, если это известно;
- какой конкретный фрагмент поддерживает утверждение;
- какие преобразования были выполнены;
- какие сведения противоречат утверждению или ограничивают его;
- что остаётся неизвестным;
- кто и в каких пределах проверил вывод;
- как исправить опубликованное заявление.

## 2. Three-store model / Модель трёх хранилищ

### RAW — source preservation / сохранение источников

RAW holds the source as received, with the minimum metadata required for provenance. Originals are not silently edited. Corrections, OCR, translations, redactions, and format conversions create new derivative records linked to the original.

Suggested fields:
- source_id (opaque stable identifier);
- original_filename and media_type;
- source_title as displayed, without silently normalizing author wording;
- creator/author attribution and attribution_status;
- publication or capture date, if known;
- source_location or acquisition method, access-controlled where necessary;
- rights_status and evidence supporting that status;
- integrity_digest and declared algorithm;
- received_at and recorder;
- language and script;
- preservation_notes and known defects.

A hash supports later byte-comparison. It does not prove authorship, date, authenticity, truth, permission, or completeness.

### WIKI — linked claims / связанные утверждения

WIKI contains typed claims, source spans, interpretations, uncertainty, counterclaims, and review states. It must not replace RAW.

### OUTPUT — published work / опубликованные материалы

OUTPUT contains articles, summaries, translations, visualizations, and reports. Every material factual claim should link back to a WIKI claim and its source lineage. Editorial synthesis must be labelled as synthesis, not quoted source text.

## 3. Core graph entities / Основные сущности графа

- **SourceRecord:** a preserved source or derivative.
- **SourceSpan:** exact page, paragraph, timestamp, line, or image region.
- **Claim:** one atomic proposition that can be assessed.
- **Interpretation:** an explanation of what a source or claim may mean.
- **EvidenceLink:** relationship between a source span and a claim.
- **Counterclaim:** a proposition that contradicts or materially limits another claim.
- **Derivation:** a recorded transformation such as OCR, translation, summary, transcription, or model extraction.
- **Review:** a bounded human or independent assessment.
- **Decision:** an accountable human choice to publish, defer, correct, or reject.
- **OutputRecord:** a public or private result derived from claims.
- **CorrectionEvent:** an append-only record that supersedes an earlier statement without erasing its history.
- **PermissionRecord:** authorization for a defined use, recipient, and purpose.

Suggested relationships:
- SourceRecord HAS_SPAN SourceSpan
- SourceSpan SUPPORTS / CONTRADICTS / CONTEXTUALIZES Claim
- Claim QUALIFIES / CONFLICTS_WITH Claim
- Interpretation INTERPRETS Claim
- Derivation TRANSFORMS SourceRecord or SourceSpan INTO another record
- Review ASSESSES Claim or OutputRecord
- Decision AUTHORIZES / DEFERS / REJECTS publication
- OutputRecord CITES Claim
- CorrectionEvent SUPERSEDES OutputRecord or Claim version
- PermissionRecord AUTHORIZES a specific action on a specified source or derivative

Relationships must have provenance, timestamp, scope, and author/agent identity. A relationship is itself a claim and may be disputed.

## 4. Atomic claim discipline / Дисциплина атомарных утверждений

A claim should express one assessable proposition. Avoid combining a factual statement, causal explanation, moral judgment, and prediction into a single record.

Each claim record should contain:
- claim_id and version;
- exact claim text;
- language;
- claim_type: descriptive, quantitative, causal, interpretive, normative, predictive, or procedural;
- scope: person/group/system, place, period, and conditions where relevant;
- epistemic_state;
- source spans and relation type;
- supporting evidence;
- counter-evidence and alternative explanations;
- assumptions and missing information;
- authoring agent/person and creation time;
- review history and decision status.

Do not force all claims into a binary true/false field. Use scoped states:
- **SUPPORTED_WITHIN_SCOPE**
- **PARTIALLY_SUPPORTED**
- **CONTRADICTED_WITHIN_SCOPE**
- **DISPUTED**
- **INSUFFICIENT_EVIDENCE**
- **UNTESTED**
- **SUPERSEDED**
- **WITHDRAWN**

A status always carries a scope, review date, and explanation. A new source may change the state without deleting the prior history.

## 5. Evidence quality is multidimensional / Качество доказательств многомерно

Do not compress evidence quality into one opaque score. Assess separate dimensions:

1. **Provenance:** can the source's origin and custody be traced?
2. **Authenticity:** what supports the claim that the record is what it purports to be?
3. **Directness:** is the source direct observation, primary record, testimony, or a later summary?
4. **Context:** is the full relevant context available?
5. **Method:** how was the information produced and measured?
6. **Independence:** does it genuinely provide an independent line of evidence?
7. **Corroboration:** are there separate sources supporting the same proposition?
8. **Contradiction:** what credible evidence challenges it?
9. **Temporal fit:** does the source relate to the relevant time?
10. **Scope fit:** does the source actually support the breadth of the claim?
11. **Rights and permission:** may this material be stored, transformed, quoted, or published?
12. **Reviewability:** can another reviewer inspect the underlying material?

A source may be authentic but inaccurate, direct but incomplete, or reliable on one narrow subject but not another. Explain the dimensions rather than inventing a universal source ranking.

## 6. Independence and evidence laundering / Независимость и отмывание доказательств

A copied article, a translation of that article, a summary of the translation, and an AI answer based on the summary are one provenance lineage unless independent evidence is demonstrated.

The graph must preserve:
- original source identity;
- all known intermediate copies;
- transformation steps and tools;
- whether the derivative was checked against the original;
- any omitted or altered context;
- the independent origin, if a second source exists.

Ten websites repeating one press release do not automatically constitute ten independent confirmations. Multiple AI models reading the same source do not create independent evidence of the underlying event.

When independence cannot be established, mark it **NOT ESTABLISHED**.

## 7. Interpretations and competing models / Толкования и конкурирующие модели

The system must preserve more than one interpretation where evidence permits disagreement.

Each interpretation should identify:
- the claim or source being interpreted;
- the interpretive method and assumptions;
- supporting passages;
- contrary passages;
- alternative interpretations;
- what evidence would strengthen or weaken it;
- author and review status.

Do not silently promote a preferred framework into a fact. A model may be useful, internally coherent, or historically influential without being empirically established.

For research projects involving religious texts, historical reconstruction, or an author's distinctive theory, separate:
- the wording of the primary text;
- the wording and choices of a translation or edition;
- the author's interpretation;
- other scholarly or historical interpretations;
- the project's own hypothesis;
- independently corroborated historical or archaeological evidence.

Do not claim that a source proves more than its text and context support. Do not silently substitute one edition or translation for another.

## 8. AI extraction and model uncertainty / Извлечение ИИ и неопределённость модели

AI may propose candidate claims, OCR corrections, translations, entity links, duplicate clusters, and possible contradictions. Every such result begins as **MACHINE_PROPOSED**, not verified fact.

Required metadata:
- model/provider and model version, when available;
- prompt or task template version where lawful and useful;
- date/time;
- input source IDs and exact spans;
- output record ID;
- transformations performed;
- confidence explanation, not merely a numeric score;
- known limitations and unresolved ambiguity;
- human review state.

AI must not fabricate missing page numbers, quotations, authorship, dates, source links, permissions, or corroboration. If extraction is uncertain, preserve the uncertain reading and route it for review.

A language model's agreement with another model is not independent confirmation unless their evidence lineages and methods are independently established.

## 9. Rights and publication gate / Проверка прав и публикации

Storage, analysis, quotation, translation, and public republication are different actions and may have different legal bases.

For each source, record separate states:
- **R0 UNKNOWN**
- **R1 IDENTIFIED**
- **R2 PERMISSION_EVIDENCE_RECORDED**
- **R3 SCOPE_REVIEW_REQUIRED**
- **R4 LIMITED_USE_APPROVED**
- **R5 PUBLICATION_APPROVED**
- **HOLD / DO_NOT_PUBLISH**

These are workflow labels, not legal determinations. Approval must state the permitted use, territory, duration, attribution, permitted transformations, and any restrictions. Permission for one article or one platform must not be generalized to an entire archive.

For the Efremov corpus and any other multi-item collection:
- preserve the catalogue as a catalogue;
- treat every article, edition, image, excerpt, and third-party element as a separate rights-review item;
- distinguish full text from metadata, excerpts, notes, and transcription status;
- do not infer permission for all items from a single permission statement;
- retain source wording and attribution accurately;
- publish only items whose specific release conditions have been reviewed.

A catalogue entry is not a full transcription. A transcription is not a publication license. A user's statement that permission exists is important context but should be linked to the specific permission evidence and scope before public release.

## 10. Contradiction and correction protocol / Протокол противоречий и исправлений

When credible evidence conflicts:
1. Preserve both records and their provenance.
2. Identify whether the conflict is factual, temporal, definitional, methodological, or interpretive.
3. Check whether sources refer to the same event, population, unit, period, and definition.
4. Seek independent review where feasible.
5. Update the claim state and explain why.
6. Keep the prior version discoverable with a superseded/corrected label.
7. Notify downstream outputs where the correction materially affects them.

No silent deletion or rewriting of a disputed claim. Privacy, safety, and lawful removal obligations may require restricting access to personal data; preserve a minimal non-identifying correction event where lawful.

## 11. Publication trace / След публикации

Every substantial OUTPUT should have a trace record:

- output_id, title, version, publication date;
- author/editor and responsible human approver;
- linked claim IDs and versions;
- source IDs and relevant spans;
- included counter-evidence or a note explaining its omission;
- methods and transformations;
- unresolved uncertainty;
- rights/permission checks;
- correction contact or process;
- last review date.

Readers should be able to move from a public statement to the supporting evidence where disclosure is lawful and safe. Private sources may be represented by a restricted evidence reference and a transparent limitation statement.

## 12. Privacy and security boundaries / Границы приватности и безопасности

The graph must not become a public dossier about people.

- Separate public research records from private operational records.
- Store only necessary personal data and restrict access by role and purpose.
- Do not publish exact private locations, personal contact details, identity documents, health information, or private correspondence without a specific lawful basis and informed consent.
- Do not expose complainants, aid recipients, whistleblowers, or vulnerable contributors.
- Apply retention and deletion rules to personal data; an immutable public ledger is not a substitute for lawful data governance.
- Avoid putting personal data or linkable identifiers on public blockchains.
- A digest or pseudonym may still be personal data if it can be linked back to a person.
- Keep access logs and review them proportionately; do not turn security monitoring into participant surveillance.

## 13. Minimal record example / Пример минимальной записи

```json
{
  "claim_id": "claim-opaque-id",
  "version": 1,
  "text": "A narrowly scoped proposition.",
  "language": "en",
  "claim_type": "descriptive",
  "scope": {
    "period": "explicit period or unknown",
    "population": "defined scope or not applicable",
    "conditions": ["stated limitations"]
  },
  "epistemic_state": "INSUFFICIENT_EVIDENCE",
  "evidence_links": [
    {
      "source_id": "source-opaque-id",
      "span_id": "span-opaque-id",
      "relation": "SUPPORTS",
      "lineage_id": "lineage-opaque-id"
    }
  ],
  "counter_evidence": [],
  "assumptions": [],
  "unknowns": ["what has not been established"],
  "created_by": "human-or-agent-id",
  "created_at": "RFC3339 timestamp",
  "review": {
    "state": "NOT_REVIEWED",
    "reviewer": null,
    "reviewed_at": null,
    "scope": null
  },
  "rights_gate": "HOLD"
}
```

This is an illustrative schema, not a production database contract. IDs are opaque and must not encode names or personal information.

## 14. Zero-cost implementation path / Путь реализации без бюджета

**Stage 0 — Markdown specification:** maintain the graph concept in versioned Markdown and CSV/JSON examples. No personal data.

**Stage 1 — Synthetic dataset:** create fictional sources and claims to test provenance, contradiction, rights gates, and correction events.

**Stage 2 — Read-only catalogue:** index public or explicitly authorized sources with stable IDs and source metadata. Keep originals separate from derivatives.

**Stage 3 — Human-reviewed claims:** add atomic claims and evidence links. AI may suggest, but a human records review decisions.

**Stage 4 — Output traceability:** require each published report to list claim IDs, sources, limitations, and rights state.

**Stage 5 — Independent evaluation:** ask an independent reviewer to test sample claims from source to output, including a deliberately misleading or contradictory case.

Do not select a database, blockchain, or hosted platform before data sensitivity, access roles, portability, retention, and export requirements are defined. A plain-text prototype is preferable to a costly or opaque system.

## 15. Acceptance tests / Критерии приёмки

All tests start as **NOT RUN**:

- **KA-01:** every factual claim in a sample report links to at least one source or is labelled unsupported.
- **KA-02:** every cited source span can be located in the preserved source or its documented derivative.
- **KA-03:** OCR and translation derivatives retain a link to the original.
- **KA-04:** copied derivatives are grouped into a common provenance lineage.
- **KA-05:** two summaries of one source do not count as independent corroboration.
- **KA-06:** a counter-source can be attached without deleting the original claim.
- **KA-07:** a claim can be marked DISPUTED or INSUFFICIENT_EVIDENCE without forced binary resolution.
- **KA-08:** correction creates a new version and preserves the prior version's history.
- **KA-09:** a source with HOLD rights status cannot enter a public full-text output workflow.
- **KA-10:** a catalogue record cannot be misrepresented as a completed transcription.
- **KA-11:** a machine-proposed claim remains unverified until reviewed.
- **KA-12:** private personal data is excluded from public output and public ledger examples.
- **KA-13:** an output can be traced to claim versions and source spans.
- **KA-14:** the system can represent two competing interpretations with their assumptions.
- **KA-15:** an independent reviewer can reproduce the reasoning path for a sample claim.

Each test record must state version, date, environment, sample IDs, expected and observed result, reviewer, evidence, and limitations. A test plan is not a passed test.

## 16. Open governance questions / Открытые вопросы управления

Before real use, reviewers must determine:
- who may create, edit, approve, or restrict each record class;
- how reviewer independence and conflicts are checked;
- how corrections and appeals are handled;
- what source types and personal-data categories are excluded;
- how rights evidence is assessed for each publication type;
- which retention and deletion obligations apply;
- how exports and backups are protected;
- how model/provider changes affect reproducibility;
- how public readers can report an error without exposing themselves.

## 17. Non-negotiable statement / Неизменяемое положение

**The Atlas records the path from evidence to conclusion; it does not turn a conclusion into truth by recording it.**

**Атлас фиксирует путь от доказательства к выводу; он не превращает вывод в истину только потому, что тот внесён в систему.**

**Deployment:** NOT DEPLOYED.  
**Independent review:** NOT COMPLETED.  
**Acceptance tests:** NOT RUN.  
**Legal and rights review:** NOT COMPLETED.  
**Operational status:** NOT ESTABLISHED.
