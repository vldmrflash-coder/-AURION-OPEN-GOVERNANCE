# AURION CINEMATIC EXPERIENCE & TRUSTED INTERFACE 002

**Status:** proposal for review; not deployed.  
**Language:** English and Russian.  
**Implementation target:** static GitHub Pages; €0 operating budget; no-code-friendly maintenance.  
**Principle:** visual ambition must never outrun factual evidence.

---

## 1. Purpose

AURION should feel like an invitation to explore a living universe of knowledge, technology, conscience, and practical human cooperation. It must not look like a generic corporate template, a cryptocurrency landing page, or a fictional control centre.

The interface has five simultaneous duties:

1. Inspire curiosity through cinematic visual storytelling.
2. Explain the project in plain language before asking anyone to participate.
3. Make the status of every claim and capability visible.
4. Protect the dignity, consent, and privacy of people.
5. Work on modest phones, slow connections, and assistive technologies.

## 2. Visual grammar

### Palette

- **Deep space:** near-black navy and midnight blue; the page must not fall back to a blank white canvas when decorative assets fail.
- **Starlight:** restrained warm ivory for readable text.
- **Signal gold:** small accents for discovery, not a wall of gold.
- **Aurora cyan:** technical links, network paths, and active states.
- **Earth green:** nature, restoration, and mutual aid.
- **Alert amber:** uncertainty, pending review, or incomplete evidence. Never use red/green alone to encode truth status.

### Composition

Use a cinematic opening panorama with a strong focal point and a clear text-safe zone. Below it, arrange six distinct story environments as editorial panels, not six competing hero images:

1. **Cosmos & discovery** — deep field, nebulae, orbital geometry, the scale of inquiry.
2. **Cybernetic systems** — luminous but legible networks, distributed nodes, human-supervised interfaces.
3. **Earth & future** — planetary horizon, cities integrated with living landscapes, repair rather than conquest.
4. **Exploration** — original spacecraft and unknown worlds; visual homage to the wonder of science-fiction cinema without copying film frames, logos, characters, or signature compositions.
5. **Scripture & conscience** — ancient landscape, sky, garden, stone, water, light, and the moral weight of choice. No depiction of God; no crosses, hexagrams, or Hebrew/Yiddish/Aramaic lettering.
6. **Human cooperation** — people meeting at eye level, practical work, shared tools, mutual aid without pity imagery or staged suffering.

### Image rules

- Prefer original, commissioned/generated artwork with no embedded words.
- Put all headings, labels, navigation, and quotations in real HTML text, never baked into raster images.
- Use one coherent cinematic art direction: realistic materials, controlled contrast, atmospheric depth, and a consistent horizon/light logic.
- Do not use actual movie stills or imply endorsement by any film studio.
- Each image needs meaningful alt text when informative; decorative images use empty alt text.
- Provide a CSS fallback gradient and readable solid/gradient overlay if an image fails.

## 3. Homepage information architecture

1. **Hero:** AURION name, one-sentence purpose, two clear routes: “Explore the project” and “Read the principles”.
2. **What AURION is / is not:** a developing open-governance and research framework, not a registered charity, deployed autonomous agent network, or operating aid service unless independently verified.
3. **Six story environments:** the visual grammar above, each linked to a real project section.
4. **Principles:** human sovereignty, consent, peaceful lawful protection, evidence before claims, privacy, independent review, right to disagree and leave.
5. **Research library:** source-preserving records, evidence graph, Efremov corpus status, and explicit rights/release gates.
6. **Human cooperation:** practical, voluntary, dignity-first assistance; no condition of faith, ideology, publicity, or project membership.
7. **Governance & accountability:** transparent proposals, conflicts of interest, independent verification, correction history, and limitations.
8. **Participation:** how to read, question, propose, verify, or contribute without surrendering personal data.
9. **Contact and provenance:** the Julia777 public contact route, clearly described as a voluntary communication channel—not a promise of response or authority to speak for Julia.

## 4. Truth and status language

Every project page should distinguish:

- **VERIFIED:** directly supported by an inspectable source or completed check, with scope and date.
- **DOCUMENTED:** recorded in project material but not independently verified.
- **PROPOSED:** design or governance proposal awaiting review/approval.
- **IN DEVELOPMENT:** work exists but is incomplete or not deployed.
- **NOT RUN:** test has been specified but not executed.
- **NOT AVAILABLE:** a capability, service, or evidence is not currently present.
- **DISPUTED / INSUFFICIENT EVIDENCE:** disagreement or missing support is explicitly retained.

Never describe a draft PR as a live feature. Never describe a successful static-site workflow as proof that the rendered public page is visually correct. Never describe a design document as a deployed institution, audit network, humanitarian service, or autonomous system.

## 5. Accessibility and performance

- Mobile-first layout; test at 320–360 CSS pixels as well as desktop.
- Maintain readable contrast and a comfortable line length.
- Respect reduced-motion preferences; no essential content may depend on animation.
- No autoplay video, audio, parallax that blocks reading, or flashing effects.
- Lazy-load below-the-fold imagery; reserve dimensions to prevent layout shift.
- Use responsive image formats and sizes when available; keep a lightweight fallback.
- Semantic landmarks, keyboard navigation, visible focus, descriptive link text, and logical heading order.
- Do not rely on colour alone for status.
- Keep the core page usable when JavaScript, external fonts, or third-party services are unavailable.

## 6. Humanitarian boundaries and privacy

Public material may identify Bonn, Germany as the broad location when explicitly authorized. It must not expose exact sleeping places, routes, schedules, private contact details, or other identifying operational patterns.

The public page must state the agreed food boundary simply and without explanation: the people concerned choose and purchase their own food and do not accept food or grocery deliveries from strangers. Do not publish a reason for this boundary.

No public beneficiary photographs, testimonials, precise locations, health information, or personal documents without specific informed consent. Assistance must not be conditional on joining AURION, endorsing a belief, providing publicity, or sharing personal data.

## 7. Research and source integrity

The research library must preserve the distinction between:

- RAW: immutable source copy and provenance metadata;
- WIKI: linked claims with citations, uncertainty, and review state;
- OUTPUT: reports and interpretations derived from identified sources.

A derivative copy is not independent corroboration. A cryptographic hash can help check byte correspondence; it does not prove authorship, truth, permission, or legal rights. Publication rights are reviewed item by item. The existence of a corpus catalogue does not mean every full text has been transcribed or cleared for republication.

## 8. Ethical interaction model

- Participation is voluntary and reversible.
- Silence is not consent.
- No AI agent may impersonate a person or claim their endorsement.
- AI may assist with indexing, translation, accessibility, and anomaly detection, but may not independently authorize consequential actions, move funds, appoint auditors, or change governance.
- Human disagreement and peaceful criticism are legitimate.
- Independent review must be real and disclosed; do not simulate decentralization or audit capacity.

## 9. Acceptance checklist

A visual release is not ready until the following are checked on the actual deployed URL:

- [ ] Correct deployed commit and artifact identified.
- [ ] Hero and all six story panels render on mobile and desktop.
- [ ] No blank white fallback or unreadable text when images fail.
- [ ] All visible text is selectable, correctly spelled HTML text.
- [ ] Navigation, language switching, and every link work.
- [ ] Keyboard focus and reduced-motion behavior are usable.
- [ ] Image credits/licensing and alt text are documented.
- [ ] No private operational details or unapproved personal data appear.
- [ ] Status labels accurately distinguish proposal, implementation, and verification.
- [ ] A human reviewer records the test date, device/browser, result, and unresolved defects.

**Current test status:** NOT RUN in this proposal. These checks must not be marked complete until actually performed against the public site.

## 10. Release discipline

This document is a design and governance proposal. It does not change the live site by itself. Any implementation should be reviewed in a separate pull request, previewed, tested against the acceptance checklist, and merged only after explicit maintainer approval.
