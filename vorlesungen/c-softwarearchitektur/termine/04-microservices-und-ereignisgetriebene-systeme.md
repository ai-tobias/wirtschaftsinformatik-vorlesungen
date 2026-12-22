# C·4 Verteilte Systeme: Microservices und Ereignisse

> Vorlesung C · Termin 4 von 12

## Lernziele

- Du kennst Microservices und ereignisgetriebene Architekturen mit ihren Vor- und Nachteilen.
- Du kennst die typischen Schwierigkeiten verteilter Systeme.
- Du entscheidest begründet, wann Verteilung sinnvoll ist, und kennst Wege dorthin.

## 1. Microservices

Ein System aus **Microservices** besteht aus kleinen, unabhängig auslieferbaren Diensten. Jeder hat eine fachliche Aufgabe, eine eigene Datenhaltung und kommuniziert mit anderen über das Netz (Lewis & Fowler, 2014). Der Auftragsdienst kennt die Datenbank des Lagerdienstes nicht, er fragt ihn über eine Schnittstelle oder reagiert auf seine Ereignisse.

**Vorteile:**

- Teams können unabhängig entwickeln und ausliefern, ohne sich abzustimmen,
- Dienste lassen sich einzeln skalieren, etwa der Webshop am Wochenende,
- Fehler bleiben, wenn gut gebaut, auf einen Dienst begrenzt,
- Technik kann je Dienst gewählt werden.

**Preis:**

- **Verteilte Systeme sind schwer.** Das Netz fällt aus, Antworten kommen verzögert oder doppelt.
- **Konsistenz:** Daten in mehreren Datenbanken sind nur „irgendwann“ stimmig (C·8).
- **Betrieb:** viele Dienste ausliefern, überwachen, absichern und aktualisieren (C·10).
- **Fehlersuche:** Ein Ablauf zieht sich über zehn Dienste. Ohne verteilte Ablaufverfolgung findet man den Fehler nicht.
- **Verteilter Monolith:** Dienste, die so eng gekoppelt sind, dass sie nur gemeinsam ausgeliefert werden können, vereinen die Nachteile beider Welten.

Microservices lösen vor allem ein **Organisationsproblem** großer Entwicklungsabteilungen, in denen sich Dutzende Teams sonst gegenseitig blockieren. Für ein IT-Team von vier Personen erzeugen sie meist mehr Probleme, als sie lösen.

## 2. Die Trugschlüsse verteilten Rechnens

Peter Deutsch und Kollegen haben bei Sun Microsystems Annahmen gesammelt, die Entwickler verteilter Systeme regelmäßig fälschlich treffen: Das Netz ist zuverlässig. Die Latenz ist null. Die Bandbreite ist unbegrenzt. Das Netz ist sicher. Die Topologie ändert sich nicht. Es gibt einen Administrator. Transport kostet nichts. Das Netz ist homogen.

Jede dieser Annahmen ist falsch, und jede führt zu typischen Fehlern. Verteilte Architekturen brauchen deshalb Schutzmechanismen:

- **Zeitlimits** für jeden Aufruf,
- **Wiederholungen** mit wachsenden Abständen und **idempotente** Operationen, die bei doppelter Ausführung nichts Doppeltes bewirken,
- **Schutzschalter** (Circuit Breaker), die einen gestörten Dienst eine Zeit lang nicht mehr aufrufen, damit er sich erholt und der Aufrufer nicht hängt,
- **Rückfallverhalten:** Was zeigt der Webshop, wenn der Bestandsdienst nicht antwortet? Besser „Verfügbarkeit wird geprüft“ als ein Fehler.

## 3. Ereignisgetriebene Architektur

In einer **ereignisgetriebenen Architektur** melden Systeme, was geschehen ist, und andere reagieren darauf, ohne dass der Absender sie kennt:

```
Händlerportal ── "AuftragAngelegt" ──► [Ereignisstrom] ──► Bestand (reserviert)
                                                     ├──► Produktion (plant)
                                                     ├──► CRM (aktualisiert Historie)
                                                     └──► Analytik (zählt)
```

Ein neuer Abnehmer, etwa ein Benachrichtigungsdienst, kommt hinzu, ohne dass das Portal geändert wird. Das entkoppelt stark und passt gut zu Integrationsaufgaben über viele Systeme.

Zwei Arten, Abläufe zu steuern:

- **Choreografie:** Jeder Dienst reagiert auf Ereignisse und löst neue aus. Es gibt keine zentrale Steuerung. Flexibel, aber der Gesamtablauf ist schwer nachvollziehbar.
- **Orchestrierung:** Ein Steuerungsdienst ruft die Schritte nacheinander auf und kennt den Zustand des Ablaufs. Nachvollziehbarer, aber eine zentrale Abhängigkeit. Workflow-Engines wie Temporal oder Camunda bieten dafür dauerhafte Abläufe, die Ausfälle überstehen.

Für lange, geschäftskritische Abläufe wie Order to Cash ist Orchestrierung oft die bessere Wahl, für lose Benachrichtigungen Choreografie.

Ereignisplattformen wie Apache Kafka speichern Ereignisse dauerhaft in der Reihenfolge ihres Auftretens. Neue Abnehmer können die Geschichte nachlesen, und der Ereignisstrom wird zum Rückgrat der Integration.

## 4. Wann verteilen?

Eine Entscheidungshilfe:

| Frage | Spricht für Verteilung, wenn … |
|---|---|
| Teamgröße | mehrere Teams sich bei Auslieferungen blockieren |
| Lastprofil | Teile sehr unterschiedlich skalieren müssen |
| Verfügbarkeit | ein Teil weiterlaufen muss, wenn ein anderer ausfällt |
| Sicherheit | Teile in getrennten Zonen laufen müssen |
| Betriebsfähigkeit | das Team Automatisierung, Überwachung und Bereitschaft beherrscht |

Die letzte Zeile ist eine Voraussetzung, kein Argument: Wer verteilte Systeme nicht betreiben kann, sollte keine bauen.

**Der Weg:** Erst ein modularer Monolith (C·3). Dann einzelne Module herauslösen, wo eine der Fragen klar mit Ja beantwortet wird. Ein neuer Dienst, der eine Aufgabe des Altsystems übernimmt, während der Rest weiterläuft, ist der Beginn des *Strangler-Fig*-Musters (C·12).

## 5. Plattformen für verteilte Systeme

Container-Plattformen wie Kubernetes, verwaltete Ereignisdienste und Serverless-Angebote der Cloud-Anbieter senken die Einstiegshürde für verteilte Systeme. Sie verschieben den Aufwand aber nur: Die Plattform selbst muss beherrscht, abgesichert und bezahlt werden. In größeren Organisationen übernimmt das ein **Plattformteam**, das den Produktteams eine vorbereitete, abgesicherte Umgebung bereitstellt (Platform Engineering). Kleinere Organisationen fahren oft besser mit wenigen, einfach betriebenen Bausteinen und verwalteten Diensten.

## Velora

1. Ein Berater schlägt vor, die neue Velora-Landschaft als 25 Microservices zu bauen. Bewerte den Vorschlag mit der Tabelle aus Abschnitt 4.
2. Welche Teile der Velora-Landschaft profitieren am meisten von Ereignissen? Entwirf drei Ereignisse mit Namen, Inhalt und Abnehmern.
3. Der Webshop ruft synchron den Bestand ab. Welche Schutzmechanismen braucht der Aufruf, und was soll der Kunde sehen, wenn er fehlschlägt?

Erwartungshorizont: [Lösungshinweise zu C·4](../loesungshinweise.md#c4)

## Kontrollfragen

1. Was ist ein verteilter Monolith?
   <details><summary>Lösungshinweis</summary>Ein System aus Diensten, die so eng gekoppelt sind, dass sie nur gemeinsam geändert und ausgeliefert werden können. Es hat die Nachteile der Verteilung ohne ihre Vorteile.</details>
2. Was bedeutet Idempotenz, und warum ist sie wichtig?
   <details><summary>Lösungshinweis</summary>Eine Operation bewirkt bei mehrfacher Ausführung dasselbe wie bei einfacher. Wichtig, weil in verteilten Systemen Nachrichten und Aufrufe doppelt ankommen können.</details>
3. Was unterscheidet Choreografie und Orchestrierung?
   <details><summary>Lösungshinweis</summary>Choreografie: Dienste reagieren selbstständig auf Ereignisse, ohne zentrale Steuerung. Orchestrierung: Ein Steuerungsdienst führt die Schritte aus und kennt den Zustand.</details>

## Literatur

- Lewis, J. & Fowler, M. (2014). *Microservices*. [martinfowler.com](https://martinfowler.com/articles/microservices.html)
- Newman, S. (2021). *Building Microservices* (2. Aufl.). O'Reilly.
- Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O'Reilly.
- Nygard, M. T. (2018). *Release It!* (2. Aufl.). Pragmatic Bookshelf.

[← C·3](03-schichten-und-modularer-monolith.md) · [Übersicht](../README.md) · [Weiter: C·5 →](05-fachlich-schneiden.md)
