# B·3 Vertrieb, CRM und Verfügbarkeitsprüfung

> Vorlesung B · Termin 3 von 12

## Lernziele

- Du kennst die Aufgaben vertrieblicher Anwendungssysteme von der Anfrage bis zur Auftragsbestätigung.
- Du erklärst, wie eine Verfügbarkeitsprüfung rechnet und warum sie das Herz der Kundenzusage ist.
- Du unterscheidest operatives, analytisches und kommunikatives CRM und kennst die Rolle von KI im Vertrieb.

## 1. Der Vertriebsprozess

Ein Auftrag durchläuft im Vertrieb typischerweise diese Schritte:

1. **Anfrage und Angebot:** Der Kunde fragt an, der Vertrieb erstellt ein Angebot mit Preis, Konditionen und Liefertermin.
2. **Auftragserfassung:** Der Auftrag wird angelegt, aus einem Angebot, einem Portal, einer E-Mail oder elektronisch per EDI (E·2).
3. **Prüfungen:** Stammdaten vollständig? Kreditlimit frei? Variante gültig (Produktkonfigurator, B·2)? Preis richtig?
4. **Verfügbarkeitsprüfung:** Wann kann geliefert werden?
5. **Auftragsbestätigung:** mit verbindlichem Termin und Preis.

Danach übergibt der Vertrieb an Produktion, Lager und Versand. Ab hier zeigt sich, ob die Zusage hält.

Die **Preisfindung** ist oft komplexer als gedacht: Listenpreis, Händlerrabatt nach Umsatzstaffel, Aktionsrabatte, Sonderkonditionen, Frachtkosten. Systeme bilden das über Konditionstabellen ab, die in festgelegter Reihenfolge angewandt werden. Je mehr Sonderregeln, desto fehleranfälliger und schwerer nachvollziehbar.

## 2. Die Verfügbarkeitsprüfung

Die Verfügbarkeitsprüfung (Available to Promise, ATP) beantwortet die wichtigste Frage des Kunden: **Wann kann ich liefern?** Eine einfache Prüfung schaut nur auf den Lagerbestand. Eine realistische rechnet mit:

- Lagerbestand abzüglich bereits reservierter Mengen,
- geplanten Zugängen aus Fertigung und Bestellungen mit ihren Terminen,
- Wiederbeschaffungszeit, wenn nichts eingeplant ist.

Ein Beispiel für die Variante „Cargo 750 Wh, Größe L“:

| Woche | Zugang | Reserviert | Kumuliert frei |
|---|---|---|---|
| Lager | – | – | 12 |
| KW 2 | +40 (Fertigung) | −35 | 17 |
| KW 4 | +40 (Fertigung) | −20 | 37 |

Ein Händler fragt nach 20 Rädern. Bis KW 2 sind kumuliert nur 17 frei, denn von den 52 Rädern aus Lager und erstem Zugang sind 35 schon zugesagt. Möglich sind also 12 sofort und 5 in KW 2 als Teillieferungen, die volle Menge von 20 erst in KW 4. Würde der Innendienst die 20 sofort vom Lager zusagen, fehlten sie in KW 2 einem anderen Kunden. Die Prüfung macht sichtbar, was ohne sie Bauchgefühl wäre.

Eine erweiterte Form, **Capable to Promise** (CTP), prüft zusätzlich, ob für einen nicht eingeplanten Bedarf Material und Kapazität reichen, und schlägt einen machbaren Termin vor. Sie setzt eine integrierte Planung voraus (B·5). Gute ATP- und CTP-Prüfungen laufen in Sekunden und sind im Händlerportal direkt verfügbar. Das ist für Händler, die ihren Kunden einen Termin nennen wollen, ein echtes Verkaufsargument.

## 3. Customer Relationship Management

CRM bündelt alles, was ein Unternehmen über seine Kunden weiß, und unterstützt die Pflege der Beziehung über alle Kanäle. Man unterscheidet drei Teile:

- **Operatives CRM:** Kontakte, Besuchsberichte, Verkaufschancen (Pipeline), Kampagnen, Servicefälle.
- **Analytisches CRM:** Auswertungen über Kundenwert, Abwanderungsrisiko, Kaufmuster, Segmente.
- **Kommunikatives CRM:** die Kanäle, über die Kunden mit dem Unternehmen in Kontakt treten: Außendienst, Telefon, E-Mail, Portal, Chat.

Ziel ist ein **vollständiges Bild des Kunden**: Ein Servicemitarbeiter sieht, welche Räder ein Händler gekauft hat, welche Reklamationen offen sind und dass der Außendienst nächste Woche zu Besuch kommt. Das klappt nur, wenn CRM mit ERP und Kundendienst integriert ist. Ein CRM ohne Auftrags- und Rechnungsdaten bleibt ein Adressbuch.

CRM-Systeme werden überwiegend als Software as a Service genutzt. Dadurch ist die Integration mit dem ERP über Schnittstellen der Normalfall und eine der typischen Integrationsaufgaben (C·7).

## 4. KI im Vertrieb

Vertrieb und Service sind die Bereiche, in denen generative KI am schnellsten angekommen ist:

- **Auftragserfassung aus unstrukturierten Eingaben:** Ein Sprachmodell liest eine Händler-E-Mail oder ein PDF und erzeugt einen Auftragsentwurf. Deterministische Prüfungen kontrollieren Artikelnummern, Mengen und Preise (C·11).
- **Vorbereitung und Nachbereitung:** Zusammenfassungen der Kundenhistorie vor einem Besuch, Gesprächsnotizen, die automatisch ins CRM gehen.
- **Prognosen im analytischen CRM:** Abwanderungsrisiko, nächstes wahrscheinliches Produkt, Bestellzeitpunkt.
- **Assistenten im Kundenkontakt:** Antworten auf Standardfragen rund um die Uhr. In einer großen Feldstudie im Kundenservice stieg die Produktivität mit einem KI-Assistenten im Mittel um rund 15 %, besonders bei unerfahrenen Beschäftigten (Brynjolfsson et al., 2025; D·4).

Die Grenze liegt dort, wo verbindliche Zusagen entstehen. Ein Assistent darf nur Termine und Preise nennen, die aus der Verfügbarkeitsprüfung und der Preisfindung kommen, nicht solche, die er formuliert.

## Velora

1. Velora nennt Händlern heute Liefertermine nach Erfahrung der Innendienstmitarbeitenden. Beschreibe, welche Daten eine Verfügbarkeitsprüfung braucht und in welchem System sie heute liegen.
2. Das Händlerrabattsystem hat 14 Sonderregeln. Der Vertrieb will sie im neuen System eins zu eins nachbauen. Wie gehst du vor?
3. Entwirf einen KI-gestützten Ablauf für Bestellungen per E-Mail. Welche Prüfungen sind Pflicht, bevor ein Auftrag bestätigt wird?

Erwartungshorizont: [Lösungshinweise zu B·3](../loesungshinweise.md#b3)

## Kontrollfragen

1. Was unterscheidet ATP und CTP?
   <details><summary>Lösungshinweis</summary>ATP prüft gegen Bestand und eingeplante Zugänge, CTP prüft zusätzlich, ob für neuen Bedarf Material und Kapazität reichen.</details>
2. Warum bleibt ein CRM ohne ERP-Integration ein Adressbuch?
   <details><summary>Lösungshinweis</summary>Ohne Auftrags-, Rechnungs- und Servicedaten fehlt das vollständige Bild des Kunden, und Analysen über Kundenwert sind nicht möglich.</details>
3. Warum darf ein KI-Assistent keine eigenen Liefertermine formulieren?
   <details><summary>Lösungshinweis</summary>Termine sind Zusagen. Sie müssen aus der Verfügbarkeitsprüfung stammen, sonst entstehen Versprechen, die niemand geprüft hat.</details>

## Literatur

- Brynjolfsson, E., Li, D. & Raymond, L. (2025). Generative AI at Work. *The Quarterly Journal of Economics*, 140(2), 889–942. [doi.org/10.1093/qje/qjae044](https://doi.org/10.1093/qje/qjae044)
- Hippner, H., Hubrich, B. & Wilde, K. D. (Hrsg.) (2011). *Grundlagen des CRM* (3. Aufl.). Gabler.
- Mertens, P. (2013). *Integrierte Informationsverarbeitung 1* (18. Aufl.), Kapitel Vertrieb. Springer Gabler.

[← B·2](02-forschung-entwicklung-und-produktdaten.md) · [Übersicht](../README.md) · [Weiter: B·4 →](04-beschaffung-und-lager.md)
