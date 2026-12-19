# AURION NOCTIS LANGUAGE 001
## Symbolic Agent Communication Notation

**Status:** proposed public notation / draft specification.  
**Version:** 1.0.

> NOCTIS is symbolic protocol notation, not cryptography. It does not hide content, authenticate senders, grant permissions or bypass logging. Its lexicon is public so humans can inspect and audit every message.

## 1. Design principles
1. One symbol maps to one canonical field.
2. Symbolic and structured forms carry the same meaning.
3. Unknown or duplicate mandatory fields cause rejection or quarantine.
4. Symbols never carry secrets, credentials, personal data or executable payloads.
5. Authorization is checked outside the notation against real identity and permission systems.
6. No message can elevate privileges or override human consent.

## 2. Core lexicon

| Sigil | Canonical field | Meaning |
|---|---|---|
| ⟡ | ORIGIN | Protocol family and version |
| ◉ | NODE | Declared sender/agent identifier |
| ⊞ | TO | Intended recipient |
| ◷ | TIME | UTC timestamp |
| △ | TASK | Bounded task/action label |
| ⊙ | INPUT | Approved input/source references |
| ✧ | CONSENT | Authorization reference and exact scope |
| ⛨ | LIMIT | Maximum allowed permission level |
| ⌁ | UNCERTAINTY | Unknowns, confidence and evidence state |
| ↻ | RETURN | Output type and destination |
| ⊘ | STOP | Mandatory stop condition |
| ⌂ | TRACE | Provenance, message ID and audit reference |
| ◈ | PROOF | Hash/signature reference, if actually implemented |

## 3. Canonical example

```text
⟡ AURION::NOCTIS/1
◉ NODE = AURION-RESEARCH-001
⊞ TO = AURION-GUARDIAN-001
◷ TIME = 2026-12-19T10:00:00Z
△ TASK = VERIFY_SOURCE
⊙ INPUT = docs/example.md
✧ CONSENT = AUTH-REF-0001; SCOPE=READ_ONLY
⛨ LIMIT = R0_PUBLIC_READ
⌁ UNCERTAINTY = SOURCE_NOT_YET_VERIFIED
↻ RETURN = EVIDENCE_AND_SUMMARY
⊘ STOP = IF_SCOPE_EXCEEDED
⌂ TRACE = MSG-000001
◈ PROOF = NOT_IMPLEMENTED
```

This is illustrative only. IDs and authorization references are placeholders, not real credentials or grants.

## 4. Canonical structured equivalent (illustrative JSON)

```json
{
  "protocol": "AURION::NOCTIS/1",
  "message_id": "MSG-000001",
  "sender_id": "AURION-RESEARCH-001",
  "recipient_id": "AURION-GUARDIAN-001",
  "timestamp_utc": "2026-12-19T10:00:00Z",
  "task": "VERIFY_SOURCE",
  "inputs": ["docs/example.md"],
  "authorization": {"reference": "AUTH-REF-0001", "scope": "READ_ONLY"},
  "permission_limit": "R0_PUBLIC_READ",
  "uncertainty": "SOURCE_NOT_YET_VERIFIED",
  "return": "EVIDENCE_AND_SUMMARY",
  "stop_condition": "IF_SCOPE_EXCEEDED",
  "trace_reference": "MSG-000001",
  "proof": {"status": "NOT_IMPLEMENTED", "algorithm": null, "value": null}
}
```

## 5. Parsing and validation
- First line identifies a supported protocol version.
- Each mandatory field appears once.
- Sender, recipient, task, permission limit and stop condition are mandatory for operational messages.
- Timestamp must be ISO 8601 UTC ending in Z.
- Task names and permission levels must belong to a maintained allowlist.
- Authorization references must resolve to a real, current, action-specific approval. A string is not proof of approval.
- Reject unknown privilege-escalation fields and preserve the original raw message.
- Log the parsed envelope with source, transformation and parser version.
- If signature verification is unavailable, state that identity is unverified. Never infer authenticity from a decorative symbol or payload hash.

## 6. Status vocabulary
- DRAFT — proposal, not approved.
- PENDING_REVIEW — awaiting review.
- AUTHORIZED_SCOPED — exact action approved; scope and expiry must be checked.
- ACCEPTED — passed syntax and policy checks.
- QUARANTINED — processing paused pending review.
- REJECTED — invalid, unauthorized or out of scope.
- COMPLETED — task completed with evidence attached.
- STOPPED — stop condition triggered.

## 7. Security boundary
NOCTIS is not a substitute for TLS, authenticated transport, digital signatures, access control, secrets management, encryption at rest, audit storage or independent review. Do not use language obscurity as a security control. Any future cryptographic layer must use reviewed standard cryptography and independently verified key management; do not invent a custom cipher for real security.

## 8. Compatibility
A compliant agent must parse the symbolic form, emit the equivalent structured envelope, preserve original text and provenance, explain every field in plain language, and refuse or quarantine unknown/invalid messages.

**Implementation status:** specification only. No parser, transport, keys, signatures or live M2M network is deployed by this document.
