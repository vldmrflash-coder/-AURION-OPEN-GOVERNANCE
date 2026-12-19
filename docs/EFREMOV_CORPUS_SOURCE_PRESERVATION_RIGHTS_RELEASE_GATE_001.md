# EFREMOV CORPUS — SOURCE PRESERVATION, RIGHTS & RELEASE GATE 001

**Version:** 1.0.0  
**Status:** Governance proposal; operational checklist, not a legal opinion  
**Date:** 2026-12-19  
**Scope:** The 306-item TotalRecall2019 collection and any future Efremov-related materials

## 1. Purpose

This protocol prevents AURION from confusing possession, attribution, integrity, authorship, permission, and publication rights. These are separate questions and must be recorded separately for every item and every media component.

The goal is twofold: preserve the author's wording faithfully and publish only what AURION has a defensible basis to distribute.

## 2. Five questions that must never be collapsed

For every item, record separate answers:

1. **Possession:** Do we have a copy, and where did it come from?
2. **Integrity:** Can we show that the preserved bytes have not changed (for example, by a recorded SHA-256 hash)?
3. **Attribution:** Who created the text, image, translation, transcription, compilation, or edition?
4. **Authority:** Who holds the relevant rights, and what evidence supports that conclusion?
5. **Permission and scope:** Which actions are permitted — preservation, private study, quotation, public display, full-text redistribution, translation, adaptation, commercial use, or model training — and under what limits?

A positive answer to one question does not answer the others. A hash does not prove authorship or permission. A public URL does not grant a reuse license. An attribution note is not a license.

## 3. Evidence already recorded for the 306-item collection

The repository's provenance report records the following evidence and limitations:

- The collected EPUB contains 306 XHTML article files and has a recorded SHA-256 hash.
- The collection metadata identifies the VK collection/creator, not an independently authenticated author identity for every item.
- The current catalogue classifies 278 records as essay/article items and 28 as biblical text editions/transcriptions.
- The collection attributes the 278 essay/article items to Pyotr Vladimirovich Efremov, while item-level original byline verification remains incomplete.
- The collected materials include a passage headed «К читателю моих статей» that instructs readers to copy, preserve, use, and disseminate the author's articles through the internet.
- The user reports that he previously published Efremov's articles on VK with the author's permission.
- The collected passage is documentary evidence in the archive, but the repository report does not claim that a signed contract or the original VK page has been independently authenticated.

These facts support a carefully attributed preservation workflow for the author's own articles. They do not create a blanket permission for every item, every embedded asset, or every possible use.

See: `docs/EFREMOV_306_CORPUS_PROVENANCE_IMPORT_STATUS_001.md`.

## 4. Item classes and default release treatment

| Material class | Current collection count | Required treatment |
|---|---:|---|
| Essay/article attributed by the collection to Efremov | 278 | Preserve RAW; verify byline and item scope; record the authorial instruction and any item-specific evidence; public full-text release only after the release gate below |
| Biblical text editions/transcriptions | 28 | Separate rights and source-edition review; do not assume these are original Efremov prose or covered by the author's instruction |
| Embedded photographs, scans, diagrams, illustrations | 271 images reported in EPUB introduction | Item-level creator/source/license/privacy review; do not assume text permission covers images |
| Third-party quotations and excerpts | Not yet counted | Identify source and applicable quotation/reuse basis; retain attribution and context |
| Future translations and adaptations | Not yet created or fully inventoried | Record translator/editor and derivative lineage; review underlying work rights separately |

Counts describe the collected EPUB classification, not a final legal rights determination.

## 5. Release states

Use one state per item and, where needed, per embedded component:

- **R0 — INVENTORIED:** item identified; no rights conclusion.
- **R1 — PRESERVED:** source copy stored with provenance and integrity metadata; preservation does not imply publication permission.
- **R2 — ATTRIBUTION REVIEWED:** creator/roles and source evidence recorded; unresolved authorship remains explicitly unknown or collection-attributed.
- **R3 — RIGHTS REVIEWED:** likely rights holder and relevant rights basis documented; this is not a legal guarantee.
- **R4 — PUBLICATION AUTHORIZED:** evidence supports the specific public use, format, territory, and conditions; privacy and third-party components separately cleared.
- **R5 — PUBLISHED & MONITORED:** published with source attribution, version/hash, rights note, correction route, and review date.
- **HOLD — RESTRICTED:** disputed, unclear, privacy-sensitive, or third-party rights unresolved.
- **WITHDRAWAL REVIEW:** a rights holder or affected person has requested correction, restriction, or cessation of future use.

No automated process may promote an item to R4 solely because a file exists, a hash matches, a collection labels it with an author's name, or an AI agent recommends publication.

## 6. Permission matrix

A permission record must name the work and the permitted action. Use separate flags or records for:

- preservation / backup;
- private research and analysis;
- short quotation with attribution;
- public linking to the source;
- public display of an excerpt;
- full-text public redistribution;
- translation;
- adaptation or abridgement;
- commercial reuse;
- sublicensing;
- model training or dataset ingestion;
- use of a person's name, image, voice, or personal data.

Do not infer a permission from another permission. In particular:
- permission to preserve does not automatically mean permission to redistribute;
- permission to publish an article does not automatically cover its photographs or quoted third-party works;
- permission to translate does not automatically authorize commercial licensing of the translation;
- permission to publish on one platform does not automatically resolve every platform, territory, or use;
- no model-training permission is inferred from repository publication.

Where the evidence does not establish a permission, mark it **UNKNOWN / NOT ESTABLISHED**, not “probably allowed”.

## 7. Immutable source and derivative handling

For every article:

1. Preserve the original EPUB and extracted XHTML as RAW.
2. Record SHA-256 for the complete EPUB and each extracted source file.
3. Keep the existing IDs `EFREMOV-306-001` through `EFREMOV-306-306`; never renumber to hide corrections.
4. Preserve source title, URL, displayed date, collection metadata, and original markup where practical.
5. Create readable Markdown only as a derivative. Record extraction tool/version, date, transformations, and hash.
6. Compare the derivative line-by-line or by a documented reproducible method against source XHTML.
7. Mark OCR/extraction uncertainties; do not silently repair spelling, punctuation, paragraph order, links, or headings.
8. Keep commentary, fact-checking, translation, and AI analysis in separate files linked to the RAW source.
9. If a correction is needed, create a new derivative version and a change record. Never rewrite the preserved original.

A content hash proves byte-level identity only. It does not prove that the source was authentic when acquired.

## 8. Required item-level record

Minimum fields:

- `article_id`, title, source URL, collection ID;
- source file path, source-file SHA-256, EPUB SHA-256;
- acquisition date and source publication date (with uncertainty);
- content class: essay/article / biblical edition / transcription / image / third-party excerpt / other;
- attribution status: verified / collection-attributed / disputed / unknown;
- creator roles: author / translator / editor / transcriber / compiler / publisher / photographer / unknown;
- rights holder and evidence reference, or unknown;
- permission evidence reference, exact wording/location, date, scope, limitations, and authentication status;
- permitted actions and prohibited/unknown actions;
- privacy and third-party component review;
- release state, reviewer, review date, and next review;
- derivative IDs and transformation log;
- correction/contact route.

Do not publish private correspondence or identifying documents as proof. A redacted evidence summary may be published where safe and lawful.

## 9. Review procedure for a rights concern

1. Acknowledge the request without assuming bad faith.
2. Preserve relevant source and audit records.
3. Temporarily restrict the disputed item if there is a credible risk of infringement or privacy harm.
4. Identify the exact item, rights claimed, and requested remedy.
5. Invite relevant evidence through a private, appropriate channel; do not ask people to post sensitive documents publicly.
6. Review text and embedded assets separately.
7. Seek qualified legal advice where the issue cannot be resolved confidently.
8. Record the decision, reasons, limits, and appeal/correction route.
9. Apply the result to future publication and derivatives; do not promise deletion from every fork, cache, or archive.

AI may help organize evidence but cannot finally adjudicate ownership, consent, or infringement.

## 10. Publication checklist

Before a full-text item is made public, a human reviewer must confirm:

- [ ] The item is correctly identified and its source is recorded.
- [ ] The original has been preserved and its hash recorded.
- [ ] Attribution is evidence-based and uncertainty is visible.
- [ ] The permission basis covers the specific public redistribution proposed.
- [ ] Third-party quotations, images, scans, and embedded media have separate review.
- [ ] Personal data and private correspondence have been screened.
- [ ] The derivative is checked against the original and labelled as a derivative.
- [ ] A correction/contact route and review date are included.
- [ ] The publication does not imply a broader license than the evidence supports.

If any mandatory item fails, keep the full text in controlled preservation and publish only a safe catalogue record or source link, where appropriate.

## 11. Immediate work plan

1. Preserve the EPUB and calculate/verify per-file hashes for all 306 XHTML files.
2. Rebuild the first Markdown transcription directly from XHTML and compare it to the existing working transcription.
3. Create a 306-row rights-status register without changing existing catalogue IDs.
4. Separate the 278 essay/article records from the 28 biblical editions/transcriptions.
5. Reconcile the 278 records against the author's own website index and original VK pages, recording unavailable sources honestly.
6. Review images and third-party excerpts independently.
7. Release only items that reach R4; keep the remainder visibly on hold.
8. Publish the release register and correction procedure, not private permission documents.

## 12. Current status and legal boundary

This document is a governance and preservation protocol, not a legal opinion and not a substitute for advice from a qualified copyright lawyer familiar with the applicable jurisdictions. The repository has no root `LICENSE` file in the checked snapshot; no project-wide license is asserted here.

**Current factual status:** the 306-item catalogue exists; the EPUB contains 306 source XHTML files; one working transcription is identified; full-text publication of all 278 essay/article items is not complete; item-level attribution and rights review remain incomplete.

**Core rule:** preserve faithfully, attribute honestly, publish within evidenced permission, and never let technical access masquerade as legal authority.
