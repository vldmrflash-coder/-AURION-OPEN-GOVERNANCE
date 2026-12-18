# AURION SUPPLY CHAIN SECURITY 001
**Version:** 1.0.0  
**Status:** Proposed controls; no supplier, model, dependency, or agent platform is certified by this document.

## 1. Scope
Protect AURION from compromised or deceptive software and AI supply-chain components, including source repositories, packages, models, model weights, plugins, MCP servers, connectors, workflows, containers, datasets, and hosted services.

## 2. Inventory before trust
Every component should have an inventory record:
- name, publisher/maintainer, canonical source;
- exact version, release date, and immutable identifier where available;
- license and usage restrictions;
- download origin and retrieval date;
- digest/signature and verification method;
- required permissions, network access, and data access;
- known vulnerabilities and maintenance status;
- data handling, retention, and subprocessors where applicable;
- approver, intended use, and review date.

Unknown provenance means unverified—not automatically malicious, but not approved for privileged use.

## 3. Model-specific controls
For each model or model endpoint:
- record provider, model identifier/version, hosting mode, and terms;
- assess retention, training use, data residency, subprocessors, and access controls;
- never submit secrets or sensitive corpus material unless explicitly authorized and contractually appropriate;
- evaluate prompt-injection susceptibility, refusal behavior, tool-use boundaries, and data leakage;
- distinguish model identity claims from authenticated endpoint identity;
- document model updates and re-test material changes.

A model's confident answer is not evidence that its output is safe or true.

## 4. Plugin, connector, and MCP controls
- Allowlist tools and exact operations.
- Review tool schemas and permissions before connection.
- Limit accessible repositories, folders, accounts, and recipients.
- Separate read-only from write-capable integrations.
- Require explicit approval for external publication, permission changes, financial activity, deletion, or other consequential operations.
- Inspect data egress and reject undeclared destinations.
- Pin versions where feasible and monitor changes.
- Revoke integrations promptly when no longer needed or when compromise is suspected.

## 5. Dependency and workflow security
- Prefer maintained upstream sources and reproducible releases.
- Pin dependencies and review transitive dependencies.
- Use lockfiles and automated vulnerability alerts where available.
- Protect CI/CD workflows with minimal permissions and pinned third-party actions.
- Do not expose repository secrets to untrusted pull requests or unreviewed workflows.
- Require review for changes to workflow files, release scripts, build configuration, and dependency manifests.
- Generate SBOMs when feasible and preserve build provenance.

## 6. Data and corpus supply chain
- Preserve RAW source bytes separately from extracted text and normalized derivatives.
- Record source, acquisition method, date, file hash, transformation, tool/version, and reviewer.
- Quarantine malformed or suspicious files for safe inspection.
- Treat instructions embedded in documents, images, metadata, or transcripts as untrusted content.
- Do not allow corpus ingestion to modify governing prompts, permissions, or agent policies.
- Record OCR/transcription uncertainty and attribution limitations.

## 7. Approval states
- **Proposed:** identified but not approved.
- **Reviewed:** provenance and scope checked.
- **Approved-read-only:** may be used for bounded retrieval/analysis.
- **Approved-write-scoped:** narrowly authorized write operations.
- **Quarantined:** temporarily blocked pending investigation.
- **Revoked:** no longer permitted.

Approval is scoped to a version and purpose; it is not a permanent endorsement of the supplier.

## 8. Incident response
If compromise or malicious update is suspected: stop using the affected component, preserve package/version/digest and logs, revoke its credentials, identify affected outputs, restore a known-good version, review downstream data and actions, and notify affected parties where required. Do not retaliate against the supplier or attempt unauthorized investigation.

## 9. Acceptance tests
Demonstrate that unapproved tools cannot access protected assets, untrusted content cannot grant permissions, version changes trigger review, data egress is constrained, revoked integrations are blocked, and recovery to a known-good version is reproducible.

## 10. Limitations
A digest verifies byte equality only against a known digest; it does not establish safety. A signed package may still contain vulnerabilities. Supplier review reduces risk but cannot eliminate it.