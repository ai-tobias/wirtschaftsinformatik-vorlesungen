# D·10 Informationssicherheitsmanagement

> Vorlesung D · Termin 10 von 12

## Lernziele

- Du erklärst den Aufbau eines Informationssicherheits-Managementsystems nach ISO/IEC 27001.
- Du kennst den IT-Grundschutz des BSI als deutsches Vorgehen.
- Du kennst die Pflichten nach NIS2 und ihre Umsetzung in Deutschland.
- Du planst Notfallmanagement und Vorfallbehandlung.

## 1. Sicherheit als Managementaufgabe

Technische Maßnahmen (A·11, C·9) wirken nur dauerhaft, wenn sie organisiert sind: Wer ist zuständig? Welche Risiken kennen wir? Werden Maßnahmen umgesetzt und überprüft? Ein **Informationssicherheits-Managementsystem** (ISMS) organisiert Sicherheit als fortlaufenden Kreislauf aus Planen, Umsetzen, Prüfen und Verbessern.

## 2. ISO/IEC 27001

Die internationale Norm **ISO/IEC 27001:2022** legt Anforderungen an ein ISMS fest. Kernbestandteile:

- **Geltungsbereich und Kontext:** Welche Teile des Unternehmens, welche Anforderungen von außen?
- **Führung:** Leitlinie zur Informationssicherheit, Rollen, Ressourcen, Verantwortung der Leitung,
- **Risikomanagement:** Risiken für Informationswerte erkennen, bewerten und behandeln,
- **Maßnahmen:** Der Anhang A der Norm enthält 93 Maßnahmen in vier Themen: organisatorisch, personell, physisch und technologisch. Die **Erklärung zur Anwendbarkeit** hält fest, welche umgesetzt werden und warum andere nicht,
- **Bewertung:** interne Audits, Kennzahlen, Managementbewertung,
- **Verbesserung:** Abweichungen beheben, aus Vorfällen lernen.

Eine Zertifizierung durch eine unabhängige Stelle weist Kunden und Partnern nach, dass ein ISMS besteht. Viele große Kunden verlangen sie von Lieferanten. In der Autoindustrie ist dafür **TISAX** verbreitet, eine branchenspezifische Prüfung auf Grundlage der Norm.

## 3. IT-Grundschutz des BSI

Der **IT-Grundschutz** des Bundesamts für Sicherheit in der Informationstechnik ist ein deutsches Vorgehen, das mit ISO 27001 vereinbar ist. Es bietet:

- **BSI-Standards** zu Managementsystem (200-1), Vorgehen (200-2), Risikoanalyse (200-3) und Notfallmanagement (200-4),
- das **IT-Grundschutz-Kompendium** mit Bausteinen für typische Systeme und Prozesse, etwa Server, Cloud-Nutzung, Webanwendungen, Personal, mit konkreten Anforderungen,
- eine **Basis-Absicherung** als Einstieg für kleinere Organisationen, die nicht sofort alles umsetzen können.

Der Vorteil gegenüber der Norm allein: Für Standardfälle muss man Risiken nicht einzeln analysieren, sondern kann auf bewährte Anforderungen zurückgreifen. Für kleinere Unternehmen ohne eigene Sicherheitsfachleute gibt es zudem vereinfachte Angebote wie die **VdS 10000**-Richtlinien.

## 4. NIS2 in Deutschland

Die NIS-2-Richtlinie der EU wurde in Deutschland durch das **NIS-2-Umsetzungs- und Cybersicherheitsstärkungsgesetz** umgesetzt, in Kraft seit dem 6. Dezember 2025. Es erweitert den Kreis der Pflichtigen stark, von einigen Hundert Betreibern kritischer Infrastrukturen auf viele Tausend Unternehmen. Betroffen sind **wichtige** und **besonders wichtige Einrichtungen** in zahlreichen Sektoren, darunter Energie, Verkehr, Gesundheit, digitale Infrastruktur, aber auch Teile des verarbeitenden Gewerbes wie Hersteller von Fahrzeugen, Maschinen und elektronischen Geräten, in der Regel ab 50 Beschäftigten oder mehr als 10 Mio. € Umsatz.

Pflichten im Kern:

- **Registrierung** beim BSI,
- **Risikomanagementmaßnahmen**, darunter Konzepte für Risikoanalyse und Sicherheit, Vorfallbehandlung, Aufrechterhaltung des Betriebs und Datensicherung, Sicherheit der Lieferkette, sichere Entwicklung und Beschaffung, Wirksamkeitsprüfung, Schulungen, Kryptografie, Zugriffskontrolle, Mehr-Faktor-Anmeldung,
- **Meldepflichten** bei erheblichen Sicherheitsvorfällen in Stufen: frühe Erstmeldung binnen 24 Stunden, Meldung binnen 72 Stunden, Abschlussbericht nach einem Monat,
- **Verantwortung der Geschäftsleitung:** Sie muss die Maßnahmen billigen, ihre Umsetzung überwachen und an Schulungen teilnehmen (D·1).

Ob ein Unternehmen betroffen ist, muss es selbst prüfen. Das BSI bietet dafür eine Betroffenheitsprüfung an.

## 5. Notfall und Vorfall

**Notfallmanagement** (Business Continuity Management) sorgt dafür, dass kritische Geschäftsprozesse auch bei schweren Störungen weiterlaufen oder schnell wieder anlaufen:

1. **Analyse:** Welche Prozesse sind kritisch, wie lange darf ihr Ausfall dauern (RTO, RPO, C·2)?
2. **Vorsorge:** Datensicherungen, die vom Netz getrennt oder unveränderbar sind, Ausweichlösungen, Notfallhandbuch, das auch ohne IT verfügbar ist,
3. **Übung:** regelmäßige Tests der Wiederherstellung und Planspiele für Szenarien wie Ransomware.

**Vorfallbehandlung:** Erkennen, Eindämmen, Beseitigen, Wiederherstellen, Nachbereiten. Dazu gehören vorab festgelegte Zuständigkeiten, Kontaktdaten für Behörden, Versicherung und externe Fachleute, Vorlagen für Meldungen und interne Kommunikation. Eine Cyberversicherung kann finanzielle Folgen abfedern, verlangt aber selbst Mindeststandards.

## Velora

1. Prüfe anhand der Kriterien, ob Velora unter NIS2 fallen könnte. Welche Informationen brauchst du dafür?
2. Entwirf die Grundstruktur eines ISMS für Velora: Geltungsbereich, Rollen, die zehn wichtigsten Maßnahmen für das erste Jahr.
3. Plane ein Planspiel „Ransomware am Montag in der Saison“. Welche Fragen muss das Spiel beantworten?

Erwartungshorizont: [Lösungshinweise zu D·10](../loesungshinweise.md#d10)

## Kontrollfragen

1. Was ist die Erklärung zur Anwendbarkeit?
   <details><summary>Lösungshinweis</summary>Das Dokument im ISMS nach ISO 27001, das festhält, welche Maßnahmen aus Anhang A umgesetzt werden und warum andere nicht.</details>
2. Welche Meldefristen sieht NIS2 vor?
   <details><summary>Lösungshinweis</summary>Frühe Erstmeldung binnen 24 Stunden, Meldung binnen 72 Stunden, Abschlussbericht nach einem Monat.</details>
3. Warum muss ein Notfallhandbuch ohne IT verfügbar sein?
   <details><summary>Lösungshinweis</summary>Weil es gerade dann gebraucht wird, wenn die IT ausgefallen oder verschlüsselt ist.</details>

## Literatur

- ISO/IEC 27001:2022. *Information security, cybersecurity and privacy protection – Information security management systems – Requirements*.
- BSI. *IT-Grundschutz*. [bsi.bund.de](https://www.bsi.bund.de/DE/Themen/Unternehmen-und-Organisationen/Standards-und-Zertifizierung/IT-Grundschutz/it-grundschutz_node.html)
- BSI. *NIS-2: Betroffenheitsprüfung und Informationen*. [bsi.bund.de](https://www.bsi.bund.de/DE/Themen/Regulierte-Wirtschaft/NIS-2-regulierte-Unternehmen/nis-2-regulierte-unternehmen_node.html)
- Richtlinie (EU) 2022/2555 (NIS 2). [eur-lex.europa.eu](https://eur-lex.europa.eu/eli/dir/2022/2555/oj)

[← D·9](09-einfuehrung-und-akzeptanz.md) · [Übersicht](../README.md) · [Weiter: D·11 →](11-recht-datenschutz-ki-resilienz.md)
