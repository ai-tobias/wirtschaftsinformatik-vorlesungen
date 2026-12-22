# C·5 Fachlich schneiden

> Vorlesung C · Termin 5 von 12

## Lernziele

- Du kennst die Grundbegriffe des Domain-Driven Design: Domäne, Bounded Context, Ubiquitous Language.
- Du kannst Kontexte abgrenzen und ihre Beziehungen in einer Context Map beschreiben.
- Du nutzt Event Storming, um gemeinsam mit Fachbereichen Grenzen zu finden.

## 1. Woran man schneidet

Woran schneidet man Module oder Dienste? Nicht an technischen Schichten (eine „Datenbank-Gruppe“, ein „Oberflächen-Team“), sondern an **fachlichen Zusammenhängen**. Eine fachliche Änderung, etwa eine neue Rabattregel, soll möglichst nur ein Modul betreffen. Das gelingt, wenn Module fachliche Aufgaben bündeln.

Das knüpft unmittelbar an Mertens an. Die Funktionsbereiche des Industriebetriebs aus Vorlesung B, also Vertrieb, Beschaffung, Lager, Produktion, Versand, Rechnungswesen, sind gute erste Kandidaten für fachliche Schnitte. Die Integrationskomplexe CRM, SCM und PLM zeigen, wo Bereiche besonders eng zusammenarbeiten müssen.

## 2. Domain-Driven Design

*Domain-Driven Design* (Evans, 2003) ist ein Ansatz, Software konsequent an der Fachlichkeit auszurichten. Die wichtigsten Begriffe:

- **Domäne:** das Fachgebiet, hier Herstellung und Vertrieb von E-Bikes.
- **Subdomänen:** Teilgebiete, unterschieden nach Bedeutung:
  - **Kern:** wo sich das Unternehmen unterscheidet, etwa Konfiguration und Verfügbarkeitszusage für Händler,
  - **unterstützend:** nötig, aber kein Wettbewerbsvorteil, etwa Händlerverwaltung,
  - **generisch:** überall gleich, etwa Buchhaltung oder Lohn.
- **Ubiquitous Language:** eine gemeinsame Sprache von Fachbereich und Entwicklung, die im Gespräch, in Dokumenten und im Code gleich verwendet wird.
- **Bounded Context:** ein Bereich, in dem jeder Begriff genau eine Bedeutung hat.

Die Unterscheidung der Subdomänen ist eine Sourcing-Entscheidung: Kern selbst bauen, Unterstützendes einfach halten oder kaufen, Generisches kaufen (D·8, B·9).

## 3. Bounded Contexts

„Kunde“ im Vertrieb (Ansprechpartner, Konditionen, Besuchshistorie) ist ein anderer Begriff als „Kunde“ in der Buchhaltung (Debitor, offene Posten, Zahlungsverhalten) und im Kundendienst (Räder, Garantiefälle). Ein einziges Kundenmodell für alle wird überladen, jeder Bereich braucht andere Felder und Regeln, und jede Änderung betrifft alle.

Stattdessen bekommt jeder Bereich sein eigenes Modell, und an den Grenzen wird übersetzt. Eine gemeinsame Händlernummer verbindet die Modelle. Das klingt nach Doppelung, ist aber ehrlicher als ein Modell, das niemandem richtig passt.

## 4. Beziehungen zwischen Kontexten

Eine **Context Map** zeigt, wie Kontexte zusammenhängen:

| Beziehung | Bedeutung | Beispiel |
|---|---|---|
| **Kunde und Lieferant** | ein Kontext liefert, was der andere braucht, und berücksichtigt dessen Wünsche | Bestand liefert Verfügbarkeit an Auftrag |
| **Konformist** | ein Kontext übernimmt das Modell des anderen unverändert | Anbindung an das Modell eines großen ERP-Systems |
| **Antikorruptionsschicht** | ein Kontext übersetzt das fremde Modell, um sein eigenes sauber zu halten | neues Händlerportal schützt sich vor dem alten ERP-Datenmodell |
| **Veröffentlichte Sprache** | ein gut dokumentiertes Austauschformat | Ereignisse und APIs mit festem Schema |
| **Gemeinsamer Kern** | ein kleines, gemeinsam gepflegtes Modell | Geldbeträge, Währung, Datum |

Die **Antikorruptionsschicht** ist bei der Ablösung von Altsystemen besonders wertvoll: Das neue System spricht seine eigene Sprache, und eine Übersetzungsschicht kapselt die Eigenheiten des alten.

## 5. Grenzen finden: Event Storming

**Event Storming** (Brandolini) ist ein Workshopformat, in dem Fachleute und Entwickler gemeinsam den Ablauf eines Geschäfts als Folge von Ereignissen auf einer langen Wand mit Haftnotizen legen: „Bestellung eingegangen“, „Verfügbarkeit bestätigt“, „Rad montiert“, „Rechnung versandt“. Dann ergänzt man, wer oder was jedes Ereignis auslöst, welche Regeln gelten und wo Fragen offen sind.

Wo sich die Sprache ändert oder die Verantwortung wechselt, liegen meist die Grenzen zwischen Kontexten. Das Format funktioniert auch online auf digitalen Whiteboards und verbindet Fachbereich und Technik früh, bevor Entscheidungen im Code feststehen.

## 6. Fachliche Schnitte und KI

Sprachmodelle helfen beim Analysieren vorhandener Dokumente und Codebasen, etwa beim Auffinden von Begriffen und ihren Bedeutungen in verschiedenen Bereichen. Ein KI-Agent, der Werkzeuge in mehreren Kontexten aufruft, braucht zudem eine klare Sprache je Kontext. Ein Werkzeug „Kunde anlegen“ muss eindeutig sagen, welcher Kunde gemeint ist. Gute Kontextgrenzen machen auch KI-Integration verlässlicher.

## Velora

1. Teile die Domäne von Velora in Subdomänen und ordne sie Kern, unterstützend oder generisch zu.
2. Zeichne eine Context Map mit mindestens fünf Kontexten und ihren Beziehungen. Wo braucht das neue Händlerportal eine Antikorruptionsschicht?
3. Bereite ein Event Storming zum Ablauf „Garantiefall“ vor: Welche Ereignisse erwartest du, wer muss im Raum sein?

Erwartungshorizont: [Lösungshinweise zu C·5](../loesungshinweise.md#c5)

## Kontrollfragen

1. Was ist ein Bounded Context?
   <details><summary>Lösungshinweis</summary>Ein fachlicher Bereich, in dem jeder Begriff genau eine Bedeutung hat. An den Grenzen wird zwischen Modellen übersetzt.</details>
2. Wozu dient eine Antikorruptionsschicht?
   <details><summary>Lösungshinweis</summary>Sie übersetzt das Modell eines fremden oder alten Systems, damit das eigene Modell nicht von dessen Eigenheiten durchsetzt wird.</details>
3. Warum ist die Unterscheidung von Kern-, unterstützenden und generischen Subdomänen eine Sourcing-Frage?
   <details><summary>Lösungshinweis</summary>Weil sie zeigt, wo eigene Entwicklung einen Wettbewerbsvorteil bringt (Kern) und wo Kaufen genügt (generisch).</details>

## Literatur

- Evans, E. (2003). *Domain-Driven Design: Tackling Complexity in the Heart of Software*. Addison-Wesley.
- Vernon, V. (2016). *Domain-Driven Design Distilled*. Addison-Wesley.
- Brandolini, A. *Introducing EventStorming*. [eventstorming.com](https://www.eventstorming.com)

[← C·4](04-microservices-und-ereignisgetriebene-systeme.md) · [Übersicht](../README.md) · [Weiter: C·6 →](06-schnittstellen-entwerfen.md)
