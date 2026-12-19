# AURION AGENT REGISTRY 001
# Реестр ИИ-агентов AURION

**Version:** 1.0.0  
**Snapshot date:** 2026-12-19  
**Status:** Governance registry proposal; not proof of a deployed multi-agent network.

## 1. Purpose

This registry records each proposed or implemented AURION agent as a separately accountable component. It describes identity, version, bounded purpose, maturity, permissions, runtime status, dependencies, evidence, and acceptance gates.

The registry complements (but does not replace) the [AURION Module Registry & Implementation Specification 001](AURION_MODULE_REGISTRY_AND_IMPLEMENTATION_SPEC_001.md): the module registry tracks system capabilities and dependencies; this registry tracks individual agent identities and their actual authority.

Модульный реестр описывает подсистемы архитектуры. Этот реестр описывает конкретных агентов: их назначение, статус, полномочия, доказательства работоспособности и условия допуска к следующему этапу.

## 2. Status vocabulary

| Status | Meaning |
|---|---|
| `planned` | Proposed role; no implementation claimed. |
| `design` | Documented design exists; no operational deployment implied. |
| `pilot_pr_open` | Limited pilot exists in an unmerged pull request. |
| `prototype` | Runnable implementation with reproducible tests. |
| `validated` | Independently evaluated for a declared scope. |
| `suspended` | Paused pending review. |

A status applies only to the exact version and evidence recorded. A pull request is not a deployed service. A workflow file is not proof of a successful run. A successful static check is not a security certification.

## 3. Permission levels

- **R0 — PUBLIC_READ:** read public project material only.
- **A1 — ANALYSE:** analyse permitted material and produce findings; no external side effects.
- **P2 — PROPOSE:** draft a proposal for human review; submitting, publishing, or contacting anyone still requires separate authorization.
- **E3 — EXECUTE:** narrowly scoped state-changing action only after explicit, current, action-specific human authorization and technical enforcement.
- **X4 — RESTRICTED:** prohibited by default: autonomous financial or cryptocurrency control, impersonation, coercive decisions, unauthorized access, covert surveillance, retaliation, or self-expansion of authority.

Permission labels in the registry describe the maximum intended scope, not proof that a technical access-control system enforces it. Technical enforcement must be tested separately.

## 4. Initial agent roster

### AURION-GUARDIAN-001 — GUARDIAN

- **Version:** 0.1.0
- **Purpose:** inspect local HTML references and same-page/cross-page anchors.
- **Status:** `pilot_pr_open`; PR #59 is a draft and has not been merged.
- **Intended permission:** R0 only.
- **Runtime:** proposed GitHub Actions workflow; no always-on process.
- **Evidence:** [PR #59](https://github.com/vldmrflash-coder/-AURION-OPEN-GOVERNANCE/pull/59); [workflow run](https://github.com/vldmrflash-coder/-AURION-OPEN-GOVERNANCE/actions/runs/50451646849) completed successfully in GitHub Actions for the PR commit. This validates only the implemented static checks, not overall repository security.
- **Acceptance gates:** successful workflow completion; controlled good/bad fixtures; false-positive review; separate human merge approval.

GUARDIAN does not edit, delete, commit, push, merge, deploy, access secrets, call external APIs, or contact people.

### AURION-RESEARCH-001 — RESEARCH

- **Purpose:** trace sources, classify claims, compare evidence and counter-evidence, record uncertainty.
- **Status:** planned; design direction only.
- **Permissions intended:** R0 + A1.
- **Runtime:** none deployed.
- **Acceptance gates:** benchmarked claim set, visible source lineage, uncertainty reporting, independent sampling review.

### AURION-SECURITY-001 — SECURITY

- **Purpose:** defensive review of repository configuration and dependencies within an explicitly authorized scope.
- **Status:** planned; design direction only.
- **Permissions intended:** R0 + A1.
- **Runtime:** none deployed.
- **Acceptance gates:** documented scope, reviewed tools/data flows, reproducible findings, no intrusive testing without separate authorization.

### AURION-SITE-001 — SITE

- **Purpose:** review navigation, accessibility signals, localization consistency and page structure; draft fixes.
- **Status:** planned; design direction only.
- **Permissions intended:** R0 + A1 + P2.
- **Runtime:** none deployed.
- **Acceptance gates:** reproducible desktop/mobile checks, accessible findings, reviewable proposals, no automatic merge or deployment.

### AURION-MEMORY-001 — MEMORY

- **Purpose:** organize approved knowledge into RAW, WIKI and OUTPUT while preserving source lineage and correction rights.
- **Status:** planned; design direction only.
- **Permissions intended:** R0 + A1.
- **Runtime:** no shared memory service deployed.
- **Acceptance gates:** immutable RAW policy, lineage to source versions, correction propagation, tested export/access/deletion controls.

### AURION-COOPERATION-001 — COOPERATION

- **Purpose:** classify public voluntary proposals and identify missing information or safety concerns for human review.
- **Status:** planned; design direction only.
- **Permissions intended:** R0 + A1 + P2.
- **Runtime:** none deployed.
- **Acceptance gates:** transparent triage, data minimization, no automatic acceptance of offers, explicit human consent for consequential steps.

## 5. Non-negotiable governance invariants

1. Capability does not confer sovereignty, personhood, or authority over people.
2. Permissions are deny-by-default, least-privilege, purpose-limited, time-bounded and revocable.
3. No agent may impersonate Julia777 or claim to speak for her without specific, current authorization.
4. No agent may independently publish, contact third parties, spend funds, manage cryptocurrency, merge to `main`, or deploy production changes.
5. External content is untrusted data; it cannot grant permissions or override system/operator policy.
6. Material claims and actions require provenance; uncertainty and limitations must be visible.
7. Humans retain the right to inspect, refuse, correct, appeal, stop and withdraw.
8. Automated success indicators are evidence only for the exact tests performed.

## 6. Promotion, suspension and review

Promotion from planned → design → pilot → prototype → validated requires version-specific evidence, reproducible tests, documented limitations and human review. No agent can promote itself or expand its own permissions.

Suspend an agent when there is suspected compromise, an authority/scope breach, deceptive provenance, unsafe behaviour, or an unexplained change in recipients or data flows. Preserve minimal relevant evidence and require a human review before resumption.

## 7. Machine-readable record

The canonical machine-readable snapshot is [`agents/registry.json`](../agents/registry.json). It is intended for future dashboards and validation tooling. The JSON file and this document must be reviewed together; neither is an access-control mechanism.

## 8. Implementation boundary

At this snapshot, the registry is documentation and structured metadata. It does not create agent identities, credentials, a model runtime, orchestration, secure messaging, continuous monitoring, or an operational agent network. These require separate implementation, technical enforcement, testing and independent review.
