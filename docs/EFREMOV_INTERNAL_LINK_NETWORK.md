# AURION — Internal Cross-Reference Network of the Efremov 306-Item Collection

**Document ID:** AURION-EFREMOV-LINKS-004  
**Status:** Automated link extraction; semantic validation pending  
**Version:** 1.0  
**Date:** 2026-12-18

## 1. Extraction result

The 306 XHTML entries in the inspected EPUB were scanned for hyperlinks that resolve to another item in the same 306-entry collection. URL matching normalized the mobile and standard VK hostnames and removed query strings and trailing slashes for matching.

Initial extraction found:
- 1,181 internal article-to-article hyperlink occurrences;
- 255 distinct source articles containing at least one matched internal link;
- 265 distinct target articles receiving at least one matched link.

The full edge list is stored in:

- `data/EFREMOV_306_INTERNAL_CROSSREFERENCES.csv`

Each row preserves the source article ID, target article ID, anchor text, target URL, and the provisional relation label `CITES_OR_LINKS_TO_REVIEW`.

## 2. What these edges mean

An extracted hyperlink is evidence that the source entry contains a link to a target URL represented by another entry in the EPUB snapshot. It is not automatically proof that:
- the target is substantively cited as evidence;
- the source author endorses every statement in the target;
- the link was authored by Efremov rather than added during platform or archive processing;
- the link was active or accessible at the time of publication;
- the two articles form a formal series;
- the linked article supports the claim for which it is referenced.

The edge list is therefore a navigation and research-discovery graph, not a validated argument graph.

## 3. Required semantic review

Each edge should eventually be classified as one of:
- CONTINUATION;
- EXPLICIT_CITATION;
- BACKGROUND_REFERENCE;
- SERIES_MEMBER;
- COUNTERARGUMENT_OR_RESPONSE;
- RELATED_TOPIC;
- NAVIGATION_OR_GROUP_LINK;
- EXTERNAL_REFERENCE;
- BROKEN_OR_AMBIGUOUS;
- UNKNOWN.

The classification must be based on surrounding text and the actual target article, not the URL alone.

## 4. How this strengthens research

The network makes it possible to:
- locate recurring concepts and repeated argument chains;
- identify articles that function as hubs or frequently referenced foundations;
- trace an article's stated intellectual dependencies;
- find missing target texts and references outside the 306-item EPUB;
- detect circular support, where later articles repeatedly rely on earlier claims without independent evidence;
- reconstruct publication series and follow-up discussions;
- find passages where an author revisits or modifies an earlier position.

High in-degree does not mean high truth or importance. Low in-degree does not mean low significance. Link counts measure document structure, not evidential strength.

## 5. Next analysis

1. Resolve each link to its exact target article and passage context.
2. Distinguish internal links from community navigation and repeated boilerplate.
3. Identify links to articles outside the 306-entry EPUB and record them as unresolved external corpus references.
4. Detect reciprocal links and cycles.
5. Group explicit series only when the text establishes the relationship.
6. Connect claims to target passages, not merely to target article IDs.
7. Compare link chronology with displayed publication dates and archive versions.
8. Preserve all uncertain classifications for human review.

## 6. Status

The 1,181 link occurrences are mechanically extracted and committed as structured metadata. Their semantic meanings have not yet been individually reviewed. No conclusion about the truth of linked claims follows from the existence of these links.
