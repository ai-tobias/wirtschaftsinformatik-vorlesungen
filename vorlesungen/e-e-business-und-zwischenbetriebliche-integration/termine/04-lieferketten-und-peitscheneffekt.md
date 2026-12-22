# E·4 Lieferketten und Peitscheneffekt

> Vorlesung E · Termin 4 von 12

## Lernziele

- Du erklärst den Peitscheneffekt und seine vier Ursachen.
- Du kennst Formen geteilter Information und gemeinsamer Planung in Lieferketten.
- Du beurteilst, wie Transparenz und Resilienz in Lieferketten durch IT gestärkt werden.

## 1. Der Peitscheneffekt

In einer Lieferkette bestellt jede Stufe bei der vorigen: Endkunde beim Händler, Händler beim Hersteller, Hersteller beim Akkulieferanten, dieser beim Zellhersteller. Schwankt die Nachfrage der Endkunden nur leicht, schwanken die Bestellungen weiter oben in der Kette immer stärker. Lee, Padmanabhan und Whang (1997) haben diesen **Peitscheneffekt** (Bullwhip-Effekt) beschrieben und vier Ursachen benannt:

1. **Prognosen auf Basis der Bestellungen:** Jede Stufe sieht nur die Bestellungen der nächsten, nicht die echte Endnachfrage, und schlägt Sicherheitszuschläge auf.
2. **Bündelung von Bestellungen:** Wer monatlich bestellt, erzeugt Spitzen, wo die Nachfrage gleichmäßig ist.
3. **Preisschwankungen:** Aktionen und Rabatte führen zu Vorratskäufen und danach zu Einbrüchen.
4. **Rationierung bei Knappheit:** Wird knappe Ware anteilig zugeteilt, bestellen Kunden mehr, als sie brauchen, und stornieren später.

E-Bike-Branche und Pandemie lieferten ein Lehrbeispiel: Erst fehlten Räder und Teile, Händler bestellten weit über Bedarf, dann sank die Nachfrage, und die Lager waren übervoll. Viele Händler und Hersteller gerieten in wirtschaftliche Schwierigkeiten.

## 2. Ein Experiment

Das **Beer Game**, ein Planspiel des MIT aus den 1960er-Jahren, zeigt den Effekt eindrücklich: Vier Spieler steuern Einzelhandel, Großhandel, Verteiler und Brauerei, sehen nur ihre eigenen Bestellungen und Bestände und kommunizieren nicht. Eine einmalige kleine Nachfrageerhöhung beim Einzelhandel führt fast immer zu starken Schwankungen bis zur Brauerei. Das Spiel ist online frei verfügbar und eine gute Übung für diesen Termin.

## 3. Geteilte Information

Die wirksamste Gegenmaßnahme ist **geteilte Information**:

- **Abverkaufs- und Bestandsdaten:** Händler geben ihre tatsächlichen Verkäufe und Bestände an den Hersteller weiter. Der Hersteller plant auf der echten Nachfrage statt auf verzerrten Bestellungen.
- **Vendor Managed Inventory** (VMI): Der Lieferant überwacht die Bestände beim Kunden und füllt selbst auf. Das ist zwischenbetriebliche Funktionsintegration: Ein Teil der Disposition wandert über die Unternehmensgrenze.
- **Collaborative Planning, Forecasting and Replenishment** (CPFR): Partner erstellen Prognosen und Pläne gemeinsam und stimmen Abweichungen ab.
- **Konsignationslager:** Ware liegt beim Kunden, gehört aber dem Lieferanten, bis sie entnommen wird.

Technisch braucht das regelmäßigen, automatischen Datenaustausch (E·2), gemeinsame Kennungen und vor allem **Vertrauen**: Ein Händler, der seine Abverkäufe offenlegt, gibt Verhandlungsmacht preis. Gute Verträge regeln, wofür die Daten verwendet werden dürfen.

## 4. Transparenz und Resilienz

Nach Pandemie, Chipkrise und gesperrten Seewegen wollen Unternehmen wissen, was in ihrer Lieferkette passiert, auch jenseits der direkten Lieferanten:

- **Transparenz über mehrere Stufen:** Wer liefert meinen Lieferanten? Wo sitzen kritische Vorlieferanten, etwa Zellhersteller für Akkus?
- **Frühwarnung:** Ereignisse wie Streiks, Naturkatastrophen oder Insolvenzen werden automatisch mit der eigenen Lieferantenliste abgeglichen. KI-gestützte Dienste werten dafür Nachrichten und Datenquellen aus.
- **Szenarioplanung:** Was passiert, wenn ein Lieferant vier Wochen ausfällt (B·5)?
- **Rechtliche Sorgfaltspflichten:** Das Lieferkettensorgfaltspflichtengesetz und die europäische Lieferketten-Richtlinie verlangen, menschenrechtliche und ökologische Risiken in der Lieferkette zu kennen. Die EU hat Anwendungsbereich und Fristen der Richtlinie 2025 im Omnibus-Verfahren deutlich verändert; ob und wann ein Unternehmen betroffen ist, muss aktuell geprüft werden.

Datenräume (E·1) bieten hier einen Weg, Informationen über mehrere Stufen zu teilen, ohne dass jeder seine Daten an einer zentralen Stelle abgeben muss.

## 5. Planung über die Firmengrenze

Moderne Planungssysteme (B·5) bilden nicht nur das eigene Unternehmen ab, sondern das Netz aus Lieferanten, Werken, Lagern und Kunden. Sie erlauben es, Bedarf und Kapazität über mehrere Stufen abzustimmen und bei Störungen schnell neu zu planen. Der Engpass ist selten die Technik, sondern die Bereitschaft der Partner, Daten zu teilen, und die Qualität dieser Daten.

## Velora

1. Velora hatte in der Pandemie Lieferengpässe, danach volle Lager. Erkläre den Verlauf mit den vier Ursachen des Peitscheneffekts.
2. Entwirf ein Programm, mit dem die 50 größten Händler ihre Abverkäufe und Bestände wöchentlich an Velora übermitteln. Was bieten wir ihnen dafür? Was regelt der Vertrag?
3. Welche Informationen über Vorlieferanten braucht Velora für Akkus, um ein Ausfallrisiko früh zu erkennen?

Erwartungshorizont: [Lösungshinweise zu E·4](../loesungshinweise.md#e4)

## Kontrollfragen

1. Welche vier Ursachen des Peitscheneffekts nennen Lee, Padmanabhan und Whang?
   <details><summary>Lösungshinweis</summary>Prognosen auf Basis der Bestellungen, Bündelung von Bestellungen, Preisschwankungen und Rationierung bei Knappheit.</details>
2. Was ist Vendor Managed Inventory?
   <details><summary>Lösungshinweis</summary>Der Lieferant überwacht die Bestände beim Kunden und füllt sie selbstständig auf.</details>
3. Warum ist Vertrauen eine Voraussetzung geteilter Information?
   <details><summary>Lösungshinweis</summary>Wer Abverkäufe und Bestände offenlegt, gibt Verhandlungsmacht preis. Ohne Vertrauen und vertragliche Regeln zur Verwendung teilen Partner keine Daten.</details>

## Literatur

- Lee, H. L., Padmanabhan, V. & Whang, S. (1997). Information Distortion in a Supply Chain: The Bullwhip Effect. *Management Science*, 43(4), 546–558.
- Sterman, J. D. (1989). Modeling Managerial Behavior: Misperceptions of Feedback in a Dynamic Decision Making Experiment. *Management Science*, 35(3), 321–339.
- Stadtler, H., Kilger, C. & Meyr, H. (Hrsg.) (2015). *Supply Chain Management and Advanced Planning* (5. Aufl.). Springer.

[← E·3](03-e-rechnung.md) · [Übersicht](../README.md) · [Weiter: E·5 →](05-batteriepass-und-digitaler-produktpass.md)
