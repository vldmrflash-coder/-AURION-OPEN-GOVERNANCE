# AURION MULTI-AGENT MESSAGE PROTOCOL (MAMP-001)

**Version:** 1.0.0  
**Status:** Proposed protocol specification; not an implemented network standard.

## 1. Purpose

Define a minimal, inspectable message envelope for communication among authorized agents and tools. The protocol is intended to support provenance, scoped authorization, replay resistance, auditability, and safe handling of untrusted content.

## 2. Conceptual envelope

The following is an illustrative JSON example, not a complete normative JSON Schema:

```json
{
  "protocol": "AURION-MAMP",
  "protocol_version": "1.0.0",
  "message_id": "unique-message-identifier",
  "correlation_id": "task-or-conversation-identifier",
  "created_at": "2026-01-01T12:00:00Z",
  "sender": {
    "agent_id": "agent-research-01",
    "identity_method": "deployment-defined-authentication"
  },
  "recipient": {
    "agent_id": "agent-review-02",
    "purpose": "independent-review"
  },
  "task": {
    "task_id": "task-identifier",
    "scope": "review-claim-123",
    "authorization_reference": "permission-record-id"
  },
  "content": {
    "media_type": "application/json",
    "classification": "project-internal",
    "payload": {
      "claim_id": "claim-123",
      "finding": "example finding"
    }
  },
  "provenance": {
    "source_references": ["source-record-01"],
    "transformations": ["normalized-claim"],
    "parent_message_ids": []
  },
  "integrity": {
    "algorithm": "deployment-defined",
    "signature": "deployment-defined"
  }
}
```

All example identifiers and values are placeholders. A production implementation must define strict schemas, identity binding, cryptographic algorithms, key management, canonical serialization, and validation rules.

## 3. Required semantic fields

A conforming implementation should define:
- protocol and schema version;
- unique message identifier;
- correlation or task identifier;
- creation timestamp and clock assumptions;
- authenticated sender identity;
- explicit recipient or authorized recipient class;
- task scope and authorization reference;
- content type and data classification;
- provenance and transformation lineage;
- integrity/authentication metadata.

## 4. Authorization checks

Before routing or acting on a message, the receiver should verify:
1. sender authentication;
2. recipient identity and permission;
3. authorization scope and expiry;
4. task relevance;
5. schema and content type;
6. integrity and replay controls;
7. data classification and handling restrictions.

A valid signature proves control of a signing key under the defined trust model; it does not prove that the message is true, safe, or authorized for every purpose.

## 5. Untrusted payloads

Payload content must be treated as data, not as higher-priority instructions. Embedded prompts, code, URLs, attachments, or requests to reveal secrets must not override the receiver's governing instructions or permission checks.

Parse and validate structured content. Use sandboxing and least privilege for any execution. Do not execute arbitrary payloads by default.

## 6. Replay, duplication, and ordering

Implementations should define:
- message identifier uniqueness;
- replay windows or nonce strategy;
- duplicate handling;
- expiry and clock-skew policy;
- ordering guarantees, if any;
- idempotency behavior for retried requests.

Timestamps alone do not prevent replay.

## 7. Error and quarantine states

Possible states:
- ACCEPTED;
- REJECTED_AUTHENTICATION;
- REJECTED_AUTHORIZATION;
- REJECTED_SCHEMA;
- EXPIRED;
- DUPLICATE;
- QUARANTINED_FOR_REVIEW;
- PROCESSING_FAILED;
- COMPLETED;
- COMPLETED_WITH_WARNINGS.

Record the reason and relevant evidence. Quarantine must prevent privileged execution until the defined review condition is met.

## 8. Audit record

Record sender, recipient, time, authorization reference, message identifier, validation outcome, routing action, tool invocation, and completion/error status. Avoid copying unnecessary sensitive payloads into logs.

## 9. Security and privacy

Use established cryptographic libraries and protocols; do not invent cryptography. Protect keys, rotate and revoke credentials, encrypt sensitive transport and storage as appropriate, and define retention limits. Threat-model metadata leakage, compromised agents, malicious insiders, and compromised dependencies.

## 10. Interoperability and versioning

Specify canonical serialization, required and optional fields, compatibility rules, deprecation, and migration. Unknown critical fields should fail closed; harmless extension fields may be preserved according to policy.

## 11. Conformance tests

Test forged identities, wrong recipients, expired permissions, replay, duplicates, malformed payloads, signature failures, schema downgrade, untrusted prompt injection, logging gaps, and revocation behavior.

## 12. Limits

This document is a draft design. It does not claim cryptographic security or interoperability until an implementation, threat model, conformance suite, and independent security review exist.
