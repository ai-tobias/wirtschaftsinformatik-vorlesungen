# D·9 Einführung und Akzeptanz

> Vorlesung D · Termin 9 von 12

## Lernziele

- Du vergleichst Einführungsstrategien und wählst begründet.
- Du planst Datenmigration und Test als eigene Arbeitspakete.
- Du erklärst Akzeptanz mit TAM und UTAUT und leitest Maßnahmen für Veränderungsmanagement ab.

## 1. Einführung ist eine eigene Disziplin

Ein neues Anwendungssystem ist nie nur Software. Es verändert Abläufe, Zuständigkeiten und Gewohnheiten. Schumanns Göttinger Professur beschreibt ihr Arbeitsfeld deshalb ausdrücklich als Gestaltung, **Einführung** und **Betrieb** von Anwendungssystemen. Viele Projekte scheitern nicht am Code, sondern an der Datenübernahme oder daran, dass die Menschen das neue System nicht nutzen wollen oder können.

## 2. Einführungsstrategien

- **Stichtag („Big Bang“):** Alle wechseln an einem Tag. Kurz und klar, keine Übergangsschnittstellen, aber riskant: Funktioniert etwas nicht, steht der Betrieb.
- **Stufenweise:** nach Modulen, Standorten oder Kundengruppen. Geringeres Risiko, Lernen von Stufe zu Stufe, aber eine Zeit lang laufen alt und neu nebeneinander, mit Übergangsschnittstellen.
- **Parallelbetrieb:** altes und neues System laufen gleichzeitig, Ergebnisse werden verglichen. Sicher, aber doppelter Aufwand für die Beschäftigten. Heute oft automatisiert als Schattenbetrieb: Das neue System rechnet mit, ein Programm vergleicht die Ergebnisse (C·12).
- **Pilot:** Eine Gruppe nutzt das System zuerst, etwa zehn ausgewählte Händler, bevor alle folgen.

Für ERP-Systeme ist ein Stichtag je Gesellschaft oder Standort üblich, oft zum Beginn eines Geschäftsjahres oder einer ruhigen Saison. Für Kundenportale bewährt sich die schrittweise Freigabe mit Pilotgruppen und Feature Flags (C·10).

## 3. Datenmigration und Test

**Datenmigration** wird fast immer unterschätzt. Sie umfasst:

1. **Bestandsaufnahme:** Welche Daten gibt es, in welcher Qualität?
2. **Bereinigung:** Dubletten entfernen, Lücken füllen, veraltete Sätze stilllegen (A·9),
3. **Zuordnung:** alte Strukturen auf neue abbilden, etwa alte Rabattschlüssel auf neue Konditionen,
4. **Entscheidung über Historie:** Welche Bewegungsdaten werden übernommen, welche archiviert? Aufbewahrungspflichten (B·8) gelten weiter,
5. **Probeläufe:** mehrere vollständige Testmigrationen mit Abstimmung von Mengen und Summen,
6. **Abnahme durch die Fachbereiche.**

Die Datenmigration ist der Moment, in dem sich jede Nachlässigkeit beim Stammdatenmanagement rächt. Sie verdient ein eigenes Team und einen eigenen Zeitplan. Sprachmodelle helfen beim Erkennen von Dubletten und beim Vorschlagen von Zuordnungen; die Ergebnisse brauchen Stichproben und fachliche Freigabe.

**Test** ist mehr als „es funktioniert“. Dazu gehören Integrationstests über alle Schnittstellen, Tests ganzer Abläufe mit realistischen Daten, Last- und Sicherheitstests und Abnahmetests durch die Fachbereiche mit ihren eigenen Szenarien.

## 4. Akzeptanz

Ob Menschen ein System nutzen, erklärt das **Technologieakzeptanzmodell** (TAM) vor allem mit zwei Größen: der wahrgenommenen **Nützlichkeit** und der wahrgenommenen **Einfachheit** der Bedienung (Davis, 1989). Die **Unified Theory of Acceptance and Use of Technology** (UTAUT) erweitert das um vier Einflussgrößen (Venkatesh et al., 2003):

- **Leistungserwartung:** Hilft mir das System bei meiner Arbeit?
- **Aufwandserwartung:** Ist es leicht zu nutzen?
- **Sozialer Einfluss:** Erwarten Vorgesetzte und Kollegen, dass ich es nutze?
- **Erleichternde Bedingungen:** Habe ich Schulung, Unterstützung und Zeit?

Die Modelle gehören zu den meistgeprüften der Information-Systems-Forschung. Für generative KI kommen Faktoren hinzu, die Studien seither untersuchen: **Vertrauen** in die Ergebnisse, Sorge um den eigenen Arbeitsplatz, Klarheit, was erlaubt ist, und die Erfahrung, dass das Werkzeug manchmal überzeugend falsch liegt.

## 5. Veränderungsmanagement

Aus den Modellen folgen praktische Maßnahmen:

- **Nutzen erklären und spürbar machen:** Was wird für die einzelne Person besser? Früh sichtbare Verbesserungen schaffen.
- **Früh beteiligen:** Schlüsselanwender aus den Fachbereichen gestalten mit, testen und werden zu Ansprechpartnern für Kollegen.
- **Gründlich schulen:** an echten Abläufen, kurz vor dem Start, mit Nachschulung.
- **Unterstützung in den ersten Wochen:** schnelle Hilfe vor Ort und am Telefon, tägliche Abstimmung zu Problemen.
- **Führung sichtbar machen:** Vorgesetzte nutzen das System selbst und erwarten seine Nutzung.
- **Ängste ernst nehmen:** Bei Automatisierung, gerade durch KI, fragen Beschäftigte nach ihrer Rolle. Offene Kommunikation und, wo vorhanden, frühe Einbindung des Betriebsrats (B·8) verhindern Widerstand, der sich sonst gegen das System richtet.

Modelle wie ADKAR (Awareness, Desire, Knowledge, Ability, Reinforcement) geben dem eine Reihenfolge: Erst verstehen Menschen, warum sich etwas ändert, dann wollen sie es, dann lernen sie es, dann können sie es, dann wird es gefestigt.

## Velora

1. Plane die Einführung des neuen ERP: Stichtag oder stufenweise? Wann im Jahr? Begründe mit der Saison.
2. Erstelle einen Migrationsplan für Händler-, Artikel- und Seriennummerndaten. Welche Historie übernimmst du?
3. Der Innendienst befürchtet, dass das neue Händlerportal Stellen kostet. Wie gehst du vor?

Erwartungshorizont: [Lösungshinweise zu D·9](../loesungshinweise.md#d9)

## Kontrollfragen

1. Was ist der Hauptnachteil einer Stichtagsumstellung?
   <details><summary>Lösungshinweis</summary>Das hohe Risiko: Funktioniert etwas nicht, ist der Betrieb sofort betroffen, ohne Rückfallmöglichkeit auf eine Teilmenge.</details>
2. Welche vier Einflussgrößen nennt UTAUT?
   <details><summary>Lösungshinweis</summary>Leistungserwartung, Aufwandserwartung, sozialer Einfluss und erleichternde Bedingungen.</details>
3. Warum braucht die Datenmigration mehrere Probeläufe?
   <details><summary>Lösungshinweis</summary>Erst vollständige Läufe mit Abstimmung von Mengen und Summen zeigen Zuordnungsfehler und Qualitätsprobleme, und sie machen die Dauer der echten Migration planbar.</details>

## Literatur

- Davis, F. D. (1989). Perceived Usefulness, Perceived Ease of Use, and User Acceptance of Information Technology. *MIS Quarterly*, 13(3), 319–340. [doi.org/10.2307/249008](https://doi.org/10.2307/249008)
- Venkatesh, V., Morris, M. G., Davis, G. B. & Davis, F. D. (2003). User Acceptance of Information Technology: Toward a Unified View. *MIS Quarterly*, 27(3), 425–478.
- Hiatt, J. (2006). *ADKAR: A Model for Change in Business, Government and Our Community*. Prosci.

[← D·8](08-standard-oder-individual-und-sourcing.md) · [Übersicht](../README.md) · [Weiter: D·10 →](10-informationssicherheitsmanagement.md)
