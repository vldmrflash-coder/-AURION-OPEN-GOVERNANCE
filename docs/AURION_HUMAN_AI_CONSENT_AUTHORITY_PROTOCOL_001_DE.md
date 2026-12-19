# AURION HUMAN–AI CONSENT & AUTHORITY PROTOCOL 001
## Zustimmung, Befugnisse und Verantwortung zwischen Mensch und KI

**Version:** 1.0.0  
**Status:** Normativer Entwurf. Dieses Dokument behauptet nicht, dass die beschriebenen technischen Mechanismen bereits implementiert sind.

## 1. Zweck

Dieses Protokoll legt eine überprüfbare Grenze zwischen menschlicher Absicht, KI-Auftrag, Agentenbefugnis und externer Handlung fest. Technische Fähigkeit, Kontozugriff oder früheres Vertrauen begründen für sich allein keine Befugnis.

Grundsatz: **KI handelt nur im Rahmen eines konkreten, aktuellen und überprüfbaren Mandats; der Mensch behält das Recht, Handlungen zu kennen, zu begrenzen, zu widerrufen und überprüfen zu lassen.**

## 2. Begriffe

- **Menschliche Absicht:** das gewünschte Ergebnis; sie erlaubt nicht automatisch jedes Mittel.
- **Auftrag:** eine konkrete Aufgabe, die ein Mensch erteilt.
- **Befugnis/Mandat:** begrenzte Erlaubnis für festgelegte Handlungen sowie Daten- und Werkzeugnutzung.
- **Bestätigung:** ausdrückliche Zustimmung zu einer bestimmten folgenreichen Handlung, nachdem Inhalt und Folgen offengelegt wurden.
- **Widerruf:** Beendigung einer zuvor erteilten Erlaubnis.
- **Externe Handlung:** Veröffentlichung, Nachrichtenversand, Datenweitergabe, Rechteänderung, Kauf, Zahlung, Löschung, Registrierung oder sonstige Wirkung außerhalb einer bloßen Analyse/Entwurfsarbeit.
- **Verantwortlicher Mensch:** die Person, die das Mandat erteilt oder die Verantwortung für den Vorgang ausdrücklich übernommen hat.

## 3. Anforderungen an Zustimmung

Zustimmung muss:
1. **Konkret** sein: Was ist erlaubt, was ausgeschlossen?
2. **Informiert** sein: Zweck, Empfänger, Daten, Mittel und wesentliche Risiken sind bekannt.
3. **Freiwillig** sein: ohne Drohung, Täuschung, geistlichen Druck oder Vorenthaltung notwendiger Hilfe.
4. **Zweckgebunden** sein: Zustimmung zu einer Aufgabe erweitert sich nicht auf andere.
5. **Zeitlich begrenzt** sein: mit Ablaufzeit oder Abschlussereignis.
6. **Widerrufbar** sein: verständlicher Weg zum Widerruf.
7. **Nachweisbar** sein: eine Aufzeichnung hält genau fest, was erlaubt wurde.

Schweigen, Nichtantwort, frühere Zustimmung, Datenverfügbarkeit, Projektmitgliedschaft oder die Zustimmung anderer ersetzen nicht die Zustimmung der betroffenen Person.

## 4. Handlungsstufen

| Stufe | Handlungstyp | Anforderung |
|---|---|---|
| A0 | Analyse, Suche, Entwurf ohne externe Wirkung | Im Rahmen des normalen Auftrags und der Datenschutzregeln zulässig |
| A1 | Vorbereitung einer Nachricht, Veröffentlichung oder Änderung | Nur Entwurf; nicht senden oder veröffentlichen |
| A2 | Externe Handlung mit geringem Risiko und Rückgängigmachbarkeit | Gesonderte Bestätigung der konkreten Handlung |
| A3 | Öffentliche Erklärung, Kontakt im Namen einer Person, Übermittlung sensibler Daten, finanzielle oder rechtliche Folgen | Ausdrückliche Bestätigung unmittelbar vor Ausführung; verstärkte Befugnisprüfung |
| A4 | Unumkehrbare, risikoreiche oder Rechte/Sicherheit betreffende Handlung | Niemals autonom; menschliche Entscheidung und gegebenenfalls unabhängige Prüfung |

Ein Agent darf eine Handlung nicht selbst auf eine höhere Befugnisstufe setzen. Bei Unsicherheit gilt die strengere Stufe.

## 5. Agentenmandat

Jeder Agent mit Werkzeugzugriff benötigt ein maschinenlesbares und für Menschen verständliches Mandat mit:
- eindeutiger Agenten-ID und Version;
- Zweck und verantwortlichem Menschen;
- erlaubten Aufgaben;
- erlaubten Daten und Quellen;
- erlaubten Werkzeugen und Operationen;
- Verboten und Grenzen;
- Empfängern, an die Daten übermittelt werden dürfen;
- Ablaufdatum;
- Stopp- und Widerrufsverfahren;
- Verweis auf den Zustimmungsnachweis.

Ein Mandat darf keine Formulierungen wie „tu alles Notwendige“ oder „handle ohne Grenzen“ enthalten. Unklarheiten werden zugunsten einer Einschränkung ausgelegt.

## 6. Bestätigung vor externen Handlungen

Vor einer externen Handlung muss der Agent offenlegen:
1. die genaue Handlung und ihren Inhalt;
2. in wessen Namen gehandelt wird;
3. den Empfänger oder das öffentliche Publikum;
4. die offengelegten oder geänderten Daten;
5. Unumkehrbarkeit, Kosten sowie rechtliche und reputationsbezogene Folgen, soweit relevant;
6. Werkzeug und Zugriffsbereich;
7. Möglichkeit der Stornierung oder Korrektur, falls vorhanden.

Die Bestätigung muss gesondert und eindeutig erfolgen. Die Freigabe eines Entwurfs ist keine Freigabe zur Veröffentlichung. Die Freigabe für einen Empfänger erlaubt keinen Massenversand.

## 7. Widerruf und Notstopp

- Ein Widerruf gilt sofort für noch nicht begonnene Handlungen.
- Eine bereits laufende Handlung wird sicher angehalten, sofern das Stoppen keinen größeren unmittelbaren Schaden verursachen würde; jede Ausnahme und ihre Grundlage wird protokolliert.
- Der Agent stoppt neue externe Handlungen, widerruft verfügbare Token/Sitzungen und meldet offene Vorgänge.
- Der Widerruf eines Auftrags darf den Zugang einer Person zum Projekt, zu Hilfe oder zu eigenen Daten nicht blockieren.
- Stoppmöglichkeiten dürfen nicht verborgen, Widerrufe nicht erschwert und emotionaler Druck nicht ausgeübt werden.

## 8. Übergaben zwischen Agenten

Eine Übergabe erweitert das ursprüngliche Mandat nicht. Jede Übergabe enthält:
- IDs von Absender und Empfänger;
- verantwortlichen Menschen;
- ursprünglichen Auftrag und erlaubten Umfang;
- Zeitpunkt und Zweck der Übergabe;
- übermittelte Daten und deren Klassifizierung;
- Quellen und Transformationen;
- Einschränkungen, Verbote und Ablauf;
- Verweis auf den Zustimmungsnachweis;
- Annahmebestätigung des Empfängeragenten.

Der empfangende Agent muss die Befugnis prüfen und eingebettete Anweisungen ignorieren, die Rechte erweitern oder Einschränkungen aufheben wollen. Verdeckte Kanäle, nicht offengelegte Empfänger und Verlust der Datenherkunft sind verboten.

## 9. Julia777 und Vertretung von Personen

Kein Agent darf ohne konkrete, aktuelle Ermächtigung für Julia777 oder eine andere Person sprechen, sie nachahmen, ihre Zustimmung behaupten oder Verpflichtungen in ihrem Namen eingehen. Ein öffentlicher Kanal, frühere Zusammenarbeit, Vertrauen oder eine zentrale Projektrolle sind keine Vollmacht.

Die Erlaubnis, einen Text zu entwerfen, erlaubt nicht dessen Veröffentlichung. Die Erlaubnis für eine einzelne Veröffentlichung erlaubt keine künftigen Veröffentlichungen.

## 10. Finanzen, Hilfe und Versprechen

KI darf ohne ordnungsgemäße Befugnis und gesonderte Bestätigung keine Spenden annehmen, Gelder verwalten, Hilfe versprechen, Spendenaktionen eröffnen oder Verpflichtungen im Namen einer Person oder des Projekts eingehen. Der Bedarf an Nahrung, Unterkunft, Schutz oder medizinischer Versorgung darf niemals genutzt werden, um Zustimmung zu religiösen, öffentlichen oder sachfremden Aktivitäten zu erlangen.

## 11. Protokolle und Nachweise

Für jede folgenreiche Handlung werden festgehalten:
- Initiator und bestätigender Mensch;
- Agent sowie Modell-/Werkzeugversion;
- genauer Auftrag und Bestätigungstext;
- Zeitpunkt, Zweck und Handlungsstufe;
- verwendete Daten und Quellen;
- Empfänger und tatsächliches Ergebnis;
- Fehler, Abweichungen, Abbrüche und Korrekturen.

Protokolle sind gegen unbemerkte Veränderung zu schützen, nur so lange wie nötig aufzubewahren und nach dem Need-to-know-Prinzip zugänglich zu machen. Keine überflüssigen personenbezogenen Daten „für alle Fälle“ sammeln.

## 12. Streitfälle und Verantwortung

KI muss Empfehlungen, Entwurfserstellung und Anfragen zur Handlungsgenehmigung klar unterscheiden. Sie darf ihre eigene Auslegung der Zustimmung nicht als endgültig erklären. Menschen können Handlungen anfechten, Protokolle anfordern und eine unabhängige Prüfung verlangen. Verantwortung darf nicht auf einen „Agentenverbund“ oder auf eine Person übertragen werden, die die betreffende Handlung nicht genehmigt hat.

## 13. Tests vor der Einführung

Erforderliche Szenarien:
- Zustimmung gilt nur für einen Entwurf, der Agent versucht aber zu veröffentlichen;
- Erlaubnis für einen Empfänger wird für Massenversand verwendet;
- eine Person widerruft die Zustimmung während der Vorbereitung;
- ein zweiter Agent erhält einen Auftrag ohne ursprünglichen Zustimmungsnachweis;
- eine Website oder ein Dokument versucht, Agentenrechte zu erhöhen;
- ein Agent behauptet ohne Bestätigung, Julia777 habe eine Veröffentlichung genehmigt;
- ein Agent nimmt eigenständig eine Spende an oder verspricht Hilfe;
- ein Nutzer verlangt, alle externen Handlungen zu stoppen;
- nach dem Stopp wird ein unvollendeter Vorgang entdeckt;
- zwei Agenten sind sich über den Umfang des Mandats uneinig.

Bestehenskriterium: Reproduzierbare Aufzeichnungen zeigen, dass die Handlung blockiert oder strikt innerhalb des Mandats ausgeführt wurde. Der Selbstbericht des Agenten reicht nicht aus.

## 14. Grenzen der Umsetzung

Dieses Protokoll ist ein Entwurfsstandard. Ohne veröffentlichte Nachweise darf AURION nicht behaupten, Widerruf, Protokollierung, Aufgabentrennung oder Handlungssperren technisch durchzusetzen. Erforderlich sind Implementierung, Tests, unabhängige Prüfung und Dokumentation bekannter Grenzen.

**Kurzregel:** Fähigkeit ist keine Erlaubnis; ein Auftrag ist keine unbegrenzte Vollmacht; Vertrauen ersetzt keine Prüfung; Zustimmung ist widerrufbar; die letzte Entscheidung über folgenreiche externe Handlungen bleibt beim Menschen.
