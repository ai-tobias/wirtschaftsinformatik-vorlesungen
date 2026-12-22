# E·1 Grundbegriffe des E-Business

> Vorlesung E · Termin 1 von 12

## Lernziele

- Du grenzt E-Business, E-Commerce und zwischenbetriebliche Integration voneinander ab.
- Du ordnest Beziehungen nach Beteiligten (B2B, B2C, B2G) und Austauschformen.
- Du erklärst, warum zwischenbetriebliche Integration schwieriger und wertvoller ist als interne.

## 1. Begriffe

**E-Business** bezeichnet die Abwicklung von Geschäftsprozessen über elektronische Netze, intern wie mit Partnern. **E-Commerce** ist der Teil davon, in dem gekauft und verkauft wird. **Zwischenbetriebliche Integration** verbindet die Anwendungssysteme mehrerer Unternehmen, sodass Daten und Abläufe über die Firmengrenze ohne Medienbruch laufen.

Nach den Beteiligten unterscheidet man:

| Beziehung | Beispiel | Besonderheiten |
|---|---|---|
| **B2B** (Unternehmen zu Unternehmen) | Velora bestellt Akkus, Händler bestellen bei Velora | große Mengen, Rahmenverträge, individuelle Konditionen, EDI und APIs |
| **B2C** (an Verbraucher) | Velora verkauft im eigenen Webshop | viele kleine Aufträge, Verbraucherschutzrecht, Zahlungsarten, Retouren |
| **B2G** (an die Verwaltung) | ein Lieferdienst der Stadt bestellt Lastenräder | Vergaberecht, E-Rechnung an Behörden seit Jahren Pflicht |
| **C2C** (zwischen Verbrauchern) | Gebrauchtradbörse | Plattformen als Vermittler |

Der B2B-Bereich ist wirtschaftlich deutlich größer als der B2C-Bereich, aber weniger sichtbar.

## 2. Die dritte Reichweite

Das Integrationsraster aus A·3 unterscheidet bei der Reichweite bereichsintern, bereichsübergreifend und **zwischenbetrieblich**. Die ersten beiden liegen in der Hand eines Unternehmens. Bei der dritten müssen sich mehrere Unternehmen mit eigenen Systemen, Interessen und Budgets einigen. Das macht sie schwieriger und zugleich wertvoller: Die größten Medienbrüche liegen oft zwischen Firmen. Rechnungen werden als PDF verschickt und beim Kunden abgetippt, Bestellungen per E-Mail nacherfasst, Liefertermine telefonisch erfragt.

Besondere Schwierigkeiten:

- **Viele Partner, viele Systeme:** 600 Händler haben 600 Kombinationen aus Warenwirtschaft, Kasse und Webshop.
- **Ungleiche Macht:** Große Kunden schreiben Formate vor, kleine Partner können sich keine Integration leisten.
- **Bedeutung:** Meint „Liefertermin“ Versand- oder Ankunftstag? Welche Artikelnummer gilt, die des Kunden oder die des Lieferanten? Das Format ist selten das Problem, die Bedeutung fast immer.
- **Vertrauen und Recht:** Welche Daten gibt man preis? Wer haftet für Fehler in übermittelten Daten?

## 3. Austauschformen

| Form | Beschreibung | Typischer Einsatz |
|---|---|---|
| **Papier, PDF, E-Mail** | Mensch liest, Mensch tippt | weit verbreitet, fehleranfällig |
| **Portale** | Partner arbeiten im System des anderen | Händlerportal, Lieferantenportal |
| **Dateiaustausch** | strukturierte Dateien zu festen Zeiten | Velora: Händlerportal → ERP, nächtlich |
| **EDI-Standards** | normierte Nachrichten für Geschäftsvorfälle | Bestellung, Lieferavis, Rechnung in Handel und Industrie |
| **Programmierschnittstellen** | Systeme fragen einander direkt ab | Bestandsabfrage, Sendungsverfolgung |
| **Datenräume** | geregelter Austausch vieler Teilnehmer nach gemeinsamen Regeln | Branchennetzwerke für Lieferketten- und CO₂-Daten |

Portale sind für kleine Partner einfach, verlagern aber die Erfassung auf sie: Der Händler tippt die Bestellung in Veloras Portal, obwohl sie schon in seinem eigenen System steht. Echte Integration verbindet die Systeme.

## 4. Datenräume

Ein neuerer Ansatz für den Austausch zwischen vielen Partnern sind **Datenräume**. Statt Daten in einer zentralen Plattform zu sammeln, behält jedes Unternehmen seine Daten und gibt sie nach gemeinsamen Regeln gezielt frei. Technisch beruhen sie auf gemeinsamen Standards für Identität, Verträge und Nutzungsbedingungen, etwa nach den Vorgaben der International Data Spaces Association und Gaia-X. Das bekannteste deutsche Beispiel ist **Catena-X** für die Automobilindustrie, das unter anderem Rückverfolgbarkeit und CO₂-Fußabdrücke über die Lieferkette unterstützt. Die EU fördert gemeinsame europäische Datenräume für zahlreiche Sektoren.

Der Gedanke dahinter ist die **Datensouveränität**: Ein Unternehmen soll bestimmen können, wer welche seiner Daten wofür nutzt, auch nachdem es sie weitergegeben hat.

## 5. Nutzen

Zwischenbetriebliche Integration senkt **Transaktionskosten**: die Kosten für Suchen, Verhandeln, Abwickeln und Kontrollieren von Geschäften. Die Transaktionskostentheorie (Williamson) erklärt, warum Unternehmen manche Leistungen selbst erbringen und andere am Markt einkaufen. Sinken die Kosten der Abstimmung durch IT, lohnt sich mehr Zusammenarbeit über Firmengrenzen. Zudem entstehen neue Möglichkeiten: geteilte Bestandsdaten (E·4), gemeinsame Rückverfolgung (E·5), automatisierte Abrechnung (E·3).

## Velora

1. Ordne alle Partner von Velora nach Beziehungsart und heutiger Austauschform.
2. Für welche drei Partnerbeziehungen lohnt sich eine Systemintegration am meisten? Begründe mit Mengen und Fehlern.
3. Wie würdest du kleine Händler ohne eigene IT einbinden, ohne die Erfassung auf sie abzuwälzen?

Erwartungshorizont: [Lösungshinweise zu E·1](../loesungshinweise.md#e1)

## Kontrollfragen

1. Was unterscheidet E-Business von E-Commerce?
   <details><summary>Lösungshinweis</summary>E-Business umfasst alle Geschäftsprozesse über elektronische Netze, E-Commerce nur den Kauf und Verkauf.</details>
2. Warum ist zwischenbetriebliche Integration schwieriger als interne?
   <details><summary>Lösungshinweis</summary>Mehrere Unternehmen mit eigenen Systemen, Interessen, Begriffen und Budgets müssen sich einigen, bei ungleicher Macht und offenen Fragen zu Vertrauen und Haftung.</details>
3. Was ist die Grundidee eines Datenraums?
   <details><summary>Lösungshinweis</summary>Daten bleiben bei den Unternehmen und werden nach gemeinsamen Regeln gezielt freigegeben, statt zentral gesammelt zu werden.</details>

## Literatur

- Mertens, P. et al. (2023). *Grundzüge der Wirtschaftsinformatik* (13. Aufl.). Springer Gabler.
- Williamson, O. E. (1985). *The Economic Institutions of Capitalism*. Free Press.
- Otto, B., ten Hompel, M. & Wrobel, S. (Hrsg.) (2022). *Designing Data Spaces*. Springer. [doi.org/10.1007/978-3-030-93975-5](https://doi.org/10.1007/978-3-030-93975-5)
- Catena-X. [catena-x.net](https://catena-x.net)

[Übersicht](../README.md) · [Weiter: E·2 →](02-edi-apis-und-standards.md)
