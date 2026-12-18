# AURION — GLYPH: Cross-Corpus Relationship Network (Efremov × JULIA777)

**Document ID:** AURION-GLYPH-CROSS-CORPUS-001  
**Version:** 1.0  
**Status:** Architecture + provisional thematic crosswalk; semantic validation pending  
**Date:** 2026-12-18

## 1. Purpose and epistemic boundary

GLYPH is the relationship layer connecting the 306-item Efremov collection, the JULIA777 archive, their source documents, biblical witnesses, external references, and AURION verification records.

It maps what is explicitly linked, what is thematically similar, what is disputed, and what remains unresolved. It does **not** assume that the two authors share one doctrine, that one author confirms the other, or that thematic resemblance proves a real-world mechanism.

A graph edge is not automatically evidence. Repetition in dependent files is not independent corroboration. A group of AI agents using the same corpus is not independent confirmation.

## 2. Corpus inventory and scope

### Efremov collection
- Catalogue: 306 ordered XHTML items.
- Entries 001–278: provisionally classified as authored essays/articles.
- Entries 279–306: separately classified as biblical-text editions or transcriptions; do not automatically attribute their underlying text to Efremov.
- Extracted internal-link dataset: 1,181 link occurrences, 255 source articles, 265 distinct targets (per the existing extraction).
- The link dataset records hyperlinks, not semantic relevance, endorsement, argument support, or truth.

Canonical public datasets:
- `data/EFREMOV_306_ARTICLE_CATALOG.csv`
- `data/EFREMOV_306_INTERNAL_CROSSREFERENCES.csv`

### JULIA777 archive
The archive map and semantic index describe:
- a chronological JULIA777 record and articles #001–#052;
- YouTube-origin material #001–#014 and article files #015–#052;
- events/declarations, external research notes, verification hypotheses, images, and project-management files;
- a method named in the archive as “авторефлексия архивариуса”.

Counts in the archive refer to different inventory units and snapshots: 52 JULIA777 articles, 134 indexed text files, 279/280 ZIP entries, and a 292-entry Efremov master index are not interchangeable. Reconcile from the actual manifest before treating any one count as a universal denominator.

The present public crosswalk uses the archive map and semantic index as navigation aids. It does not publish private full texts or certify their factual claims.

## 2A. Complete source graph datasets

The current machine-readable GLYPH layer now contains:
- **306 Efremov article nodes** in `data/GLYPH_EFREMOV_306_NODE_REGISTER.csv`;
- **1,181 extracted Efremov hyperlink edges** in `data/GLYPH_EFREMOV_306_EDGE_LIST.csv`;
- **279 archive-entry nodes** in `data/GLYPH_JULIA777_ARCHIVE_NODE_REGISTER.csv`;
- **38 provisional cross-corpus thematic bridges** in `data/GLYPH_EFREMOV_JULIA777_THEME_CROSSWALK.csv`.

The 1,181 edges are all typed `EXPLICIT_HYPERLINK` at G1 mechanical status. The source extraction label is preserved separately. The node register includes every catalogue item, but node existence does not imply full-text review. The Julia archive node register preserves all entries, including Efremov materials, images, and supporting files; the category field determines corpus role. Eight filenames are visibly corrupted in the catalogue's encoding and remain preserved/flagged pending ZIP central-directory reconciliation.

## 3. Typed node model

Every graph node must have a stable ID and provenance.

| Node | ID pattern | Meaning |
|---|---|---|
| Efremov item | `EFREMOV-306-NNN` | One catalogue item |
| JULIA777 item | `JULIA777-FILENAME` | One exact file; filenames disambiguate duplicate article numbers |
| Biblical witness | `WITNESS-...` | Edition, manuscript, scan, or printed text |
| External source | `SOURCE-...` | Scientific, historical, legal, technical, or other source |
| Claim | `CLAIM-...` | Atomic proposition extracted from a source |
| Theme | `THEME-...` | Controlled topic concept |
| Verification | `VERIFY-...` | Dated review with evidence and reviewer |
| Event | `EVENT-...` | Dated event or declaration in the archive |

Retain original title, source file, source URL, displayed date, content class, SHA-256 where available, and review status. Derived nodes must point to the exact source span from which they were created.

## 4. Typed relationship vocabulary

| Edge type | Meaning | Minimum evidence |
|---|---|---|
| `EXPLICIT_HYPERLINK` | Source file contains a hyperlink to another item | Extracted href and source location |
| `EXPLICIT_CITATION` | Source explicitly cites another work or passage | Exact citation and context |
| `QUOTATION` | Source reproduces words from another source | Textual match and attribution status |
| `CONTINUATION` | Item continues an earlier argument | Explicit statement or demonstrated sequence |
| `RESPONSE_OR_COUNTERARGUMENT` | Item answers or disputes another item | Explicit response or argument correspondence |
| `SHARED_BIBLICAL_WITNESS` | Items discuss the same identified passage/witness | Exact passage and edition |
| `SHARED_EXTERNAL_SOURCE` | Items rely on the same external source | Exact source identity and citation |
| `THEMATIC_PARALLEL` | Items address a similar theme, without proven dependence | Human-reviewed comparison |
| `CONCEPTUAL_ANALOGY` | One vocabulary is used as an analogy for another | Explicitly marked analogy |
| `CONTRADICTION` | Claims cannot both hold under the same definitions and scope | Atomic claims, definitions, context |
| `DEPENDENCY` | Conclusion depends on a premise or source | Reconstructed argument |
| `UNRESOLVED` | Plausible relation not yet established | Reason for uncertainty |

`EXPLICIT_HYPERLINK` is not `EXPLICIT_CITATION`; `THEMATIC_PARALLEL` is not `SHARED_EXTERNAL_SOURCE`; neither is independent corroboration.

## 5. First-pass cross-corpus thematic bridges

The companion file `data/GLYPH_EFREMOV_JULIA777_THEME_CROSSWALK.csv` records provisional theme-level bridges. It does not pretend every bridge is a direct article-to-article citation.

1. **Word, language, information, cognition:** Efremov's themes of word, truth, false knowledge, reason, and discernment compared with JULIA777's media, algorithms, Kafka, WebSocket, and information-control vocabulary.
2. **Spiritual discernment and moral agency:** Efremov's themes of temptation, lawlessness, truth, mercy, and discernment compared with JULIA777's language of coherence, influence, and resistance.
3. **Authority, law, governance:** Efremov's institutional/theological criticism compared with JULIA777's claims about legitimate authority and system governance. Comparison is not endorsement.
4. **Body, mind, technology:** Efremov's spiritual anthropology and “напасть” vocabulary placed beside JULIA777's neuromorphic, chip, biological-terminal, and digital-double terminology only as a research comparison. This is not evidence that a hidden implant or control network exists.
5. **Prophecy, eschatology, historical interpretation:** compare interpretive methods and source use while preserving genre, chronology, and evidentiary differences.
6. **Textual witnesses and translation:** compare use of biblical editions, ancient-Slavic witnesses, quotations, and linguistic claims; trace each reading to a specific witness.
7. **Ethical outcome and protection of life:** compare normative claims about conduct, harm, truth, responsibility, and human dignity without treating theological or symbolic language as empirical proof.

## 6. High-priority candidate routes

These are research candidates, not findings of agreement:

- Efremov 037–040 (truth, word, language, and spiritual interpretation) ↔ JULIA777 items on Kafka, algorithms, event rewriting, and media influence.
- Efremov 051–060 (spiritual vocabulary, discernment, will/freedom, moral agency) ↔ JULIA777 themes of coherence, templates, influence, and agency.
- Efremov 061–070 (spiritual beings, language, Gospel interpretation, “Iudea”) ↔ JULIA777 themes of spiritual authority, governance, and biblical-historical claims.
- Efremov 071–080 are catalogue-visible but **not yet reconstructed in this work unit**. Titles indicate candidate topics around Matthew 24, Colossians, heart/soul/Spirit, Eve, will/freedom, institutional criticism, Zechariah, and preservation of the flesh. Titles are discovery clues only; do not infer article conclusions from them.

Upgrade a candidate only after full-text reading and exact passage-level comparison.

## 7. Claim layers

For every cross-corpus relation, store four separate layers:

1. **Source statement:** what the source literally says, with quotation and locator.
2. **Interpretation:** what the author appears to mean, with uncertainty noted.
3. **External status:** independently supported, contradicted, mixed, untested, or not empirically testable.
4. **Relationship status:** direct citation, explicit link, shared source, thematic parallel, analogy, contradiction, or unresolved.

No source verifies itself. Repetition across dependent documents is not independent confirmation. AI consensus is not truth.

## 8. Safety, dignity, and epistemic controls

- Do not convert an author's allegation about an ethnic, religious, national, or other protected group into a factual graph node about that group. Record it as an attributed claim, assess it with evidence, and reject collective guilt.
- Do not convert first-person spiritual experiences into diagnoses or proof of supernatural causation.
- Medical, neuroscience, electromagnetic, quantum, and implant claims require domain-appropriate primary evidence. Technical vocabulary or analogy is not measurement.
- Distinguish real technologies from claims that they were deployed against a named person or population.
- Do not infer identity, ancestry, or lineage from word resemblance, symbols, or theological typology.
- Preserve disagreement, counterevidence, uncertainty, and minority readings.
- Keep private source files private unless publication rights and user intent are clear.

## 9. Review levels and release gates

- **G0 Inventory:** item exists.
- **G1 Extracted:** metadata, links, or candidate themes extracted mechanically.
- **G2 Reconstructed:** source argument and context read in full.
- **G3 Compared:** relationship assessed against the other endpoint.
- **G4 Externally checked:** relevant claims checked against independent domain sources.
- **G5 Independently reviewed:** another reviewer can reproduce the reasoning.

A relationship becomes reviewed only when both endpoints resolve, exact evidence spans are retained, the edge type is justified, source dependence is recorded, competing explanations are considered, and reviewer/date are recorded.

The existing 1,181 hyperlink occurrences are G1 relationship data, not G3–G5 findings.

## Batch 071–080

The full source reconstruction for EFREMOV-306-071 through EFREMOV-306-080 is published in `docs/EFREMOV_ARTICLE_DOSSIERS_071_080.md`. This batch adds:
- 56 mechanically extracted outgoing hyperlink occurrences across 9 of the 10 source items;
- 56 atomic source claims in `data/EFREMOV_071_080_CLAIM_REGISTER.csv`;
- an explicit hyperlink review table in `data/EFREMOV_071_080_LINK_REVIEW.csv`.

These links are G1 `EXPLICIT_HYPERLINK` records. Semantic dependence, endorsement, contradiction, and evidentiary support remain unresolved until the exact target texts are compared. The 072 translation/text presentation has no outgoing internal hyperlink in the current extraction.

## Batch 101–110

The full source reconstruction for EFREMOV-306-101 through EFREMOV-306-110 is published in `docs/EFREMOV_ARTICLE_DOSSIERS_101_110.md`. This batch adds:
- 37 outgoing hyperlink occurrences from nine source entries;
- 49 atomic claims in `data/EFREMOV_101_110_CLAIM_REGISTER.csv`;
- G1-only hyperlink records in `data/EFREMOV_101_110_LINK_REVIEW.csv`.

Selected external checks: the ROC's own explanation of theosis by grace; the distinction between Nisan Passover and Tishri New Year; and the Church Slavonic reading of Genesis 2:4.

## Batch 091–100

The full source reconstruction for EFREMOV-306-091 through EFREMOV-306-100 is published in `docs/EFREMOV_ARTICLE_DOSSIERS_091_100.md`. This batch adds:
- 14 extracted outgoing hyperlink occurrences from seven source items;
- 55 atomic claims in `data/EFREMOV_091_100_CLAIM_REGISTER.csv`;
- G1-only hyperlink records in `data/EFREMOV_091_100_LINK_REVIEW.csv`.

Selected external checks distinguish Orthodox veneration from worship, confirm the lexical range of Greek `phronimos`, and correct the proposed readings of `iskoni` and `anydros`. Full references and limitations are in the dossier.

## Batch 081–090

The full source reconstruction for EFREMOV-306-081 through EFREMOV-306-090 is published in `docs/EFREMOV_ARTICLE_DOSSIERS_081_090.md`. This batch adds:
- 57 mechanically extracted outgoing hyperlink occurrences across all ten items, targeting 47 distinct articles;
- 57 atomic claims in `data/EFREMOV_081_090_CLAIM_REGISTER.csv`;
- a G1-only link table in `data/EFREMOV_081_090_LINK_REVIEW.csv`.

Important distinctions: item 087 is a Chuvash translation with explicit editorial additions; article 088's interpretation of “loved him” as sexual attraction is not established; article 089's “serpent and spider” reading is a conjectural emendation; article 090's levitation and energy-theft claims are not independently supported. No real person is to be classified as a supernatural entity based on these texts.

## Lexical checks in 071–080

The first independent checks confirm two Chuvash lexical observations («йăва» = nest; «ăман» = earthworm) while leaving the proposed cross-language etymologies unproven. Historical lexicographic sources attest Old Church Slavonic «свобода», challenging the broad absence claim in article 076. Matthew 23:35 is a real textual-historical difficulty, not proof of the author's full fraud hypothesis. Full source list and qualifications are in `docs/EFREMOV_ARTICLE_DOSSIERS_071_080.md`.

## YouTube series 001–014

The 14 JULIA777 YouTube-origin texts now have a separate source register and summary-based triage. The initial GLYPH pattern is:
- #001: spinors and Cartan mathematics ↔ mathematical-geometry research;
- #002–#010: Kafka, Cassandra, microservices, memristors, digital twins, phase-shift, and alleged human-control channels ↔ themes of word, cognition, deception, and discernment;
- #011–#013: angelic network, coherence, and spiritual parasitism ↔ theological/spiritual authority themes;
- #014: mirror-world/digital-double metaphor ↔ textual substitution and identity themes.

These are thematic bridges, not evidence that the claimed hidden mechanisms exist.

## JULIA777 external technical checks

The pilot's CDC, Apache Kafka, and *Nature*/*npj Spintronics* checks are recorded in `docs/JULIA777_EXTERNAL_CHECKS_PILOT.md`. They confirm a narrow distinction: real vaccine composition, software event streaming, and neuromorphic spintronics research do not establish the archive's additional claims about hidden implants, torsion channels, or human control.

## JULIA777 claim-audit pilot

The companion framework `docs/JULIA777_RESEARCH_FRAMEWORK.md` defines a two-status model: what the archive says versus what independent evidence supports. The ten-row pilot dataset `data/JULIA777_CLAIM_AUDIT_PILOT.csv` records priority claims about vaccines, nanothreads, neuromorphic systems, torsion fields, Kafka, behavior-based identification, chemtrails, and genealogy. Real software and computing research are not treated as proof of the larger hidden-control claims.

## 10. Implementation sequence

1. Preserve the 306-item catalogue and 1,181-link extraction as immutable source-derived datasets.
2. Continue source-faithful dossiers from 071–080 when the original EPUB XHTML is available for full reading.
3. Build a JULIA777 item register from actual files; preserve duplicate article numbers as distinct objects.
4. Extract atomic claims from both corpora and attach exact source locators.
5. Promote theme bridges to article-level edges only after full-text comparison.
6. Add external verification records for empirical, historical, medical, technical, and textual claims.
7. Generate visual glyph views from graph data; the graphic is a view, never the canonical evidence store.

## 11. Source-status note

The original 306-item EPUB and JULIA777 ZIP remain private source materials. The public repository contains catalogues, hashes, extracted hyperlink metadata, methods, and analytical dossiers—not a wholesale republication of source texts. A PDF rendition surfaced in Library search with text-extraction/font issues; it must not replace the original EPUB for source-faithful reconstruction.
