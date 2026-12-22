# C·8 Daten in verteilten Systemen

> Vorlesung C · Termin 8 von 12

## Lernziele

- Du erklärst, warum verteilte Daten nicht zugleich immer konsistent und immer verfügbar sein können.
- Du kennst das Saga-Muster für Abläufe über mehrere Systeme.
- Du kennst Replikation, Zwischenspeicher, CQRS und Event Sourcing und ihre Einsatzgebiete.

## 1. Das Grundproblem

In einem einzelnen System sorgt die Datenbank mit Transaktionen für Konsistenz (A·8): Eine Buchung passiert ganz oder gar nicht. Liegen Daten in mehreren Systemen, etwa Auftrag im Portal, Reservierung im Lager, Rechnung im ERP, gibt es keine gemeinsame Transaktion mehr. Was passiert, wenn die Reservierung gelingt und die Auftragsanlage im ERP scheitert?

Das **CAP-Theorem** (Brewer; Gilbert & Lynch, 2002) beschreibt die Grenze: Fällt die Verbindung zwischen Teilen eines verteilten Systems aus, muss man wählen, ob man weiter antwortet (Verfügbarkeit) und dabei möglicherweise veraltete Daten liefert, oder ob man die Antwort verweigert, bis die Daten sicher stimmen (Konsistenz). Beides zugleich geht nicht.

Die Wahl ist fachlich, nicht technisch:

- Eine **Bestandsanzeige im Webshop** darf kurz veraltet sein. Verfügbarkeit ist wichtiger.
- Eine **Kreditlimitprüfung** darf nicht mit veralteten Daten freigeben. Konsistenz ist wichtiger.

## 2. Eventual Consistency

Viele verteilte Systeme sind **letztlich konsistent** (eventual consistency): Nach einer Änderung dauert es eine kurze Zeit, bis alle Teile sie kennen. Das ist für viele betriebliche Zwecke ausreichend, wenn man es bewusst entwirft:

- Wie lange darf die Verzögerung höchstens sein?
- Was sieht der Nutzer in der Zwischenzeit? „Bestellung wird bestätigt“ statt eines falschen Status.
- Welche Entscheidungen dürfen auf möglicherweise veralteten Daten getroffen werden, welche nicht?

## 3. Sagas

Ein Ablauf über mehrere Systeme wird als **Saga** gebaut: eine Folge lokaler Transaktionen, jede mit einer **Ausgleichsaktion**, falls ein späterer Schritt scheitert (Garcia-Molina & Salem, 1987).

```
1. Auftrag anlegen               ↺ Auftrag stornieren
2. Bestand reservieren           ↺ Reservierung freigeben
3. Kreditlimit belasten          ↺ Limit wieder freigeben
4. Auftrag bestätigen            (letzter Schritt)
```

Scheitert Schritt 3, weil das Limit nicht reicht, werden die Ausgleichsaktionen für 2 und 1 ausgeführt. Ausgleich heißt nicht Rückgängigmachen im technischen Sinn: Eine versandte E-Mail lässt sich nicht zurückholen, man kann nur eine Korrektur schicken. Sagas werden choreografiert oder, bei geschäftskritischen Abläufen meist besser, orchestriert (C·4).

## 4. Daten nah an die Nutzung bringen

**Replikation:** Kopien der Daten an mehreren Orten erhöhen Verfügbarkeit und Lesegeschwindigkeit. Eine Hauptkopie nimmt Änderungen an, Lesekopien verteilen die Last.

**Zwischenspeicher (Cache):** Häufig gelesene Daten wie Produktkatalog oder Preislisten werden im Speicher gehalten. Die schwierige Frage ist das **Invalidieren**: Wann ist die Kopie veraltet? Feste Lebensdauern sind einfach, Benachrichtigungen bei Änderung genauer.

**CQRS** (Command Query Responsibility Segregation): Schreib- und Lesemodell werden getrennt. Bestellungen werden in einem normalisierten Modell geschrieben, für die Anzeige im Händlerportal entsteht aus Ereignissen ein eigenes, schnell lesbares Modell. Das lohnt sich, wenn Lese- und Schreibanforderungen stark voneinander abweichen.

**Event Sourcing:** Statt des aktuellen Zustands speichert man alle Ereignisse, die zu ihm geführt haben. Der Zustand ergibt sich durch Nachspielen. Das liefert eine vollständige Historie und passt gut zu Bereichen mit Nachweispflichten, ist aber anspruchsvoll in Entwurf und Betrieb. Die doppelte Buchführung ist im Grunde ein uraltes Event Sourcing: Man ändert keine Salden, man bucht.

## 5. Daten für Auswertung und KI

Verteilte operative Daten müssen für Analysen wieder zusammengeführt werden (B·11). **Change Data Capture** (C·7) und Ereignisströme liefern Änderungen nahezu in Echtzeit an die Datenplattform, statt nächtlicher Ladeläufe.

Für KI-Anwendungen kommt eine weitere Datenart hinzu: **Einbettungen** (Embeddings), also Zahlenvektoren, die die Bedeutung von Texten abbilden. Sie werden in Vektorindizes gespeichert, um zu einer Frage passende Dokumente zu finden (C·11). Auch sie sind abgeleitete Daten mit Konsistenzproblem: Ändert sich ein Handbuch, muss sein Eintrag im Index nachgezogen werden, sonst antwortet der Assistent mit dem alten Stand. Und wie für jeden Datenbestand gilt: Personenbezogene Daten in einem Index unterliegen der DSGVO, auch dem Recht auf Löschung.

## Velora

1. Entwirf die Saga für „Händlerbestellung annehmen“ über Portal, Lager, Finanzbuchhaltung und Produktion, mit Ausgleichsaktionen.
2. Entscheide für Bestandsanzeige im Portal, Kreditlimitprüfung, Preisliste und Seriennummernzuordnung, ob Verfügbarkeit oder Konsistenz Vorrang hat.
3. Velora will einen Assistenten für Servicehandbücher bauen. Wie stellst du sicher, dass er nach einer Handbuchänderung nicht den alten Stand zitiert?

**Zum Ausprobieren:** [Connected Systems](https://vinhoven.de/lab/connected), eine Bestellung über Schnittstellen und von Hand im Vergleich, mit Ausfall einzelner Dienste.

Erwartungshorizont: [Lösungshinweise zu C·8](../loesungshinweise.md#c8)

## Kontrollfragen

1. Was besagt das CAP-Theorem für die Praxis?
   <details><summary>Lösungshinweis</summary>Bei einer Netzstörung muss ein verteiltes System wählen, ob es weiter antwortet und möglicherweise veraltete Daten liefert oder die Antwort verweigert, bis die Daten sicher stimmen.</details>
2. Was ist eine Ausgleichsaktion?
   <details><summary>Lösungshinweis</summary>Eine fachliche Gegenbuchung, die einen abgeschlossenen Schritt einer Saga ausgleicht, wenn ein späterer Schritt scheitert.</details>
3. Warum ist die doppelte Buchführung eine Form von Event Sourcing?
   <details><summary>Lösungshinweis</summary>Salden werden nicht überschrieben, sondern aus unveränderlichen Buchungen berechnet. Die Historie ist vollständig.</details>

## Literatur

- Gilbert, S. & Lynch, N. (2002). Brewer's Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services. *ACM SIGACT News*, 33(2), 51–59.
- Garcia-Molina, H. & Salem, K. (1987). Sagas. *ACM SIGMOD Record*, 16(3), 249–259.
- Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O'Reilly.
- Fowler, M. (2005). *Event Sourcing*. [martinfowler.com](https://martinfowler.com/eaaDev/EventSourcing.html)

[← C·7](07-integrationsmuster.md) · [Übersicht](../README.md) · [Weiter: C·9 →](09-sicherheit-in-der-architektur.md)
