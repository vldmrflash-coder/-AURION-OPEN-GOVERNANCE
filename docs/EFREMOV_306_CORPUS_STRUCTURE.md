# AURION — Structure of the 306-Item Efremov Corpus

**Document ID:** AURION-EFREMOV-CORPUS-002  
**Status:** Initial structural analysis of the Library EPUB  
**Version:** 1.0  
**Date:** 2026-12-18

## 1. Inspection result

The Library EPUB identified as the TotalRecall2019 306-article collection was programmatically inspected as a ZIP-based EPUB package.

Observed:
- 584 total EPUB package entries;
- exactly 306 XHTML files matching `OEBPS/article-NNN.xhtml`;
- sequential article identifiers from 001 through 306;
- each inspected XHTML entry contains a title element and a source-link pattern;
- source metadata includes a displayed publication date and an original-publication URL for the inspected entries.

This verifies the internal structure of this EPUB snapshot. It does not independently verify the truth of article contents, the continuing availability of every URL, or the authorship of every item.

## 2. Critical structural distinction

The 306 entries are not one uniform genre.

| Sequence | Count | Initial structural class | Required treatment |
|---|---:|---|---|
| 001–278 | 278 | Essay/article publications | Reconstruct argument, authorial thesis, citations, claims, and polemical context |
| 279–306 | 28 | Long-form biblical text editions/transcriptions | Identify underlying witness, transcription, normalization, translation, editorial role, and publication provenance |

The second group contains long-form old-script biblical text entries, including multi-part material associated with Jeremiah, Isaiah, Sirach, Psalms, Judges, Joshua, Deuteronomy, Numbers, Leviticus, Exodus, and Genesis. The exact book/part mapping is available in the catalog and must be checked against each full text.

Do not count all 306 entries as 306 equivalent essays. Do not attribute every word in the 28 text editions to Efremov as original prose. The responsible bibliographic distinction is author, translator, transcriber, editor, source witness, and publisher.

## 3. Approximate corpus scale

The initial extraction pass counted approximately 847,706 whitespace/tokenized word units across the 306 XHTML entry bodies. This is a machine-derived estimate, not a scholarly word count. It may include headings, quoted passages, metadata, and transcription artifacts. The exact count depends on tokenization and editorial segmentation.

The displayed publication metadata spans 46 distinct date strings in the EPUB snapshot. Dates are preserved as displayed; they have not all been independently verified against original platform records.

## 4. Catalog

The machine-readable catalog is:

- `data/EFREMOV_306_ARTICLE_CATALOG.csv`

Each row contains:
- stable AURION article ID;
- sequence number;
- preserved title;
- displayed publication date;
- original URL;
- EPUB internal path;
- approximate word count;
- preliminary topic tags;
- SHA-256 hash of the extracted XHTML entry bytes;
- content class;
- source-presence status;
- authorship caution.

The per-entry hash identifies the exact extracted XHTML bytes used to create the catalog row. It does not prove that the publication is authentic, that the text was not changed before entering the EPUB, or that the attributed author is correct.

## 5. Preliminary thematic tags

The catalog uses deliberately broad, automated discovery tags:
- Biblical textual criticism;
- Biblical interpretation and theology;
- Lexicology and etymology;
- Historical and documentary claims;
- Ethics and social criticism;
- Canonical and manuscript corpus.

These tags are overlapping search aids, not a scholarly classification or final thematic analysis. Their counts must not be interpreted as a percentage of the author's work or as a quality judgment. Human review must add more precise themes, subthemes, biblical references, lexical topics, genres, and series membership.

## 6. Why article numbering must remain stable

The sequence in the EPUB is a container order. It may not represent chronology, original article numbering, a complete publication history, or a deliberate authorial sequence.

AURION assigns stable IDs `EFREMOV-306-NNN` and preserves:
- the EPUB sequence;
- any original numbering found in the article;
- any archive filename identifier;
- any original platform URL;
- aliases and crosswalks to older catalogs.

Never renumber an article by overwriting its original identifier. Add a mapping record instead.

## 7. Reconciliation still required

The ZIP archive contains 280 file entries, while the EPUB contains 306 article XHTML entries. An older archive catalog and index may report different numbers because they count files, articles, summaries, links, images, and other records differently.

Required reconciliation:
1. inventory every archive member;
2. identify all Efremov-related files;
3. match by original URL, normalized title, article number, and content fingerprint;
4. identify full-text, partial-text, summary-only, link-only, duplicate, and missing records;
5. record uncertain matches without forcing them;
6. compare the 28 text editions with their underlying source and editorial metadata;
7. publish a reconciliation report with explicit count definitions.

The current data does not justify claiming that all materials in the ZIP and all 306 EPUB entries have already been matched.

## 8. Current status

Completed:
- EPUB materialized from the Library;
- EPUB package inspected;
- 306 article XHTML entries counted;
- titles, displayed dates, URLs, internal paths, approximate word counts, and per-entry hashes extracted;
- 278/28 structural distinction recorded;
- CSV catalog committed to the AURION repository.

Not completed:
- original byline verification for every item;
- live source URL checks;
- complete comparison against all 280 ZIP members;
- complete duplicate and missing-article reconciliation;
- manuscript and edition provenance for the 28 text entries;
- deep semantic tagging and full article dossiers;
- independent claim verification.

The distinction between completed and pending work is mandatory for all AURION reporting.


## 9. Correction to the initial genre description

An initial summary described entries 001–278 too broadly as essay/article publications. That label is not sufficiently precise and is corrected here.

The first 278 sequence positions are a **mixed publication set**. They include argumentative articles, lexical and theological essays, textual comparisons, translations, reproductions of biblical material, and at least some third-party textual material. Examples identified by direct structural inspection include:
- entry 013, *Плач пророка Иеремии* — a long scriptural text reproduction/compilation;
- entry 016, Ezekiel 18 — an author-attributed translation with commentary;
- entry 018, 2 Peter — a translation/text edition with commentary;
- entry 238, James — a text attributed in the title to preparation by O. P. Likhacheva;
- entry 276, 1 Peter — a translation/text edition.

This list is not claimed to be exhaustive. Other entries may contain substantial source text, translation, or editorial material. The correct procedure is item-level classification after reading the complete item. Until then, the register uses the cautious label `PROVISIONAL_ARGUMENTATIVE_OR_MIXED_PUBLICATION_NOT_YET_CLASSIFIED`.

The phrase “278 essays” must not be used as a factual description of the corpus. The accurate description is “the first 278 sequence entries, provisionally mixed, with item-level genre classification pending.”

## 10. Dossier progress register

A separate CSV, `data/EFREMOV_278_DOSSIER_REGISTER.csv`, records each of the first 278 sequence entries, its exact title, displayed date, source URL, EPUB path, extracted-source hash, approximate body size, block count, outgoing internal-link count, provisional content class, and deep-review status.

Only entries 001–003 are marked `DEEP_REVIEWED_V1` because those three source texts have been read and reconstructed in the published dossier. Entries 004–278 remain `NOT_YET_DEEP_REVIEWED`. A catalog row or automated topic tag is not a completed dossier.
