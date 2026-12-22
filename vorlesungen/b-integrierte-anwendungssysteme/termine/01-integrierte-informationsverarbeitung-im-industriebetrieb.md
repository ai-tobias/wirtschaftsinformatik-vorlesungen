# B·1 Integrierte Informationsverarbeitung im Industriebetrieb

> Vorlesung B · Termin 1 von 12

## Lernziele

- Du kennst die Gliederung eines Industriebetriebs in Funktionsbereiche und ihre Informationsbeziehungen.
- Du kannst den Weg eines Auftrags durch alle Bereiche im Überblick verfolgen.
- Du kennst die bereichsübergreifenden Integrationskomplexe CRM, SCM und PLM.

## 1. Die Sicht von Mertens

Peter Mertens hat die integrierte Informationsverarbeitung im Industriebetrieb über Jahrzehnte in einem Standardwerk beschrieben (Mertens, 2013). Die Gliederung folgt bewusst nicht der Technik, sondern den **Funktionsbereichen** des Betriebs:

```
Forschung & Entwicklung → Vertrieb → Beschaffung → Lager → Produktion → Versand → Kundendienst
                              ↘            ↓            ↓          ↓          ↙
                         Finanzen · Rechnungswesen · Personal (begleiten alle Bereiche)
```

Für jeden Bereich fragt das Buch: Welche Aufgaben kann ein Anwendungssystem übernehmen? Welche Daten braucht es? Wohin gibt es sie weiter? Der Gedanke dahinter: Ein Industriebetrieb ist ein einziger großer Informationsfluss. Was der Vertrieb erfasst, braucht die Produktion. Was die Produktion meldet, braucht die Kostenrechnung. Gute operative Systeme lassen diesen Fluss ohne Medienbrüche laufen.

Mertens unterscheidet in jedem Bereich zwischen **Administration** (Daten verwalten) und **Disposition** (Entscheidungen vorbereiten oder treffen) und stellt die Frage nach dem sinnvollen Automationsgrad (A·2, A·3).

## 2. Der Weg eines Auftrags im Überblick

Ein Fachhändler bestellt 20 E-Bikes. In einem integrierten Betrieb geschieht nacheinander:

1. **Vertrieb:** Auftrag erfassen, gegen Stammdaten und Kreditlinie prüfen, Verfügbarkeit prüfen, Termin bestätigen (B·3).
2. **Produktionsplanung:** aus Aufträgen und Prognose den Bedarf an Rädern und Teilen ableiten, Fertigungsaufträge planen (B·5).
3. **Beschaffung:** fehlende Teile bestellen, Wareneingang buchen (B·4).
4. **Fertigung:** Aufträge ausführen, Fortschritt und Verbräuche zurückmelden (B·6).
5. **Versand:** kommissionieren, verpacken, Seriennummern zuordnen, ausliefern (B·7).
6. **Fakturierung und Finanzen:** Rechnung aus Auftrag und Lieferung, offener Posten, Zahlungseingang (B·8).
7. **Kundendienst:** Garantie und Reparatur auf Basis der Auftrags- und Seriennummerndaten (B·7).

An jeder Station entstehen Daten, die die nächste braucht. Wo das nicht automatisch geschieht, entstehen Wartezeiten, Fehler und Mehrarbeit.

## 3. Bereichsübergreifende Integrationskomplexe

Einige Aufgaben ziehen sich so stark durch mehrere Bereiche, dass sie eigene Systemklassen hervorgebracht haben:

| Komplex | Leitfrage | Bereiche |
|---|---|---|
| **CRM** (Customer Relationship Management) | Was wissen wir über unsere Kunden, und wie pflegen wir die Beziehung? | Marketing, Vertrieb, Kundendienst |
| **SCM** (Supply Chain Management) | Wie stimmen wir Bedarf, Bestände und Kapazitäten über die Lieferkette ab? | Beschaffung, Produktion, Versand, Lieferanten |
| **PLM** (Product Lifecycle Management) | Wie verwalten wir ein Produkt von der Idee bis zur Entsorgung? | Entwicklung, Produktion, Kundendienst |

Die neueren Auflagen von Mertens' Werk geben diesen Komplexen mehr Raum, weil sich die Integrationsfragen dorthin verschoben haben: Nicht mehr der einzelne Bereich ist das Problem, sondern die Übergänge.

## 4. Was „integriert“ hier konkret heißt

Das Raster aus A·3, angewandt auf den Auftragsweg:

- **Datenintegration:** Der Auftrag wird einmal erfasst. Lieferschein, Rechnung und Buchung entstehen daraus.
- **Funktionsintegration:** Die Verfügbarkeitsprüfung im Vertrieb nutzt die Planungsfunktionen der Produktion, statt eigene Annahmen zu treffen.
- **Prozessintegration:** Der Ablauf von Auftrag bis Zahlung ist als zusammenhängender Prozess gestaltet und messbar.
- **Vertikale Integration:** Aus den operativen Daten entstehen Kennzahlen für die Führung (B·10, B·11).

## 5. Vom einen System zur integrierten Landschaft

- **Kein Monolith mehr.** Die integrierte Informationsverarbeitung war lange gleichbedeutend mit einem großen ERP-System. Heute bestehen Landschaften meist aus einem ERP-Kern und vielen spezialisierten Cloud-Diensten für CRM, Webshop, Personal oder Planung. Die Integrationsaufgabe hat sich von „ein System“ zu „viele Systeme richtig verbinden“ verschoben (Vorlesung C).
- **Ereignisse statt Batch.** Statt nächtlicher Datenübertragungen melden Systeme Ereignisse in Echtzeit. Ein Auftrag ist sofort in Planung und Lager sichtbar.
- **Neue Integrationsgegenstände.** Nachhaltigkeitsdaten, Produktpässe und Lieferkettensorgfalt verlangen Informationen, die quer durch alle Bereiche und über die Unternehmensgrenze hinaus gesammelt werden müssen.
- **KI in jedem Bereich.** Vom Lesen eingehender Bestellungen über Prognosen bis zur Beantwortung von Kundenanfragen. Die Frage nach dem sinnhaften Automationsgrad stellt sich in jedem Termin dieser Vorlesung.

## Velora

Zeichne den Informationsfluss eines Händlerauftrags durch die heutige Velora-Landschaft. Markiere jede Stelle, an der Daten von Hand übertragen oder mit Verzögerung weitergegeben werden. Welche drei Stellen kosten Velora vermutlich am meisten?

Erwartungshorizont: [Lösungshinweise zu B·1](../loesungshinweise.md#b1)

## Kontrollfragen

1. Warum gliedert Mertens nach Funktionsbereichen und nicht nach Technik?
   <details><summary>Lösungshinweis</summary>Weil die Aufgaben und Informationsbeziehungen des Betriebs stabil sind, die Technik dagegen wechselt. Die Frage ist, welche Aufgaben ein System übernimmt und welche Daten es braucht und weitergibt.</details>
2. Was ist ein bereichsübergreifender Integrationskomplex?
   <details><summary>Lösungshinweis</summary>Eine Aufgabe, die mehrere Funktionsbereiche durchzieht und eigene Systeme hervorgebracht hat, etwa CRM, SCM oder PLM.</details>
3. Wie hat sich die Integrationsaufgabe seit der ERP-Zeit verschoben?
   <details><summary>Lösungshinweis</summary>Von einem System mit gemeinsamer Datenbank zu vielen spezialisierten Systemen, die über Schnittstellen und Ereignisse verbunden werden müssen.</details>

## Literatur

- Mertens, P. (2013). *Integrierte Informationsverarbeitung 1: Operative Systeme in der Industrie* (18. Aufl.). Springer Gabler.
- Scheer, A.-W. (1997). *Wirtschaftsinformatik: Referenzmodelle für industrielle Geschäftsprozesse* (7. Aufl.). Springer.

[Übersicht](../README.md) · [Weiter: B·2 →](02-forschung-entwicklung-und-produktdaten.md)
