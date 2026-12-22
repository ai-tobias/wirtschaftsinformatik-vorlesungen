# D·3 IT-Governance und Organisation der IT

> Vorlesung D · Termin 3 von 12

## Lernziele

- Du erklärst, was IT-Governance regelt, und kennst die Rahmenwerke COBIT und ITIL.
- Du gestaltest Entscheidungsrechte über IT mit einer Entscheidungsmatrix.
- Du vergleichst Organisationsformen der IT von der zentralen Abteilung bis zu Produktteams.

## 1. Was Governance regelt

**IT-Governance** legt fest, **wer über IT entscheidet und wie** (Weill & Ross, 2004). Sie ist nicht das Management selbst, sondern der Rahmen dafür: Entscheidungsrechte, Verantwortlichkeiten, Gremien und Regeln, mit denen sichergestellt wird, dass IT die Unternehmensziele unterstützt, Risiken beherrscht und Mittel sinnvoll eingesetzt werden.

Weill und Ross unterscheiden fünf Entscheidungsfelder:

1. **IT-Prinzipien:** Welche Rolle spielt IT im Unternehmen?
2. **IT-Architektur:** Welche Standards und Strukturen gelten?
3. **IT-Infrastruktur:** Welche gemeinsamen Dienste werden bereitgestellt?
4. **Geschäftliche Anwendungsbedarfe:** Welche Anwendungen werden gebraucht?
5. **IT-Investitionen und Prioritäten:** Wie viel wird wofür ausgegeben?

Für jedes Feld ist zu klären, wer entscheidet und wer beteiligt wird: Geschäftsführung, IT-Leitung, Fachbereiche oder ein gemeinsames Gremium.

## 2. Entscheidungsrechte festlegen

Eine **RACI-Matrix** macht Zuständigkeiten sichtbar: Wer ist **v**erantwortlich für die Durchführung (Responsible), wer **e**ntscheidet und haftet (Accountable), wer wird **k**onsultiert (Consulted), wer **i**nformiert (Informed)?

| Entscheidung | Geschäftsführung | IT-Leitung | Fachbereich | Datenschutz/ISB |
|---|---|---|---|---|
| IT-Budget | A | R | C | I |
| Neue Anwendung im Vertrieb | I | C | A/R | C |
| Architekturstandards | I | A/R | C | C |
| Einsatz eines KI-Dienstes mit Kundendaten | I | C | R | A |

Typische Gremien sind ein **IT-Lenkungsausschuss**, der Prioritäten und Budgets festlegt, und ein **Architekturgremium**, das Standards beschließt und Abweichungen genehmigt. Wichtig ist, dass Gremien entscheiden dürfen. Ein Gremium, das nur berät, wird bald umgangen.

## 3. Rahmenwerke

**COBIT** (ISACA, aktuelle Fassung COBIT 2019) ist ein Rahmenwerk für Governance und Management von Informationstechnik. Es beschreibt Ziele, Prozesse und Reifegrade und wird vor allem in größeren und regulierten Unternehmen sowie in der Wirtschaftsprüfung genutzt.

**ITIL** (aktuelle Fassung ITIL 4) beschreibt bewährte Praktiken für das IT-Service-Management: wie IT ihre Leistungen als Dienste definiert, erbringt und verbessert. Zentrale Praktiken sind etwa Störungsmanagement, Änderungsmanagement, Problemmanagement und ein Servicekatalog mit Vereinbarungen über die Qualität der Dienste.

Beide sind Werkzeugkästen, keine Vorschriften. Ein Unternehmen mit vier IT-Mitarbeitenden braucht nicht 40 Prozesse, sondern wenige gut gelebte: Störungen erfassen und beheben, Änderungen kontrolliert ausliefern, Zugänge verwalten, Lieferanten steuern.

## 4. Organisation der IT

| Form | Merkmal | Stärke | Schwäche |
|---|---|---|---|
| **Zentral** | eine IT-Abteilung für alle | Standards, Skaleneffekte | Abstand zum Geschäft, Engpass |
| **Dezentral** | IT in den Geschäftsbereichen | Nähe, Tempo | Doppelungen, Insellösungen |
| **Föderal** | zentrale Plattform und Standards, dezentrale Fachanwendungen | Balance | anspruchsvolle Abstimmung |
| **Produktorganisation** | dauerhafte Teams je fachlichem Produkt mit Fachbereich und IT gemeinsam | Verantwortung von Anfang bis Betrieb | verlangt Reife und klare Produktgrenzen |

Viele Unternehmen bewegen sich von **Projekten** zu **Produkten**: Statt ein Projekt zu starten, nach dessen Ende das Team auseinandergeht und der Betrieb das Ergebnis übernimmt, gibt es dauerhafte Teams, die ein fachliches Produkt wie das Händlerportal verantworten, weiterentwickeln und betreiben. Das passt zu DevOps (C·10) und zu fachlichen Schnitten der Architektur (C·5, Gesetz von Conway in C·1).

## 5. Governance für Daten und KI

Zu den klassischen Feldern sind zwei neue gekommen:

- **Data Governance** (A·9): Wer verantwortet welche Daten, welche Qualitätsregeln gelten, wer darf was nutzen?
- **KI-Governance:** Welche KI-Dienste sind zugelassen? Welche Anwendungen sind nach der KI-Verordnung hochriskant? Wer prüft neue Anwendungsfälle? Wie werden Ergebnisse überwacht? Die Norm **ISO/IEC 42001:2023** beschreibt ein Managementsystem für KI, aufgebaut wie die Norm für Informationssicherheit (D·10).

Eine einfache, wirksame Form für ein mittelständisches Unternehmen ist ein **Register der KI-Anwendungen** mit Zweck, Daten, Anbieter, Risikoklasse, verantwortlicher Person und Prüfungen, dazu eine kurze Richtlinie, welche Daten in welche Dienste dürfen.

## Velora

1. Erstelle eine RACI-Matrix für zehn typische IT-Entscheidungen bei Velora.
2. Welche Organisationsform passt zu Velora? Begründe mit Größe und Zielen.
3. Entwirf die Struktur eines KI-Registers für Velora und trage zwei denkbare Anwendungen ein.

Erwartungshorizont: [Lösungshinweise zu D·3](../loesungshinweise.md#d3)

## Kontrollfragen

1. Was unterscheidet Governance von Management?
   <details><summary>Lösungshinweis</summary>Governance legt den Rahmen fest, also Entscheidungsrechte, Verantwortlichkeiten und Regeln. Management trifft und setzt innerhalb dieses Rahmens Entscheidungen um.</details>
2. Wofür steht das A in einer RACI-Matrix?
   <details><summary>Lösungshinweis</summary>Accountable: die Person, die entscheidet und haftet. Es soll je Aufgabe genau eine sein.</details>
3. Was ist der Unterschied zwischen Projekt- und Produktorganisation?
   <details><summary>Lösungshinweis</summary>Projekte sind zeitlich begrenzt, das Team löst sich auf. Produktteams verantworten ein fachliches Produkt dauerhaft, von der Entwicklung bis zum Betrieb.</details>

## Literatur

- Weill, P. & Ross, J. W. (2004). *IT Governance: How Top Performers Manage IT Decision Rights for Superior Results*. Harvard Business School Press.
- ISACA. *COBIT 2019 Framework*. [isaca.org](https://www.isaca.org/resources/cobit)
- AXELOS/PeopleCert. *ITIL 4*. [peoplecert.org](https://www.peoplecert.org)
- ISO/IEC 42001:2023. *Information technology – Artificial intelligence – Management system*.

[← D·2](02-it-strategie-und-ausrichtung.md) · [Übersicht](../README.md) · [Weiter: D·4 →](04-nutzeffekte-von-it.md)
