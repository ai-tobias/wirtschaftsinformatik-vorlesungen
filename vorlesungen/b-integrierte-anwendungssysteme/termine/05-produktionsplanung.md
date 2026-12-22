# B·5 Produktionsplanung

> Vorlesung B · Termin 5 von 12

## Lernziele

- Du kennst die Stufen der Produktionsplanung von der Absatzplanung bis zur Feinplanung.
- Du kannst eine Bedarfsermittlung über die Stückliste rechnen: Brutto-, Netto-, Sekundärbedarf.
- Du erklärst die Schwächen der klassischen Sukzessivplanung und wie moderne Planungsverfahren sie überwinden.

## 1. Planungsstufen

Produktionsplanung ist eine Kaskade von grob nach fein:

1. **Absatz- und Produktionsprogrammplanung:** Wie viele Räder welcher Modellreihe wollen wir pro Monat verkaufen und bauen? Grundlage sind Prognosen, Aufträge und strategische Ziele. Im **Sales and Operations Planning** (S&OP) stimmen Vertrieb, Produktion, Einkauf und Finanzen diese Zahlen monatlich gemeinsam ab.
2. **Primärbedarfsplanung:** Wie viele Räder welcher Variante werden in welcher Woche fertig?
3. **Materialbedarfsplanung:** Welche Teile werden wann gebraucht?
4. **Losgrößen- und Terminplanung:** In welchen Mengen und wann wird gefertigt?
5. **Kapazitätsplanung und Feinplanung:** Reichen Maschinen und Personal? In welcher Reihenfolge laufen die Aufträge?

## 2. Bedarfsermittlung

Die **programmgesteuerte Bedarfsermittlung** (Material Requirements Planning, MRP) leitet den Teilebedarf aus dem Primärbedarf über die Stückliste ab:

- **Bruttobedarf:** Primärbedarf mal Menge je Stück laut Stückliste,
- **Nettobedarf:** Bruttobedarf minus Lagerbestand minus offene Bestellungen und Fertigungsaufträge plus Sicherheitsbestand,
- **Vorlaufverschiebung:** Der Bedarf an einem Teil entsteht um die Fertigungs- oder Montagedauer früher als der Bedarf am Endprodukt.

Ein Beispiel: In KW 10 sollen 400 Räder „Trekking 625“ montiert werden. Jedes braucht einen Akku. Auf Lager sind 150 Akkus, in KW 8 kommt eine Lieferung über 100. Die Montage dauert eine Woche.

- Bruttobedarf Akkus: 400, benötigt in KW 9 (Vorlauf eine Woche)
- Nettobedarf: 400 − 150 − 100 = 150 Akkus, spätestens in KW 9
- Bestellung: bei zwölf Wochen Wiederbeschaffungszeit hätte sie in KW 49 des Vorjahres erfolgen müssen.

Das letzte Ergebnis zeigt die eigentliche Schwierigkeit: Bei langen Wiederbeschaffungszeiten wird auf Prognosen bestellt, nicht auf Aufträge.

## 3. Losgrößen und Termine

**Losgrößen** wägen Rüstkosten gegen Lagerkosten ab, wie die Bestellmenge in B·4. In der Montage von Rädern spielen Rüstkosten eine kleinere Rolle als in der Lackiererei, wo jeder Farbwechsel Reinigung und Material kostet.

Die **Durchlaufterminierung** rechnet vom Liefertermin über den Arbeitsplan rückwärts, wann jeder Arbeitsgang beginnen muss. Die Durchlaufzeit besteht aus Bearbeitungs-, Rüst-, Transport- und Wartezeiten. Wartezeiten machen oft den größten Teil aus.

## 4. Das Problem der Sukzessivplanung

Klassische Systeme planen die Stufen **nacheinander**: erst Material, dann Termine, erst danach wird die Kapazität geprüft. Das hat drei Schwächen:

- Die Kapazität wird zu spät betrachtet. Engpässe zeigen sich, wenn der Plan schon steht, und verschieben dann Termine.
- Die Planung rechnet mit festen, durchschnittlichen Durchlaufzeiten, obwohl diese von der Auslastung abhängen.
- Planungsläufe dauerten lange und liefen nachts. Der Plan war am Morgen schon veraltet.

Deshalb sind die Termine klassischer MRP-Planung oft zu optimistisch, und Planer korrigieren sie in Tabellenkalkulationen, wie bei Velora.

## 5. Moderne Planungsverfahren

**Advanced Planning and Scheduling** (APS) plant Material und Kapazität **gleichzeitig** und berücksichtigt Engpässe von Anfang an. Mathematische Optimierung sucht Pläne, die Liefertermine, Rüstkosten und Auslastung zugleich gut erfüllen. Weil Rechenleistung billig geworden ist, laufen solche Planungen in Minuten und werden mehrmals täglich oder bei jedem neuen Auftrag aktualisiert.

**Demand-Driven MRP** ersetzt die starre Berechnung durch gezielt platzierte Puffer an strategischen Punkten der Stückliste. Die Planung reagiert auf tatsächliche Nachfrage statt auf Prognosen, wo das möglich ist.

**Prognosen mit maschinellem Lernen** beziehen mehr Einflussgrößen ein als klassische Zeitreihenverfahren: Wetter, Ferien, Aktionen, Händlerbestände. Sie verbessern die Prognosequalität vor allem bei vielen Varianten mit unregelmäßiger Nachfrage. Entscheidend bleibt, die Prognosegüte laufend zu messen und Planer die Prognose übersteuern zu lassen, wenn sie etwas wissen, das das Modell nicht weiß.

**Szenarioplanung:** Was passiert, wenn der Akkulieferant vier Wochen ausfällt? Integrierte Planungssysteme rechnen solche Szenarien durch und zeigen betroffene Aufträge. Das ist der Kern dessen, was oft als *Supply Chain Control Tower* bezeichnet wird.

## Velora

1. Rechne die Bedarfsermittlung für Motoren: In KW 14 sollen 600 Räder montiert werden, 220 Motoren sind auf Lager, in KW 12 kommen 200. Vorlauf eine Woche, Sicherheitsbestand 50.
2. Velora plant in Tabellenkalkulationen. Welche drei Probleme dieser Lösung würde ein integriertes Planungssystem lösen? Welche Voraussetzungen müssen dafür in den Stammdaten erfüllt sein?
3. Wie sollte Velora den Saisonverlauf (Spitze im Frühjahr) in der Programmplanung berücksichtigen, wenn die Montagekapazität konstant ist?

Erwartungshorizont: [Lösungshinweise zu B·5](../loesungshinweise.md#b5)

## Kontrollfragen

1. Was ist Vorlaufverschiebung?
   <details><summary>Lösungshinweis</summary>Der Bedarf an einem Teil entsteht um die Fertigungs- oder Montagedauer früher als der Bedarf am übergeordneten Erzeugnis.</details>
2. Warum sind sukzessiv geplante Termine oft zu optimistisch?
   <details><summary>Lösungshinweis</summary>Kapazitäten werden erst nach Material und Terminen geprüft, und die Planung rechnet mit festen Durchlaufzeiten, die bei hoher Auslastung nicht stimmen.</details>
3. Nettobedarf an Motoren aus der Velora-Aufgabe?
   <details><summary>Lösungshinweis</summary>600 − 220 − 200 + 50 = 230 Motoren, benötigt in KW 13.</details>

## Literatur

- Mertens, P. (2013). *Integrierte Informationsverarbeitung 1* (18. Aufl.), Kapitel Produktion. Springer Gabler.
- Stadtler, H., Kilger, C. & Meyr, H. (Hrsg.) (2015). *Supply Chain Management and Advanced Planning* (5. Aufl.). Springer. [doi.org/10.1007/978-3-642-55309-7](https://doi.org/10.1007/978-3-642-55309-7)
- Ptak, C. & Smith, C. (2019). *Demand Driven Material Requirements Planning* (Version 3). Industrial Press.

[← B·4](04-beschaffung-und-lager.md) · [Übersicht](../README.md) · [Weiter: B·6 →](06-fertigung-betriebsdaten-und-industrie-4-0.md)
