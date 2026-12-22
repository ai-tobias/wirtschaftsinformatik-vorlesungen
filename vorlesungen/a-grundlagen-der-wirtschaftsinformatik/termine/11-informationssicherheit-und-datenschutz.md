# A·11 Informationssicherheit und Datenschutz

> Vorlesung A · Termin 11 von 12

## Lernziele

- Du kennst die Schutzziele der Informationssicherheit und kannst Bedrohungen zuordnen.
- Du unterscheidest Informationssicherheit und Datenschutz.
- Du kennst die Grundsätze der DSGVO und grundlegende technische und organisatorische Maßnahmen.

Vertiefung zum Sicherheitsmanagement in D·10, zum Recht in D·11 und zur Sicherheitsarchitektur in C·9.

## 1. Schutzziele

Informationssicherheit schützt Informationen nach drei klassischen Zielen:

- **Vertraulichkeit:** Nur Befugte sehen die Daten.
- **Integrität:** Daten sind korrekt und unverfälscht, Änderungen nachvollziehbar.
- **Verfügbarkeit:** Systeme und Daten stehen bereit, wenn sie gebraucht werden.

Oft ergänzt um **Authentizität** (Ist der Absender, wer er vorgibt?) und **Nachweisbarkeit** (Lässt sich eine Handlung später belegen?). Für jedes System lässt sich fragen, welches Ziel am wichtigsten ist. Beim Lohn ist es Vertraulichkeit, beim Webshop Verfügbarkeit, bei der Buchhaltung Integrität.

## 2. Bedrohungen

Die Lageberichte des Bundesamts für Sicherheit in der Informationstechnik (BSI) nennen seit Jahren **Ransomware** als größte Bedrohung für Unternehmen: Angreifer verschlüsseln Daten und erpressen Lösegeld, oft verbunden mit der Drohung, gestohlene Daten zu veröffentlichen. Häufige Einfallstore:

- **Phishing:** gefälschte Nachrichten, die zur Eingabe von Zugangsdaten oder zum Öffnen von Schadsoftware verleiten,
- **ungepatchte Systeme:** bekannte Lücken in öffentlich erreichbaren Systemen,
- **schwache oder gestohlene Zugangsdaten**, besonders ohne zweiten Faktor,
- **Lieferkette:** kompromittierte Software oder Dienstleister mit Zugang.

Dazu kommen nicht böswillige Risiken: Hardwareausfall, Bedienfehler, Brand, Wasser.

## 3. Grundlegende Maßnahmen

Die meisten erfolgreichen Angriffe nutzen einfache Lücken. Grundmaßnahmen mit großer Wirkung:

- **Mehr-Faktor-Anmeldung**, vor allem für Fernzugänge, E-Mail und Administration, möglichst mit Phishing-resistenten Verfahren wie Passkeys,
- **zügiges Aktualisieren** von Systemen, priorisiert nach Erreichbarkeit,
- **minimale Rechte:** jeder nur, was er braucht; Administratorrechte getrennt,
- **Datensicherung nach der 3-2-1-Regel:** drei Kopien, zwei Medien, eine außer Haus, mindestens eine nicht veränderbar oder getrennt, und regelmäßig geprüfte Wiederherstellung,
- **Schulung**, damit Beschäftigte Phishing erkennen und Vorfälle früh melden,
- **Protokollierung und Überwachung**, damit Angriffe bemerkt werden.

## 4. Datenschutz

Datenschutz schützt **Menschen**, nicht Daten: ihr Recht, über die Verwendung ihrer personenbezogenen Daten mitzubestimmen. Personenbezogen ist jede Information über eine identifizierte oder identifizierbare Person, also auch Kundennummer, IP-Adresse oder Seriennummer eines Rads, das einer Person zugeordnet ist.

Die **Datenschutz-Grundverordnung** (DSGVO) nennt in Art. 5 die Grundsätze:

- **Rechtmäßigkeit:** Jede Verarbeitung braucht eine Rechtsgrundlage (Art. 6), etwa Vertrag, gesetzliche Pflicht, berechtigtes Interesse oder Einwilligung.
- **Zweckbindung:** Daten nur für festgelegte Zwecke.
- **Datenminimierung:** nur, was nötig ist.
- **Richtigkeit, Speicherbegrenzung, Integrität und Vertraulichkeit.**
- **Rechenschaftspflicht:** Das Unternehmen muss die Einhaltung nachweisen können.

Betroffene haben Rechte auf Auskunft, Berichtigung, Löschung und Widerspruch. Dienstleister, die Daten im Auftrag verarbeiten, brauchen einen Vertrag zur Auftragsverarbeitung (Art. 28). **Datenschutz durch Technikgestaltung** (Art. 25) verlangt, Datenschutz schon beim Entwurf eines Systems zu berücksichtigen.

Sicherheit und Datenschutz überschneiden sich, sind aber nicht dasselbe: Ein perfekt gesichertes System kann Daten unrechtmäßig verarbeiten. Ein datenschutzkonformes Konzept nützt nichts, wenn das System gehackt wird.

## 5. Regulierung und neue Angriffsflächen

- **Regulierung für Unternehmen und Produkte.** Die NIS-2-Umsetzung verpflichtet seit Dezember 2025 deutlich mehr Unternehmen zu Risikomanagement und Meldungen. Der Cyber Resilience Act verpflichtet Hersteller von Produkten mit digitalen Elementen seit dem 11. September 2026, aktiv ausgenutzte Schwachstellen zu melden; ab dem 11. Dezember 2027 gelten die übrigen Anforderungen an sichere Produkte.
- **KI auf beiden Seiten.** Angreifer schreiben mit Sprachmodellen überzeugendere Phishing-Nachrichten und imitieren Stimmen. Verteidiger nutzen KI, um Auffälligkeiten in Protokollen zu erkennen.
- **KI als neues Datenschutzthema.** Wer Kundendaten in Eingaben an Sprachmodelle gibt, verarbeitet personenbezogene Daten, oft bei einem Anbieter außerhalb der EU. Unternehmen brauchen Regeln dafür.
- **Passkeys.** Anmeldung ohne Passwort über kryptografische Schlüssel auf dem Gerät setzt sich durch und macht Phishing von Zugangsdaten wirkungslos.

## Velora

1. Bewerte für ERP, Webshop, Händlerportal und Seriennummern-Datenbank, welches Schutzziel am wichtigsten ist.
2. Welche personenbezogenen Daten verarbeitet Velora? Denke an Endkunden über Händler, Leasingnehmer und Beschäftigte.
3. Nenne die fünf Maßnahmen, mit denen ein Team von vier Leuten die Sicherheit von Velora am stärksten verbessern kann.

Erwartungshorizont: [Lösungshinweise zu A·11](../loesungshinweise.md#a11)

## Kontrollfragen

1. Was ist der Unterschied zwischen Informationssicherheit und Datenschutz?
   <details><summary>Lösungshinweis</summary>Sicherheit schützt Informationen nach Vertraulichkeit, Integrität und Verfügbarkeit. Datenschutz schützt Menschen vor unrechtmäßiger Verarbeitung ihrer Daten.</details>
2. Warum gehört eine nicht veränderbare Datensicherung zu den wichtigsten Maßnahmen gegen Ransomware?
   <details><summary>Lösungshinweis</summary>Angreifer verschlüsseln oder löschen auch erreichbare Sicherungen. Nur eine getrennte oder unveränderbare Kopie erlaubt die Wiederherstellung ohne Lösegeld.</details>
3. Was bedeutet Datenminimierung?
   <details><summary>Lösungshinweis</summary>Nur die personenbezogenen Daten verarbeiten, die für den Zweck nötig sind.</details>

## Literatur

- BSI. *Die Lage der IT-Sicherheit in Deutschland* (jährlich). [bsi.bund.de](https://www.bsi.bund.de/DE/Service-Navi/Publikationen/Lagebericht/lagebericht_node.html)
- Verordnung (EU) 2016/679 (DSGVO). [eur-lex.europa.eu](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
- Verordnung (EU) 2024/2847 (Cyber Resilience Act). [eur-lex.europa.eu](https://eur-lex.europa.eu/eli/reg/2024/2847/oj)

[← A·10](10-geschaeftsprozesse-modellieren.md) · [Übersicht](../README.md) · [Weiter: A·12 →](12-forschung-in-der-wirtschaftsinformatik.md)
