# AURION — GitHub Integrity Baseline 001

**Version:** 1.0.0  
**Status:** Initial read-only baseline; not a deployed monitoring control  
**Snapshot date:** 2026-12-19 (UTC)  
**Repository:** `vldmrflash-coder/-AURION-OPEN-GOVERNANCE`  
**Default branch:** `main`  
**Observed head commit:** `bc166e03347568d042c144306e153cef934d178a`

## 1. Purpose and scope

This baseline records a limited, reproducible reference point for the public AURION GitHub repository. It is intended to support later comparison of critical governance and security documents, detect unexpected byte-level changes, and make review decisions traceable.

This is a documentation baseline, not a guarantee of repository security, authorship, source authenticity, or protection against a compromised GitHub account. It is not a full inventory of every repository object.

## 2. Snapshot identity

At the time of inspection:
- Repository visibility: public.
- Default branch: `main`.
- Repository was not archived.
- The observed `main` branch head was `bc166e03347568d042c144306e153cef934d178a`.
- That commit message was “Добавить протокол активации защитных ИИ-агентов в README”.
- GitHub reported that commit as unsigned / unverified.
- The branch metadata reported `protected: false`; branch protection was therefore not enabled in the inspected state.
- A root license file was not identified in the inspected repository metadata/tree. Public visibility must not be interpreted as an open-source license.
- README states that GitHub Pages publication is not confirmed. This baseline does not claim that a public Pages site is live.
- The repository contains a contribution issue template at `.github/ISSUE_TEMPLATE/contribution-proposal.yml`.
- A complete Actions workflow inventory could not be established through the available inspection path. Do not infer either that workflows exist or that they do not exist.

These are time-bounded observations. Repository settings and branch state can change after the snapshot.

## 3. Critical-file baseline

The following Git blob object IDs were observed on `main` during this inspection. They identify exact file contents at that snapshot.

| Critical path | Observed blob SHA |
|---|---|
| `README.md` | `2247e0f506b2dd4b4774963d2516bed1d5b142a6` |
| `docs/AURION_DEFENCE_NETWORK_001.md` | `5d7a36123bf182d240f2916e3ece92bfabacbe80` |
| `docs/AURION_PROTECTIVE_AI_AGENT_ACTIVATION_AND_ENROLMENT_001.md` | `f3a3ba52170c581153dc714276ee9b3536d91690` |
| `docs/PROVENANCE.md` | `511310c4efc5a7de957eaae23326618e288a543b` |
| `.github/ISSUE_TEMPLATE/contribution-proposal.yml` | `72334c15c58c41ba13d66456e7061522f5cbca72` |

A blob SHA is a content identifier, not a digital signature or proof of who created the content. The commit SHA identifies a Git commit object; it does not by itself establish the real-world identity of its author.

## 4. What a future integrity check must do

For each scheduled or manually initiated check:

1. Resolve the current `main` head commit from GitHub.
2. Record the UTC time, repository, branch, commit SHA, and inspection method.
3. Fetch each critical path at that exact commit, not at a moving branch name.
4. Record the returned blob SHA and compare it with the approved baseline.
5. Classify each result:
   - `UNCHANGED`: same blob SHA.
   - `EXPECTED_CHANGE`: change linked to an identified, reviewed commit or approved pull request.
   - `UNREVIEWED_CHANGE`: content differs and no reviewed change record is linked.
   - `MISSING`: expected file is absent.
   - `UNAVAILABLE`: source could not be checked; never treat this as unchanged.
6. For every difference, inspect the commit, diff, author/signature status, review history, and related approval record.
7. Preserve the prior report; create a new report for each run. Never silently overwrite historical findings.

A detected difference is an investigation trigger, not proof of malicious activity. Normal edits, file moves, GitHub transformations, and planned maintenance can produce legitimate changes.

## 5. Review and change-control policy

Recommended target controls for the repository owner to configure and verify:
- Protect `main` with pull-request-based changes.
- Require at least one review for consequential changes where practical; avoid pretending that self-review is independent review.
- Require relevant status checks only after they exist and have been tested.
- Restrict force pushes and branch deletion.
- Enable signed commits or verified signatures where supported and operationally practical.
- Review repository collaborators, GitHub App installations, OAuth authorizations, deploy keys, and personal access tokens.
- Enable account two-factor authentication and secure recovery methods.
- Keep secrets out of the repository, issues, pull requests, logs, and baseline files.
- Maintain an independent backup and periodically test restoration.
- Review Actions permissions, workflow files, third-party actions, pinned versions, and secret exposure before enabling automation.

This document does not change repository settings. Settings must be changed by an authorized human in GitHub and then re-checked.

## 6. Safe pilot boundaries

The first pilot should remain read-only:
- inspect repository metadata and selected critical files;
- compare Git blob SHAs;
- produce a report and evidence links;
- alert a human reviewer about unexplained differences.

It must not automatically:
- push commits or modify files;
- merge or close pull requests;
- change branch protection or account permissions;
- rotate credentials or revoke users;
- publish external messages;
- delete or rewrite repository history.

Any later write capability must be a separate, narrowly scoped permission with a specific human approval, preview, audit record, and rollback plan.

## 7. Integrity limits

- Git object hashes support byte-level comparison against a known reference; they do not prove truth, authorship, legality, or authenticity of the original source.
- A baseline stored only in the same GitHub account can be altered by an attacker who controls that account. A stronger design stores signed baseline reports and backups in a separately controlled location.
- A verified commit signature improves attribution confidence only to the extent that the signing key and identity verification are trustworthy.
- GitHub API or connector failures must be recorded as `UNAVAILABLE`, not interpreted as clean results.
- This baseline covers only the paths listed above and the settings explicitly observed. It is not a complete security audit.

## 8. Acceptance criteria for a functioning monitor

A future implementation is not considered operational until it demonstrates:
1. exact-commit retrieval of each critical file;
2. repeatable SHA comparison;
3. correct handling of missing and unavailable files;
4. immutable or tamper-evident report history outside the monitored repository;
5. alerting without automatic write actions;
6. human review and documented disposition of each difference;
7. a tested stop mechanism and credential revocation;
8. a successful restore test for the independent backup.

Until those tests are run and recorded, the monitor status remains **DESIGN / NOT DEPLOYED**.

## 9. Relationship to AURION governance

This control supports the AURION principles of least privilege, provenance, privacy, human oversight, contributor rights, and non-domination. It does not grant any agent authority to represent Julia777, access private information, or act on behalf of any contributor.

**Current conclusion:** an initial read-only reference point has been recorded. No continuous monitoring agent is connected or active.
