# D·5 Wirtschaftlichkeitsrechnung

> Vorlesung D · Termin 5 von 12

## Lernziele

- Du berechnest Kapitalwert und Amortisationsdauer einer IT-Investition.
- Du stellst die Gesamtkosten der Nutzung (TCO) vollständig auf.
- Du ergänzt monetäre Verfahren um eine Nutzwertanalyse und gehst mit Unsicherheit um.

## 1. Warum rechnen?

IT-Investitionen konkurrieren mit anderen Verwendungen des Kapitals: einer neuen Montagelinie, Marketing, Schuldentilgung. Eine Wirtschaftlichkeitsrechnung macht sie vergleichbar. Sie ersetzt keine Entscheidung, sie macht die Annahmen sichtbar, auf denen eine Entscheidung beruht. Die Nutzeffekte aus D·4 sind ihr Rohstoff.

## 2. Kapitalwert

Der **Kapitalwert** (Net Present Value) zinst alle künftigen Ein- und Auszahlungen auf heute ab:

> Kapitalwert = −Anschaffung + Σ (Überschuss im Jahr t) / (1 + i)ᵗ

mit dem Kalkulationszinssatz i, der die Kapitalkosten oder die geforderte Mindestrendite widerspiegelt. Ist der Kapitalwert positiv, lohnt sich die Investition bei diesem Zinssatz.

Ein Beispiel: Ein Händlerportal kostet 300.000 € in der Einführung und spart danach fünf Jahre lang je 90.000 € (weniger Innendienstaufwand, weniger Fehler). Der Betrieb kostet 20.000 € im Jahr. Zinssatz 8 %.

| Jahr | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Überschuss (T€) | −300 | 70 | 70 | 70 | 70 | 70 |
| Abzinsungsfaktor | 1,000 | 0,926 | 0,857 | 0,794 | 0,735 | 0,681 |
| Barwert (T€) | −300 | 64,8 | 60,0 | 55,6 | 51,5 | 47,7 |

Kapitalwert ≈ −300 + 279,6 = **−20,4 T€**. Bei diesen Annahmen lohnt sich das Portal knapp nicht. Kommen Umsatzeffekte hinzu oder läuft das Portal sieben statt fünf Jahre, kippt das Ergebnis ins Positive. Die Rechnung zeigt also vor allem, **an welchen Annahmen die Entscheidung hängt**.

Die **Amortisationsdauer** gibt an, nach wie vielen Jahren die Anschaffung zurückgeflossen ist. Sie ist anschaulich, ignoriert aber alles danach und ist deshalb nur ein ergänzendes Risikomaß.

## 3. Gesamtkosten der Nutzung

Die **Total Cost of Ownership** (TCO) erfasst alle Kosten über die Lebensdauer, nicht nur den Kaufpreis:

| Kategorie | Beispiele |
|---|---|
| **Einmalig** | Lizenzen oder Einrichtungsgebühr, Beratung, eigene Projektzeit, Datenmigration, Schulung, Schnittstellen |
| **Laufend** | Abonnement oder Wartung, Betrieb und Hosting, Support, Weiterentwicklung, Updates und Tests nach Updates |
| **Versteckt** | Arbeitszeit der Fachbereiche, Produktivitätsverlust während der Einführung, Ausfälle, Sicherheitsaufwand |
| **Am Ende** | Ausstieg, Datenexport, Parallelbetrieb, Archivierung |

Typisch ist, dass die eigene Arbeitszeit der Fachbereiche und die Kosten nach Updates unterschätzt werden. Bei Cloud-Diensten kommen nutzungsabhängige Kosten hinzu, die mit dem Erfolg wachsen. Bei KI-Diensten sind das Kosten je verarbeiteter Texteinheit, die bei hoher Nutzung erheblich werden können. Eine TCO-Rechnung sollte deshalb mit Mengengerüsten rechnen: Wie viele Nutzer, Aufträge, Abfragen in drei Jahren?

## 4. Nutzwertanalyse

Nicht alles lässt sich in Geld ausdrücken: Abhängigkeit vom Anbieter, Zukunftsfähigkeit, Bedienbarkeit, Datenhoheit. Die **Nutzwertanalyse** bewertet Alternativen nach gewichteten Kriterien:

| Kriterium | Gewicht | ERP A (Punkte 1–5) | gewichtet | ERP B | gewichtet |
|---|---|---|---|---|---|
| Abdeckung der Szenarien | 30 % | 4 | 1,20 | 5 | 1,50 |
| Gesamtkosten 7 Jahre | 25 % | 4 | 1,00 | 2 | 0,50 |
| Integrationsfähigkeit (APIs, Ereignisse) | 20 % | 3 | 0,60 | 4 | 0,80 |
| Ausstiegsfähigkeit und Datenhoheit | 15 % | 4 | 0,60 | 2 | 0,30 |
| Bedienbarkeit | 10 % | 3 | 0,30 | 4 | 0,40 |
| **Summe** | 100 % | | **3,70** | | **3,50** |

Regeln für eine ehrliche Nutzwertanalyse: Kriterien und Gewichte **vor** den Angeboten festlegen; Punkte mit nachvollziehbaren Belegen begründen; prüfen, wie empfindlich das Ergebnis auf andere Gewichte reagiert. Liegen zwei Alternativen so eng beieinander wie hier, entscheidet die Analyse nicht, sondern zeigt, worüber man reden muss.

## 5. Mit Unsicherheit umgehen

IT-Rechnungen beruhen auf Schätzungen, und Schätzungen für große Vorhaben sind oft zu optimistisch. Flyvbjerg und Budzier (2011) fanden in einer großen Stichprobe von IT-Projekten, dass ein kleiner Teil extreme Kostenüberschreitungen aufwies, die das Ergebnis dominieren. Hilfreiche Verfahren:

- **Szenarien:** schlechter, erwarteter und guter Fall,
- **Sensitivitätsanalyse:** Welche Annahme verändert das Ergebnis am stärksten?
- **Referenzklassen:** Wie lange und wie teuer waren vergleichbare Projekte anderswo, statt der eigenen Schätzung von unten?
- **Realoptionen:** Eine kleine erste Stufe kaufen, die die Option auf mehr eröffnet, statt alles auf einmal festzulegen.

## Velora

1. Stelle die TCO für das neue ERP über sieben Jahre für zwei Alternativen auf: Public-Cloud-SaaS und Betrieb bei einem Hoster.
2. Berechne den Kapitalwert der Alternativen mit 8 % Zinssatz. Welche Annahme verändert das Ergebnis am stärksten?
3. Entwirf eine Nutzwertanalyse mit fünf bis sieben Kriterien. Lege die Gewichte vor der Bewertung fest und begründe sie.

Erwartungshorizont: [Lösungshinweise zu D·5](../loesungshinweise.md#d5)

## Kontrollfragen

1. Warum ist die Amortisationsdauer allein kein gutes Entscheidungskriterium?
   <details><summary>Lösungshinweis</summary>Sie ignoriert alle Überschüsse nach dem Rückfluss der Anschaffung und den Zeitwert des Geldes.</details>
2. Welche Kosten werden in TCO-Rechnungen typischerweise unterschätzt?
   <details><summary>Lösungshinweis</summary>Eigene Arbeitszeit der Fachbereiche, Tests und Anpassungen nach Updates, Produktivitätsverlust während der Einführung, nutzungsabhängige Cloud- und KI-Kosten, Ausstiegskosten.</details>
3. Warum müssen Gewichte einer Nutzwertanalyse vorher festgelegt werden?
   <details><summary>Lösungshinweis</summary>Sonst passt man sie unbewusst an die bevorzugte Alternative an, und die Analyse begründet nur eine schon getroffene Entscheidung.</details>

## Literatur

- Flyvbjerg, B. & Budzier, A. (2011). Why Your IT Project May Be Riskier Than You Think. *Harvard Business Review*, 89(9), 23–25.
- Krcmar, H. (2015). *Informationsmanagement* (6. Aufl.), Kapitel zur Wirtschaftlichkeit. Springer Gabler.
- Schumann, M. (1992). *Betriebliche Nutzeffekte und Strategiebeiträge der großintegrierten Informationsverarbeitung*. Springer.

[← D·4](04-nutzeffekte-von-it.md) · [Übersicht](../README.md) · [Weiter: D·6 →](06-it-controlling.md)
