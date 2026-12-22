# D·8 Standard oder Individual, Make or Buy

> Vorlesung D · Termin 8 von 12

## Lernziele

- Du triffst die Entscheidung zwischen Standard- und Individualsoftware strukturiert.
- Du unterscheidest Customizing, Erweiterung und Modifikation.
- Du kennst Formen des IT-Sourcings und gestaltest Verträge und Lieferantensteuerung.

## 1. Standard oder individuell

| | Standardsoftware | Individualsoftware |
|---|---|---|
| **Kosten** | Lizenz oder Abo, geringere Entwicklungskosten | hohe Entwicklungskosten, keine Lizenzen |
| **Zeit bis zur Nutzung** | kürzer | länger |
| **Passgenauigkeit** | Prozesse passen sich an | genau zugeschnitten |
| **Weiterentwicklung** | durch Hersteller, für viele Kunden, auch für neue Gesetze | eigene Verantwortung |
| **Abhängigkeit** | vom Hersteller | von eigenen Entwicklern oder Dienstleistern |

Eine bewährte Leitlinie: **Standard für das, was alle gleich machen, Eigenentwicklung für das, was einen unterscheidet.** Buchhaltung, Lohn und Lager sind selten Wettbewerbsvorteile. Ein Konfigurator für Händler oder ein besonderer Serviceprozess vielleicht schon. Die Unterscheidung in Kern-, unterstützende und generische Subdomänen (C·5) gibt dafür das Werkzeug.

Die Kosten der Eigenentwicklung haben sich verschoben: KI-gestützte Programmierwerkzeuge und Low-Code-Plattformen machen das Bauen kleinerer Anwendungen deutlich günstiger. Das Betreiben, Absichern, Integrieren und Weiterentwickeln über Jahre wird dadurch aber kaum billiger. Gerade diese Kosten entscheiden über die Gesamtkosten (D·5).

## 2. Customizing, Erweiterung, Modifikation

Bei Standardsoftware gibt es drei Arten der Anpassung:

- **Customizing:** Einstellen vorgesehener Parameter, etwa Belegarten, Preisfindung oder Freigabestufen. Bleibt bei Updates erhalten.
- **Erweiterung:** eigene Funktionen über vorgesehene Erweiterungspunkte oder außerhalb des Kerns auf einer Erweiterungsplattform, angebunden über Schnittstellen (Clean Core, B·9). Bleibt bei Updates meist funktionsfähig, muss aber getestet werden.
- **Modifikation:** Ändern des Herstellercodes. Muss bei jedem Update nachgezogen werden, macht das System auf Dauer teuer und blockiert Updates. Velora erlebt das gerade mit seinem ERP.

Bei Cloud-Software ist Modifikation meist gar nicht möglich. Das ist eine Einschränkung und zugleich ein Schutz vor sich selbst.

## 3. Sourcing

**Sourcing** entscheidet, wer IT-Leistungen erbringt:

| Form | Beispiel |
|---|---|
| **Insourcing** | eigenes Team betreibt und entwickelt |
| **Outsourcing** | ein Dienstleister übernimmt Betrieb oder Entwicklung vollständig |
| **Selektives Sourcing** | einzelne Leistungen werden vergeben, etwa Arbeitsplatzbetreuung oder Lohn |
| **Cloud-Sourcing** | Bezug standardisierter Dienste, IaaS bis SaaS (A·6) |
| **Nearshore/Offshore** | Erbringung in Ländern mit geringeren Kosten |

Die Entscheidung folgt ähnlichen Fragen wie Standard oder Individual: Ist die Leistung ein Wettbewerbsvorteil? Kann ein Dienstleister sie besser oder günstiger erbringen, weil er sie für viele Kunden erbringt? Welches Wissen muss im Haus bleiben, um den Dienstleister steuern zu können? Eine bewährte Regel: **Man kann Aufgaben auslagern, aber keine Verantwortung.** Wer seine IT vollständig auslagert, braucht trotzdem Menschen, die Anforderungen formulieren, Leistungen prüfen und Verträge steuern können.

## 4. Verträge und Lieferantensteuerung

Gute IT-Verträge regeln:

- **Leistungen und Qualität:** Service-Level-Vereinbarungen mit messbaren Werten (Verfügbarkeit, Reaktions- und Lösungszeiten) und Folgen bei Verfehlung,
- **Daten:** Wo liegen sie, wer darf zugreifen, Auftragsverarbeitung nach Art. 28 DSGVO, Export in offenen Formaten jederzeit,
- **Ausstieg:** Unterstützung beim Wechsel, Fristen, Kosten. Der Data Act verpflichtet Cloud-Anbieter, einen Wechsel zu ermöglichen, und schafft Wechselentgelte bis Januar 2027 ab (A·6),
- **Sicherheit:** Nachweise wie Zertifizierungen und Prüfberichte, Meldung von Vorfällen, Prüfrechte,
- **Preise:** Entwicklung über die Laufzeit, Mengenstaffeln, Kündigungsrechte bei Preiserhöhung,
- **Unterauftragnehmer:** Wer ist noch beteiligt, auch Anbieter von KI-Modellen?

NIS2 und DORA verlangen ausdrücklich, Risiken durch Dienstleister zu steuern. Ein **Lieferantenregister** mit Kritikalität, Verträgen, Ausstiegsplänen und regelmäßiger Bewertung wird damit zur Pflicht für betroffene Unternehmen und ist für alle anderen sinnvoll.

## 5. KI-Dienste beschaffen

KI-Dienste sind ein eigener Beschaffungsfall. Zu klären sind:

- **Datenverwendung:** Werden Eingaben zum Training genutzt? Wie lange werden sie gespeichert?
- **Ort und Recht:** Wo werden Daten verarbeitet, welchem Recht unterliegt der Anbieter?
- **Modellwechsel:** Was passiert, wenn der Anbieter das Modell ändert oder abkündigt? Bewertungen (C·11) müssen dann neu laufen.
- **Rolle nach KI-Verordnung:** Ist das Unternehmen nur Betreiber oder durch Anpassungen selbst Anbieter mit weitergehenden Pflichten?
- **Alternative:** Wäre ein offenes Modell im eigenen Betrieb oder bei einem europäischen Anbieter möglich, und was kostet das?

## Velora

1. Ordne jedes System der Velora-Landschaft in Standard oder Individual ein und begründe es mit der Leitlinie.
2. Velora lagert die Lohnabrechnung aus. Welche Leistungen und Pflichten muss der Vertrag regeln?
3. Welches Wissen muss Velora im Haus behalten, wenn der Betrieb des neuen ERP an einen Dienstleister vergeben wird?

Erwartungshorizont: [Lösungshinweise zu D·8](../loesungshinweise.md#d8)

## Kontrollfragen

1. Was unterscheidet Customizing, Erweiterung und Modifikation?
   <details><summary>Lösungshinweis</summary>Customizing nutzt vorgesehene Einstellungen, Erweiterungen nutzen vorgesehene Erweiterungspunkte oder laufen außerhalb des Kerns, Modifikationen ändern den Herstellercode und müssen bei jedem Update nachgezogen werden.</details>
2. Warum kann man Aufgaben, aber keine Verantwortung auslagern?
   <details><summary>Lösungshinweis</summary>Das Unternehmen haftet weiter für Ergebnisse, Datenschutz und Sicherheit gegenüber Kunden, Behörden und Gesetz. Es braucht eigene Fähigkeiten zur Steuerung.</details>
3. Welche Fragen sind bei KI-Diensten besonders zu klären?
   <details><summary>Lösungshinweis</summary>Datenverwendung zum Training, Speicherdauer, Verarbeitungsort und anwendbares Recht, Umgang mit Modellwechseln, Rolle nach KI-Verordnung, Alternativen.</details>

## Literatur

- Krcmar, H. (2015). *Informationsmanagement* (6. Aufl.), Kapitel zum Sourcing. Springer Gabler.
- Lacity, M. C. & Willcocks, L. P. (2012). *Advanced Outsourcing Practice*. Palgrave Macmillan.
- Verordnung (EU) 2023/2854 (Data Act), Kapitel VI. [eur-lex.europa.eu](https://eur-lex.europa.eu/eli/reg/2023/2854/oj)

[← D·7](07-projekte-und-vorgehensmodelle.md) · [Übersicht](../README.md) · [Weiter: D·9 →](09-einfuehrung-und-akzeptanz.md)
