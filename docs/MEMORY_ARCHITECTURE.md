# AURION MEMORY AND KNOWLEDGE-STORE ARCHITECTURE

**Status:** Proposed architecture (D2 target; not yet implemented or audited).

## Three-layer knowledge model

### RAW — source preservation
- Preserve original files and source records without silent modification.
- Record origin, acquisition context, date, format, and integrity metadata where appropriate.
- Restrict access to sensitive or copyrighted materials.
- Derived text must never overwrite the source.

### WIKI — reviewed knowledge
- Store claims as small, linkable statements.
- Link each factual claim to its supporting RAW sources.
- Mark confidence, disagreements, unresolved questions, reviewer, and review date.
- Separate direct quotation, paraphrase, interpretation, and hypothesis.

### OUTPUT — generated work
- Store reports, drafts, translations, summaries, and other outputs.
- Link outputs to the WIKI claims and RAW sources used.
- Record model/tool, date, prompt or method where appropriate, and human edits.
- Label unverified generated content clearly.

## Lifecycle

Ingest → preserve → classify → extract → verify → link → review → generate → audit.

## Privacy and control

- Minimize personal data and apply retention limits.
- Respect copyright, consent, and access permissions.
- Provide correction and deletion workflows consistent with legal obligations.
- Do not treat model-generated memory as authoritative evidence.
- Keep human review available for consequential updates.

## Interoperability

Markdown files and ordinary folders are preferred for portability. Tools such as Obsidian may be used as interfaces, but the repository must not imply unsupported direct integration with any AI provider. External connectors require explicit user authorization and their own permission model.

## Evaluation

Test source traceability, broken links, duplicate claims, stale information, deletion propagation, access control, and reproducibility.
