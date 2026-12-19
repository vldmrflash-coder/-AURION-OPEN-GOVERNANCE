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
## Three reusable journey patterns

### Path 01 — Seek truth
Preserve the source in ORIGIN; decompose the question into atomic claims; review supporting and opposing evidence in TRUTH; check affected-person permissions in HUMAN; publish a bounded finding with uncertainty and a correction route.

### Path 02 — Build together
Define a concrete task in ARTEL; review offer, risks, and boundaries; obtain specific consent in HUMAN; use bounded tools from INTELLIGENCE only within scope; create an execution receipt and outcome review in TRUTH.

### Path 03 — Explore the future
Frame a research question in HORIZON; preserve assumptions and source material in ORIGIN; use INTELLIGENCE for a limited, documented experiment; require human review; record benefits, harms, uncertainty, reversibility, and stop conditions before considering scale.

These routes are explanatory patterns, not automatic workflows or deployed services. A transition never grants permission by itself. Each real action requires a valid actor, explicit authority, a bounded scope, and an auditable record.


## Cross-world hand-off contract

Every meaningful transfer between worlds should carry a compact, reviewable hand-off record. A suggested record contains:

- **handoff_id:** stable identifier for this transfer.
- **from_world / to_world:** the originating and receiving domains.
- **initiator / responsible_actor:** who proposed the transfer and who is accountable for the next step.
- **purpose:** the specific question or task; never a vague mandate.
- **source_refs:** exact source and evidence references, including provenance lineage.
- **claim_refs:** claims or interpretations being transferred, with status labels.
- **permission_ref:** the permission authorising this transfer and its exact scope; if no permission is required, record the reason.
- **data_minimisation:** what is included, what is deliberately excluded, and why.
- **known_uncertainties:** missing information, conflicting evidence, and assumptions.
- **risk_and_stop_conditions:** relevant safety, privacy, legal, quality, and reversibility concerns.
- **expiry:** when the hand-off ceases to be actionable.
- **expected_output:** the specific result requested from the receiving world.
- **receipt:** what was actually received or performed, by whom, and when.
- **review_route:** how to challenge, correct, or appeal the result.

A hand-off record documents a proposed or authorised transfer; it does not create authority. Permission must be checked at the point of action, not merely inherited from an earlier stage.

## Failure states and safe degradation

The system should fail visibly and conservatively rather than silently filling gaps:

- **SOURCE_MISSING:** preserve the question, but do not present unsupported claims as established.
- **PROVENANCE_BROKEN:** quarantine the affected item until its origin and transformations can be reconstructed.
- **PERMISSION_ABSENT / PERMISSION_EXPIRED / PERMISSION_WITHDRAWN:** stop the affected action; do not infer renewed permission.
- **SCOPE_AMBIGUOUS:** ask for a narrower human decision before acting.
- **CONFLICT_UNREVIEWED:** disclose the conflict and seek independent review; do not collapse competing accounts into one.
- **AGENT_IDENTITY_UNCONFIRMED:** restrict the agent to non-sensitive public information and verification steps; do not grant private access or delegated authority.
- **RECEIPT_MISSING:** mark execution as unconfirmed; never describe the intended action as completed.
- **REVIEW_INDEPENDENCE_FAILED:** disclose the conflict and obtain a different reviewer where possible.
- **CORRECTION_PENDING:** visibly mark affected outputs as under review and link to the correction record.

Safe degradation means the project can still explain what is known, what is unknown, and why work stopped. It must not simulate success.

## Minimal agent-to-agent message envelope

For future machine-to-machine exchanges, a message envelope may include:

```json
{
  "message_id": "unique-id",
  "sender_id": "declared-agent-id",
  "recipient_id": "declared-recipient-id",
  "created_at": "ISO-8601 timestamp",
  "purpose": "bounded task purpose",
  "protocol_version": "NCC-001-compatible version",
  "content_type": "text | structured-data | reference",
  "source_refs": [],
  "permission_ref": null,
  "requested_action": "describe-only",
  "expiry": "ISO-8601 timestamp",
  "transformations": [],
  "human_interpretation_ref": null
}
```

This is a conceptual envelope, not an implemented protocol or authentication mechanism. A declared sender ID is not proof of identity; signatures, key management, replay protection, transport security, and independent verification would be required before sensitive deployment. Messages with missing, invalid, expired, or mismatched permissions must not trigger consequential actions.

## Design invariants

1. **Human sovereignty:** no agent, donor, administrator, or world may acquire general authority over a person.
2. **Least authority:** grant the smallest action scope for the shortest useful time.
3. **Provenance before confidence:** preserve where information came from before judging its reliability.
4. **Uncertainty stays visible:** unknown does not mean false, and plausible does not mean verified.
5. **No silent escalation:** a task cannot expand its data, audience, recipients, or action scope without fresh permission.
6. **Reversibility where possible:** prefer experiments and decisions that can be paused, rolled back, or corrected.
7. **Independent challenge:** important claims and outcomes need a route for review outside the original decision chain.
8. **Honest completion:** only a recorded receipt can support a claim that an action was performed; impact requires separate outcome evidence.

All protocol fields and invariants remain proposed until implemented, tested, and independently reviewed.
