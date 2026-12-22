# A·7 Datenmodellierung

> Vorlesung A · Termin 7 von 12

## Lernziele

- Du kannst einen betrieblichen Sachverhalt als Entity-Relationship-Modell darstellen.
- Du bestimmst Kardinalitäten und erkennst, wann eine Beziehung eigene Attribute hat.
- Du weißt, warum Modellieren vor dem Bauen Geld spart.

## 1. Warum modellieren?

Bevor eine Datenbank gebaut wird, muss klar sein, was sie speichern soll. Ein **Datenmodell** beschreibt das: welche Dinge es gibt, welche Eigenschaften sie haben und wie sie zusammenhängen. Es ist zugleich eine Verständigung zwischen Fachbereich und Technik. Wenn der Vertrieb sagt „ein Kunde hat einen Ansprechpartner“ und die Buchhaltung „ein Kunde hat mehrere Rechnungsadressen“, zeigt das Modell, ob beides zusammenpasst. Fehler im Modell werden später teuer: Eine Datenbank umzubauen, in der schon Millionen Datensätze liegen, ist aufwendig.

## 2. Das Entity-Relationship-Modell

Das ER-Modell (Chen, 1976) kennt drei Bausteine:

- **Entitätstypen:** Dinge, über die man etwas speichern will, etwa *Händler*, *Bestellung*, *Modell*.
- **Attribute:** Eigenschaften, etwa Name, Anschrift und Kreditlinie des Händlers. Ein **Schlüsselattribut** identifiziert jedes Exemplar eindeutig, etwa die Händlernummer.
- **Beziehungstypen:** Verbindungen zwischen Entitätstypen, etwa „Händler *erteilt* Bestellung“.

## 3. Kardinalitäten

Wie viele Exemplare stehen in Beziehung? Die drei Grundfälle:

| Kardinalität | Bedeutung | Beispiel |
|---|---|---|
| **1:1** | jedem genau einer | Rad – Rahmennummer |
| **1:n** | einer zu vielen | Händler – Bestellungen |
| **m:n** | viele zu vielen | Bestellung – Modell |

Genauer ist die **Min-Max-Notation**: Ein Händler erteilt *0 bis beliebig viele* Bestellungen, eine Bestellung gehört zu *genau einem* Händler. Das klärt Fragen, die in der Praxis wichtig sind: Darf es einen Händler ohne Bestellung geben? Ja. Eine Bestellung ohne Händler? Nein.

## 4. Ein Beispiel

```
Händler (1) ────< erteilt >──── (n) Bestellung (m) ────< enthält >──── (n) Variante
                                                         │
                                             (Menge, vereinbarter Preis)

Variante (n) ────< gehört zu >──── (1) Modell
```

Die m:n-Beziehung „enthält“ hat eigene Attribute: Menge und vereinbarter Preis. Sie beschreiben weder die Bestellung noch die Variante allein, sondern ihre Verbindung. In der Datenbank wird daraus eine eigene Tabelle, die **Bestellposition** (A·8).

## 5. Gute Modelle

- **Begriffe klären.** Was ist ein „Kunde“? Händler, Endkunde, Leasinggesellschaft? Unklare Begriffe sind die häufigste Fehlerquelle.
- **Eine Tatsache an einer Stelle.** Die Anschrift gehört zum Händler, nicht in jede Bestellung, außer man will bewusst die Lieferadresse zum Zeitpunkt der Bestellung festhalten. Dann ist es eine eigene Tatsache.
- **Zeit bedenken.** Preise, Anschriften und Zuständigkeiten ändern sich. Muss das Modell frühere Zustände kennen? Bei Rechnungen fast immer.
- **Nicht übermodellieren.** Ein Modell soll den Zweck erfüllen, nicht die Welt abbilden.

## 6. Modelle als Grundlage für Datenprodukte und KI

- **Modelle als gemeinsame Sprache.** In größeren Organisationen wird das Datenmodell zu einem eigenen Produkt mit Verantwortlichen. Ansätze wie *Data Mesh* geben Fachbereichen die Verantwortung für ihre Daten und verlangen dafür klar beschriebene Datenprodukte mit festen Schnittstellen.
- **Semantische Modelle für KI.** KI-Assistenten, die Fragen an Unternehmensdaten beantworten sollen, brauchen eine verständliche Beschreibung der Daten: Was bedeutet welche Spalte, wie hängen Tabellen zusammen? Gute Modellierung zahlt sich hier doppelt aus.
- **Werkzeuge.** Modelle werden zunehmend als Text oder Code gepflegt, versioniert und automatisch in Datenbankstrukturen übersetzt.

## Velora

Zeichne ein ER-Modell für Händler, Bestellung, Modell, Variante und Seriennummer. Achte auf die Kardinalitäten: Kann eine Seriennummer zu mehreren Bestellungen gehören? Wie bildest du ab, dass ein Akku ausgetauscht wird?

Erwartungshorizont: [Lösungshinweise zu A·7](../loesungshinweise.md#a7)

## Kontrollfragen

1. Wann bekommt eine Beziehung eigene Attribute?
   <details><summary>Lösungshinweis</summary>Wenn eine Eigenschaft weder zum einen noch zum anderen Entitätstyp allein gehört, sondern zu ihrer Verbindung, etwa die Menge in einer Bestellposition.</details>
2. Was sagt die Min-Max-Notation mehr als 1:n?
   <details><summary>Lösungshinweis</summary>Sie legt auch die Untergrenze fest, also ob eine Beziehung Pflicht oder optional ist.</details>
3. Warum ist Zeit eine Modellierungsfrage?
   <details><summary>Lösungshinweis</summary>Weil sich Eigenschaften ändern und viele Vorgänge den Zustand zu einem früheren Zeitpunkt brauchen, etwa Preis oder Anschrift zum Rechnungszeitpunkt.</details>

## Literatur

- Chen, P. P. (1976). The Entity-Relationship Model: Toward a Unified View of Data. *ACM Transactions on Database Systems*, 1(1), 9–36. [doi.org/10.1145/320434.320440](https://doi.org/10.1145/320434.320440)
- Dehghani, Z. (2022). *Data Mesh: Delivering Data-Driven Value at Scale*. O'Reilly.

[← A·6](06-cloud-und-betriebsmodelle.md) · [Übersicht](../README.md) · [Weiter: A·8 →](08-relationale-datenbanken-und-sql.md)
