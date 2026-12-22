# B·2 Forschung, Entwicklung und Produktdaten

> Vorlesung B · Termin 2 von 12

## Lernziele

- Du kennst die Anwendungssysteme der Produktentwicklung: CAD, PDM und PLM.
- Du erklärst, was eine Stückliste ist und warum es mehrere Sichten auf sie gibt.
- Du kennst Variantenmanagement und Änderungswesen als Integrationsaufgaben.

## 1. Wo Produktdaten entstehen

In der Entwicklung entsteht das Produkt zunächst als Information: Zeichnungen, 3D-Modelle, Berechnungen, Stücklisten, Prüfvorschriften. Fast alles, was später in Produktion, Einkauf, Kalkulation und Kundendienst gebraucht wird, hat hier seinen Ursprung. Fehler in Produktdaten wirken deshalb besonders weit. Eine falsche Schraube in der Stückliste wird bestellt, montiert, berechnet und im Ersatzteilkatalog angeboten.

Typische Systeme:

- **CAD** (Computer-Aided Design): 3D-Konstruktion von Teilen und Baugruppen,
- **CAE** (Computer-Aided Engineering): Simulation von Festigkeit, Wärme, Strömung,
- **PDM** (Produktdatenmanagement): Verwaltung von Dokumenten, Versionen und Freigaben,
- **PLM** (Product Lifecycle Management): die Produktdaten über den ganzen Lebenszyklus, von der Idee bis zur Entsorgung.

## 2. Stücklisten

Die **Stückliste** beschreibt, woraus ein Produkt besteht. Ein E-Bike besteht etwa aus Rahmen, Antriebseinheit (Motor, Akku, Steuerung), Laufrädern, Bremsen und Anbauteilen, die selbst wieder aus Teilen bestehen. Formen:

- **Strukturstückliste:** zeigt die ganze Hierarchie über alle Ebenen,
- **Baukastenstückliste:** zeigt je Baugruppe nur die direkt enthaltenen Teile,
- **Mengenübersichtsstückliste:** listet alle Teile mit Gesamtmenge, ohne Struktur.

Verschiedene Bereiche sehen das Produkt verschieden. Die **Konstruktionsstückliste** (engineering bill of materials) folgt der Funktion. Die **Fertigungsstückliste** (manufacturing bill of materials) folgt der Montagereihenfolge und enthält auch Hilfsstoffe. Die **Servicestückliste** zeigt austauschbare Teile. Sie konsistent zu halten, ist eine zentrale Integrationsaufgabe zwischen PLM und ERP.

## 3. Varianten

Velora bietet Modelle in Rahmengrößen, Farben, Akkukapazitäten und Ausstattungen an. Wenige Merkmale ergeben schnell Tausende Kombinationen. Für jede Kombination eine eigene Stückliste zu pflegen, ist unmöglich. Stattdessen arbeitet man mit **Variantenstücklisten** und **Konfigurationsregeln**: Eine Stückliste enthält alle möglichen Teile, Regeln wählen je nach Merkmalen aus („Akku 750 Wh nur mit Rahmen ab Größe M“). Ein **Produktkonfigurator** prüft im Vertrieb, ob eine Kombination gültig ist, und erzeugt daraus die konkrete Stückliste.

## 4. Änderungswesen

Produkte ändern sich laufend: ein neuer Lieferant für die Bremse, ein verstärktes Bauteil nach Rückmeldungen aus dem Kundendienst. Ein geordnetes **Änderungswesen** legt fest:

- wer eine Änderung beantragt, bewertet und freigibt,
- ab wann sie gilt, nach Datum oder Seriennummer,
- was mit vorhandenen Beständen und laufenden Aufträgen passiert,
- welche Dokumente angepasst werden müssen.

Ohne geordnetes Änderungswesen weiß später niemand, welches Rad mit welchem Bauteilstand gebaut wurde, und Rückrufe werden teuer (B·7).

## 5. Digitaler Zwilling, Produktpass und KI in der Entwicklung

- **Digitaler Zwilling.** Ein durchgängiges digitales Abbild des Produkts, das Konstruktionsdaten mit Daten aus Produktion und Nutzung verbindet. Für Velora hieße das: Zu jeder Seriennummer ist bekannt, mit welchem Bauteilstand gebaut wurde und wie das Rad genutzt wird.
- **Digitaler Produktpass.** Die EU-Ökodesign-Verordnung (Verordnung (EU) 2024/1781) führt schrittweise digitale Produktpässe für Produktgruppen ein. Für Batterien kommt der Batteriepass schon ab Februar 2027 (E·5). Daten über Materialien, Herkunft, Reparierbarkeit und CO₂-Fußabdruck werden damit zur Pflicht und müssen in PLM gepflegt werden.
- **Generatives Design und KI.** Software schlägt Bauteilformen vor, die bei gleicher Festigkeit leichter sind. Sprachmodelle helfen, in großen Beständen von Dokumenten und Normen das Richtige zu finden.
- **Cloud-PLM.** PLM wird zunehmend als Cloud-Dienst angeboten, was die Zusammenarbeit mit externen Entwicklungspartnern und Lieferanten erleichtert.

## Velora

1. Skizziere die Strukturstückliste eines Velora-E-Bikes über drei Ebenen.
2. Velora wechselt den Akkulieferanten. Welche Schritte muss das Änderungswesen durchlaufen? Was muss mit den Seriennummern passieren?
3. Welche Daten aus PLM braucht der künftige Batteriepass?

Erwartungshorizont: [Lösungshinweise zu B·2](../loesungshinweise.md#b2)

## Kontrollfragen

1. Warum gibt es verschiedene Stücklisten für dasselbe Produkt?
   <details><summary>Lösungshinweis</summary>Weil Konstruktion, Fertigung und Service das Produkt unterschiedlich gliedern: nach Funktion, Montagereihenfolge oder austauschbaren Teilen.</details>
2. Wie geht man mit Tausenden Produktvarianten um?
   <details><summary>Lösungshinweis</summary>Mit Variantenstücklisten und Konfigurationsregeln statt einzelner Stücklisten je Variante, geprüft durch einen Produktkonfigurator.</details>
3. Was legt ein Änderungswesen fest?
   <details><summary>Lösungshinweis</summary>Antrag, Bewertung, Freigabe, Gültigkeit nach Datum oder Seriennummer, Umgang mit Beständen und Aufträgen, anzupassende Dokumente.</details>

## Literatur

- Eigner, M. & Stelzer, R. (2009). *Product Lifecycle Management: Ein Leitfaden für Product Development und Life Cycle Management* (2. Aufl.). Springer.
- Mertens, P. (2013). *Integrierte Informationsverarbeitung 1* (18. Aufl.), Kapitel Forschung und Entwicklung. Springer Gabler.
- Verordnung (EU) 2024/1781 (Ökodesign-Verordnung). [eur-lex.europa.eu](https://eur-lex.europa.eu/eli/reg/2024/1781/oj)

[← B·1](01-integrierte-informationsverarbeitung-im-industriebetrieb.md) · [Übersicht](../README.md) · [Weiter: B·3 →](03-vertrieb-crm-und-verfuegbarkeitspruefung.md)
