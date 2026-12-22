# D·6 IT-Controlling

> Vorlesung D · Termin 6 von 12

## Lernziele

- Du kennst die Aufgaben des IT-Controllings über den Lebenszyklus von Projekten und Systemen.
- Du erklärst Verfahren der IT-Kostenverrechnung und ihre Steuerungswirkung.
- Du kennst Kennzahlen für IT und das Kostenmanagement von Cloud-Diensten (FinOps).

## 1. Aufgaben

IT-Controlling unterstützt die Steuerung der IT mit Planung, Information und Kontrolle. Es beantwortet: Was kostet die IT? Wofür wird das Geld ausgegeben? Bringen Projekte, was versprochen wurde? Es arbeitet auf mehreren Ebenen:

- **Portfolio-Controlling:** Welche Vorhaben werden gestartet, fortgeführt, gestoppt (D·2)?
- **Projekt-Controlling:** Laufen Projekte nach Plan bei Kosten, Terminen und Ergebnissen?
- **Produkt- und Service-Controlling:** Was kostet der laufende Betrieb je Anwendung oder Dienst, und wie gut ist er?
- **Infrastruktur-Controlling:** Auslastung, Kapazität, Verträge.

## 2. IT-Kosten verstehen

Ein Unternehmen sollte seine IT-Kosten in drei Sichten kennen:

- **nach Kostenarten:** Personal, externe Dienstleister, Lizenzen und Abonnements, Hardware, Cloud, Kommunikation,
- **nach Leistungen:** Was kostet der Arbeitsplatz je Person? Das ERP-System je Jahr? Der Webshop je Bestellung?
- **nach Wirkung:** Wie viel geht in den Betrieb des Bestehenden, wie viel in Veränderung? Viele Unternehmen geben den größten Teil ihres IT-Budgets für den Betrieb aus. Ein steigender Anteil an „Laufen lassen“ ist ein Warnsignal für technische Schulden.

Vergleiche mit anderen Unternehmen (Benchmarks), etwa IT-Kosten als Anteil am Umsatz, sind nur eingeschränkt aussagekräftig. Ein Unternehmen mit digitalem Geschäftsmodell gibt bewusst mehr aus als eines mit einfacher Fertigung. Aussagekräftiger ist die Entwicklung im eigenen Unternehmen über die Zeit.

## 3. Kostenverrechnung

Wer bezahlt die IT? Verrechnungsverfahren verteilen IT-Kosten auf die Fachbereiche:

| Verfahren | Funktionsweise | Steuerungswirkung |
|---|---|---|
| **Keine Verrechnung** | IT ist Gemeinkosten | einfach; Fachbereiche fordern ohne Kostenbewusstsein |
| **Umlage** | Verteilung nach Schlüssel, etwa Mitarbeiterzahl | einfach; wenig Bezug zur tatsächlichen Nutzung |
| **Leistungsverrechnung** | Preise je Leistung, etwa je Arbeitsplatz oder Nutzer | Kostenbewusstsein; Aufwand für Messung und Preisbildung |
| **Nutzungsabhängig** | nach tatsächlichem Verbrauch, etwa Cloud-Kosten je Abteilung | genaue Zurechnung; schwankende Kosten |

Verrechnung soll Verhalten steuern, nicht nur Kosten verteilen. Wer eine Anwendung bestellt, soll ihre laufenden Kosten sehen. Sie darf aber nicht dazu führen, dass Fachbereiche sinnvolle gemeinsame Dienste meiden und lieber eigene Schatten-IT aufbauen.

## 4. Projekte und Nutzen nachhalten

Ein häufiger Mangel: Vor der Investition wird ein Nutzen versprochen, danach prüft niemand, ob er eintritt. Ein wirksames IT-Controlling verlangt:

- einen **Business Case** mit Wirkungsketten und messbaren Kennzahlen (D·4, D·5) vor dem Start,
- **Meilensteine mit Abbruchkriterien:** Unter welchen Bedingungen wird das Projekt gestoppt?
- eine **Nachbetrachtung** sechs bis zwölf Monate nach der Einführung: Sind die erwarteten Effekte eingetreten? Wenn nicht, warum?
- eine **verantwortliche Person im Fachbereich** für den Nutzen, nicht nur in der IT für das System.

## 5. Kennzahlen für die IT

Eine kleine Auswahl, gegliedert nach den Perspektiven einer Balanced Scorecard (B·10):

- **Finanzen:** IT-Kosten je Arbeitsplatz, Anteil Betrieb gegenüber Veränderung, Abweichung vom Budget,
- **Kunden (Fachbereiche):** Zufriedenheit, Anteil der Vorhaben mit erreichtem Nutzen, Verfügbarkeit der wichtigsten Dienste,
- **Prozesse:** Durchlaufzeit von Anforderungen, die DORA-Kennzahlen der Auslieferung (C·10), Zeit bis zur Behebung von Sicherheitslücken,
- **Lernen und Entwicklung:** Weiterbildungstage, Anteil unbesetzter Stellen, Abhängigkeit von einzelnen Wissensträgern.

## 6. FinOps

Cloud-Dienste verschieben IT-Kosten von festen Investitionen zu laufenden, nutzungsabhängigen Ausgaben. Jede Entwicklerin kann mit wenigen Klicks Kosten auslösen. **FinOps** ist die Disziplin, die Technik, Finanzen und Fachbereiche zusammenbringt, um Cloud-Kosten sichtbar, verantwortet und optimiert zu halten. Kernpraktiken nach der FinOps Foundation:

- **Sichtbarkeit:** Jede Ressource ist mit Kostenstelle, Produkt und Verantwortlichem gekennzeichnet,
- **Zuordnung:** Kosten werden Produkten und Teams zugerechnet und regelmäßig besprochen,
- **Optimierung:** ungenutzte Ressourcen abschalten, Größen anpassen, Rabatte für zugesagte Nutzung nutzen,
- **Kosten je Geschäftseinheit:** etwa Cloud-Kosten je Bestellung. Steigt die Zahl der Bestellungen, dürfen die Gesamtkosten steigen, die Kosten je Bestellung sollten es nicht.

Für KI-Anwendungen gilt dasselbe in verschärfter Form: Kosten je Anfrage hängen von Modellgröße und Textmenge ab und können sich bei wachsender Nutzung schnell vervielfachen. Kosten je erledigtem Vorgang gehören in jede Bewertung eines KI-Ablaufs.

## Velora

1. Gliedere ein plausibles IT-Budget von Velora nach Kostenarten und nach Betrieb gegenüber Veränderung. Welche Größenordnungen erwartest du?
2. Welches Verrechnungsverfahren empfiehlst du Velora? Begründe mit der gewünschten Steuerungswirkung.
3. Lege für das neue Händlerportal fünf Kennzahlen fest, mit denen die Nachbetrachtung nach einem Jahr arbeitet.

Erwartungshorizont: [Lösungshinweise zu D·6](../loesungshinweise.md#d6)

## Kontrollfragen

1. Warum ist ein steigender Anteil der Betriebskosten ein Warnsignal?
   <details><summary>Lösungshinweis</summary>Er zeigt, dass immer mehr Mittel in den Erhalt des Bestehenden fließen, oft wegen technischer Schulden, und weniger für Veränderungen bleibt.</details>
2. Welche Gefahr hat eine strenge Leistungsverrechnung?
   <details><summary>Lösungshinweis</summary>Fachbereiche meiden gemeinsame Dienste, um Kosten zu sparen, und bauen Schatten-IT auf.</details>
3. Was ist eine sinnvolle FinOps-Kennzahl für einen Webshop?
   <details><summary>Lösungshinweis</summary>Cloud-Kosten je Bestellung, weil sie Kosten ins Verhältnis zum Geschäftserfolg setzt.</details>

## Literatur

- Gadatsch, A. (2020). *IT-Controlling: Von der IT-Kosten- und Leistungsverrechnung zum Smart-Controlling* (2. Aufl.). Springer Vieweg.
- FinOps Foundation. *FinOps Framework*. [finops.org](https://www.finops.org/framework/)
- Krcmar, H. (2015). *Informationsmanagement* (6. Aufl.), Kapitel zum IT-Controlling. Springer Gabler.

[← D·5](05-wirtschaftlichkeitsrechnung.md) · [Übersicht](../README.md) · [Weiter: D·7 →](07-projekte-und-vorgehensmodelle.md)
