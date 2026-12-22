# E·8 Digitale Geschäftsmodelle

> Vorlesung E · Termin 8 von 12

## Lernziele

- Du beschreibst ein Geschäftsmodell mit dem Business Model Canvas.
- Du kennst typische digitale Geschäftsmodellmuster: Abonnement, Freemium, Plattform, datenbasierte Dienste, Product as a Service.
- Du beurteilst, welche Anforderungen ein neues Geschäftsmodell an Anwendungssysteme stellt.

## 1. Was ein Geschäftsmodell ist

Ein **Geschäftsmodell** beschreibt, wie ein Unternehmen Wert schafft, vermittelt und davon einen Teil für sich gewinnt. Das **Business Model Canvas** (Osterwalder & Pigneur, 2010) gliedert es in neun Felder:

| Feld | Frage |
|---|---|
| Kundensegmente | Für wen schaffen wir Wert? |
| Wertangebot | Welches Problem lösen wir? |
| Kanäle | Wie erreichen wir die Kunden? |
| Kundenbeziehungen | Welche Beziehung pflegen wir? |
| Einnahmequellen | Wofür zahlen Kunden? |
| Schlüsselressourcen | Was brauchen wir dafür? |
| Schlüsselaktivitäten | Was müssen wir tun? |
| Schlüsselpartner | Wer hilft uns? |
| Kostenstruktur | Was kostet es? |

Ein **digitales** Geschäftsmodell ist eines, bei dem digitale Technik im Wertangebot, in den Kanälen oder in den Einnahmequellen wesentlich ist, nicht nur in der Verwaltung.

## 2. Muster

- **Abonnement:** wiederkehrende Zahlung für dauerhaften Zugang oder Leistung, etwa Software, Medien oder Wartung. Planbare Einnahmen, aber die Kunden müssen jeden Monat neu überzeugt werden.
- **Freemium:** Grundversion kostenlos, Erweiterungen kostenpflichtig. Funktioniert, wenn die Grenzkosten je Nutzer gering sind (E·9) und ein kleiner zahlender Anteil die Kosten trägt.
- **Plattform und Vermittlung:** Einnahmen aus Provisionen oder Gebühren für die Vermittlung zwischen Gruppen (E·7).
- **Datenbasierte Dienste:** Daten aus Produkten oder Transaktionen ermöglichen Zusatzleistungen wie Analysen, Prognosen oder Benchmarks.
- **Product as a Service:** Statt ein Produkt zu verkaufen, verkauft man seine Nutzung oder sein Ergebnis, etwa Räder im Abonnement mit Wartung und Versicherung, Druckluft statt Kompressoren, Flugstunden statt Triebwerken.
- **Nutzungsabhängige Preise:** Bezahlung je Nutzung, wie bei Cloud-Diensten oder KI-Schnittstellen je verarbeiteter Texteinheit.

Gassmann et al. (2014) haben 55 wiederkehrende Geschäftsmodellmuster beschrieben und gezeigt, dass die meisten Innovationen neue Kombinationen bekannter Muster sind.

## 3. Was neue Geschäftsmodelle von Systemen verlangen

Ein neues Geschäftsmodell scheitert oft nicht an der Idee, sondern an den Systemen dahinter. Ein Abonnement verlangt etwa:

- **Vertragsverwaltung** mit Laufzeiten, Kündigungen, Wechseln zwischen Tarifen,
- **wiederkehrende Abrechnung** mit Zahlungseinzug, Mahnwesen und Umgang mit fehlgeschlagenen Zahlungen,
- **Kennzahlen**, die es im Einmalverkauf nicht gibt: wiederkehrender Monatsumsatz, Kündigungsquote, Kundenwert über die Laufzeit, Kosten der Neukundengewinnung,
- **Bestandsführung für Leihgüter:** Wo ist welches Rad, in welchem Zustand?
- **Kundenportal** für Selbstbedienung.

Ein ERP-System für Verkauf und Fertigung kann das oft nicht oder nur mit Mühe. Product as a Service verbindet zudem Industrie und Dienstleistung (B·12) und verschiebt Risiken: Der Hersteller trägt Ausfälle und Wertverlust.

## 4. Daten als Geschäftsgrundlage

Vernetzte Produkte erzeugen Daten über Nutzung und Zustand. Daraus können Dienste entstehen: Wartungshinweise, Diebstahlortung, Versicherungen nach Nutzung, Daten für Leasinggeber über den Zustand der Flotte. Drei Bedingungen sind dabei zu beachten:

- **Datenschutz:** Nutzungsdaten eines Rads sind oft personenbezogen. Einwilligung und Transparenz sind Voraussetzung (D·11).
- **Data Act:** Nutzer haben Anspruch auf Zugang zu den Daten ihres Produkts und können sie an Dritte weitergeben, etwa an unabhängige Werkstätten. Ein Geschäftsmodell, das auf exklusivem Datenzugang beruht, ist dadurch begrenzt.
- **Wertangebot:** Der Dienst muss den Kunden nützen, nicht nur dem Hersteller.

## 5. KI-basierte Geschäftsmodelle

Generative KI erlaubt neue Wertangebote, etwa individuelle Beratung in großem Maßstab oder automatische Erstellung von Inhalten. Sie verändert auch die Kostenstruktur: Jede Nutzung verursacht Rechenkosten, anders als bei klassischer Software, deren Grenzkosten nahe null liegen. Preismodelle verschieben sich deshalb von Lizenzen je Nutzer zu Preisen je Nutzung oder je erzieltem Ergebnis, etwa je gelöstem Servicefall. Für Anbieter heißt das, Kosten je Vorgang genau zu kennen (D·6).

## Velora

1. Beschreibe das heutige Geschäftsmodell von Velora im Business Model Canvas.
2. Entwirf ein Abonnement „Velora Care“ mit Rad, Wartung und Versicherung für Unternehmen als Dienstradflotte. Fülle ein zweites Canvas aus.
3. Welche Anwendungssysteme bräuchte Velora für dieses Modell, die heute fehlen? Welche Kennzahlen würdest du wöchentlich verfolgen?

Erwartungshorizont: [Lösungshinweise zu E·8](../loesungshinweise.md#e8)

## Kontrollfragen

1. Was unterscheidet Product as a Service vom Verkauf?
   <details><summary>Lösungshinweis</summary>Der Kunde zahlt für Nutzung oder Ergebnis statt für Eigentum. Der Anbieter behält das Produkt und trägt Risiken wie Ausfall und Wertverlust.</details>
2. Welche Kennzahlen braucht ein Abonnementmodell?
   <details><summary>Lösungshinweis</summary>Wiederkehrender Umsatz, Kündigungsquote, Kundenwert über die Laufzeit und Kosten der Kundengewinnung.</details>
3. Wie verändert generative KI die Kostenstruktur digitaler Dienste?
   <details><summary>Lösungshinweis</summary>Jede Nutzung verursacht Rechenkosten, die Grenzkosten sind nicht mehr nahe null. Das verschiebt Preismodelle zu nutzungs- oder ergebnisabhängigen Preisen.</details>

## Literatur

- Osterwalder, A. & Pigneur, Y. (2010). *Business Model Generation*. Wiley.
- Gassmann, O., Frankenberger, K. & Csik, M. (2014). *The Business Model Navigator*. Pearson.
- Tzuo, T. & Weisert, G. (2018). *Subscribed*. Portfolio/Penguin.

[← E·7](07-plattformen.md) · [Übersicht](../README.md) · [Weiter: E·9 →](09-digitale-gueter-und-medien.md)
