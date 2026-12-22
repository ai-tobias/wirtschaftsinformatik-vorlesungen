# Lösungshinweise · B · Integrierte Anwendungssysteme

Die Hinweise sind ein Erwartungshorizont, keine Musterlösung. Sie nennen, was eine gute Antwort enthält und wo typische Fehler liegen. Versuch die Aufgabe erst selbst, dann vergleiche. Abweichende Antworten sind richtig, wenn sie gut begründet sind.

## B·1

- Fluss: Händlerportal → nächtlicher Dateiexport → ERP (Auftrag) → Planungstabellen (Einplanung, von Hand) → Montage (Strichliste) → Versand → Rechnung im ERP; Seriennummern separat, Liefertermin per Telefon oder E-Mail zurück an den Händler.
- Teuerste Stellen: (1) Liefertermin von Hand, weil er Ziel 1 direkt verfehlt und Rückfragen erzeugt; (2) Planung in Tabellen, weil Bedarfe und Kapazitäten nicht zusammenpassen; (3) Seriennummern ohne Auftragsbezug, weil Rückrufe und Garantie teuer werden. Gute Antworten begründen „teuer“ mit Häufigkeit mal Folgekosten.

## B·2

1. Ebene 0: E-Bike (Variante). Ebene 1: Rahmen-Baugruppe, Antrieb (Motor, Akku, Display), Laufräder, Bremsanlage, Anbauteile. Ebene 2: z. B. Laufrad aus Felge, Nabe, Speichen, Reifen; Antrieb aus Motor, Akku, Kabelbaum, Sensor.
2. Änderungsantrag, Bewertung (Kosten, Zulassung, Kompatibilität), Freigabe, Änderung der Stücklisten mit Gültigkeitsdatum, Information an Einkauf, Produktion und Service. Seriennummern: Alte und neue Akkus müssen unterscheidbar bleiben, damit Ersatzteile und Rückrufe der richtigen Variante zugeordnet werden.
3. Hersteller, Modell und Chemie, Kapazität und Energie, Herkunft kritischer Rohstoffe, CO₂-Fußabdruck, Recyclinganteile, Angaben zu Haltbarkeit und Demontage, Seriennummer je Akku.

## B·3

1. Bestände (ERP), geplante Zugänge aus Produktion und Einkauf (Tabellen, ERP), bereits reservierte Aufträge (ERP, Portal mit Verzögerung), Montagekapazität (Tabellen), Wiederbeschaffungszeiten kritischer Teile (Einkauf). Eine Prüfung braucht alle fünf in einem System oder in Echtzeit verbunden.
2. Erst den Zweck jeder Regel klären und mit Umsatzdaten prüfen, welche überhaupt genutzt werden. Dann auf die Mechanismen des Standards abbilden (Konditionsarten, Staffeln), den Rest streichen oder als Ausnahme mit Freigabe führen. Ein Nachbau eins zu eins verbiegt den Standard (D·8).
3. Klassifizieren, Felder extrahieren, gegen Stammdaten prüfen. Pflichtprüfungen: Händler bekannt und Absender berechtigt, Artikelnummern existieren, Mengen plausibel, Preise und Konditionen aus dem System statt aus der Mail, Kreditlimit, Dublettenprüfung. Unsichere Fälle gehen an einen Menschen. Ein Sprachmodell entscheidet nicht über Preise.

## B·4

1. Akku und Motor: A-Teile mit hohem Wert; Akku eher Y (saisonal), Motor X/Y. Rahmen: A/B. Bremse: B, X. Sattel: C, X. Schrauben: C, X. Strategie: A-Teile eng disponieren, mit Lieferanten abstimmen und Risiko streuen; C-Teile vereinfachen (Kanban, Lieferantenlager).
2. Risiken: Ausfall des einzigen Lieferanten, lange Wiederbeschaffung, Kapitalbindung, Abhängigkeit bei Preisen. Maßnahmen: zweite Quelle qualifizieren, Rahmenvertrag mit Kapazitätszusage, Sicherheitsbestand für die Saison, Frühwarnung über Vorlieferanten (E·4).
3. Meldebestand = Verbrauch × Wiederbeschaffungszeit + Sicherheitsbestand = 900 × 3 + 1.000 = **3.700 Stück**.

## B·5

1. Bruttobedarf in KW 14: 600 Motoren. Verfügbar: 220 auf Lager + 200 Zugang in KW 12 − 50 Sicherheitsbestand = 370. Nettobedarf: 600 − 370 = **230 Motoren**, wegen einer Woche Vorlauf bereitzustellen in **KW 13**.
2. Probleme: keine Verbindung zu Beständen und Aufträgen, kein Abgleich mit Kapazität, Wissen bei zwei Personen und fehleranfällige Formeln. Voraussetzungen: vollständige und gepflegte Stücklisten, Arbeitspläne mit Zeiten, korrekte Wiederbeschaffungszeiten und Bestände.
3. Vorproduktion auf Lager in den Wintermonaten für gängige Varianten, Montage nach Auftrag für seltene Varianten, Saisonbedarf mit Händlern früh abstimmen (Vororder), Kosten der Lagerhaltung gegen entgangene Umsätze abwägen.

## B·6

1. Start und Ende je Rad mit Seriennummer, Linie und Station, Stillstände mit Grund, Ausschuss und Nacharbeit, eingebaute Akku-Seriennummer. Ziel: ERP (Rückmeldung zum Auftrag), Rückverfolgung (B·7) und Kennzahlen (B·10).
2. Verfügbarkeit = 14 / 16 = 87,5 %. Leistung = 57 / 60 = 95 %. Qualität = 96 %. **OEE = 0,875 × 0,95 × 0,96 ≈ 79,8 %**.
3. Gute Kandidaten: BDE mit Seriennummernerfassung (Ziele 1, 2 und 3 zugleich) oder vorausschauende Instandhaltung in der Lackiererei. Begründung über den Engpass: Wenn die Lackiererei der Engpass ist, bringt jede gewonnene Stunde dort direkte Lieferfähigkeit.

## B·7

1. Wareneingang: Akku-Seriennummern aus dem Lieferavis (EDI) übernehmen. Montage: Scan Rahmen- und Akku-Seriennummer an der Station, Zuordnung zum Auftrag. Versand: Scan beim Verladen, Zuordnung zum Händler. Service: Akkutausch beim Händler über Portal oder App mit Scan. Geräte: Handscanner, Kameras an der Linie.
2. Soll: Abfrage Charge → Akkus → Räder → Händler, Ergebnis in Minuten, gezielte Information der betroffenen Händler und Endkunden. Heute: Tage oder Wochen mit manueller Suche und vorsorglichem Rückruf zu vieler Räder.
3. Seriennummer, Konfiguration und Ersatzteile, Wartungs- und Reparaturhistorie, Software-Stände, Fehlerprotokolle des Antriebs. Nach dem Data Act können Nutzer die Daten vernetzter Räder und Dritte in ihrem Auftrag Zugang verlangen; Velora sollte Schnittstellen vorsehen, statt Einzelanfragen von Hand zu bedienen.

## B·8

1. Stammdaten der Beschäftigten, Arbeitszeiten, Zulagen, Fehlzeiten, Bankverbindung, Steuer- und Sozialversicherungsdaten, teils Gesundheitsdaten. Schutz: verschlüsselte Übertragung, Zugriff nur für Berechtigte, Protokolle, Datensparsamkeit. Vertrag: Auftragsverarbeitung nach Art. 28 DSGVO.
2. Erlöse je Händler (Rechnungen), Rabatte und Boni, variable Kosten je Variante (Stückliste, Montage), Frachtkosten, Garantie- und Kulanzkosten je Händler. Quellen: ERP, Ticketsystem, Logistikdienstleister.
3. Eingang ohne Erfassung, Zuordnung zu Bestellung und Wareneingang, automatische Drei-Wege-Prüfung, Kontierung, Freigabe bei Abweichung unter Schwelle, Zahlung. Von Hand bleiben Abweichungen und neue Lieferanten.

## B·9

1. Beispiele: Variantenkonfiguration für 3.000 Varianten, Seriennummernverwaltung mit Rückverfolgung, offene Schnittstellen (APIs, Ereignisse), E-Rechnung in beiden Richtungen, Verfügbarkeitsprüfung mit Kapazität, Datenexport beim Ausstieg.
2. Dafür: Betrieb und Updates beim Anbieter, entlastet vier Leute, gesetzliche Änderungen kommen mit. Dagegen: weniger Anpassung, Release-Takt des Anbieters, Abhängigkeit. Clean Core: Anpassungen außerhalb des Kerns über Schnittstellen, damit Updates möglich bleiben; für Velora die Voraussetzung, damit SaaS funktioniert.
3. Händlerbestellung mit verbindlichem Liefertermin; Rückruf für eine Akku-Charge; Wochenbericht mit Absatz, Marge und Lieferzeit, jeweils mit echten Velora-Daten statt Demo-Daten.
4. Kern: Finanzen, Einkauf, Lager, Aufträge, Produktionsplanung. Eigenständig: Händlerportal, Webshop, Seriennummern- und Servicedienste, Analytik; Lohn bleibt beim Dienstleister.

## B·10

1. Beispiele (je mit Definition, Verantwortung, Quelle, Zielwert): Liefertreue, durchschnittliche Lieferzeit, Absatz je Woche, Deckungsbeitrag, Auftragsbestand, Bestandsreichweite kritischer Teile, Garantiefälle je 1.000 Räder. Höchstens sieben, sonst ist die Steuerung nicht mehr wöchentlich leistbar.
2. Liefertreue: Termine werden großzügiger zugesagt. Lieferzeit: schwierige Aufträge werden liegen gelassen. Absatz: Druck in den Handel, Rabatte steigen. Gegenmittel: Kennzahlen paarweise lesen (Liefertreue mit Lieferzeit, Absatz mit Marge), Definitionen festschreiben.
3. Zerlegen nach Menge und Preis, nach Kanal, Händlergruppe, Region, Modell und Variante, nach Lieferfähigkeit (nicht lieferbar oder nicht nachgefragt?) und zeitlich nach Woche.

## B·11

1. Faktentabelle Absatz (Menge, Umsatz, Rabatt, Deckungsbeitrag); Dimensionen Zeit, Händler, Variante bzw. Modell, Kanal, Region.
2. ERP (Aufträge, Rechnungen, Bestände), Händlerportal, Webshop, Planung, BDE, Ticketsystem. Probleme: unterschiedliche Händlernummern, fehlende Zeitstempel, unvollständige Stücklisten und Kosten.
3. Ein sauberes semantisches Modell mit festgelegten Kennzahlen, geklärte Rechte, eine geprüfte Datenqualität und Testfragen mit bekannten Antworten. Sonst erzeugt der Assistent schnell falsche Zahlen.

## B·12

1. Fahrrad, Kaufpreis und Konfiguration, Vertragsnummer, Arbeitgeber und Beschäftigter (soweit nötig), Lieferung und Übergabe, Rechnung an die Leasinggesellschaft, Wartungs- und Versicherungsfälle, Rückgabe am Vertragsende.
2. Vertragsverwaltung für Abos, wiederkehrende Abrechnung, Terminplanung für Inspektionen mit Händlern, Schadensabwicklung mit dem Versicherer, Kundenkonto für Endkunden. Ein reiner Hersteller kennt seine Endkunden kaum.
3. Inhalte einmal strukturiert erstellen und mehrfach verwerten (Content Management, Rechte, Formate): ein PIM liefert Bilder und Texte in den Formaten, die Händler brauchen.
