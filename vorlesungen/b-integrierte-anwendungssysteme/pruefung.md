# Probeklausur · B · Integrierte Anwendungssysteme

90 Minuten, 100 Punkte, Taschenrechner erlaubt. Die Klausur prüft Verständnis und Übertragung auf einen neuen Fall. Der Erwartungshorizont steht am Ende; lies ihn erst nach deinem Versuch.

## Fall: Brandt Sitzsysteme GmbH

> Brandt ist erfunden. Der Zulieferer fertigt mit 520 Beschäftigten Sitze für Busse und Bahnen in Einzel- und Kleinserien. Kunden bestellen Varianten mit eigenen Stoffen und Farben. Liefertermine werden oft überschritten, weil Stoffe fehlen. Die Fertigung meldet Rückmeldungen am Schichtende auf Papier.

## Teil 1: Grundlagen (30 Punkte)

1. Erkläre den Unterschied zwischen Brutto- und Nettobedarf und nenne die Daten, die die Bedarfsermittlung braucht. (8 P.)
2. Was ist eine Verfügbarkeitsprüfung, und welche Daten muss sie für Brandt verbinden? (8 P.)
3. Erkläre Clean Core und warum es für Cloud-ERP wichtig ist. (6 P.)
4. Nenne vier Kennzahlen für die Fertigung und ihre Datenquelle. (8 P.)

## Teil 2: Rechnen und Anwenden (45 Punkte)

5. Für einen Stoff gilt: Verbrauch 400 m pro Woche, Wiederbeschaffungszeit 5 Wochen, Sicherheitsbestand 600 m. Berechne den Meldebestand. (5 P.)
6. Für KW 20 sind 80 Sitze geplant, je Sitz 2,5 m Stoff. Lager 90 m, Zugang in KW 18: 50 m, Sicherheitsbestand 20 m, Vorlauf zwei Wochen. Berechne den Nettobedarf und den Bereitstellungstermin. (10 P.)
7. Die Polsterei hatte 16 h geplante Zeit, 1,5 h Stillstand, geplant 12 Sitze/h, erreicht 11 Sitze/h, 5 % Nacharbeit. Berechne die OEE. (10 P.)
8. Entwirf die Rückmeldung aus der Fertigung (BDE): Welche Daten, wann, wohin? Welche Probleme aus dem Fall löst sie? (20 P.)

## Teil 3: Urteil (25 Punkte)

9. Brandt will ein Standard-ERP einführen, die Fertigung besteht aber auf ihrem eigenen Variantensystem. Beurteile, was in den ERP-Kern gehört und was eigenständig bleiben sollte, und wie beides verbunden wird. (25 P.)

---

## Erwartungshorizont

1. Brutto: gesamter Bedarf aus Primärbedarf und Stückliste. Netto: Brutto minus verfügbarer Bestand und Zugänge, plus Sicherheitsbestand. Daten: Primärbedarf, Stücklisten, Bestände, offene Bestellungen, Vorlaufzeiten.
2. Prüfung, ob und wann ein Auftrag lieferbar ist. Verbindet Bestände, Zugänge, Reservierungen, Kapazität und Wiederbeschaffungszeit der Stoffe.
3. Kern unverändert lassen, Erweiterungen über Schnittstellen und Erweiterungsplattformen; sonst scheitern die Updates des Anbieters.
4. Etwa OEE (BDE), Durchlaufzeit (BDE, ERP), Liefertreue (ERP), Ausschussquote (Qualitätssicherung). 2 P. je Kennzahl mit Quelle.
5. 400 × 5 + 600 = **2.600 m**.
6. Brutto 80 × 2,5 = 200 m. Verfügbar 90 + 50 − 20 = 120 m. Netto **80 m**, bereitzustellen in **KW 18**.
7. Verfügbarkeit 14,5 / 16 = 90,6 %, Leistung 11 / 12 = 91,7 %, Qualität 95 %. **OEE ≈ 78,9 %**.
8. Auftrag, Arbeitsgang, Start und Ende, Menge, Ausschuss, Stillstandsgründe, verbrauchtes Material mit Charge; sofort an ERP und Kennzahlensystem. Löst: verspätete Rückmeldungen, unbekannter Fortschritt, fehlende Daten für Termine und Nachkalkulation.
9. Kern: Finanzen, Einkauf, Lager, Aufträge, Planung. Eigenständig darf bleiben, was Brandt unterscheidet (Variantenkonfiguration), wenn es über eine definierte Schnittstelle Stücklisten und Preise liefert. Spitzenbewertung für Clean Core, klare Datenhoheit und eine Begründung über Unterscheidungskraft gegenüber Wettbewerbern.
