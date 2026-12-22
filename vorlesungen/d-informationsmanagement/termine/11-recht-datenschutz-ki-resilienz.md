# D·11 Recht: Datenschutz, KI, Resilienz

> Vorlesung D · Termin 11 von 12

## Lernziele

- Du wendest die Grundsätze und Instrumente der DSGVO in IT-Vorhaben an.
- Du ordnest KI-Anwendungen den Risikoklassen der KI-Verordnung zu und kennst die Fristen.
- Du kennst die europäischen Rechtsakte zu Daten und Resilienz und weißt, wen sie betreffen.

Diese Einführung ersetzt keine Rechtsberatung. Sie zeigt, welche Regeln die Gestaltung von Anwendungssystemen prägen und welche Fragen man in einem Projekt früh stellen muss.

## 1. Datenschutz in IT-Vorhaben

Die Grundsätze der DSGVO (A·11) werden in Projekten über einige Instrumente wirksam:

- **Verzeichnis von Verarbeitungstätigkeiten** (Art. 30): Welche personenbezogenen Daten werden wofür, auf welcher Rechtsgrundlage, wie lange verarbeitet, und wer erhält sie?
- **Datenschutz durch Technikgestaltung und datenschutzfreundliche Voreinstellungen** (Art. 25): Datenminimierung, Pseudonymisierung, Löschfristen und Rechte im System selbst angelegt.
- **Datenschutz-Folgenabschätzung** (Art. 35): Pflicht bei voraussichtlich hohem Risiko für Personen, etwa bei umfangreicher Überwachung, Profilbildung oder neuen Techniken. Für viele KI-Anwendungen mit personenbezogenen Daten ist sie nötig.
- **Auftragsverarbeitung** (Art. 28): Vertrag mit jedem Dienstleister, der Daten im Auftrag verarbeitet, einschließlich Cloud- und KI-Anbietern.
- **Drittlandübermittlung** (Kapitel V): Für Übermittlungen in die USA besteht seit 2023 ein Angemessenheitsbeschluss für zertifizierte Unternehmen (EU-US Data Privacy Framework). Das Gericht der EU hat ihn im September 2025 bestätigt (T-553/23, Latombe), ein Rechtsmittel zum Gerichtshof ist möglich, und seine Grundlage im US-Recht hängt von der jeweiligen Regierung ab. Ein Plan B, etwa europäische Anbieter oder Verschlüsselung mit eigenen Schlüsseln, gehört in die Risikoabwägung.
- **Automatisierte Einzelentscheidungen** (Art. 22): Entscheidungen mit erheblicher Wirkung für Personen dürfen nur unter engen Voraussetzungen ausschließlich automatisiert getroffen werden. Der Europäische Gerichtshof hat 2023 entschieden, dass schon die maßgebliche Erstellung eines Bonitätswerts darunter fallen kann (EuGH, C-634/21, SCHUFA).

## 2. Die KI-Verordnung

Die KI-Verordnung (Verordnung (EU) 2024/1689) regelt KI nach **Risiko**:

| Klasse | Beispiele | Folge |
|---|---|---|
| **Verboten** | Social Scoring, manipulative Techniken, Emotionserkennung am Arbeitsplatz (mit Ausnahmen) | seit 2. Februar 2025 untersagt |
| **Hochrisiko** | KI in Personalauswahl und -bewertung, Kreditwürdigkeit von Privatpersonen, kritische Infrastruktur, Bildung; KI als Sicherheitsbauteil regulierter Produkte | Risikomanagement, Datenqualität, Dokumentation, Protokollierung, menschliche Aufsicht, Genauigkeit und Robustheit, Konformitätsbewertung |
| **Transparenzpflichten** | Chatbots, KI-erzeugte oder manipulierte Inhalte | Kennzeichnung und Information der Nutzer, ab 2. August 2026 |
| **Minimales Risiko** | Spamfilter, Prognosen in der Lagerhaltung | keine besonderen Pflichten außer KI-Kompetenz |

Für **Modelle mit allgemeinem Verwendungszweck** gelten seit August 2025 Pflichten für deren Anbieter, etwa technische Dokumentation und Angaben zu Trainingsdaten. Seit Februar 2025 müssen alle Anbieter und Betreiber für ausreichende **KI-Kompetenz** ihres Personals sorgen (Art. 4).

Die Fristen für **Hochrisiko-Anwendungen** hat die Verordnung (EU) 2026/1744 (KI-Omnibus), in Kraft seit Juli 2026, verschoben: Für eigenständige Hochrisiko-Systeme nach Anhang III gilt der 2. Dezember 2027, für KI in regulierten Produkten nach Anhang I der 2. August 2028.

Wichtig ist die **Rolle**: Wer ein KI-System entwickelt und in Verkehr bringt, ist **Anbieter** mit den meisten Pflichten. Wer es im eigenen Betrieb nutzt, ist **Betreiber**, etwa mit Pflichten zu Aufsicht, Protokollen und Information Betroffener. Wer ein fremdes System wesentlich verändert oder unter eigenem Namen anbietet, kann selbst zum Anbieter werden.

## 3. Daten und Plattformen

- **Data Act** (Verordnung (EU) 2023/2854), seit 12. September 2025: Zugang zu Daten vernetzter Produkte für Nutzer und von ihnen benannte Dritte (B·7), Pflichten zum Cloud-Wechsel (A·6, D·8).
- **Digital Services Act** und **Digital Markets Act:** Pflichten für Online-Plattformen und große „Torwächter“ (E·7).
- **Data Governance Act:** Rahmen für Datenvermittlungsdienste und gemeinsame Datennutzung.

## 4. Resilienz und Produkte

- **NIS2** (D·10): Risikomanagement und Meldepflichten für wichtige und besonders wichtige Einrichtungen.
- **DORA** (Verordnung (EU) 2022/2554), seit 17. Januar 2025: digitale operationale Resilienz im Finanzsektor einschließlich der Steuerung von IT-Dienstleistern (B·12).
- **Cyber Resilience Act** (Verordnung (EU) 2024/2847): Sicherheitsanforderungen an Produkte mit digitalen Elementen. Meldepflichten für aktiv ausgenutzte Schwachstellen seit 11. September 2026, die übrigen Pflichten ab 11. Dezember 2027 (C·9).
- **Produkthaftungsrichtlinie** (Richtlinie (EU) 2024/2853): bezieht Software, auch KI, ausdrücklich als Produkt ein. Die Mitgliedstaaten müssen sie bis Dezember 2026 umsetzen.

## 5. Recht als Gestaltungsgröße

Die Fülle der Regeln wirkt erdrückend. Für die Gestaltung von Anwendungssystemen lassen sie sich auf wiederkehrende Anforderungen zurückführen:

- **Wissen, was man hat:** Verzeichnisse von Verarbeitungen, KI-Anwendungen, Komponenten (SBOM), Dienstleistern,
- **Risiken bewerten und dokumentieren,**
- **Nachvollziehbarkeit:** Protokolle, Versionen, Entscheidungen (C·12),
- **Menschliche Aufsicht** dort, wo Entscheidungen Menschen erheblich betreffen,
- **Melden können:** Vorfälle schnell erkennen und dokumentieren (C·10),
- **Wechseln können:** Daten exportieren, Anbieter tauschen.

Wer diese Fähigkeiten in Architektur und Organisation verankert, erfüllt die meisten Regeln mit einem Fundament statt mit vielen Einzelprojekten.

## Velora

1. Ordne drei denkbare KI-Anwendungen bei Velora den Risikoklassen zu: Auftragserfassung aus E-Mails, Vorauswahl von Bewerbungen für die Montage, Chatbot für Endkunden auf der Website. Welche Pflichten folgen jeweils?
2. Für welche Verarbeitung bei Velora wäre eine Datenschutz-Folgenabschätzung nötig?
3. Velora stellt E-Bikes mit App-Anbindung her. Welche der Rechtsakte aus den Abschnitten 3 und 4 betreffen Velora, und was muss im Produkt vorgesehen werden?

Erwartungshorizont: [Lösungshinweise zu D·11](../loesungshinweise.md#d11)

## Kontrollfragen

1. Wann ist eine Datenschutz-Folgenabschätzung nötig?
   <details><summary>Lösungshinweis</summary>Wenn eine Verarbeitung voraussichtlich ein hohes Risiko für die Rechte und Freiheiten von Personen mit sich bringt, etwa bei umfangreicher Überwachung, Profilbildung oder neuen Techniken.</details>
2. Was unterscheidet Anbieter und Betreiber nach der KI-Verordnung?
   <details><summary>Lösungshinweis</summary>Der Anbieter entwickelt ein KI-System und bringt es in Verkehr, der Betreiber nutzt es in eigener Verantwortung. Anbieter haben die umfangreicheren Pflichten.</details>
3. Ab wann gelten die Pflichten für eigenständige Hochrisiko-KI-Systeme?
   <details><summary>Lösungshinweis</summary>Nach der Verschiebung durch den KI-Omnibus ab dem 2. Dezember 2027.</details>

## Literatur

- Verordnung (EU) 2016/679 (DSGVO). [eur-lex.europa.eu](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
- Verordnung (EU) 2024/1689 (KI-Verordnung). [eur-lex.europa.eu](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)
- Europäische Kommission. *AI Omnibus enters into force*. [digital-strategy.ec.europa.eu](https://digital-strategy.ec.europa.eu/de/news/ai-omnibus-enters-force)
- EuGH, Urteil vom 7. Dezember 2023, C-634/21 (SCHUFA Holding).
- Richtlinie (EU) 2024/2853 (Produkthaftung). [eur-lex.europa.eu](https://eur-lex.europa.eu/eli/dir/2024/2853/oj)

[← D·10](10-informationssicherheitsmanagement.md) · [Übersicht](../README.md) · [Weiter: D·12 →](12-fehlschlaege-und-digitaler-wandel.md)
