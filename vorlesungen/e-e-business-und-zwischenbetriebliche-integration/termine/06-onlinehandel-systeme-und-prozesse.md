# E·6 Onlinehandel: Systeme und Prozesse

> Vorlesung E · Termin 6 von 12

## Lernziele

- Du kennst die Bausteine eines Onlinehandelssystems und ihre Integration mit ERP und Lager.
- Du erklärst Produktinformationsmanagement, Bestellabwicklung und Retourenprozess.
- Du vergleichst Architekturen von Shop-Systemen und beurteilst kanalübergreifenden Handel.

## 1. Mehr als eine Oberfläche

Ein Webshop ist für Kunden eine Seite mit Bildern und einem Warenkorb. Dahinter steht eine Kette von Systemen:

| Baustein | Aufgabe |
|---|---|
| **Produktinformationsmanagement** (PIM) | Produktdaten, Texte, Bilder, Merkmale für alle Kanäle |
| **Shop und Katalog** | Darstellung, Suche, Filter, Warenkorb, Kundenkonto |
| **Preise und Aktionen** | Preise je Kanal und Land, Gutscheine, Rabatte |
| **Bestand und Verfügbarkeit** | anzeigbare Mengen, Liefertermine (B·3) |
| **Bestellabwicklung** (Order Management) | Bestellung annehmen, prüfen, aufteilen, an Lager und Versand übergeben |
| **Zahlung** | Zahlungsarten, Betrugsprüfung, Abgleich (E·10) |
| **Versand und Sendungsverfolgung** | Paketdienste, Speditionen, Lieferankündigung |
| **Retouren** | Rücksendung, Prüfung, Erstattung, Wiedereinlagerung |
| **Kundenservice** | Anfragen, Reklamationen, CRM (B·3) |

Das ERP-System bleibt führend für Artikel, Bestände, Aufträge und Rechnungen. Der Shop ist ein Kanal, der in Echtzeit mit ihm sprechen muss. Velora zeigt im Shop Bestände mit vier Stunden Verzögerung; bei 600 Händlern und einem eigenen Shop, die auf dieselben Räder zugreifen, führt das zu Zusagen, die nicht eingehalten werden können.

## 2. Produktdaten

Produktdaten sind im Onlinehandel das Schaufenster. Ein Kunde kann ein Rad nicht anfassen. Er braucht Bilder, Maße, Gewicht, Reichweite, Rahmengrößen, Kompatibilität mit Zubehör. Ein **PIM-System** pflegt diese Daten zentral und verteilt sie an alle Kanäle: eigener Shop, Händlerportale, Marktplätze, Händler-Webshops, Kataloge. Gute Produktdaten sind ein Verkaufsargument, schlechte sind Ursache von Retouren.

Sprachmodelle verändern die Produktdatenpflege deutlich: Sie erstellen Beschreibungen in mehreren Sprachen, leiten Merkmale aus technischen Datenblättern ab und prüfen Daten auf Vollständigkeit. Die fachliche Richtigkeit, etwa von Reichweitenangaben, braucht weiterhin eine Freigabe, denn falsche Angaben sind ein rechtliches Risiko (E·11).

## 3. Bestellung und Retoure

**Bestellabwicklung:** Eine Bestellung wird auf Zahlung und Betrugsrisiko geprüft, gegen Bestand reserviert, gegebenenfalls aufgeteilt (Teile aus verschiedenen Lagern), an Lager und Versand übergeben und dem Kunden laufend über den Status informiert.

**Retouren** sind im Onlinehandel ein großer Kostenfaktor. Verbraucher haben ein Widerrufsrecht von 14 Tagen (E·11). Ein guter Retourenprozess:

- erfasst Rücksendegründe strukturiert, um Ursachen zu erkennen (Größe falsch, Beschreibung irreführend, Transportschaden),
- prüft zurückgekommene Ware schnell und entscheidet über Wiederverkauf, Aufbereitung oder Entsorgung,
- erstattet zügig.

Für E-Bikes sind Retouren besonders teuer: Speditionsversand, Prüfung des Akkus, Wertverlust. Beratung, Probefahrt beim Händler und gute Größenhilfen verhindern Retouren besser als jeder Prozess.

## 4. Architekturen

- **All-in-one-Systeme:** Ein Shopsystem bringt Katalog, Warenkorb, Kasse und Verwaltung mit, als Software as a Service oder selbst betrieben. Schnell startklar, aber in Gestaltung und Integration begrenzt.
- **Headless und Composable Commerce:** Die Oberfläche ist von der Shoplogik getrennt und spricht über Schnittstellen mit spezialisierten Diensten für Katalog, Suche, Warenkorb, Zahlung und Inhalte. Das erlaubt mehrere Oberflächen (Website, App, Kiosk im Laden) und den Austausch einzelner Bausteine, erhöht aber den Integrations- und Betriebsaufwand (C·4). Viele Anbieter folgen den Grundsätzen der MACH-Allianz: Microservices, API-first, Cloud-native, Headless.

Für ein mittelständisches Unternehmen ist ein gut integriertes SaaS-Shopsystem meist der vernünftige Start, Composable Commerce lohnt sich bei mehreren Kanälen, Ländern und einem eigenen Entwicklungsteam.

## 5. Kanalübergreifender Handel

Kunden wechseln zwischen Kanälen: Sie informieren sich online, fahren beim Händler Probe, bestellen im Shop, lassen das Rad zum Händler liefern und bringen es dort zur Inspektion. **Omnichannel** heißt, dass alle Kanäle auf dieselben Daten zugreifen: einen Bestand, ein Kundenkonto, eine Auftragshistorie.

Für einen Hersteller mit Händlernetz ist das heikel. Ein eigener Shop konkurriert mit den Händlern. Modelle, die Händler einbeziehen, etwa Online-Bestellung mit Lieferung, Übergabe und Provision über den Händler vor Ort, verbinden beide Interessen. Sie verlangen, dass Shop, Händlerportal und ERP eng integriert sind und die Verteilung von Aufträgen und Provisionen automatisch läuft.

## Velora

1. Zeichne die Systemlandschaft für Veloras Direktvertrieb: Welche Bausteine aus Abschnitt 1 gibt es heute, welche fehlen?
2. Entwirf ein Modell „online bestellen, beim Händler abholen“, das die Händler einbindet. Welche Daten fließen zwischen Shop, Händler und ERP?
3. Wie würdest du die Retourenquote für E-Bikes senken?

Erwartungshorizont: [Lösungshinweise zu E·6](../loesungshinweise.md#e6)

## Kontrollfragen

1. Welches System ist im Onlinehandel führend für Bestände und Aufträge?
   <details><summary>Lösungshinweis</summary>In der Regel das ERP- oder ein eigenes Auftragsverwaltungssystem. Der Shop ist ein Kanal, der damit integriert ist.</details>
2. Wozu dient ein PIM-System?
   <details><summary>Lösungshinweis</summary>Es pflegt Produktdaten zentral und verteilt sie an alle Kanäle in jeweils passender Form.</details>
3. Was bedeutet Headless Commerce?
   <details><summary>Lösungshinweis</summary>Die Oberfläche ist von der Shoplogik getrennt und greift über Schnittstellen auf die Dienste zu, sodass mehrere Oberflächen und austauschbare Bausteine möglich sind.</details>

## Literatur

- Heinemann, G. (2023). *Der neue Online-Handel* (14. Aufl.). Springer Gabler.
- Verhoef, P. C., Kannan, P. K. & Inman, J. J. (2015). From Multi-Channel Retailing to Omni-Channel Retailing. *Journal of Retailing*, 91(2), 174–181.
- MACH Alliance. [machalliance.org](https://machalliance.org)

[← E·5](05-batteriepass-und-digitaler-produktpass.md) · [Übersicht](../README.md) · [Weiter: E·7 →](07-plattformen.md)
