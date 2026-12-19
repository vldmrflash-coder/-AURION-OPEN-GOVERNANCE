# EFREMOV 306 CORPUS — PROVENANCE, ATTRIBUTION & IMPORT STATUS 001

**Status:** source audit completed; metadata catalogue is already present on `main`; public redistribution of full text is on hold pending rights and item-level attribution review.  
**Audit date:** 2026-12-19.

## 1. What is actually in the source collection

The Library contains an EPUB named `TotalRecall2019_306_articles.epub` (73,111,162 bytes). Its package metadata identifies:
- title: `ПОСЛЕДНЕЕ ВРЕМЯ — 306 статей`;
- creator: `ПОСЛЕДНЕЕ ВРЕМЯ (totalrecall2019)`;
- language: Russian;
- package modified timestamp: `2026-10-08T10:39:27Z`.

The EPUB contains exactly 306 files named `OEBPS/article-001.xhtml` through `OEBPS/article-306.xhtml`. The introduction says the collection was assembled from the VK source `https://vk.ru/@totalrecall2019`, that full texts and 271 of 272 embedded images are included, and that spelling, wording, links, and captions were preserved as collected. It also says one image in item 252 was unavailable at the VK source when the compilation was made.

SHA-256 of the complete EPUB file:
`78cae7fa1f407571af1d3ac56a19b18c108a7410a9267bd36886abc4af25016e`.

## 2. Existing AURION catalogue — already published

The following files already exist on the repository's `main` branch:
- `data/EFREMOV_306_ARTICLE_CATALOG.csv` — 306 data rows, IDs `EFREMOV-306-001` through `EFREMOV-306-306`;
- `data/EFREMOV_306_INTERNAL_CROSSREFERENCES.csv` — 1,181 cross-reference rows.

The catalogue records title, sequence, displayed date, source URL, EPUB path, approximate word count, topic tags, source-text SHA-256, content status, authorship note, and content class. A direct check confirmed that the first catalogue SHA-256 equals the SHA-256 of the corresponding raw XHTML file in the EPUB. The catalogue's hashes therefore provide a practical integrity check for the collected source records.

Current catalogue classification:
- 278 records: `AUTHORED_ESSAY_OR_ARTICLE`;
- 28 records: `BIBLICAL_TEXT_EDITION_OR_TRANSCRIPTION`.

All 306 source texts are present in the Library EPUB. This is not the same as saying that all 306 are independently verified original works by one author.

## 3. Attribution must remain precise

The EPUB's own metadata names the VK collection/creator, not Pyotr Vladimirovich Efremov as the creator of every individual item. The existing AURION catalogue appropriately says for the 278 essay/article records: the collection attributes the publication to Pyotr Vladimirovich Efremov, but the original author/byline metadata must be checked item by item.

The 28 biblical text editions/transcriptions must not be attributed wholesale as original prose by Efremov. For each, AURION should distinguish the underlying biblical text, source edition, translator/transcriber/editor, compiler, and publisher wherever evidence permits.

A separate file in the Library, `opis_statey_efremov.txt`, points to Efremov's own website index and states 103 unique articles. That 103-item web index and the 306-record VK compilation are distinct inventories. They must be reconciled by title, URL, date, and text identity; do not silently treat 103 and 306 as equivalent counts or assume the difference is 203 missing articles.

## 4. Import architecture

AURION should preserve five separate layers:
1. **RAW:** immutable source EPUB and original article files, with source URL, collection metadata, retrieval date, and SHA-256.
2. **AUTHORSHIP:** item-level byline evidence and role attribution (author, editor, translator, transcriber, compiler, publisher); unknown remains unknown.
3. **WIKI:** normalized metadata, topics, entity references, article-to-article links, and carefully attributed summaries.
4. **VERIFICATION:** each factual, historical, linguistic, theological, or scientific claim separated from the author's argument and independently checked where possible.
5. **OUTPUT:** AURION reports and research products that cite exact article IDs and source passages.

Original text must never be silently corrected, merged with another text, shortened, or overwritten by an AI summary. Any normalized/transcribed copy must link back to its immutable RAW source and record every transformation.

## 5. Public release and copyright gate

The source being publicly accessible on VK, or present in the user's Library, does not by itself establish permission to redistribute all full texts in a public GitHub repository.

Until a suitable licence or written permission from the author/rightsholder is documented:
- keep the full EPUB and article text in the controlled source archive;
- publish metadata, stable IDs, source URLs, integrity hashes, and original-source citations;
- publish only summaries or excerpts to the extent permitted by applicable law;
- do not commit the 306 full texts, embedded images, or the 73 MB EPUB to the public repository.

If permission is obtained, record the rights holder, licence/permission scope, date, permitted formats, attribution wording, and any restrictions before public ingestion. If permission covers only some records, release only those records.

## 6. Next reconciliation tasks

- Compare all 306 EPUB records against the 103-item Efremov website inventory.
- Identify exact duplicates, alternate editions, translations/transcriptions, and works absent from either inventory.
- Verify author/byline evidence for each essay/article against its original source page or other reliable author-controlled evidence.
- Resolve missing or changed VK pages and record unavailable sources without inventing replacements.
- Preserve the existing 306 IDs and hashes; do not renumber records when adding evidence.
- Update catalogue statuses only with a documented evidence trail.

## 7. Current completion statement

**Completed:** source EPUB located and opened; 306 article XHTML files counted; EPUB metadata and source statement inspected; complete-file SHA-256 calculated; existing AURION 306-row catalogue and 1,181-row cross-reference table verified; first raw XHTML hash matched against the published catalogue.

**Not completed:** publication of the 278 essay/article full-text files into GitHub; item-by-item author/byline verification; reconciliation with the 103-item author-site index; separate rights review for third-party components, images, and the 28 biblical text editions/transcriptions.

This status is intentionally conservative. It protects the author's attribution, the integrity of the archive, and AURION's credibility.
