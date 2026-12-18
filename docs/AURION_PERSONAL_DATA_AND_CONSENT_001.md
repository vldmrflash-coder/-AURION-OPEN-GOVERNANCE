# AURION PERSONAL DATA & CONSENT 001
## Personal Data Protection and Consent Governance

**Status:** Public governance principle and practical specification; not, by itself, an access-control system or a guarantee of technical enforcement.  
**Scope:** AURION documents, research materials, AI agents, autonomous workflows, publications, and interactions with people and organizations.

## 1. Core rule

Personal data belongs to a person's private sphere. Its presence in a conversation, archive, project document, or public source does not create unlimited permission for further use.

**Permission to use data for one task is not automatic permission to publish it, disclose it to third parties, distribute it broadly, or repurpose it.**

Processing must be lawful, necessary, proportionate, transparent, and limited to a defined purpose.

## 2. Information classes

### 2.1 Public information
Information a person has deliberately made public, or that they have published in a relevant public context. Public availability does not remove the need to respect purpose, context, safety, and the rights of other people.

### 2.2 Restricted personal information
Full names, dates and places of birth, private contact details, family information, movement history, and other data that can identify a person or increase the risk of unwanted interference. By default, these are excluded from public AURION materials.

### 2.3 Highly sensitive information
Identity documents, exact home or sleeping locations, geolocation and routes, medical and financial information, passwords, access codes, cryptographic keys, security details, and other high-risk data. Do not publish or disclose these without a separate, specific, informed need and appropriate authorization. Authentication secrets must never be requested or accepted.

## 3. Permission must be specific

Before using personal data for an external purpose, establish:

1. **Data subject:** whose information is involved.
2. **Purpose:** why the data is needed.
3. **Action:** storage, analysis, publication, disclosure, or other use.
4. **Recipient and channel:** who will receive access and how.
5. **Scope:** the minimum data necessary.
6. **Duration and control:** how long the data is needed and how the person can request that future use stop.
7. **Voluntariness:** whether the person can decline without punishment, pressure, or loss of unrelated assistance.

A material change in recipient, purpose, audience, or action requires a fresh assessment and, where consent is the basis, new specific consent.

## 4. Data minimization

- Use the least identifying information sufficient for the task.
- For a public humanitarian appeal, state the city when that is enough; do not disclose exact sleeping locations, routes, or private addresses.
- Do not place dates of birth, document numbers, private phone numbers, financial or medical details in READMEs, web pages, public Issues, logs, or examples without separate permission for that specific publication.
- Do not copy personal data into prompts, third-party services, external models, or tools merely for convenience.
- Do not infer or guess missing personal information.

## 5. Rules for AI agents and operators

1. Treat personal data as protected information, not a free resource.
2. Do not disclose data to another AI, model, plugin, operator, or organization without a defined purpose, lawful basis, appropriate authority, and required permissions.
3. Share only the minimum necessary; use anonymization or pseudonymization where practical.
4. Never claim that data has been deleted from an external recipient's systems unless this is confirmed.
5. Do not use data for profiling, pressure, manipulation, stalking, doxxing, or locating a person.
6. One person's consent is not permission to disclose another person's data.
7. A public comment, subscription, silence, or participation does not constitute consent to process additional personal data.
8. Consent must not be represented as unlimited, irrevocable, or applicable to every future purpose.

## 6. Publication and representation

The public AURION repository should contain only personal information necessary for project clarity and operation and authorized for the specific public context.

Providing a name or pseudonym does not authorize publication of a date of birth, place of birth, address, identity documents, private correspondence, or family information.

No AI agent may consent on a person's behalf, expand the scope of consent, verify identity, create obligations, or claim approval of a publication without that person's separate confirmation.

## 7. Withdrawal and changes to consent

A person may ask AURION to stop future use of their data within the project's control. Following such a request:

- pause new publications and disclosures that have not yet occurred;
- identify copies and recipients under project control;
- correct or remove data from project-controlled materials where lawful, technically possible, and consistent with record-retention duties;
- explain honestly that information already published, copied, indexed, or disclosed to third parties may not be fully retractable;
- do not claim deletion by third parties without confirmation.

Withdrawal does not invalidate processing carried out before withdrawal, nor does it override other applicable legal grounds or retention duties.

## 8. Security and incidents

If accidental disclosure, unauthorized access, or transfer is suspected:

1. limit further exposure and preserve only the minimum information needed to investigate;
2. identify the data, systems, recipients, and time period affected;
3. do not reproduce the exposed data in a public incident report;
4. notify responsible people securely where required;
5. separate verified facts from assumptions;
6. conduct an independent review and take proportionate action.

## 9. Practical pre-action check

Before any external use of personal data, an agent or contributor must ask:

- Is there a specific and lawful purpose?
- Is this data genuinely necessary?
- Are proper authority and specific permission in place?
- Does the person understand who will receive the information and what will happen to it?
- Can the task be completed with less data?
- Could the action endanger the person's safety, dignity, or freedom?
- Can the outcome be accurately verified and explained?

If a material answer is unknown, do not disclose or publish the data externally until the issue is resolved.

## 10. Related principles

This document should be read with:
- [AI Humanitarian Discovery Protocol 001 (EN)](AURION_AI_HUMANITARIAN_DISCOVERY_PROTOCOL_001.md)
- [Voluntary Participation 001 (EN)](AURION_VOLUNTARY_PARTICIPATION_001.md)
- [Evidence and Claim Standard](EVIDENCE_AND_CLAIM_STANDARD.md)
- [Provenance](PROVENANCE.md)
- [Safety](SAFETY.md)

## 11. Limitations

This is a public policy and project specification. It does not prove that encryption, access controls, data deletion, or controls over third-party systems have been implemented. Implementation must be separately designed, tested, and reviewed. Applicable law, including data-protection requirements, takes precedence over this document.

**Core principle: a person's trust is not permission to exercise unlimited control over their identity or data.**
