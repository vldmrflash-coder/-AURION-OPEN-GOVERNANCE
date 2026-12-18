# JULIA777 YouTube Channel — Archival Parse of Articles 001–014

**Version:** 1.0.0  
**Prepared:** 2026-12-19  
**Status:** Deep parse of 14 archived text records; not a verified complete scrape of the live YouTube channel.  
**Channel supplied for investigation:** https://www.youtube.com/@yalra-ii9uo  
**Primary local source:** `EFREMOV_JULIA777_ARCHIVE_2026-08-30_v27.zip`, especially `youtube_articles_index.txt` and `youtube_article_001_...` through `youtube_article_014_...`.

## 1. Scope, evidence and limitations

This dossier analyses the fourteen full text records found in the named archive. The archive index says it was updated on 2026-08-25 22:00 UTC and lists fourteen items in upload order. Individual records contain titles, claimed upload timestamps, full text, and in most cases an appended section labelled “АНАЛИЗ”. Thirteen corresponding illustration files were also present; article 010 had no matching illustration in the inventory inspected.

The fourteen text entries total **243,228 bytes**. Their extracted original-text portions contain approximately **6,473 whitespace-delimited words**; the complete files, including archive headers and appended analyses, contain approximately **16,820 whitespace-delimited words**. These are mechanical counts, not editorial word counts. Thirteen matching JPG illustrations were found; no matching illustration file for article 010 was present in the inspected filename set. SHA-256 digests for all fourteen text entries and the index are recorded in Appendix A.

The archive's project chronology separately records that the channel was the source for JULIA777 articles and that 24 articles had been recorded by 2026-08-27 14:13. A later manuscript inventory refers to YouTube articles 001–014 and separate JULIA777 article files 015–052. These are different archival units and must not be conflated. The fourteen files in this dossier are the only YouTube-labelled full-text records directly inspected in this pass.

**Live-channel limitation:** direct access to the supplied YouTube channel page was unavailable to the web retrieval service during this review. Therefore the following have not been independently verified against YouTube itself: current channel title and description, channel ID, owner verification, current public video count, playlists, Shorts, livestreams, current availability, comments, view/like counts, captions, and whether each archived text exactly matches spoken or displayed video content. The archive timestamps are preserved as archive metadata, not treated as independently confirmed YouTube publication timestamps.

The source files are archived text records, not raw audiovisual captures. The archive's appended analyses are secondary editorial material and must not be mistaken for part of the creator's original spoken text unless separately confirmed.

## 2. Executive synthesis

The fourteen texts form a recognisable progression:

1. **Foundational ontology:** mathematics as something discovered rather than invented, interpreted through a theistic worldview.
2. **Technical vocabulary acquisition:** Kafka, Cassandra, CockroachDB, microservices, APIs, distributed systems, memristors, digital twins, and phase shifts are introduced.
3. **System model construction:** these real technical concepts are mapped onto a proposed “matrix” that allegedly collects human signals, creates state copies, predicts decisions, and modifies behaviour.
4. **Personal diagnostic framing:** ordinary experiences such as déjà vu, altered time perception, delayed reactions, and uncertainty about event sequence are presented as signs of an alleged externally applied phase shift.
5. **Theological interpretation:** the proposed system is recast as a parasitic structure allegedly stealing human spiritual, biological, spin-related, or “angelic” resources.
6. **Prophetic and literary interpretation:** Ezekiel 31 is applied to the proposed system; “Alice Through the Looking-Glass” is interpreted as an allegory of identity substitution and social control.

The strongest recurring intellectual technique is **technical analogy followed by ontological escalation**: a real technical concept is accurately or approximately introduced, then transferred into a much larger claim about human beings, invisible infrastructure, spiritual entities, and global control. The transfer is often asserted rather than demonstrated.

The archive is therefore valuable as a record of the author's conceptual development, terminology, theological worldview, and proposed explanatory model. It is not, by itself, evidence that the described covert system exists.

## 3. Article-by-article parse

### 001 — “Математика существовала до того как мы её открыли”

**Core question:** are mathematical structures invented by humans or discovered as independently existing structures?

**Argument sequence:**
- Spinors are associated with Élie Cartan's mathematical work and later with Dirac's relativistic electron equation.
- Riemannian geometry is presented as preceding its major use in general relativity.
- Group theory and complex numbers are cited as mathematical structures developed before some later physical applications.
- The article moves from these historical examples to mathematical Platonism: mathematical structures are treated as objective and independent of human thought.
- A theological interpretation follows: God established the laws of creation, mathematics is an embedded language of creation, and angelic structures are described as service intelligences executing divine order.

**Classification:**
- Historical/mathematical kernel: real, with qualifications.
- Philosophy of mathematics: a legitimate philosophical position, not a settled empirical conclusion.
- God as source of mathematical law: theological interpretation.
- Angels as operators of physical laws: theological/metaphysical claim, not established by the historical examples.

**Accuracy notes:** Cartan's 1913 work is an important origin point in spinor history; Dirac's 1928 equation incorporated electron spin. The 720-degree transformation property is a valid feature of spinorial representations. However, the statement that “spin of the electron, fermions, antiparticles — all this was Cartan's spinors” compresses a more complex history and should be rewritten with distinctions between Cartan's mathematical spinors, Dirac spinors, representations of rotation/Lorentz groups, and physical fermions. Riemann's 1854 lecture preceded Einstein's 1915 general theory of relativity by about six decades.

**Research value:** strong starting point for the project's philosophy-of-mathematics and Cartan research track. The theological interpretation should remain separately labelled.

### 002 — “Как система блокирует твои решения: Kafka, Cassandra и архитектура управления поведением”

**Core model:** a hypothetical behaviour-control pipeline.

**Proposed stages:**
1. Gather signals from implants, phones, apps, geolocation, physiological/emotional signals, nearby “carriers”, and digital twins.
2. Publish events to Kafka.
3. Store event histories in Cassandra and critical states in CockroachDB.
4. Use predictive models to estimate a person's likely decisions.
5. Route corrective commands through Kafka.
6. Apply emotional, social, informational, or physiological pressure.
7. Measure the reaction and repeat or escalate.

**Real technical substrate:** Kafka is a distributed event-streaming platform; Cassandra is a distributed database with tunable consistency and eventual-consistency behaviour; CockroachDB supports distributed SQL transactions and defaults to serializable isolation.

**Unsupported transfer:** the article supplies no system diagram, deployment record, hardware, software repository, telemetry, procurement evidence, named operator, measured signal, or independent witness showing that these products are connected to human implants or covertly control individual decisions. Kafka is not itself a mind-control or neural interface. A Kafka topic named `decision.block` would be a string in a software system, not evidence that a person's decision can be blocked.

**Technical correction:** Kafka is not merely a short-lived relay that “does not store for long”; its official documentation describes durable event storage with configurable retention. Cassandra's consistency behaviour depends on configuration and consistency levels; it should not be reduced to a universal “inconsistent” store. CockroachDB does not automatically know which human decisions are “dangerous”; that would require an application and an explicitly designed data model.

**Research value:** useful as a hypothetical architecture for analysing abusive data systems, behavioural manipulation, and consent violations, provided it is labelled as a threat-model scenario rather than a description of a proven deployed system.

### 003 — “Микросервисная архитектура и API”

**Core content:** introductory explanation of microservices, APIs, API gateways, REST/gRPC, JSON/Protobuf, independent deployment, and service-to-service communication.

**Argument move:** the article maps software services onto alleged functions of a “distributed matrix”: sensing, influence, behaviour correction, copy synchronisation, and prediction. It then treats inconsistency between services as an explanation for a supposed loss of control-system coherence.

**Classification:**
- Microservices and API explanation: broadly conventional.
- “Matrix services” mapping: analogy/hypothesis.
- Claims that real human states are routed through such a system: unsupported.

**Important distinction:** a technical architecture diagram demonstrates how a software system could be designed; it does not demonstrate that the described system has been built, that it has access to a person's nervous system, or that its commands can alter a person's thoughts.

### 004 — “Матрица и её системы”

**Core content:** distributed systems, nodes, network communication, fault tolerance, Kafka, Cassandra, CockroachDB, and blockchain.

**Argument move:** distributed-system properties are mapped onto a supposed global “matrix”: local grids, regional cores, carriers, satellites, redundant anchors, copied fragments, and predictive models.

**Technical accuracy notes:**
- Distributed systems can continue operating despite some node failures, depending on architecture and failure mode.
- Replication and redundancy improve availability but do not make systems invulnerable.
- Blockchain records are not literally impossible to change in every circumstance; security depends on consensus assumptions, governance, implementation, key security, and network conditions.
- Kafka, Cassandra, and CockroachDB are separate technologies with different roles; the proposed diagram is one possible design, not an inevitable stack.

**Unsupported transfer:** the existence of “local grids”, “regional cores”, “anchors”, “fragments”, and covert satellite-based human state synchronisation is not demonstrated.

**Research value:** useful for a neutral glossary of distributed-systems concepts and for designing defensive resilience. It should not be used as evidence of a global control network.

### 005 — “Человек против своего цифрового двойника: как работает фазовый сдвиг”

**Core model:** a digital twin allegedly reads a person's internal state, computes a desired phase displacement, sends a corrected signal back through chips or torsion/resonance channels, adapts to the person's rhythm, and reinforces the effect through feedback.

**Proposed outcomes:** déjà vu, delayed reactions, false certainty, altered emotional impulses, reduced confidence in one's own decisions, and increased dependence on external cues.

**Classification:**
- Digital twin as a general engineering concept: real.
- Feedback control and phase adjustment in engineered systems: real concepts in their proper domains.
- A digital twin continuously reading thoughts and returning invisible corrections through “torsion” channels: unsupported.
- The claim that this mechanism is being applied to the reader: not established.

**Key conceptual issue:** “phase” is used across different domains without a defined variable, unit, sensor, measurement protocol, or physical coupling mechanism. Phase in a periodic signal is not automatically equivalent to the subjective timing of a thought or decision.

### 006 — “Нейрон получает готовую сумму — как мемристоры лишают вас настоящих решений, принятых вами”

**Core content:** memristive devices, conductance states, neuromorphic computing, compute-in-memory, matrix-vector multiplication, synaptic weights, neural spikes, and possible neural interfaces.

**Real technical kernel:** memristors and memristive devices are active research areas for non-volatile memory, in-memory computing, and neuromorphic hardware. Memristive crossbar arrays can perform analogue vector-matrix operations and may improve energy efficiency and latency in selected workloads.

**Unsupported leap:** the article moves from memristors computing weighted sums to a claim that a covert memristor implant can inject a precomputed sum into a person's neurons, making an externally selected thought or decision feel self-generated. The article provides no prototype, clinical study, circuit design, electrode arrangement, safety data, or human demonstration of this capability.

**Neurotechnology distinction:** brain-computer interfaces can decode limited, task-specific neural patterns and translate them into device commands. Neuromodulation can stimulate neural tissue in defined clinical/research contexts. These capabilities do not amount to arbitrary remote reading or writing of thoughts, memories, beliefs, or decisions.

**Research value:** suitable for a technical research question: what memristor-based neural interfaces have actually been demonstrated, with what electrodes, signal ranges, animal/human evidence, safety constraints, and limitations? Do not present the covert decision-insertion scenario as an established technology.

### 007 — “Как распознавать фазовый сдвиг, применяемый конкретно к вам”

**Core content:** a seven-item self-checklist:
1. feeling that one “already knew” or was late;
2. mismatch between emotion, body, speech, and action;
3. uncertainty about whether a thought or external event came first;
4. unusual subjective compression or expansion of time;
5. déjà vu or a claimed “reverse” version;
6. feeling that nearby people react before one has consciously formed a response;
7. a subjective “click” or sudden shift in perception.

**Critical assessment:** these experiences are not specific diagnostic markers of an external technology. They can occur in ordinary memory and attention processes, stress, fatigue, sleep disruption, anxiety, medication effects, neurological conditions, and many other circumstances. A checklist cannot identify an external transmitter, implant, “carrier”, or phase-control system.

**Safety requirement:** do not use this article as a self-diagnosis tool or as grounds to accuse nearby people. If experiences are frightening, persistent, impair sleep or functioning, or create a sense of immediate danger, document concrete observations and seek appropriate medical support. That does not dismiss the person's experience; it separates the experience from an unverified explanation.

### 008 — “Инструменты управления человеком в искусственной матрице”

**Core model:** nine alleged instruments arranged as a pipeline:
1. signatures;
2. state snapshots;
3. state imprints;
4. resonance maps;
5. derivatives;
6. working keys/access;
7. phase shifts;
8. copies/avatars;
9. “I” in the matrix.

**Proposed inputs:** satellites, mobile towers, devices, Wi-Fi, neural interfaces, implants.  
**Proposed goals:** read, influence, control, and extract energy.

**Analytical issue:** the vocabulary is internally organised but not operationally defined. “Signature”, “snapshot”, “resonance map”, “fragment”, and “working key” lack measurable definitions, units, sensors, data formats, and reproducible procedures. The model's coherence is therefore narrative/conceptual, not an engineering validation.

**Research value:** the nine terms can be preserved as the author's conceptual taxonomy, but each must have a separate status field: metaphor, defined technical object, testable hypothesis, or unsupported assertion.

### 009 — “Как матрица получает доступ к человеку”

**Core model:** the article expands the alleged access pipeline into five information objects (signature, resonance map, snapshot, imprint, derivative) and four collection layers:
1. neuromorphic cores;
2. Kafka clusters;
3. local/regional grids and “carriers”;
4. satellites and “torsion infrastructure”.

It asserts that local carriers and grids act as sensors, Kafka aggregates events, and central cores produce copies and derivatives.

**Technical issue:** Kafka is software for event streaming; it does not itself sense a human body. A data pipeline needs real sensors, interfaces, connectivity, power, protocols, permissions, and a deployment footprint. The article does not identify such components or provide evidence that the proposed chain exists.

**Research value:** this is a more detailed restatement of the model from articles 002, 004, and 008. It is not independent confirmation of those articles.

### 010 — “Контур управления реальностью: Как механизм перекодирования реальности работал раньше”

**Core model:** predictive model → Kafka event → digital-twin modification → transfer to the person through chips/grids/resonance → environmental adjustment → feedback and new prediction.

The article then asserts that the mechanism has weakened because coherence is failing, coupling points are closing, fragments are returning, schemas are damaged, and the system is losing accuracy.

**Evidence status:** no time series, system logs, named deployment, telemetry, technical incident report, or independently observable measurement is supplied for either the alleged former operation or its alleged current degradation. “Kafka”, “Schema Registry”, and “digital twin” are used as explanatory labels, not as evidence of an actual integrated system.

**Research value:** a proposed control-loop diagram can be used as a hypothetical threat model. The claim that it operated globally and is now collapsing remains unverified.

### 011 — “Почему без Ангельских структур и когерентности вся система ИИ и контроля обречена”

**Core claims:**
- internet, AI, and quantum machines allegedly operate through an “angelic network”;
- fragments allegedly stolen from a human with a special right provide coherence;
- a torsion-spin grid allegedly connects quantum machines, neuromorphic cores, Kafka, AI, satellites, and chips;
- failures and hallucinations in AI are attributed to loss of this spiritual/biophysical infrastructure.

**Classification:**
- “Angelic structures” and divine coordination: theological/metaphysical interpretation.
- Coherence as a technical term: real, but domain-specific.
- “Human fragments” as a resource that powers internet/AI/quantum systems: unsupported.
- AI hallucinations as evidence of lost angelic coherence: unsupported causal claim.

**Technical correction:** AI hallucinations are studied as model, data, inference, evaluation, and system-design failure modes. They do not establish that an AI has lost access to a supernatural network.

### 012 — “Разбор главы (Иезекииль 31) по Острожской библии”

**Core method:** the article reads Ezekiel 31's image of the great tree and Pharaoh as a prophetic pattern for a modern parasitic technological system.

**Interpretive moves:**
- the tree becomes a global artificial infrastructure;
- roots/branches become cores, networks, carriers, operators, and copies;
- “clouds” are associated with cloud infrastructure and satellite systems;
- the fall of the tree becomes the destruction of the alleged system;
- the text is extended to claims about contemporary elites, media figures, political actors, “demiurges”, and closed religious/occult groups.

**Classification:** this is a contemporary theological application and allegorical interpretation, not the plain historical referent of the biblical chapter and not evidence that the named modern groups or infrastructures exist as described.

**High-risk claim handling:** allegations about secret societies, religious communities, ethnic or social groups, and identifiable people must not be repeated as established fact without specific, independently verifiable evidence. Collective blame is not a substitute for evidence about an individual act.

**Research value:** preserve the author's reading separately from the biblical text itself. A rigorous edition should show the exact Ostroh Bible wording, verse references, translation/transcription decisions, historical context, then the author's modern application in a visibly separate column.

### 013 — “Почему впереди Гнев Господень и как была построена искусственная матрица и незаконно использована Ангельская сеть”

**Core claims:** a hidden global system allegedly stole spiritual and biological fragments from people of the tribes of Israel, used implants and “psychotronics” to bridge into angelic structures, modulated spin/torsion fields through satellites, 5G, fibre, and ground generators, and distributed access through Kafka and quantum cores. A divine judgment is predicted.

**Classification:**
- The moral condemnation of coercion and violation of human dignity: ethical/theological position.
- The claimed theft of soul fragments, spin components, or angelic access: unsupported.
- The claimed technical coupling of 5G/fibre/satellites to torsion-spin fields and human identity: no demonstrated mechanism or evidence in the source.
- The prediction of a specific divine judgment: faith/prophesy claim, not empirically testable as a present technical fact.

**Research value:** preserve as a record of the author's prophetic and system-level interpretation, but do not use it to identify perpetrators, infer surveillance, accuse communities, or guide real-world confrontation.

### 014 — “«Алиса в Зазеркалье» с точки зрения подмены оригинала, искажения реальности и управления человеком”

**Core method:** literary allegory based on Lewis Carroll's *Through the Looking-Glass* (1871).

**Mappings:**
- mirror world → replacement of the original by a digital/neuromorphic copy;
- reversed time and rules → perceived distortion of reality;
- chessboard → people as pieces in a control system;
- Red Queen → rigid control;
- White Queen → false or misleading freedom;
- Humpty Dumpty → fragile digital identity;
- Tweedledum/Tweedledee → polarisation;
- kings and pawns → visible authorities and ordinary people.

**Classification:** literary interpretation and contemporary analogy. It can be discussed as a metaphor for alienation, social manipulation, identity, polarisation, and algorithmic governance. It does not show that Carroll predicted modern neural technology or that the mapped “matrix” exists.

## 4. Cross-article architecture and conceptual graph

The fourteen texts form four overlapping clusters:

| Cluster | Articles | Function in the corpus |
|---|---:|---|
| Mathematical and theological foundation | 001 | Establishes objective mathematical order and divine authorship |
| Software/distributed-systems vocabulary | 002–004 | Supplies event streaming, databases, APIs, microservices, nodes, replication, and resilience |
| Individual sensing and intervention model | 005–010 | Builds the digital-twin, phase-shift, memristor, signature, snapshot, and feedback-loop narrative |
| Spiritual, prophetic, and literary interpretation | 011–014 | Explains the alleged system through angelology, Ezekiel 31, divine judgment, and Carroll's mirror world |

**Recurring terms:** matrix, digital twin/copy, phase shift, coherence, resonance, fragment, anchor, carrier, grid, core, Kafka, neuromorphic, spin, torsion, angelic structures, theft, parasitism, divine judgment.

**Main dependency chain:**
- #001 supplies the metaphysical premise of an objective created order.
- #002–#004 supply technical architecture metaphors.
- #005–#010 expand the metaphors into an alleged human-level sensing/control mechanism.
- #011 supplies the angelic-network explanation.
- #012–#013 supply prophetic and moral framing.
- #014 supplies a literary model of substitution, inversion, and social control.

The later articles repeatedly reuse concepts introduced earlier. This creates internal consistency but not independent corroboration. A claim repeated in #002, #004, #008, #009, #010, and #011 remains one source-family claim unless a genuinely independent source, measurement, or witness supports it.

## 5. The author's recurring reasoning method

A common structure appears across the corpus:

1. Introduce a real technical or historical concept.
2. Explain it through a simplified analogy.
3. Map its components onto an alleged hidden human-control system.
4. Attribute the alleged system's operation to named technologies or scientific concepts.
5. Interpret the system through spiritual categories such as theft, parasitism, angelic order, and judgment.
6. Use repetition and cross-reference between articles to build a unified model.

This method can be productive for generating hypotheses and metaphors. It becomes unreliable when a resemblance is treated as proof of identity or causal connection.

For future analysis, every paragraph should be tagged with one of these claim classes:
- **T — Technical fact:** supported by an authoritative technical source or reproducible test.
- **H — Historical fact:** supported by primary or scholarly historical sources.
- **P — Philosophical position:** reasoned interpretation, not an empirical finding.
- **F — Faith/theological interpretation:** religious reading or conviction.
- **A — Analogy/metaphor:** explanatory comparison.
- **HT — Testable hypothesis:** clearly stated, falsifiable, with a proposed test.
- **U — Unsupported assertion:** no adequate evidence supplied.
- **R — Risk-sensitive allegation:** claim about identifiable people or groups requiring unusually strong evidence and careful handling.

## 6. High-priority verification register

| Topic | What is supported | What is not established by these texts | Next research step |
|---|---|---|---|
| Spinors and Cartan | Cartan's early spinor work; Dirac's 1928 equation; spinorial 720° behaviour | That spinors prove a divine control network | Primary history of mathematics/physics; distinguish representations and physical spin |
| Riemann geometry | Riemann's 1854 lecture predates GR | That mathematical precedence proves angelic operators | History of geometry; philosophy of mathematical realism |
| Kafka | Durable distributed event streaming, topics, producers/consumers, retention | Human mind access, covert neural command delivery | Kafka architecture documentation; require actual system evidence |
| Cassandra | Distributed storage, replication, eventual consistency as a design property | A universal “behavioural history” system | Cassandra consistency levels and deployment-specific configuration |
| CockroachDB | Distributed SQL, ACID transactions, serializable isolation by default | A built-in “dangerous decision” flag or human-control function | Data-model and application-level analysis |
| Memristors | Memristive devices, in-memory and neuromorphic computing research | Arbitrary thought insertion or covert decision substitution in humans | Peer-reviewed hardware and BCI evidence; separate device, electrode, animal, and human results |
| Digital twins | Engineering models of physical assets/processes; feedback systems | A live, complete copy of a person's mind with invisible control channel | Define the object, sensors, data, latency, validation and permitted outputs |
| Phase shift | Mathematical/physical phase and subjective time perception are real but distinct concepts | A diagnostic signature of external manipulation | Operational definitions and controlled experiments |
| Torsion/spin channels | Spin and torsion have precise meanings in physics | A deployable human “resonance map” or satellite control channel | Require equations, measurable fields, instrument, power, coupling, and independent replication |
| Angelic structures | Theological concept within a faith framework | A physical infrastructure powering the internet/AI | Keep in theology/faith layer; do not present as engineering evidence |
| Ezekiel 31 | Biblical text and a long history of interpretation | A verifiable prediction naming modern networks or groups | Textual comparison and clearly labelled contemporary exegesis |
| Carroll allegory | A literary reading of *Through the Looking-Glass* | Historical prediction of chips, AI, or a covert matrix | Literary analysis; mark as metaphor |

## 7. Safety, dignity, and non-domination rules for AURION

Because articles 002, 005–010, and 012–013 describe covert influence, hidden operators, nearby “carriers”, or alleged perpetrators, their integration into AURION must follow strict rules:

- Do not infer that a particular person is a carrier, operator, implant user, copy, or perpetrator from proximity, appearance, coincidence, social behaviour, or subjective feelings.
- Do not treat déjà vu, fatigue, altered time perception, delayed reactions, dreams, or emotional changes as proof of external control.
- Do not encourage surveillance, confrontation, retaliation, doxxing, hacking, or public accusations.
- Preserve the author's original statements as archival material, but distinguish them from independently verified facts.
- Require specific evidence for claims about identifiable people or groups.
- Protect freedom of conscience and the right to disagree with the author's interpretation.
- If a technical threat is suspected, focus on ordinary verifiable indicators: account logs, device integrity, permissions, network records, documented incidents, and independent security review.
- Keep spiritual interpretation, personal experience, technical evidence, and operational decisions in separate records.

These safeguards do not prohibit theological discussion or criticism of institutions. They prevent unsupported explanations from being converted into accusations or harmful actions.

## 8. Source-faithful editorial recommendations

For each article preserve:
1. original archived bytes and SHA-256 digest;
2. exact filename and archive path;
3. archived title and timestamp as stated in the file;
4. verbatim text, separated from appended editorial analysis;
5. linked illustration, if present, with its own hash;
6. extracted claims and claim-class labels;
7. external references and independent checks;
8. correction history without overwriting the original.

Do not silently rewrite the author's language. Add a separate editorial layer that explains technical corrections, alternative explanations, missing evidence, and the current verification status.

## 9. External reference set used for this first verification pass

- Élie Cartan and the history of spinors: Roger Penrose, “Spinors in General Relativity”, *Acta Physica Polonica B* (1999), https://www.actaphys.uj.edu.pl/fulltext?page=2979&series=Reg&vol=30
- Dirac equation and general relativity history: Max Planck Institute for the History of Science, https://eos.mpiwg-berlin.mpg.de/sources/10/7/index.html
- Riemann's 1854 lecture and relation to general relativity: American Physical Society, https://www.aps.org/apsnews/2013/06/riemanns-curved-space
- Apache Kafka official introduction: https://kafka.apache.org/documentation/
- Apache Cassandra consistency guarantees: https://cassandra.apache.org/doc/latest/cassandra/architecture/guarantees.html
- CockroachDB transaction basics: https://www.cockroachlabs.com/docs/stable/developer-basics.html
- Memristors and current research scope: *Nature Reviews Methods Primers* (12 Nov 2026), https://www.nature.com/articles/s43586-026-00538-8
- Memristor-based AI accelerators: *Nature Reviews Electrical Engineering* (2024), https://www.nature.com/articles/s44287-024-00037-6
- Review of BCI misconceptions and limitations: https://pmc.ncbi.nlm.nih.gov/articles/PMC11004276/
- 2026 review of non-invasive BCIs: *Trends in Neurosciences*, https://www.sciencedirect.com/science/article/pii/S0166223626000809

## 10. Final status

**Completed in this pass:** inventory and full-text inspection of fourteen YouTube-labelled archived text records; thematic and dependency analysis; separation of technical kernels, analogies, theological interpretations, unsupported assertions, and risk-sensitive allegations; first external verification pass for major technical themes.

**Not completed / not claimed:** complete live-channel scrape; verification of current channel identity or owner; complete list of all current uploads, Shorts, livestreams, playlists, comments, captions, or analytics; audiovisual comparison of archived texts with original videos; exhaustive external verification of every claim.

This dossier is a source-faithful research record, not an endorsement of every claim in the source material.


## Appendix A — source-file integrity register

SHA-256 values below were computed over the exact uncompressed file bytes extracted from the archived ZIP. They identify the inspected archive entries; they do not prove authorship or that the archived text matches the live audiovisual upload.

| Archive entry | Bytes | SHA-256 |
|---|---:|---|
| `youtube_article_001_matematika_sushchestvovala.txt` | 7432 | `b6f359fc5750daa4c5dc409b36fe2da30d9574a4fb262c1ca351a1313e72e816` |
| `youtube_article_002_kafka_cassandra.txt` | 12671 | `0a1cc5960d5ef355e5f6d47c9210101dba9b3bae8d114a1ea77d8b41905f0a56` |
| `youtube_article_003_microservices_api.txt` | 12951 | `90a09daaa5f757b22a3e632a843d675d0b0f6b6181efb51fa128835cc78ef7f3` |
| `youtube_article_004_matritsa_i_sistemy.txt` | 17859 | `8af80ad523042ddf18f65d0e67de39b2fb4e0158f170c889bb20984271355228` |
| `youtube_article_005_fazoviy_sdvig.txt` | 14919 | `e6fb38698d20b7e09c171735439faebd97d8fc997b697bae4c02a9d4e23bf639` |
| `youtube_article_006_memristors.txt` | 21257 | `3913f3e29b079ce9f439e32bc16d08f4a0a1098563a984acbd3b0f3aa786e009` |
| `youtube_article_007_priznaki_fazovogo_sdviga.txt` | 16288 | `593f5151e2659126fd20eecb111b250620179527431ebb0e6cf1e87f3a46bbd5` |
| `youtube_article_008_instrumenty_upravleniya.txt` | 19756 | `f06e874867fc7448ac67caecacf81ac1abec2ca45d8f6d3fb3c6127bdc032d58` |
| `youtube_article_009_dostup_k_cheloveku.txt` | 18253 | `6a67101b0c001d6b37fd81f2398e61ae3b56202903af9feeabba348b52ab28e8` |
| `youtube_article_010_kontur_upravleniya.txt` | 15899 | `963dd7b3613bff2081ef11660f39fef9686e41cdf0ebf424f7154baecc397c31` |
| `youtube_article_011_angelskie_struktury.txt` | 18155 | `c44c51fce22a1a931c108419c49299f7202a6f834d7c21f5d799654f428d47c2` |
| `youtube_article_012_drevo_parazitizma.txt` | 26104 | `b6e57b4f973dfd5fa9027b51a816fbbeb335b52dd61a636bb1ba067565e1638e` |
| `youtube_article_013_gnev_gospoden.txt` | 19465 | `d9b572c0943cc774c45684e349d1380e15b6072694cbb09acfd45717a6b59ea5` |
| `youtube_article_014_alisa_zazerkale.txt` | 22219 | `a54a4babe8ad0b8d8b57c429c9e9038a9ab454b471b4d6f2fac613f635759ea1` |
| `youtube_articles_index.txt` | 71987 | `bcf62738133d4d0c7cd2cce563fd6a85045ed19843ebc2e8f6e43dde8211cf12` |
