# E·2 EDI, APIs und Standards

> Vorlesung E · Termin 2 von 12

## Lernziele

- Du kennst EDI, seine Standards und seine Übertragungswege.
- Du kennst Identifikationsstandards wie GTIN und GLN.
- Du vergleichst EDI und APIs und wählst für eine Partnerbeziehung begründet.

## 1. Was EDI ist

**EDI** (Electronic Data Interchange) bezeichnet den Austausch strukturierter Geschäftsdokumente zwischen Anwendungssystemen ohne menschliches Eingreifen. Eine typische Kette zwischen Händler und Hersteller:

```
Händler                          Velora
  ORDERS (Bestellung)      ──►
                           ◄──  ORDRSP (Auftragsbestätigung)
                           ◄──  DESADV (Lieferavis mit Packstücken und Seriennummern)
  RECADV (Wareneingang)    ──►
                           ◄──  INVOIC (Rechnung)
```

Jede Nachricht entsteht automatisch im System des Absenders und wird im System des Empfängers automatisch verarbeitet. Das **Lieferavis** ist besonders wertvoll: Der Händler weiß vor der Ankunft, was kommt, und kann den Wareneingang mit einem Scan des Packstücks buchen.

## 2. Standards

- **UN/EDIFACT:** der internationale Standard der Vereinten Nationen mit Nachrichtentypen für fast alle Geschäftsvorfälle. Branchen legen Teilmengen fest, sogenannte Subsets, etwa **EANCOM** im Handel oder die Empfehlungen des VDA in der Automobilindustrie.
- **ANSI X12:** der in Nordamerika verbreitete Standard.
- **XML- und JSON-basierte Formate:** neuere Standards für dieselben Inhalte, etwa GS1 XML.
- **Peppol:** ein europäisches Netz mit gemeinsamen Regeln für den Austausch von Bestellungen und Rechnungen, ursprünglich für öffentliche Beschaffung, zunehmend auch zwischen Unternehmen (E·3).

**Übertragungswege:** Früher über Mehrwertnetze von Dienstleistern, heute meist über das Internet, etwa mit dem Protokoll **AS2** (gesicherte Übertragung mit Empfangsbestätigung), über SFTP oder über EDI-Dienstleister, die Formate übersetzen und viele Partner anbinden. Für ein mittelständisches Unternehmen ist ein solcher Dienstleister meist günstiger, als jede Verbindung selbst zu bauen.

## 3. Identifikation

Zwischenbetriebliche Integration braucht eindeutige Kennungen, die alle Partner verstehen. Die Organisation **GS1** vergibt weltweit genutzte Nummern:

- **GTIN** (Global Trade Item Number, früher EAN): identifiziert ein Produkt, etwa die Variante „Trekking 625, Rahmen M, Grau“. Sie steht im Strichcode.
- **GLN** (Global Location Number): identifiziert Unternehmen und Orte, etwa das Lager eines Händlers.
- **SSCC** (Serial Shipping Container Code): identifiziert ein Packstück oder eine Palette in der Lieferung.
- **Digital Link:** ein QR-Code, der eine GTIN mit einer Internetadresse verbindet und so zu Produktinformationen, Anleitungen oder dem Produktpass führt (E·5).

Ohne gemeinsame Kennungen muss jeder Partner Zuordnungstabellen pflegen, und jede neue Variante erzeugt Arbeit und Fehler.

## 4. EDI oder API

| | EDI | API |
|---|---|---|
| **Kommunikation** | asynchron, Dokumente | synchron oder asynchron, Abfragen und Ereignisse |
| **Standardisierung** | hoch, branchenweit | meist je Anbieter |
| **Echtzeit** | eingeschränkt | ja |
| **Einstieg für Partner** | Konverter oder Dienstleister | Entwicklung je Schnittstelle |
| **Stärke** | robuste Massenabwicklung von Geschäftsdokumenten | Abfragen wie Bestand und Termin, Statusverfolgung, neue Dienste |

EDI ist alt, aber in Lieferketten weiterhin das Rückgrat, gerade weil es standardisiert ist: Ein Händler mit EDI kann mit Hunderten Lieferanten nach denselben Regeln arbeiten. APIs ergänzen es, wo Echtzeit nötig ist, etwa für die Verfügbarkeitsprüfung oder die Sendungsverfolgung. Viele Unternehmen nutzen beides: EDI für Bestellung, Avis und Rechnung, APIs für Abfragen.

## 5. Daten aus Dokumenten

Viele Partner werden nie EDI oder APIs nutzen. Sie schicken Bestellungen als PDF oder E-Mail. Hier haben sich die Möglichkeiten stark verbessert: Sprachmodelle und Dokumentenerkennung lesen auch unbekannte Formate zuverlässig genug, um daraus strukturierte Datensätze zu erzeugen. Die Architektur folgt dem Muster aus C·11: Das Modell erzeugt einen Entwurf, deterministische Prüfungen gleichen ihn mit Stammdaten, Preisen und Konditionen ab, und nur bei Abweichungen prüft ein Mensch. So lässt sich auch der „lange Schwanz“ kleiner Partner weitgehend automatisch einbinden, ohne dass sie ihre Systeme ändern müssen.

## Velora

1. Entwirf die EDI-Kette mit den drei größten Händlerverbünden. Welche Nachrichten, welcher Standard, welcher Übertragungsweg?
2. Velora vergibt bisher eigene Artikelnummern. Welche Vorteile hätten GTINs für alle Varianten? Was kostet die Umstellung?
3. Entwirf den Ablauf für Bestellungen kleiner Händler per E-Mail mit automatischer Erfassung und Prüfung.

**Zum Ausprobieren:** [Semantic Pipelines](https://vinhoven.de/lab/semantic), Nachrichten an einen Shop werden automatisch Themen zugeordnet, Unsicheres geht an einen Menschen.

Erwartungshorizont: [Lösungshinweise zu E·2](../loesungshinweise.md#e2)

## Kontrollfragen

1. Wozu dient ein Lieferavis?
   <details><summary>Lösungshinweis</summary>Es kündigt die Lieferung mit Packstücken, Inhalt und Seriennummern vor der Ankunft an, sodass der Empfänger planen und den Wareneingang per Scan buchen kann.</details>
2. Was ist eine GLN?
   <details><summary>Lösungshinweis</summary>Eine weltweit eindeutige Nummer für Unternehmen und Orte, etwa Lager oder Lieferadressen.</details>
3. Wann ist eine API dem EDI vorzuziehen?
   <details><summary>Lösungshinweis</summary>Wenn Echtzeitabfragen nötig sind, etwa für Bestand, Termine oder Sendungsstatus.</details>

## Literatur

- GS1 Germany. *EANCOM und GS1-Standards*. [gs1-germany.de](https://www.gs1-germany.de)
- UNECE. *UN/EDIFACT*. [unece.org](https://unece.org/trade/uncefact/introducing-unedifact)
- OpenPeppol. [peppol.org](https://peppol.org)
- Hohpe, G. & Woolf, B. (2003). *Enterprise Integration Patterns*. Addison-Wesley.

[← E·1](01-grundbegriffe-des-e-business.md) · [Übersicht](../README.md) · [Weiter: E·3 →](03-e-rechnung.md)
