# C·12 Dokumentieren und weiterentwickeln

> Vorlesung C · Termin 12 von 12

## Lernziele

- Du dokumentierst Architekturentscheidungen mit ADRs und Architekturen mit arc42 und C4.
- Du kennst Wege, eine gewachsene Landschaft schrittweise zu modernisieren.
- Du sicherst Architektur über Zeit mit Fitnessfunktionen und Reviews ab.

## 1. Warum dokumentieren?

Architektur besteht aus Entscheidungen, und Entscheidungen geraten in Vergessenheit. Drei Jahre später fragt jemand, warum das System so gebaut ist, und niemand weiß es mehr. Die Folge sind zwei typische Fehler: Man behält eine Entscheidung bei, deren Gründe längst weggefallen sind, oder man kippt sie, ohne die Gründe zu kennen, die weiterhin gelten.

Gute Dokumentation ist **knapp, nah am Code und aktuell**. Ein Dokument, das niemand liest, ist schlechter als keines, weil es falsche Sicherheit erzeugt.

## 2. Architecture Decision Records

Ein **ADR** ist ein kurzes Dokument je Entscheidung mit festem Aufbau (Nygard, 2011):

- **Titel und Nummer,**
- **Status:** vorgeschlagen, akzeptiert, abgelöst, verworfen,
- **Kontext:** Welches Problem, welche Rahmenbedingungen, welche Kräfte wirken?
- **Optionen:** Welche Alternativen wurden betrachtet?
- **Entscheidung:** Was wird gemacht?
- **Konsequenzen:** Was folgt daraus, auch an Nachteilen und Risiken?

Ein Beispiel in Kurzform:

> **ADR-007: Aufträge vom Händlerportal per Nachricht an das ERP übergeben** · akzeptiert
> *Kontext:* Das ERP ist werktags nachts zwei Stunden in Wartung, Händler bestellen rund um die Uhr. *Optionen:* synchroner Aufruf, nächtlicher Dateiexport, Nachrichtenwarteschlange. *Entscheidung:* Warteschlange mit Outbox im Portal. *Konsequenzen:* Bestellungen gehen nie verloren; Auftragsbestätigung kann sich um Minuten verzögern, das Portal zeigt den Status „wird bestätigt“; das Team muss den Broker betreiben.

Wird eine Entscheidung geändert, schreibt man ein neues ADR und verweist auf das alte, statt es zu überschreiben. So bleibt nachvollziehbar, was wann aus welchem Grund galt. ADRs liegen am besten im selben Repository wie der Code und werden mit ihm geprüft.

## 3. arc42 und C4

**arc42** (Starke & Hruschka) ist eine verbreitete Gliederung für Architekturdokumentation mit zwölf Abschnitten, darunter Ziele, Randbedingungen, Kontext, Lösungsstrategie, Bausteinsicht, Laufzeitsicht, Verteilungssicht, Querschnittskonzepte, Entscheidungen, Qualitätsanforderungen und Risiken. Man füllt nur, was gebraucht wird.

Das **C4-Modell** (Brown) liefert die Diagramme dazu in vier Zoomstufen: Kontext, Container, Komponenten, Code (C·1). Werden Diagramme als Text gepflegt, etwa mit Werkzeugen, die aus einer Beschreibung Diagramme erzeugen, lassen sie sich versionieren und mit dem Code aktuell halten.

## 4. Gewachsene Landschaften modernisieren

Betriebliche Systeme leben Jahrzehnte. Der große Neubau, der alles auf einmal ersetzt, ist eines der riskantesten Vorhaben der IT (D·12). Bewährt haben sich schrittweise Wege:

- **Strangler Fig** (Fowler, 2004): Das neue System wächst um das alte herum. Eine Fassade leitet Anfragen je nach Funktion an Alt oder Neu. Funktion um Funktion wandert ins neue System, bis das alte abgeschaltet werden kann.
- **Antikorruptionsschicht** (C·5): Das neue System spricht seine eigene Sprache und ist vor dem Datenmodell des alten geschützt.
- **Change Data Capture** (C·7): Änderungen im Altsystem werden als Ereignisse verfügbar, ohne dass man es anfassen muss.
- **Parallelbetrieb mit Abgleich:** Alt und neu rechnen dasselbe, Abweichungen werden automatisch gemeldet, bis man dem neuen vertraut.

Eine Modernisierung beginnt am besten dort, wo der Nutzen hoch und das Risiko überschaubar ist, nicht beim schwierigsten Kern.

Sprachmodelle helfen bei der Modernisierung: Sie erklären alten Code, erzeugen Dokumentation aus bestehenden Systemen, schlagen Tests vor und übersetzen Code in andere Sprachen. Das senkt die Kosten deutlich, ersetzt aber nicht das Verständnis der Fachlogik. Übersetzter Code ohne Tests übernimmt alte Fehler und fügt neue hinzu.

## 5. Architektur über Zeit sichern

Architekturen erodieren, wenn niemand hinschaut. Gegenmittel:

- **Fitnessfunktionen** (Ford et al., 2017): automatische Prüfungen von Architektureigenschaften bei jeder Änderung, etwa erlaubte Abhängigkeiten zwischen Modulen, maximale Antwortzeiten in Lasttests, keine bekannten Schwachstellen in Abhängigkeiten,
- **regelmäßige Architekturreviews** gegen die Qualitätsszenarien (C·2),
- **Kennzahlen zur technischen Schuld:** Wo häufen sich Fehler und Änderungen? Dort lohnt Aufräumen am meisten,
- **Technologieradar:** eine Übersicht, welche Techniken das Team einsetzt, erprobt, beobachtet oder nicht mehr einsetzen will.

## Velora

1. Schreibe drei ADRs für Entscheidungen aus deinem Abschlussprojekt.
2. Entwirf einen Strangler-Fig-Plan, mit dem Velora das Händlerportal und den Datenaustausch zum alten ERP schrittweise ablöst, bevor das neue ERP kommt. Was wandert in welcher Reihenfolge?
3. Formuliere drei Fitnessfunktionen für die Velora-Zielarchitektur.

Erwartungshorizont: [Lösungshinweise zu C·12](../loesungshinweise.md#c12)

## Kontrollfragen

1. Warum überschreibt man ein ADR nicht, wenn sich die Entscheidung ändert?
   <details><summary>Lösungshinweis</summary>Damit nachvollziehbar bleibt, was wann galt und warum. Ein neues ADR löst das alte ab und verweist darauf.</details>
2. Wie funktioniert das Strangler-Fig-Muster?
   <details><summary>Lösungshinweis</summary>Eine Fassade leitet Anfragen an Alt oder Neu. Funktionen wandern schrittweise ins neue System, bis das alte abgeschaltet werden kann.</details>
3. Was ist eine Fitnessfunktion?
   <details><summary>Lösungshinweis</summary>Eine automatische Prüfung einer Architektureigenschaft, die bei jeder Änderung läuft, damit die Architektur nicht unbemerkt erodiert.</details>

## Literatur

- Nygard, M. (2011). *Documenting Architecture Decisions*. [cognitect.com](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
- Starke, G. & Hruschka, P. *arc42*. [arc42.org](https://arc42.org)
- Fowler, M. (2004). *StranglerFigApplication*. [martinfowler.com](https://martinfowler.com/bliki/StranglerFigApplication.html)
- Ford, N., Parsons, R. & Kua, P. (2017). *Building Evolutionary Architectures*. O'Reilly.

[← C·11](11-architektur-ki-gestuetzter-systeme.md) · [Übersicht](../README.md) · Nächste Vorlesung: [D · Informationsmanagement](../../d-informationsmanagement/README.md)
