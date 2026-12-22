# C·2 Qualitätsziele und Szenarien

> Vorlesung C · Termin 2 von 12

## Lernziele

- Du kennst die Qualitätsmerkmale nach ISO/IEC 25010.
- Du formulierst Qualitätsanforderungen als prüfbare Szenarien.
- Du erkennst Zielkonflikte und kannst Qualitätsziele priorisieren.

## 1. Warum Qualität die Architektur bestimmt

Fast jede Architektur kann die fachlichen Funktionen erfüllen. Einen Auftrag anlegen kann ein Programm auf einem Laptop genauso wie ein verteiltes System in drei Rechenzentren. Den Unterschied machen die **Qualitätsmerkmale**: Wie schnell, wie verfügbar, wie sicher, wie änderbar soll das System sein? Sie entscheiden über die Struktur, und sie sind es, die später teuer nachzurüsten sind.

## 2. Das Qualitätsmodell

Die Norm ISO/IEC 25010:2023 ordnet die Produktqualität in Merkmale, darunter:

| Merkmal | Fragen |
|---|---|
| **Funktionale Eignung** | Tut es, was es soll, vollständig und richtig? |
| **Leistung** | Antwortzeit, Durchsatz, Ressourcenverbrauch |
| **Kompatibilität** | Zusammenarbeit mit anderen Systemen |
| **Interaktionsfähigkeit** | Erlernbarkeit, Bedienbarkeit, Barrierefreiheit |
| **Zuverlässigkeit** | Verfügbarkeit, Fehlertoleranz, Wiederherstellbarkeit |
| **Sicherheit** | Vertraulichkeit, Integrität, Nachweisbarkeit, Authentizität, Widerstandsfähigkeit |
| **Wartbarkeit** | Modularität, Analysierbarkeit, Änderbarkeit, Testbarkeit |
| **Flexibilität** | Anpassbarkeit, Skalierbarkeit, Installierbarkeit |
| **Betriebssicherheit** (Safety) | Schutz von Menschen und Umwelt vor Schäden |

Die Fassung von 2023 hat gegenüber 2011 unter anderem „Übertragbarkeit“ zu „Flexibilität“ erweitert und Betriebssicherheit als eigenes Merkmal aufgenommen. Barrierefreiheit ist auch rechtlich gefordert: Seit dem 28. Juni 2025 gilt das Barrierefreiheitsstärkungsgesetz für viele digitale Angebote an Verbraucher, etwa Webshops.

## 3. Qualitätsszenarien

„Das System soll schnell sein“ ist keine Anforderung, sondern ein Wunsch. Prüfbar wird er als **Qualitätsszenario** mit sechs Teilen (Bass et al., 2021):

| Teil | Beispiel |
|---|---|
| **Quelle** | ein Händler |
| **Auslöser** | fragt die Verfügbarkeit einer Variante ab |
| **Umgebung** | Normalbetrieb, Montag 9 Uhr, 50 gleichzeitige Händler |
| **Betroffener Teil** | Händlerportal und Verfügbarkeitsprüfung |
| **Reaktion** | das Ergebnis mit Termin wird angezeigt |
| **Maß** | in 95 % der Fälle unter zwei Sekunden |

Weitere Beispiele:

- **Verfügbarkeit:** Fällt das ERP-System aus, nimmt das Händlerportal weiter Bestellungen an und überträgt sie nach Wiederanlauf ohne Verlust.
- **Änderbarkeit:** Eine neue Rabattregel ist von einer Person in höchstens zwei Tagen umgesetzt, getestet und ausgeliefert.
- **Sicherheit:** Ein Händler sieht nie Preise, Aufträge oder Kunden eines anderen Händlers; ein Versuch wird protokolliert und gemeldet.
- **Wiederherstellbarkeit:** Nach Verlust des Rechenzentrums ist der Betrieb in vier Stunden wiederhergestellt, mit höchstens 15 Minuten Datenverlust.

Für das letzte Szenario gibt es zwei feste Begriffe: **RTO** (Recovery Time Objective), die maximale Wiederherstellungszeit, und **RPO** (Recovery Point Objective), der maximale Datenverlust gemessen in Zeit. Beide bestimmen Kosten und Aufbau von Sicherung und Notfallvorsorge erheblich.

## 4. Zielkonflikte

Qualitätsziele widersprechen sich oft:

- Mehr **Sicherheit** kostet Bedienkomfort und manchmal Leistung.
- Mehr **Verfügbarkeit** kostet Geld, für Redundanz, zweite Standorte und Bereitschaft.
- Maximale **Flexibilität** kostet Einfachheit und damit Wartbarkeit.
- Höchste **Leistung** verlangt oft Spezialisierung, die Änderbarkeit einschränkt.

Architekturarbeit heißt, diese Abwägungen **bewusst** zu treffen. Dafür braucht es eine Priorisierung. Ein bewährtes Werkzeug ist ein **Qualitätsbaum** mit den drei bis fünf wichtigsten Zielen, gewichtet nach Nutzen und Schwierigkeit. Die Methode ATAM (Architecture Tradeoff Analysis Method) bewertet eine Architektur systematisch gegen diese Szenarien.

## 5. Neue Qualitätsziele

Einige Qualitätsziele haben an Gewicht gewonnen:

- **Kosteneffizienz im Betrieb:** In der Cloud kostet jede Abfrage Geld. Kosten werden zu einem messbaren Qualitätsmerkmal der Architektur.
- **Nachhaltigkeit:** Energieverbrauch von Rechenzentren und KI-Modellen ist ein Ziel, das man messen und gegen Leistung abwägen kann. Ein kleines Modell, das genügt, ist besser als ein großes, das mehr kann als nötig.
- **Nachvollziehbarkeit von KI-Ergebnissen:** Für KI-gestützte Abläufe kommen Ziele wie Erklärbarkeit, Prüfbarkeit und Stabilität bei Modellwechseln dazu (C·11).
- **Regulatorische Nachweisbarkeit:** NIS2, DORA, Cyber Resilience Act und KI-Verordnung verlangen Nachweise über Sicherheit, Protokollierung und Risiken. Systeme müssen so gebaut sein, dass sie diese Nachweise liefern können.

## Velora

1. Formuliere fünf Qualitätsszenarien für die Velora-Zielarchitektur mit allen sechs Teilen.
2. Lege RTO und RPO für ERP, Webshop und Händlerportal fest und begründe sie mit den Kosten eines Ausfalls.
3. Erstelle einen Qualitätsbaum mit den drei wichtigsten Zielen. Wo liegen die Zielkonflikte?

Erwartungshorizont: [Lösungshinweise zu C·2](../loesungshinweise.md#c2)

## Kontrollfragen

1. Was macht eine Qualitätsanforderung prüfbar?
   <details><summary>Lösungshinweis</summary>Ein konkretes Szenario mit Auslöser, Umgebung und messbarem Maß der Reaktion.</details>
2. Was unterscheidet RTO und RPO?
   <details><summary>Lösungshinweis</summary>RTO ist die maximale Dauer bis zur Wiederherstellung, RPO der maximale Datenverlust, gemessen als Zeitspanne vor dem Ausfall.</details>
3. Warum braucht man eine Priorisierung von Qualitätszielen?
   <details><summary>Lösungshinweis</summary>Weil sie sich widersprechen. Ohne Priorität werden Abwägungen zufällig statt bewusst getroffen.</details>

## Literatur

- Bass, L., Clements, P. & Kazman, R. (2021). *Software Architecture in Practice* (4. Aufl.), Kapitel zu Qualitätsattributen. Addison-Wesley.
- ISO/IEC 25010:2023. *Systems and software engineering – Product quality model*.
- arc42. *Quality Model*. [quality.arc42.org](https://quality.arc42.org)
- Barrierefreiheitsstärkungsgesetz (BFSG). [gesetze-im-internet.de](https://www.gesetze-im-internet.de/bfsg/)

[← C·1](01-was-architektur-ist.md) · [Übersicht](../README.md) · [Weiter: C·3 →](03-schichten-und-modularer-monolith.md)
