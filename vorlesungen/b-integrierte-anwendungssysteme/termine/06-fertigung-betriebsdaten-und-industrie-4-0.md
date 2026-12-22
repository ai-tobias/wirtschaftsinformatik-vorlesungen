# B·6 Fertigung, Betriebsdaten und Industrie 4.0

> Vorlesung B · Termin 6 von 12

## Lernziele

- Du kennst die Aufgaben der Fertigungssteuerung und der Betriebsdatenerfassung.
- Du ordnest ERP, MES und Maschinensteuerung in die Automatisierungspyramide ein und weißt, warum sie sich auflöst.
- Du erklärst Kennzahlen wie die Gesamtanlageneffektivität und die Bausteine von Industrie 4.0.

## 1. Von der Planung in die Werkstatt

Die Produktionsplanung (B·5) erzeugt Fertigungsaufträge. Die **Fertigungssteuerung** sorgt dafür, dass sie in der Werkstatt ausgeführt werden:

- **Auftragsfreigabe:** Ein Auftrag wird erst freigegeben, wenn Material und Kapazität verfügbar sind. Zu frühe Freigabe verstopft die Werkstatt.
- **Reihenfolgeplanung:** Welcher Auftrag läuft als Nächstes an welchem Arbeitsplatz? Regeln wie „frühester Liefertermin zuerst“ oder „kürzeste Bearbeitungszeit zuerst“ wirken sich unterschiedlich auf Termintreue und Durchlaufzeit aus.
- **Materialbereitstellung:** Teile kommen rechtzeitig an den Arbeitsplatz, etwa per Kanban oder aus dem Lager.
- **Überwachung:** Wo steht jeder Auftrag? Wo gibt es Störungen?

## 2. Betriebsdatenerfassung

Ohne Rückmeldung aus der Werkstatt plant das System im Blindflug. Die **Betriebsdatenerfassung** (BDE) erfasst:

- **Auftragsdaten:** Arbeitsgang begonnen und beendet, gefertigte Menge, Ausschuss,
- **Maschinendaten:** Laufzeit, Stillstände mit Grund, Störungen,
- **Personaldaten:** Anwesenheit und Arbeitszeit je Auftrag,
- **Qualitätsdaten:** Prüfergebnisse, Messwerte, Fehlerarten.

Diese Daten fließen in Planung (tatsächlicher Fortschritt), Kostenrechnung (tatsächliche Verbräuche und Zeiten), Lohn (Zeiten) und Qualitätsmanagement. Je automatischer erfasst wird, über Scanner, Maschinensignale oder Sensoren, desto genauer und aktueller sind sie.

## 3. ERP, MES und Maschine

Die klassische **Automatisierungspyramide** ordnet die Systeme in Ebenen:

| Ebene | System | Zeithorizont |
|---|---|---|
| Unternehmen | ERP: Aufträge, Material, Kosten | Tage bis Monate |
| Betrieb | MES (Manufacturing Execution System): Feinplanung, BDE, Qualität, Rückverfolgung | Minuten bis Stunden |
| Prozessführung | Leitsysteme, Visualisierung | Sekunden |
| Steuerung | speicherprogrammierbare Steuerungen | Millisekunden |
| Feld | Sensoren, Aktoren | Millisekunden |

Das **MES** schließt die Lücke zwischen ERP und Maschine. Es kennt den aktuellen Zustand jedes Auftrags und jeder Maschine und gibt verdichtete Daten nach oben weiter.

Die Pyramide löst sich zunehmend auf. Maschinen und Sensoren liefern ihre Daten über standardisierte Schnittstellen wie OPC UA direkt an Plattformen, auf die alle Ebenen zugreifen. Statt strenger Schichten entsteht ein Netz, in dem Daten einmal erfasst und überall genutzt werden, also das Integrationsprinzip aus A·3, angewandt auf die Fabrik.

## 4. Gesamtanlageneffektivität

Die **Gesamtanlageneffektivität** (Overall Equipment Effectiveness, OEE) misst, wie gut eine Anlage genutzt wird:

> OEE = Verfügbarkeit × Leistung × Qualität

- **Verfügbarkeit:** Anteil der geplanten Zeit, in der die Anlage läuft,
- **Leistung:** tatsächliche gegenüber möglicher Geschwindigkeit,
- **Qualität:** Anteil guter Teile.

Eine Lackieranlage mit 90 % Verfügbarkeit, 85 % Leistung und 97 % Qualität kommt auf 0,9 × 0,85 × 0,97 ≈ 74 % OEE. Die Kennzahl zeigt, wo die Verluste liegen. Sie ist nur so gut wie die Betriebsdaten, auf denen sie beruht.

## 5. Industrie 4.0

Unter **Industrie 4.0** versteht man die durchgängige Vernetzung von Maschinen, Produkten und Systemen. Bausteine:

- **Vernetzte Maschinen und Sensoren** (Industrial Internet of Things), die laufend Zustandsdaten liefern,
- **Verwaltungsschale** (Asset Administration Shell): ein standardisiertes digitales Abbild jeder Anlage und Komponente mit ihren Daten und Schnittstellen,
- **vorausschauende Instandhaltung:** Modelle erkennen aus Vibration, Temperatur oder Stromaufnahme, dass ein Bauteil bald ausfällt, und planen die Wartung, bevor es passiert,
- **Bildverarbeitung in der Qualitätsprüfung:** Kameras und KI-Modelle erkennen Lackfehler oder fehlende Schrauben zuverlässiger als das Auge bei Schichtende,
- **Assistenzsysteme für Werker:** digitale Arbeitsanweisungen je Variante, KI-Assistenten, die Fragen zu Störungen anhand von Handbüchern und früheren Fällen beantworten.

Für die Wirtschaftsinformatik ist entscheidend, dass Industrie 4.0 vor allem eine **Integrationsaufgabe** ist. Sensordaten allein erzeugen keinen Nutzen. Er entsteht, wenn sie mit Aufträgen, Seriennummern und Qualitätsdaten verbunden werden. Viele Projekte scheitern nicht an der Technik, sondern an fehlenden Stammdaten und unklaren Zielen. Mit dem Netz wächst außerdem die Angriffsfläche: Produktionsanlagen, die früher isoliert waren, brauchen jetzt Sicherheitskonzepte (A·11, C·9).

## Velora

1. Velora meldet Montagefortschritt heute per Strichliste am Schichtende. Welche Daten sollte eine BDE an den Montagelinien erfassen, und wohin sollen sie fließen?
2. Berechne die OEE der Lackiererei: geplante Zeit 16 h, Stillstand 2 h, geplante Leistung 60 Rahmen/h, tatsächlich 3 Rahmen/h weniger, 4 % Nacharbeit.
3. Welche Industrie-4.0-Anwendung würde bei Velora den größten Nutzen stiften? Begründe mit den Zielen der Geschäftsführung.

Erwartungshorizont: [Lösungshinweise zu B·6](../loesungshinweise.md#b6)

## Kontrollfragen

1. Was ist die Aufgabe eines MES?
   <details><summary>Lösungshinweis</summary>Es verbindet ERP und Maschinenebene: Feinplanung, Betriebsdatenerfassung, Qualität und Rückverfolgung in kurzen Zeithorizonten.</details>
2. OEE der Lackiererei aus der Velora-Aufgabe?
   <details><summary>Lösungshinweis</summary>Verfügbarkeit 14/16 = 0,875; Leistung 57/60 = 0,95; Qualität 0,96. OEE ≈ 0,875 × 0,95 × 0,96 ≈ 0,80, also rund 80 %.</details>
3. Warum ist Industrie 4.0 vor allem eine Integrationsaufgabe?
   <details><summary>Lösungshinweis</summary>Der Nutzen entsteht erst, wenn Sensor- und Maschinendaten mit Aufträgen, Seriennummern und Qualitätsdaten verbunden werden.</details>

## Literatur

- Kagermann, H., Wahlster, W. & Helbig, J. (2013). *Umsetzungsempfehlungen für das Zukunftsprojekt Industrie 4.0*. acatech.
- Plattform Industrie 4.0. *Verwaltungsschale*. [plattform-i40.de](https://www.plattform-i40.de)
- Mertens, P. (2013). *Integrierte Informationsverarbeitung 1* (18. Aufl.), Kapitel Produktion. Springer Gabler.

[← B·5](05-produktionsplanung.md) · [Übersicht](../README.md) · [Weiter: B·7 →](07-versand-kundendienst-und-rueckverfolgbarkeit.md)
