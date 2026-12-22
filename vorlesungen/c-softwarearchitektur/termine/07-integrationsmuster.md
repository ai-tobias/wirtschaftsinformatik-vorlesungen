# C·7 Integrationsmuster

> Vorlesung C · Termin 7 von 12

## Lernziele

- Du kennst die vier Grundformen der Integration und ihre Stärken und Schwächen.
- Du kennst zentrale Nachrichtenmuster aus den *Enterprise Integration Patterns*.
- Du vergleichst Punkt-zu-Punkt-Integration, Integrationsplattformen und Ereignisstrom als Landschaftsentscheidung.

## 1. Vier Grundformen

Wie Systeme verbunden werden, ist eine der folgenreichsten Architekturentscheidungen. Hohpe und Woolf (2003) unterscheiden vier Grundformen:

| Muster | Funktionsweise | Stärke | Schwäche |
|---|---|---|---|
| **Dateiaustausch** | ein System schreibt Dateien, das andere liest sie | einfach, robust, jedes System kann es | verzögert, Fehler werden spät sichtbar |
| **Gemeinsame Datenbank** | beide nutzen dieselben Tabellen | sofort konsistent | enge Kopplung: jede Tabellenänderung betrifft alle |
| **Entfernter Aufruf (API)** | ein System ruft Funktionen des anderen auf | aktuell, klarer Vertrag | Aufrufer hängt von der Verfügbarkeit des anderen ab |
| **Nachrichten** | Systeme tauschen Nachrichten über einen Vermittler | entkoppelt, ausfallsicher | komplexer: Reihenfolge, Doppelungen, Fehlerbehandlung |

Es gibt kein bestes Muster. Für eine Bestandsabfrage im Webshop passt ein synchroner Aufruf, für die Übergabe von Aufträgen an das ERP eher eine Nachricht, für den Monatsabschluss an das Steuerbüro eine Datei. Auch Dateien sind nicht veraltet, wenn sie gut gemacht sind: mit festem Schema, Prüfsummen und automatischer Fehlermeldung.

## 2. Nachrichtenmuster

Die *Enterprise Integration Patterns* beschreiben wiederkehrende Bausteine:

- **Punkt-zu-Punkt-Kanal:** Eine Nachricht hat genau einen Empfänger, etwa ein Auftrag für das ERP.
- **Veröffentlichen und Abonnieren:** Eine Nachricht geht an alle Interessierten, etwa ein Ereignis „Rad versandt“.
- **Inhaltsbasierter Router:** leitet Nachrichten nach Inhalt weiter, etwa Garantiefälle je nach Bauteil an verschiedene Teams.
- **Übersetzer:** wandelt Formate um, etwa das Bestellformat eines großen Händlers in das eigene.
- **Aggregator:** sammelt zusammengehörige Nachrichten, etwa alle Positionen einer Lieferung.
- **Toter-Briefkasten-Kanal** (Dead Letter Queue): nimmt Nachrichten auf, die nicht verarbeitet werden konnten, damit sie geprüft statt verloren werden.

## 3. Zuverlässige Nachrichten

Zwei Probleme kehren immer wieder:

**Doppelte Zustellung.** Die meisten Systeme garantieren „mindestens einmal“, nicht „genau einmal“. Empfänger müssen deshalb **idempotent** sein (C·4): Eine doppelt zugestellte Nachricht „Auftrag 4711 angelegt“ darf keinen zweiten Auftrag erzeugen.

**Datenbank und Nachricht zugleich.** Ein Dienst speichert einen Auftrag und will ein Ereignis senden. Stürzt er dazwischen ab, ist eines passiert und das andere nicht. Das **Outbox-Muster** löst das: Der Dienst schreibt das Ereignis in derselben Transaktion in eine Ausgangstabelle, und ein separater Prozess überträgt es zuverlässig. Alternativ liest **Change Data Capture** Änderungen direkt aus dem Protokoll der Datenbank und erzeugt daraus Ereignisse, auch für Altsysteme, die selbst keine Ereignisse senden können.

## 4. Integration als Landschaftsentscheidung

**Punkt-zu-Punkt.** Jedes System wird direkt mit jedem anderen verbunden. Bei wenigen Systemen einfach, bei vielen ein Geflecht: n Systeme können bis zu n·(n−1)/2 Verbindungen haben, bei zehn Systemen 45. Niemand überblickt mehr, was wovon abhängt.

**Zentrale Integrationsplattform.** Früher als Enterprise Service Bus, heute meist als **Integration Platform as a Service** (iPaaS): ein Cloud-Dienst mit vorgefertigten Verbindungen zu verbreiteten Systemen, Übersetzern und Abläufen. Er schafft Überblick und senkt Aufwand für Standardanbindungen. Die Gefahr: Fachlogik wandert in die Plattform, und sie wird zum Engpass, an dem jede Änderung hängt.

**Ereignisstrom als Rückgrat.** Systeme veröffentlichen Ereignisse an eine zentrale Plattform, andere abonnieren sie. Die Logik bleibt in den Systemen, die Plattform transportiert nur. Das skaliert gut, verlangt aber Disziplin bei Schemas und Verantwortlichkeiten.

Bewährt hat sich das Prinzip **„kluge Endpunkte, dumme Leitungen“**: Fachlogik gehört in die Systeme, nicht in die Verbindung.

## 5. Integration mit SaaS und KI

Die meisten Unternehmen integrieren überwiegend gekaufte Cloud-Dienste. Deren Schnittstellen bestimmt der Anbieter, inklusive Nutzungsgrenzen und Änderungsrhythmus. Integration bedeutet hier vor allem: Schnittstellenänderungen der Anbieter beobachten, Nutzungsgrenzen einplanen und Daten, die mehrere Dienste brauchen, an einer führenden Stelle halten (A·9). **Webhooks**, also Benachrichtigungen, die ein Dienst bei Ereignissen an eine Adresse schickt, ersetzen dabei häufig das regelmäßige Abfragen.

KI verändert die Integration auf zwei Wegen. Sprachmodelle helfen beim Bau: Sie erzeugen Abbildungen zwischen Formaten und Testdaten. Und sie werden selbst zum Integrationsteilnehmer: Ein Agent, der Werkzeuge in mehreren Systemen aufruft, ist eine neue Form der Punkt-zu-Punkt-Integration, mit allen ihren Risiken. Auch für Agenten gilt: Was sie aufrufen dürfen, wie Fehler behandelt werden und wie man nachvollzieht, was sie getan haben, muss entworfen werden (C·11).

## Velora

1. Wähle für jede Verbindung ein Integrationsmuster und begründe es: Webshop ↔ Bestand, Händlerportal → Aufträge, Akku-Lieferant → Seriennummern, Lohn → Steuerbüro, ERP → Data Warehouse.
2. Velora hat neun Systeme. Wie viele Punkt-zu-Punkt-Verbindungen sind möglich? Lohnt sich eine Integrationsplattform?
3. Das alte ERP kann keine Ereignisse senden. Wie kommt das neue Händlerportal trotzdem zeitnah an Statusänderungen?

Erwartungshorizont: [Lösungshinweise zu C·7](../loesungshinweise.md#c7)

## Kontrollfragen

1. Wann ist eine gemeinsame Datenbank als Integrationsmuster problematisch?
   <details><summary>Lösungshinweis</summary>Wenn mehrere Systeme sich unabhängig ändern sollen: Die Tabellenstruktur wird zur Schnittstelle, jede Änderung betrifft alle.</details>
2. Welches Problem löst das Outbox-Muster?
   <details><summary>Lösungshinweis</summary>Dass Speichern und Senden nicht atomar sind. Das Ereignis wird in derselben Transaktion gespeichert und anschließend zuverlässig übertragen.</details>
3. Was bedeutet „kluge Endpunkte, dumme Leitungen“?
   <details><summary>Lösungshinweis</summary>Fachlogik gehört in die Systeme. Die Integrationsinfrastruktur transportiert und übersetzt höchstens, damit sie nicht zum Engpass wird.</details>

## Literatur

- Hohpe, G. & Woolf, B. (2003). *Enterprise Integration Patterns*. Addison-Wesley. [enterpriseintegrationpatterns.com](https://www.enterpriseintegrationpatterns.com)
- Richardson, C. *Pattern: Transactional outbox*. [microservices.io](https://microservices.io/patterns/data/transactional-outbox.html)
- Kleppmann, M. (2017). *Designing Data-Intensive Applications*, Kapitel zu Datenströmen. O'Reilly.

[← C·6](06-schnittstellen-entwerfen.md) · [Übersicht](../README.md) · [Weiter: C·8 →](08-daten-in-verteilten-systemen.md)
