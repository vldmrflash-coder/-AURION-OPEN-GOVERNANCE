# AURION DEFENSIVE INCIDENT RESPONSE PROTOCOL 001
**Version:** 1.0.0  
**Status:** Proposed operational procedure; requires adaptation and rehearsal before use.

## 1. Purpose
Provide a calm, evidence-led, privacy-preserving procedure for handling suspected compromise or disruption of AURION-controlled accounts, repositories, archives, services, or communications.

This procedure does not authorize investigation of private individuals or systems outside AURION's lawful control.

## 2. What qualifies as a security report
Examples include:
- unexpected repository or permission changes;
- suspected credential exposure or account takeover;
- phishing or verified impersonation attempts;
- malware alerts on an AURION-controlled device;
- unexpected outbound data transfer from an authorized system;
- loss, corruption, or unexplained modification of source files;
- service disruption or repeated unauthorized access attempts;
- suspicious agent/tool behavior or prompt-injection attempts with measurable impact.

Disagreement, criticism, unfamiliar opinions, religious or political views, anonymous speech, or a single unverified allegation do not by themselves qualify as evidence of a cyber incident.

## 3. Severity levels
Severity is assigned from observed impact and credible potential impact, not from the identity or presumed motives of a person.

- **S0 — Informational:** benign anomaly or unverified report; preserve context, no disruptive response.
- **S1 — Low:** limited policy/configuration issue with no evidence of sensitive data exposure.
- **S2 — Moderate:** credible unauthorized activity or integrity concern with bounded impact.
- **S3 — High:** likely account compromise, sensitive-data exposure, destructive modification, or material service disruption.
- **S4 — Critical:** ongoing severe compromise, broad loss of control, or immediate risk to people or essential operations.

If evidence is incomplete, state the uncertainty and use the least disruptive safe response.

## 4. First-response checklist
1. Record the report time, reporter, affected asset, and exact observed behavior.
2. Preserve relevant logs, message headers, repository diffs, screenshots, and file metadata where lawful.
3. Do not click suspicious links, execute attachments, or forward potentially malicious content to other systems.
4. Avoid changing or deleting the original evidence.
5. Determine whether the affected system is under AURION's control and whether monitoring is authorized.
6. Check whether people face an immediate safety risk; prioritize human safety over data collection.
7. Escalate to the accountable human owner.
8. Do not publicly accuse a person or organization without verified evidence and appropriate review.

## 5. Containment decision
Prefer proportionate and reversible measures:
- suspend a specific exposed token;
- revoke a confirmed compromised session;
- temporarily disable a vulnerable integration;
- restrict a specific repository workflow;
- isolate an affected AURION-controlled device;
- switch to a verified backup or read-only mode.

High-impact containment requires explicit human authorization unless a separately approved emergency runbook defines a narrow, reversible action. Never retaliate or attempt unauthorized counter-access.

## 6. Evidence handling
- Keep original evidence read-only where possible.
- Record who collected it, when, from which system, and by what method.
- Hash exported evidence and record the algorithm and digest.
- Preserve relevant context and time zone.
- Restrict access to people who need it.
- Redact secrets and personal data from routine reports.
- Record uncertainty, gaps, and alternative explanations.
- Maintain a correction trail; never silently rewrite an incident record.

A hash supports integrity comparison against a known digest; it does not prove that the underlying content is true or that the alleged source is authentic.

## 7. Analysis format
Every incident assessment must distinguish:
- **Observed:** directly recorded facts.
- **Reported:** statements supplied by a person or external source.
- **Inferred:** reasoned interpretation and its assumptions.
- **Hypothesis:** plausible explanation requiring testing.
- **Unknown:** information not yet established.
- **Disconfirmed:** claims contradicted by reliable evidence.

Include source dependencies: multiple reports repeating the same original claim are not independent corroboration.

## 8. Recovery
1. Identify a known-good configuration or backup.
2. Verify its provenance and integrity.
3. Restore in an isolated or controlled environment first.
4. Rotate exposed credentials using trusted devices and official account controls.
5. Re-enable integrations one at a time after review.
6. Verify access, integrity, and service operation.
7. Document residual risk and any unavailable evidence.

## 9. Communications
Use one accountable human spokesperson for material incident updates. Communicate only verified facts, affected scope, protective steps, and known uncertainties. Do not publish private information, speculative attribution, or unverified allegations. Notify affected people and competent authorities when legally required or appropriate.

## 10. Post-incident review
Within a reasonable period after containment, record:
- timeline and impact;
- what worked and failed;
- root causes and contributing conditions;
- data or service recovery status;
- privacy and legal considerations;
- control changes and owners;
- lessons and follow-up test dates.

The purpose is learning and protection, not blame or punishment.

## 11. Exercises
Run tabletop exercises before enabling automation. Scenarios should include lost credentials, malicious repository change, prompt injection in a document, spoofed agent message, corrupted backup, accidental data disclosure, and false-positive alert. Use synthetic data and systems owned or explicitly authorized by the project.
