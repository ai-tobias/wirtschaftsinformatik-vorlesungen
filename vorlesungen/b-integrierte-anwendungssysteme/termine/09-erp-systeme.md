# B·9 ERP-Systeme

> Vorlesung B · Termin 9 von 12

## Lernziele

- Du erklärst, was ein ERP-System ausmacht, und kennst seine Stärken und Schwächen.
- Du kennst die Betriebsmodelle und Architekturansätze aktueller ERP-Systeme.
- Du kannst eine ERP-Auswahl strukturieren und die Grundsatzfrage „Software an Prozesse oder Prozesse an Software“ beantworten.

## 1. Was ein ERP-System ist

Ein **ERP-System** (Enterprise Resource Planning) bündelt die operativen Funktionen aus B·2 bis B·8 auf einer gemeinsamen Datenbasis: Vertrieb, Beschaffung, Lager, Produktion, Versand, Finanzen, Controlling, oft auch Personal. Es ist die verbreitetste Umsetzung der integrierten Informationsverarbeitung.

**Stärken:**

- ein einheitlicher Datenbestand ohne Abgleich zwischen Systemen,
- durchgängige Belegketten vom Auftrag bis zur Zahlung,
- eingebaute betriebswirtschaftliche Logik und branchenübliche Prozesse,
- ein Hersteller, der Weiterentwicklung und gesetzliche Änderungen liefert.

**Schwächen:**

- hohe Komplexität und hohe Einführungskosten,
- starke Abhängigkeit vom Hersteller,
- die Versuchung, die Software durch Anpassungen zu verbiegen, bis sie sich nicht mehr aktualisieren lässt,
- Spezialbereiche wie CRM, Planung oder Webshop sind in eigenständigen Produkten oft besser gelöst.

## 2. Der Markt

Der ERP-Markt teilt sich grob in Anbieter für Großunternehmen, für den Mittelstand und für kleine Unternehmen, dazu Branchenlösungen. In Deutschland ist SAP dominierend, daneben gibt es viele mittelständische und internationale Anbieter. Für viele Unternehmen ist das Ende der Standardwartung von SAP ERP 6.0 (ECC) Ende 2027 ein Anlass zur Neuausrichtung; eine optionale verlängerte Wartung gegen Aufpreis ist bis Ende 2030 möglich. Nach einer Umfrage der deutschsprachigen SAP-Anwendergruppe Anfang 2026 wird rund die Hälfte der Anwender die Frist 2027 überschreiten. Diese Lage zeigt ein grundsätzliches Muster: ERP-Wechsel werden selten freiwillig zum besten Zeitpunkt begonnen, sondern unter Termindruck.

## 3. Betriebsmodelle und Architektur

**Betriebsmodelle** (A·6):

- **im eigenen Rechenzentrum oder gehostet:** volle Kontrolle und Anpassbarkeit, eigene Verantwortung für Betrieb und Updates,
- **Private Cloud:** der Hersteller betreibt eine eigene Instanz für den Kunden, mit eingeschränkter Anpassbarkeit,
- **Public Cloud (SaaS):** gemeinsame Plattform für viele Kunden, regelmäßige Updates durch den Hersteller, Anpassungen nur über vorgesehene Erweiterungspunkte.

Hersteller treiben ihre Kunden in die Cloud: Neue Funktionen, gerade KI-Funktionen, erscheinen oft zuerst oder nur dort.

**Architekturansätze:**

- **Clean Core:** Der ERP-Kern bleibt unverändert im Standard. Eigene Erweiterungen laufen außerhalb, auf einer Erweiterungsplattform, und sprechen über stabile Schnittstellen mit dem Kern. So bleiben Updates möglich.
- **Composable ERP:** Statt eines Systems für alles setzt man einen schlanken Kern für Finanzen und Logistik und kombiniert ihn mit spezialisierten Diensten für CRM, Planung, Webshop oder Personal. Das erhöht die Flexibilität und verlagert die Integrationsarbeit zum Kunden (Vorlesung C).
- **In-Memory-Datenbanken und Echtzeit-Auswertung:** Operative und analytische Abfragen auf demselben Datenbestand, ohne nächtliche Übertragung in ein Data Warehouse, zumindest für operative Berichte.
- **Eingebaute KI-Assistenten:** Hersteller integrieren Sprachmodelle in die Oberfläche. Nutzer stellen Fragen in natürlicher Sprache, lassen Belege erklären oder Vorgänge anlegen. Ihr Nutzen hängt von der Datenqualität ab und muss im eigenen Fall geprüft werden.

## 4. Software an Prozesse oder Prozesse an Software?

Bei jeder Einführung stellt sich dieselbe Grundfrage. Eine bewährte Leitlinie:

- **Branchenübliche Abläufe übernehmen.** Im Standard steckt das Wissen vieler Einführungen. Buchhaltung, Lager und Einkauf sind selten Wettbewerbsvorteile.
- **Anpassen, wo sich das Unternehmen wirklich unterscheidet.** Wenn ein Ablauf einen Wettbewerbsvorteil begründet, lohnt eine Erweiterung, möglichst außerhalb des Kerns.
- **Customizing statt Modifikation.** Customizing nutzt vorgesehene Einstellungen und bleibt bei Updates erhalten. Modifikation ändert den Herstellercode und muss bei jedem Update nachgezogen werden (D·8).

## 5. ERP-Auswahl

Eine strukturierte Auswahl verläuft in Stufen:

1. **Ziele und Anforderungen:** Was soll besser werden? Welche Prozesse, welche Mengen, welche Branchenbesonderheiten?
2. **Marktüberblick und Vorauswahl:** fünf bis acht Anbieter nach K.-o.-Kriterien,
3. **Lastenheft und Angebote:** mit konkreten Szenarien statt Funktionslisten,
4. **Präsentationen mit eigenen Szenarien:** Die Anbieter zeigen den Velora-Auftragsweg mit Velora-Daten, nicht ihre Standarddemo,
5. **Bewertung:** Nutzwertanalyse (D·5) mit Gewichten, die vorher festgelegt wurden, dazu Gesamtkosten über mindestens fünf Jahre,
6. **Referenzbesuche und Vertrag:** mit Regeln für Ausstieg, Datenexport, Verfügbarkeit und Preisentwicklung.

## Velora

1. Formuliere fünf K.-o.-Kriterien für das neue ERP-System von Velora.
2. Velora hat vier IT-Beschäftigte. Was spricht für ein Public-Cloud-ERP, was dagegen? Welche Rolle spielt Clean Core dabei?
3. Entwirf drei Szenarien, die jeder Anbieter in der Präsentation mit Velora-Daten vorführen muss.
4. Welche Teile der Velora-Landschaft gehören in den ERP-Kern, welche bleiben eigenständige Dienste?

Erwartungshorizont: [Lösungshinweise zu B·9](../loesungshinweise.md#b9)

## Kontrollfragen

1. Was bedeutet Clean Core?
   <details><summary>Lösungshinweis</summary>Der ERP-Kern bleibt im Standard. Erweiterungen laufen außerhalb über stabile Schnittstellen, damit Updates möglich bleiben.</details>
2. Was ist der Preis von Composable ERP?
   <details><summary>Lösungshinweis</summary>Mehr Flexibilität, aber die Integration der Dienste wird zur Aufgabe des Kunden, mit Schnittstellen, Datenabgleich und Betrieb.</details>
3. Warum sollten Anbieter mit eigenen Szenarien präsentieren?
   <details><summary>Lösungshinweis</summary>Standarddemos zeigen die Stärken des Produkts. Eigene Szenarien zeigen, ob es die Anforderungen des Unternehmens erfüllt.</details>

## Literatur

- Gronau, N. (2021). *ERP-Systeme: Architektur, Management und Funktionen des Enterprise Resource Planning* (4. Aufl.). De Gruyter Oldenbourg.
- Mertens, P. et al. (2023). *Grundzüge der Wirtschaftsinformatik* (13. Aufl.). Springer Gabler.
- Wittmann, B. (2026). SAP ECC läuft aus: Die Frist entscheidet nicht die Reihenfolge. *CIO*. [cio.de](https://www.cio.de/article/4250628/sap-ecc-laeuft-aus-die-frist-entscheidet-nicht-die-reihenfolge.html)
- The Register (2026). Half of German-speaking SAP users set to blow past 2027 ECC support deadline. [theregister.com](https://www.theregister.com/2026/02/27/dsag_ecc_sap/)

[← B·8](08-rechnungswesen-finanzen-und-personal.md) · [Übersicht](../README.md) · [Weiter: B·10 →](10-planungs-und-kontrollsysteme.md)
