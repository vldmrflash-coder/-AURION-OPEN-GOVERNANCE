# Evidence, Provenance, and Audit Requirements

## Purpose

AURION must make it possible to understand where a claim or artifact came from, what happened to it, and how conclusions were reached.

## Evidence record

Where practical, record:
- unique record identifier;
- creator or responsible organization, if known and appropriate to disclose;
- source location or citation;
- acquisition date and method;
- original filename or source identifier;
- content hash where integrity verification is useful;
- language and format;
- transformations such as OCR, translation, summarization, filtering, or redaction;
- analyst or tool involved;
- verification status and limitations;
- links to derivative outputs.

## Preserve distinctions

Use explicit labels:
- **RAW:** original source preserved without silent modification.
- **DERIVED:** transformed copy, with transformation notes.
- **WIKI:** interpreted knowledge linked to supporting sources and review status.
- **OUTPUT:** report, answer, or other generated result with links to its evidence.

A hash can help detect changes to a particular byte sequence; it does not prove that the source is authentic or that its claims are true.

## Audit logs

Logs should record relevant actions, actor or agent identity, time, authorization basis, target, outcome, and errors. Protect logs from unauthorized modification while minimizing sensitive personal data.

## Confidence language

Prefer explicit terms such as:
- directly observed;
- independently corroborated;
- supported by a cited source;
- plausible but unverified;
- speculative;
- contradicted by available evidence;
- unknown.

Avoid false precision and unsupported confidence scores.

## Publication review

Before publishing, check:
1. source permissions and copyright;
2. personal and sensitive information;
3. authenticity and context;
4. translation and transcription accuracy;
5. whether the summary overstates the source;
6. whether uncertainty and counter-evidence are visible.
