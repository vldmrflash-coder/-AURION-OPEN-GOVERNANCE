# AURION Research Corpus — JULIA777 & Pyotr Vladimirovich Efremov

**Document ID:** AURION-CORPUS-001  
**Status:** Source-corpus registration and ingestion specification  
**Version:** 1.0  
**Date:** 2026-12-18

## 1. Purpose

AURION registers the JULIA777 archive and the 306-article collection by Pyotr Vladimirovich Efremov as a dedicated research corpus. The corpus is intended to support source-preserving research, claim extraction, cross-reference analysis, critical review, and traceable publication.

This registration does **not** declare every statement in the corpus true, independently verified, scientifically established, or endorsed by AURION. It records the materials as authored source material and establishes a disciplined method for working with them.

## 2. Source inventory currently located in the user's ChatGPT Library

The following source files were located in the user's Library. They are source assets, not yet files committed to this public Git repository.

| Asset | Library filename | Recorded size | Current description |
|---|---|---:|---|
| Combined source archive | `EFREMOV_JULIA777_ARCHIVE_2026-08-30_v27.zip` | 90,602,032 bytes | Archive containing materials associated with Efremov and JULIA777 |
| 306-article collection | `cli-uploads_XcQRYkfXahomzHDGJiDcsibfm35mURuq_g9ya_PZVQZKlscwm6hlWGy_totalrecall2019_306_articles.epub` | 73,111,162 bytes | EPUB reported to contain XHTML articles `article-001` through `article-306` |
| 306-article PDF | `TotalRecall2019_306_articles.pdf` | 2,421,775 bytes | Derived PDF edition |
| 306-article DOCX | `TotalRecall2019_306_statey_polnye_teksty.docx` | 2,179,880 bytes | Derived editable text edition |
| Corpus semantic index | `EFREMOV_JULIA777_semantic_index.csv` | 262,049 bytes | Search/catalog index of archive items |
| Corpus semantic index | `EFREMOV_JULIA777_semantic_index.md` | 309,947 bytes | Readable index |
| Full catalog | `EFREMOV_JULIA777_full_catalog.csv` | 49,716 bytes | Catalog of indexed archive contents |
| Full catalog | `EFREMOV_JULIA777_full_catalog.md` | 24,931 bytes | Readable catalog |
| Analytical map | `EFREMOV_JULIA777_analytical_map.md` | 15,079 bytes | Research map |
| Preliminary 306 catalog | `efremov_306_catalog_preliminary.csv` | 119,754 bytes | Preliminary article catalog |
| Claim register | `EFREMOV_JULIA777_claim_register.csv` | 7,886 bytes | Extracted claims register |
| Claim-audit pilot | `EFREMOV_JULIA777_claim_audit_pilot.csv` | 6,035 bytes | Pilot claim audit |

The Library also contains related HTML and workflow files. The inventory above is a discovery snapshot, not a complete manifest of every file inside the ZIP.

**Important count distinction:** an earlier archive inventory described approximately 280 archive entries (with reported categories of text, images, and PDFs); the EPUB contains 306 article documents; an older workflow/index snapshot reports 292 indexed articles. These are different counting units and snapshots. They must not be treated as interchangeable or silently reconciled. The 306-article EPUB is the current identified 306-item source collection; its article-by-article reconciliation against the ZIP and earlier 292-entry index remains a task.

## 3. Corpus separation

The corpus must preserve distinct authorship and source classes:

1. **EFREMOV** — articles and other materials authored by Pyotr Vladimirovich Efremov.
2. **JULIA777** — authored posts, statements, notes, diagrams, images, and other materials attributed to JULIA777.
3. **ARCHIVE METADATA** — filenames, dates, source URLs, index entries, screenshots, and catalog records.
4. **DERIVED RESEARCH** — summaries, translations, OCR, extracted claims, annotations, and AI-generated analyses.
5. **EXTERNAL EVIDENCE** — independent primary sources, scholarly literature, official records, experiments, and other materials used to test claims.

Do not merge these classes. A derived summary is not the original article. A screenshot is not automatically equivalent to the original publication. An attribution in a filename or index is a lead to verify, not proof of authorship.

## 4. Preservation and ingestion rules

- Preserve original files unchanged in a read-only **RAW** area wherever technically and legally possible.
- Store normalized text, OCR, metadata, and machine-readable extraction as separate derived objects.
- Store reviewed, cross-linked knowledge in **WIKI**; store reports and generated outputs in **OUTPUT**.
- Never silently replace an original with OCR, a corrected transcription, a summary, or a translation.
- Every derived object must point to its parent source and identify the transformation, tool or method, version, date, and responsible actor where known.
- Record cryptographic hashes for integrity checking after ingestion. A hash can detect byte changes relative to a recorded digest; it does not prove authorship, truth, date, or authenticity.
- Preserve missing-text, duplicate, damaged-file, OCR uncertainty, and incomplete-source flags.
- Keep source numbering stable. If an article is renumbered in a later catalog, retain the previous identifier as an alias rather than overwriting it.
- Do not infer missing content from summaries or nearby articles.

## 5. Evidence and claim handling

Each substantive claim extracted from a source should receive a stable claim ID and, where possible:

- exact source file and source version;
- article identifier, title, author attribution, publication date, and original URL (each separately marked as verified, reported, or unknown);
- page, paragraph, image, or text-span locator;
- verbatim excerpt in the source language;
- faithful translation, if used, stored separately;
- claim type and domain;
- supporting and contradicting evidence;
- dependencies on other claims or sources;
- extraction and transformation history;
- reviewer notes, uncertainty, and current review status.

Use the AURION claim vocabulary: OBSERVED, VERIFIED, SUPPORTED, INFERRED, HYPOTHESIS, PROPOSAL, SPECULATIVE, DISPUTED, REFUTED, and UNKNOWN.

An author's interpretation must be attributed to that author. It must not be presented as a consensus view or independently established fact unless separate evidence supports that status. The same standard applies to claims made in JULIA777 materials and to claims made by external critics.

## 6. Independent verification

AURION's verification process must distinguish:

- what the source literally says;
- what the author appears to mean;
- what follows logically if the stated premises are accepted;
- whether those premises are supported;
- what independent sources or methods confirm or contradict the claim;
- what remains unresolved.

Multiple copies, reposts, mirrors, screenshots, or AI summaries derived from one original are not independent corroboration. Several agents repeating one source do not create multiple independent sources.

For historical, linguistic, scientific, technical, legal, or theological claims, use domain-appropriate methods and qualified external evidence. Preserve disagreements and minority interpretations rather than suppressing them.

## 7. Copyright, privacy, and public-repository boundary

The public AURION repository may contain this inventory, schemas, metadata standards, source references, and original research written for AURION. It must not automatically redistribute the complete ZIP, EPUB, PDF, DOCX, images, or full article texts.

Before publishing any source content, establish the applicable rights, license, author or rights-holder permission, privacy implications, and any platform restrictions. Public availability of a source does not by itself establish permission to republish it. Where rights are unclear, retain the source in the user's private Library or another authorized private store and publish only a minimal bibliographic reference or a rights-cleared excerpt.

Do not expose private correspondence, personal data, credentials, or unrelated archive contents. Apply data minimization and access controls.

## 8. Planned integration with AURION core

The corpus connects to the architecture through the following proposed interfaces:

- **Memory Core:** RAW/WIKI/OUTPUT separation, versioning, retention, access controls, and source-linked records.
- **Evidence Graph:** Source, SourceVersion, Article, Claim, EvidenceItem, Transformation, Review, Verdict, and Decision nodes; edges such as cites, supports, contradicts, derived_from, reviews, and supersedes.
- **Truth Verification Engine:** claim decomposition, evidence mapping, source-dependency analysis, reasoning audit, uncertainty, and correction workflow.
- **Multi-Agent Governance:** separate research, analysis, adversarial review, and safety/rights review roles, with explicit provenance and recorded dissent.
- **Permission Engine:** rights-aware access and publication controls; no agent may grant itself permission to disclose or republish source material.
- **Audit Log:** append-only or tamper-evident records of ingestion, transformations, access, review, corrections, and publication events.

These are architectural requirements, not claims that the corresponding software modules are already implemented.

## 9. Ingestion milestones and acceptance criteria

### Phase 1 — Inventory
- Confirm the exact source files and versions.
- Record hashes and sizes from the actual bytes.
- Inventory every ZIP member and every EPUB article.
- Identify duplicate, missing, unreadable, and non-text assets.

### Phase 2 — Reconciliation
- Compare article-001 through article-306 against the ZIP contents, the preliminary 306 catalog, and the older 292-entry index.
- Produce a reconciliation table with statuses: MATCHED, POSSIBLE_MATCH, DUPLICATE, MISSING_FROM_ARCHIVE, MISSING_FROM_EPUB, INCOMPLETE, and UNRESOLVED.
- Do not force uncertain matches.

### Phase 3 — Source-preserving extraction
- Extract full article text and metadata without modifying the source edition.
- Preserve original language, images, captions, and source locators.
- Label OCR and other machine-derived text as derived and reviewable.

### Phase 4 — Claim and evidence graph
- Create stable IDs for articles and atomic claims.
- Link claims to exact source passages and independent evidence.
- Detect circular citation and shared-source dependencies.

### Phase 5 — Review and publication
- Conduct independent and adversarial review.
- Record unresolved disagreements and correction history.
- Publish only rights-cleared material and clearly labeled research outputs.

Acceptance requires traceability from every published claim back to a source locator, explicit uncertainty, preservation of original source versions, and a documented rights decision for every publicly reproduced source asset.

## 10. Current status

**Located in Library:** the combined ZIP archive, EPUB containing 306 reported article documents, derived PDF and DOCX editions, catalogs, semantic indexes, and claim-analysis files.

**Not yet completed by this document:** byte-level hash verification, full archive-member inventory, article-by-article reconciliation, rights review, complete ingestion into an AURION-controlled storage system, or implementation of the proposed graph and memory services.

This document registers the corpus and defines the controls required for responsible integration. It does not claim that the source files have been uploaded to this Git repository or that the ingestion pipeline is operational.
