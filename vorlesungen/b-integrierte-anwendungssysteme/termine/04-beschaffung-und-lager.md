# B·4 Beschaffung und Lager

> Vorlesung B · Termin 4 von 12

## Lernziele

- Du kennst den Beschaffungsprozess von der Bedarfsmeldung bis zur Zahlung.
- Du kannst die ABC-/XYZ-Analyse anwenden und daraus Beschaffungsstrategien ableiten.
- Du erklärst Meldebestand, Sicherheitsbestand und Bestellmenge und kannst sie berechnen.
- Du kennst die Aufgaben eines Lagerverwaltungssystems.

## 1. Procure to Pay

Der Beschaffungsprozess (Procure to Pay) umfasst:

1. **Bedarf:** aus der Bedarfsermittlung (B·5), einer Bestandsunterschreitung oder einer Anforderung aus einer Abteilung,
2. **Bestellanforderung und Freigabe:** je nach Wert und Kategorie,
3. **Lieferantenauswahl und Bestellung:** bei Rahmenverträgen als automatischer Abruf, sonst mit Angeboten und Verhandlung,
4. **Wareneingang:** Menge und Qualität prüfen, einbuchen,
5. **Rechnungsprüfung:** der **Dreifachabgleich** von Bestellung, Wareneingang und Rechnung. Stimmen Menge und Preis überein, wird die Rechnung automatisch freigegeben,
6. **Zahlung:** zum optimalen Zeitpunkt, mit Skonto, wenn es sich lohnt.

Ein großer Teil der Beschaffungskosten steckt nicht im Preis, sondern im Ablauf: Freigaben, Rückfragen, abweichende Rechnungen. Hier liegt das Automationspotenzial. Mit der verpflichtenden E-Rechnung im B2B-Bereich (E·3) können Rechnungen ohne Abtippen gegen Bestellung und Wareneingang geprüft werden.

## 2. Was wie beschafft wird

Die **ABC-Analyse** ordnet Teile nach ihrem Anteil am Beschaffungswert. Typisch machen wenige A-Teile (etwa 20 % der Positionen) rund 80 % des Werts aus. Die **XYZ-Analyse** ordnet nach der Gleichmäßigkeit des Verbrauchs: X gleichmäßig, Y schwankend, Z sporadisch. Zusammen ergeben sie Strategien:

| | X (gleichmäßig) | Y (schwankend) | Z (sporadisch) |
|---|---|---|---|
| **A (hochwertig)** | bedarfssynchron, enge Lieferantenanbindung | programmgesteuert, Sicherheitsbestand gezielt | Einzelbeschaffung bei Bedarf |
| **B** | Rahmenverträge mit Abrufen | programmgesteuert | Einzelbeschaffung |
| **C (geringwertig)** | verbrauchsgesteuert, automatisch, Kanban | verbrauchsgesteuert mit großem Puffer | Vorratshaltung oder Katalog |

Für Velora sind Akkus und Motoren A-Teile, Schrauben und Kabelbinder C-Teile. Der Aufwand gehört zu den A-Teilen, C-Teile sollen möglichst ohne Arbeit nachkommen.

## 3. Bestände berechnen

Bei verbrauchsgesteuerter Disposition wird nachbestellt, sobald der Bestand unter den **Meldebestand** fällt:

> Meldebestand = Tagesverbrauch × Wiederbeschaffungszeit + Sicherheitsbestand

Der **Sicherheitsbestand** fängt Schwankungen von Verbrauch und Lieferzeit ab. Je höher der gewünschte Servicegrad, desto höher der Sicherheitsbestand, und zwar überproportional: Die letzten Prozentpunkte Lieferfähigkeit sind teuer.

Die **Bestellmenge** wägt Bestellkosten gegen Lagerkosten ab. Die klassische Formel nach Andler:

> optimale Bestellmenge = √(2 × Jahresbedarf × Kosten je Bestellung / Lagerkostensatz je Stück und Jahr)

Ein Beispiel: 50.000 Kabelbinder im Jahr, 40 € je Bestellung, 0,02 € Lagerkosten je Stück und Jahr ergibt √(2 × 50.000 × 40 / 0,02) ≈ 14.142 Stück je Bestellung. Die Formel beruht auf vereinfachten Annahmen wie gleichmäßigem Verbrauch und festen Preisen. Sie ist ein Ausgangspunkt, kein Gesetz.

## 4. Lager

Ein **Lagerverwaltungssystem** (Warehouse Management System, WMS) verwaltet nicht nur Mengen, sondern Plätze: Welche Palette steht in welchem Fach? Es steuert Einlagerung, Umlagerung, Kommissionierung und Inventur, oft über mobile Scanner. Prinzipien wie **FIFO** (first in, first out) sind für Akkus wichtig, weil sie altern, auch wenn sie nicht benutzt werden.

Wichtige Kennzahlen:

- **Lagerumschlag:** Verbrauch je Zeitraum geteilt durch durchschnittlichen Bestand,
- **Reichweite:** Wie viele Tage reicht der Bestand?
- **Servicegrad:** Anteil der Bedarfe, die sofort aus dem Lager erfüllt werden,
- **Bestandsgenauigkeit:** Stimmt das System mit dem Regal überein?

## 5. Widerstandsfähige Lieferketten

Pandemie, Chipkrise und gesperrte Seewege haben gezeigt, dass schlanke Lieferketten mit einem Lieferanten und minimalen Beständen anfällig sind. Beschaffung plant deshalb wieder stärker mit **Resilienz**: zweite Lieferanten für kritische Teile, gezielte Sicherheitsbestände, Transparenz über Vorlieferanten. Das Lieferkettensorgfaltspflichtengesetz und die europäische Lieferketten-Richtlinie verlangen zudem, Risiken für Menschenrechte und Umwelt in der Lieferkette zu kennen, was Daten über Lieferanten und deren Lieferanten voraussetzt.

KI unterstützt dabei an mehreren Stellen: bei Bedarfsprognosen, beim Auswerten von Lieferantenangeboten, bei der automatischen Rechnungsprüfung und beim Beobachten von Risikosignalen wie Nachrichten über Streiks oder Naturereignisse bei Lieferanten.

## Velora

1. Führe eine grobe ABC-/XYZ-Einordnung für Akku, Motor, Rahmen, Bremse, Sattel und Schrauben durch und leite eine Strategie ab.
2. Der Akku hat zwölf Wochen Wiederbeschaffungszeit, Velora verbaut in der Saison 1.200 Akkus pro Woche. Velora hat nur einen Akkulieferanten. Welche Risiken siehst du, welche Maßnahmen schlägst du vor?
3. Berechne den Meldebestand für Bremsscheiben: 900 Stück pro Woche, Wiederbeschaffungszeit drei Wochen, Sicherheitsbestand 1.000 Stück.

Erwartungshorizont: [Lösungshinweise zu B·4](../loesungshinweise.md#b4)

## Kontrollfragen

1. Was ist der Dreifachabgleich?
   <details><summary>Lösungshinweis</summary>Der Abgleich von Bestellung, Wareneingang und Rechnung. Stimmen sie überein, kann die Rechnung automatisch freigegeben werden.</details>
2. Warum steigt der Sicherheitsbestand überproportional mit dem Servicegrad?
   <details><summary>Lösungshinweis</summary>Um auch seltene, starke Schwankungen abzufangen, braucht man große zusätzliche Puffer. Die letzten Prozentpunkte kosten am meisten.</details>
3. Meldebestand für Bremsscheiben aus der Velora-Aufgabe?
   <details><summary>Lösungshinweis</summary>900 × 3 + 1.000 = 3.700 Stück.</details>

## Literatur

- Mertens, P. (2013). *Integrierte Informationsverarbeitung 1* (18. Aufl.), Kapitel Beschaffung und Lagerhaltung. Springer Gabler.
- Tempelmeier, H. (2018). *Material-Logistik* (8. Aufl.). Springer.
- Gesetz über die unternehmerischen Sorgfaltspflichten in Lieferketten (LkSG). [gesetze-im-internet.de](https://www.gesetze-im-internet.de/lksg/)

[← B·3](03-vertrieb-crm-und-verfuegbarkeitspruefung.md) · [Übersicht](../README.md) · [Weiter: B·5 →](05-produktionsplanung.md)
