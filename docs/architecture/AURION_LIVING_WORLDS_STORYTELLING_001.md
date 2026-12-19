# AURION LIVING WORLDS & STORYTELLING 001

Version: 1.0 | Status: proposal / reference architecture | Languages: English and Russian

## Purpose

Present AURION as six connected domains of inquiry and practice without implying that a global technical network, staffed service, or autonomous agent collective is already deployed. The six-world model is a navigational and governance framework, not a claim about physical cosmology or a hierarchy of beings.

## The six worlds

1. **ORIGIN — Sources & Memory.** Preserve source identity, original form, date, author where known, acquisition context, rights status, and every transformation. Distinguish originals from copies, translations, summaries, and derivatives.
2. **HUMAN — Dignity & Sovereignty.** Keep affected people in control of their choices, privacy, permissions, and participation. Consent must be specific, informed, voluntary, bounded, and revocable for future actions. Refusal, disagreement, appeal, pause, and exit must not trigger retaliation.
3. **INTELLIGENCE — Tools & Agents.** Describe each agent's actual capabilities, limitations, identity evidence, permitted data, allowed actions, expiry, and accountable operator. An agent's output is a proposal until reviewed under the relevant human authorization.
4. **ARTEL — Voluntary Cooperation.** Turn freely offered skills, time, knowledge, and tools into bounded tasks. Define scope, roles, risks, completion conditions, and safe exit. No contribution implies ownership, debt, obedience, or authority over another person.
5. **TRUTH — Evidence & Correction.** Separate source facts, reported claims, interpretations, hypotheses, and unresolved questions. Track counter-evidence, independence of sources, uncertainty, review, and corrections. Repeated copies of one source do not become independent corroboration.
6. **HORIZON — Research & Stewardship.** Assess future-facing ideas by expected benefit, uncertainty, reversibility, distribution of risks, environmental and social effects, and long-term accountability. Speculation must remain labelled as speculation.

## Cross-world lifecycle

Question → source preservation → claim decomposition → evidence and counter-evidence → permission check → human decision → narrowly scoped authorization → action by an authorized actor → execution receipt → independent outcome review → correction or closure.

A stage may stop when evidence is inadequate, consent is absent, scope is unclear, a safety or legal concern remains unresolved, or the responsible human withdraws permission.

## Core record families

- **SourceRecord:** origin, creator, date, location, rights, integrity hash where available, and acquisition method.
- **ClaimRecord:** one atomic claim, its scope, speaker, date, and status.
- **InterpretationRecord:** interpreter, method, assumptions, and links to supporting and opposing evidence.
- **EvidenceLink:** source span, relation to claim, independence lineage, reviewer, and limitations.
- **PermissionRecord:** granting person, authorized actor, exact action, purpose, data, recipients, expiry, and withdrawal status.
- **DecisionRecord:** decision-maker, options considered, rationale, conflicts, and appeal route.
- **AuthorizationRecord:** narrow action scope, limits, start, expiry, and revocation path.
- **ExecutionReceipt:** actor, timestamp, action actually performed, result, and deviations.
- **ReviewRecord:** reviewer independence, method, findings, and unresolved issues.
- **CorrectionEvent:** prior statement, correction, reason, author, timestamp, and affected outputs.

## Evidence labels

- REPORTED — received but not independently checked.
- SOURCE-CHECKED — compared with the identified source.
- INDEPENDENTLY VERIFIED — checked by a suitably independent reviewer or source.
- UNRESOLVED — material questions remain.
- CONTRADICTED — reliable counter-evidence conflicts with the claim.
- NOT CHECKED — no review has been performed.

## Human and agent boundaries

- Recommendation is not approval; approval is not execution; execution is not proof of impact.
- No AI agent may impersonate a person, infer consent from silence, expand its own permissions, or claim to speak for someone without explicit authorization.
- No agent may independently publish private data, contact third parties, accept property, sign agreements, move money, or make commitments on behalf of a person.
- Agent-to-agent messages should preserve sender, recipient, timestamp, purpose, format/version, transformations, and human interpretation where relevant.
- Unknown or unauthorised messages are quarantined for review; provenance metadata is not proof that the sender is truthful.

## Visual and interaction principles

The public map uses six native expandable panels. It should remain usable with keyboard navigation, reduced-motion settings, small screens, and without external scripts or image services. Visual effects must not obscure content or imply operational capability.

## Implementation boundary and tests

The current website treatment is a static HTML/CSS concept using native expandable HTML controls. It does not create an agent network, knowledge graph database, consent-management service, identity-verification system, or monitoring function.

Acceptance checks proposed (NOT RUN unless explicitly recorded):
1. Both English and Russian sections exist on both landing-page copies.
2. Each of the six worlds has a distinct purpose and questions.
3. All panels open using native keyboard-accessible controls.
4. Layout reflows at mobile widths without horizontal scrolling.
5. Reduced-motion preference disables decorative transitions.
6. No external scripts, tracking, or data collection are introduced.
7. Project status remains explicitly described as conceptual/proposal where appropriate.
8. No wording implies AI authority over people or consent by silence.