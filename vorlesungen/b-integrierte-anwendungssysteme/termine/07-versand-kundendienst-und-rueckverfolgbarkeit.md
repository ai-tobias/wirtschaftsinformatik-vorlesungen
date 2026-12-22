# B·7 Versand, Kundendienst und Rückverfolgbarkeit

> Vorlesung B · Termin 7 von 12

## Lernziele

- Du kennst die Aufgaben von Versand- und Transportsystemen.
- Du erklärst, wie Kundendienstsysteme auf Daten aus allen vorherigen Bereichen zugreifen.
- Du kannst Rückverfolgbarkeit über Seriennummern und Chargen entwerfen und begründen, warum sie Pflicht wird.

## 1. Versand

Der Versand macht aus dem Auftrag eine Lieferung:

1. **Kommissionierung:** Räder und Zubehör aus dem Lager holen, gesteuert durch das Lagerverwaltungssystem (B·4),
2. **Verpackung und Kennzeichnung:** Packstücke mit Etiketten, die Auftrag, Inhalt und Empfänger codieren,
3. **Zuordnung der Seriennummern** zu Auftrag und Kunde, durch Scannen, nicht von Hand,
4. **Versandpapiere:** Lieferschein, Frachtbrief, bei Akkus auch die Gefahrgutkennzeichnung, denn Lithium-Akkus sind Gefahrgut,
5. **Avis:** elektronische Lieferankündigung an den Händler mit Sendungsnummer (E·2),
6. **Transport:** eigene Touren oder Spediteure, mit Sendungsverfolgung.

**Transportmanagementsysteme** (TMS) planen Touren, wählen Spediteure, berechnen Frachtkosten und verfolgen Sendungen. Kunden erwarten Sendungsverfolgung in Echtzeit, wie sie es von Paketdiensten kennen. Das setzt voraus, dass Spediteure Statusmeldungen über Schnittstellen liefern.

## 2. Kundendienst

Der Kundendienst ist der Bereich, in dem sich zeigt, ob die Integration vorher funktioniert hat. Bei einem Garantiefall braucht er:

- **Auftragsdaten:** Wann wurde das Rad an welchen Händler geliefert?
- **Produktdaten:** Mit welcher Stückliste und welchem Bauteilstand wurde es gebaut (B·2)?
- **Seriennummern:** Welcher Akku, welcher Motor ist verbaut?
- **Servicehistorie:** Frühere Reparaturen, Softwarestände der Steuerung.
- **Ersatzteile:** Welche Teile passen, sind sie verfügbar?

**Service-Management-Systeme** verwalten Servicefälle, Garantieprüfung, Ersatzteillogistik und Techniker-Einsätze. Die Fälle selbst sind wertvolle Information für die Entwicklung: Häufen sich Defekte an einem Bauteil, ist das ein Signal für das Änderungswesen.

Zunehmend liefern Produkte selbst Daten. Ein vernetztes E-Bike meldet Fehlercodes, Akkuzustand und Ladezyklen. Daraus entstehen Dienste wie Ferndiagnose, Software-Updates über die Luftschnittstelle oder Hinweise an den Händler, dass ein Kunde zur Wartung sollte. Der **Data Act** (A·6) gibt Nutzern vernetzter Produkte seit September 2025 einen Anspruch auf Zugang zu den Daten, die ihr Produkt erzeugt, auch zur Weitergabe an Dritte wie unabhängige Werkstätten. Hersteller müssen das in Produkt und Systemen vorsehen.

## 3. Rückverfolgbarkeit

**Rückverfolgbarkeit** bedeutet, in beide Richtungen zu wissen, was wo verbaut ist:

- **vorwärts:** In welchen Rädern stecken Akkus der Zellcharge X, und an welche Händler und Kunden gingen sie?
- **rückwärts:** Aus welcher Charge, von welchem Lieferanten, mit welchen Prüfergebnissen stammen die Teile in Rad Y?

Technisch braucht das eine Kette von Kennungen:

```
Zellcharge (Lieferant) → Akku-Seriennummer → Rad-Seriennummer → Auftrag → Händler → (Endkunde)
```

Jede Verbindung muss an der Stelle erfasst werden, an der sie entsteht: beim Wareneingang (Charge), bei der Montage (Akku in Rad), beim Versand (Rad an Händler). Fehlt ein Glied, bricht die Kette. Im Ernstfall, einem Rückruf wegen Brandgefahr, entscheidet die Kette darüber, ob man 300 betroffene Räder gezielt zurückholt oder 30.000 vorsorglich.

## 4. Rückverfolgbarkeit als Pflicht

Was früher eine Qualitätsentscheidung war, wird zunehmend rechtlich gefordert:

- Die **EU-Batterieverordnung** (Verordnung (EU) 2023/1542) verlangt ab dem 18. Februar 2027 einen **digitalen Batteriepass** für Batterien leichter Verkehrsmittel wie E-Bikes, für Industriebatterien über 2 kWh und für Batterien von Elektrofahrzeugen. Er enthält Angaben zu Herkunft, Zusammensetzung, CO₂-Fußabdruck und Zustand, erreichbar über einen QR-Code (E·5).
- Die **Produktsicherheitsverordnung** (Verordnung (EU) 2023/988) verlangt, Produkte und ihre Lieferwege so zu kennzeichnen und zu dokumentieren, dass Rückrufe wirksam möglich sind.
- Der **Cyber Resilience Act** (A·11) verlangt von Herstellern vernetzter Produkte, Schwachstellen über den Lebenszyklus zu behandeln. Dafür muss man wissen, welche Softwarestände in welchen Produkten laufen.

## Velora

1. Velora speichert Akku-Seriennummern in einer separaten Datenbank, die nicht mit Aufträgen verbunden ist. Entwirf die Rückverfolgungskette für Velora. An welcher Stelle wird welche Verbindung erfasst, von wem und mit welchem Gerät?
2. Ein Zellhersteller meldet ein Problem mit einer Charge. Beschreibe, wie die Rückrufabfrage im Soll-Zustand abläuft und wie lange sie dauert, im Vergleich zu heute.
3. Welche Daten über ein Rad sollte Velora Händlern und unabhängigen Werkstätten bereitstellen, auch mit Blick auf den Data Act?

Erwartungshorizont: [Lösungshinweise zu B·7](../loesungshinweise.md#b7)

## Kontrollfragen

1. Was unterscheidet Vorwärts- und Rückwärtsverfolgung?
   <details><summary>Lösungshinweis</summary>Vorwärts: Wohin ist eine Charge gegangen? Rückwärts: Woraus besteht ein Produkt, und woher kommen seine Teile?</details>
2. Warum muss jede Verbindung dort erfasst werden, wo sie entsteht?
   <details><summary>Lösungshinweis</summary>Später lässt sie sich nicht zuverlässig rekonstruieren. Fehlt ein Glied, bricht die Kette.</details>
3. Ab wann braucht ein E-Bike-Akku einen Batteriepass?
   <details><summary>Lösungshinweis</summary>Ab dem 18. Februar 2027 für Batterien leichter Verkehrsmittel, die in der EU in Verkehr gebracht werden.</details>

## Literatur

- Verordnung (EU) 2023/1542 (Batterieverordnung), Art. 77. [eur-lex.europa.eu](https://eur-lex.europa.eu/eli/reg/2023/1542/oj)
- Verordnung (EU) 2023/988 (Produktsicherheitsverordnung). [eur-lex.europa.eu](https://eur-lex.europa.eu/eli/reg/2023/988/oj)
- Mertens, P. (2013). *Integrierte Informationsverarbeitung 1* (18. Aufl.), Kapitel Versand und Kundendienst. Springer Gabler.

[← B·6](06-fertigung-betriebsdaten-und-industrie-4-0.md) · [Übersicht](../README.md) · [Weiter: B·8 →](08-rechnungswesen-finanzen-und-personal.md)
