# AURION ROOT JULIA777 — IDENTITY, INTEGRITY & RECOVERY 001
**Version:** 1.0.0  
**Status:** Proposed governance and security architecture; no root service, identity authority, or recovery infrastructure is represented as deployed.

## 1. Purpose and meaning of ROOT
ROOT JULIA777 is designated as the originating knowledge, archive, identity, and coordination root of the AURION project. It anchors the project's documented origin, source corpus, foundational principles, and continuity records.

This designation does not create ownership over people, their beliefs, independent work, accounts, or lawful speech. It does not confer spiritual authority on software, agents, or a technical account. Participation remains voluntary; criticism, disagreement, and exit remain protected.

## 2. Separate four kinds of root
1. **Knowledge root:** authoritative catalogue of originating materials and their provenance.
2. **Project identity root:** stable public identity, naming, canonical repository references, and signed project statements.
3. **Governance root:** foundational principles and change-control process. Changes require documented human review; no AI agent may amend them unilaterally.
4. **Technical administrator:** operational credentials that can change systems. These are limited, individually assigned, protected, logged, and revocable. They are not identical to the knowledge or governance root.

No single credential, device, agent, or person should be a single point of catastrophic failure.

## 3. Root identity record
Maintain a versioned root manifest containing:
- project identifier and canonical repository;
- current root-manifest version and creation timestamp;
- canonical names and locations of source collections;
- source-item identifiers, original filenames, media types, sizes, and hashes;
- provenance and attribution status, including unresolved attribution;
- foundational governance document versions;
- approved public signing-key fingerprints, validity periods, and revocation status;
- backup locations and last successful restore-test record;
- change history and human approvals.

Do not place private recovery secrets, seed phrases, passwords, API keys, or personal identity documents in the public manifest or repository.

## 4. Cryptographic integrity
- Use a modern, documented digest such as SHA-256 or SHA-512 for file-integrity comparisons.
- Preserve the exact original bytes; create normalized or converted derivatives separately.
- Sign release manifests where practical using independently protected signing keys.
- Publish key fingerprints through more than one independently controlled channel.
- Record key rotation, compromise, revocation, and replacement.
- Verify signatures and hashes using independently obtained trusted software.

A hash proves only that bytes match a previously recorded digest. A signature links a statement to control of a key; it does not by itself prove the signer's legal identity, truth of the content, or legitimacy of a claim. A compromised signing key can produce misleading signatures.

## 5. Root protection model
### 5.1 Access
- No shared root password.
- Hardware-backed MFA or passkeys where supported; keep independent recovery methods.
- Separate everyday accounts from administrative accounts.
- Minimum number of administrators; individually attributable accounts.
- Time-limited, task-specific access; remove stale access.
- No AI agent receives unrestricted root credentials or long-lived secrets.

### 5.2 Change control
A change to root identity, canonical source manifest, foundational principles, signing keys, or recovery configuration requires:
- a written change proposal;
- exact diff and affected assets;
- provenance and rationale;
- independent review;
- explicit human approval by the designated accountable owner(s);
- a recorded commit/version and recovery path.

A routine content correction must not silently rewrite the historical source record.

### 5.3 Separation of duties
Where feasible, separate proposer, approver, executor, and reviewer. A single-person project may not always have multiple human operators; in that case, compensate with delayed execution, external review, transparent logs, and reversible steps. Do not pretend that multiple AI personas are independent humans.

## 6. Recovery hierarchy
1. Recover access through the official provider's verified recovery process.
2. Use a protected recovery channel and pre-established trusted contacts, where available.
3. Verify current root manifest and signing-key status from independent copies.
4. Restore the repository and corpus from a known-good, tested backup.
5. Rotate potentially exposed credentials and revoke compromised tokens.
6. Reconcile all changes made during the outage.
7. Publish a factual continuity notice if public project identity or source integrity was affected.

Never ask a person to send passwords, private keys, seed phrases, one-time codes, or recovery tokens to an agent, chat, or issue tracker.

## 7. Root continuity copies
Maintain at least:
- primary working copy;
- independent encrypted backup under separate access control;
- offline or otherwise isolated recovery copy;
- public, non-sensitive manifest and release history.

Backups should be versioned and protected against ransomware and accidental deletion. Test restoration periodically. The actual storage design must be selected according to available resources and privacy/legal requirements.

## 8. Root compromise response
If root credentials, signing keys, or canonical records may be compromised:
- pause privileged changes;
- preserve relevant logs and current state;
- revoke or rotate affected credentials through trusted channels;
- mark compromised key fingerprints as revoked;
- validate the last known-good manifest and backups;
- independently review the event;
- record what is known, unknown, and still disputed.

Do not automatically treat a disagreement about project direction as an identity attack.

## 9. Role of defensive agents
ARCHIVE GUARD validates corpus integrity; GITHUB WATCHER reviews repository changes; IDENTITY & ACCESS GUARD checks scoped permissions; BACKUP & RECOVERY tests restoration; INDEPENDENT AUDITOR checks evidence and recovery claims. These are proposed roles until implemented and tested.

## 10. Acceptance criteria
A future implementation must demonstrate:
- no single agent can change root governance or grant itself root access;
- revoked credentials cease to authorize access;
- source originals remain recoverable and byte-verifiable;
- key rotation and compromise procedures work in a rehearsal;
- restoration from an independent backup succeeds;
- every privileged root change has attributable approval and audit evidence;
- recovery does not depend on one device or one long-lived credential.

## 11. Status
This document defines policy and design requirements. It does not establish a legal trust, a cryptographic identity service, a deployed backup system, or a guarantee against loss or compromise.