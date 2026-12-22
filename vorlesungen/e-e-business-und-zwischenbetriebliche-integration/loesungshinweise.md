# Lösungshinweise · E · E-Business und zwischenbetriebliche Integration

Die Hinweise sind ein Erwartungshorizont, keine Musterlösung. Sie nennen, was eine gute Antwort enthält und wo typische Fehler liegen. Versuch die Aufgabe erst selbst, dann vergleiche. Abweichende Antworten sind richtig, wenn sie gut begründet sind.

## E·1

1. B2B: Händler (Portal, E-Mail, Telefon), Lieferanten (E-Mail, PDF, teils EDI), Leasinggesellschaften (Portal, Datei), Paketdienste und Speditionen (Webportal), Lohndienstleister (Datei). B2C: Endkunden über den Webshop.
2. Händlerbestellungen (Menge und Fehler durch Abtippen), Akku- und Rahmenlieferanten (Wert, Seriennummern, Rechnungen), Leasinggesellschaften (viele Vorgänge mit festen Abläufen).
3. Ein einfaches Portal oder strukturierte E-Mail mit automatischer Erfassung auf Velora-Seite, nicht eigene IT beim Händler. Velora trägt den Integrationsaufwand, weil Velora den Nutzen hat.

## E·2

1. Nachrichten: Bestellung, Bestellbestätigung, Lieferavis, Rechnung. Standard etwa EDIFACT oder ein branchenüblicher XML-Standard, Übertragung über AS2 oder einen EDI-Dienstleister.
2. Eindeutige, weltweit gültige Nummern, einfachere Abstimmung mit Händlern, Marktplätzen und dem Batteriepass. Kosten: Mitgliedschaft und Nummernkreis, Umstellung der Stammdaten, Etiketten und Systeme.
3. Eingang → Klassifikation → Extraktion → Prüfung gegen Stammdaten, Preise und Kreditlimit → automatische Anlage bei vollständiger Prüfung, sonst Freigabe durch den Innendienst → Bestätigung mit Liefertermin an den Händler.

## E·3

1. Velora liegt weit über 800.000 € Vorjahresumsatz und muss ab dem **1. Januar 2027** E-Rechnungen ausstellen. Vorher nötig: Ausgabe in XRechnung oder ZUGFeRD, Versandweg je Händler, vollständige Stammdaten (USt-IdNr., Adressen, Bestellbezüge, ggf. Leitweg).
2. Eingang, Validierung, Zuordnung zu Bestellung und Wareneingang, Drei-Wege-Abgleich, Kontierung, Freigabe nach Schwelle, Zahlung. Der Anteil ohne Menschen hängt von sauberen Bestellungen, gepflegten Stammdaten und dem Anteil der Abweichungen ab, nicht von der Technik.
3. Prüfen, ob der Lieferant noch unter die Übergangsregel fällt (Vorjahresumsatz bis 800.000 € bis Ende 2027). Wenn nicht, ist das PDF keine ordnungsgemäße Rechnung; eine E-Rechnung anfordern, um den Vorsteuerabzug nicht zu gefährden.

## E·4

1. Bedarfsschwankungen verstärken sich stufenweise durch Prognosen auf Basis von Bestellungen statt Abverkäufen, Losgrößen, Preisaktionen und Rationierung mit Hamsterbestellungen. In der Pandemie haben Händler und Velora mehrfach bestellt, danach kamen alle Lieferungen gleichzeitig.
2. Wöchentliche Übermittlung von Abverkäufen und Beständen, automatisch über Kassen- und Warenwirtschaftssysteme. Gegenleistung: bessere Lieferzusagen, Nachschubvorschläge, Konditionen. Vertrag: Zweck der Nutzung, Vertraulichkeit, kartellrechtliche Grenzen beim Austausch, Datenformat.
3. Herkunft der Zellen, Hersteller der Zellen und weiterer Vorlieferanten, Standorte, Kapazitäten, finanzielle Stabilität, Lieferzeiten. Gute Antworten nennen auch Signale wie Verzögerungen bei Lieferavisen.

## E·5

1. In Verkehr bringt, wer die Batterie zuerst auf dem EU-Markt bereitstellt. Sitzt der Akkulieferant in der EU, ist er Hersteller und für den Pass verantwortlich; importiert Velora die Akkus oder bringt sie unter eigener Marke in Verkehr, wird Velora selbst verantwortlich. Gute Antworten erkennen, dass die Antwort von Sitz und Kennzeichnung abhängt.
2. Hersteller, Modell, Seriennummer, Chemie, Kapazität, Leistungs- und Haltbarkeitswerte, CO₂-Fußabdruck, Recyclinganteile, Sorgfaltspflichten in der Lieferkette, Hinweise zu Demontage. Datenfluss: Lieferant stellt die Daten je Seriennummer per Schnittstelle bereit, Velora verknüpft sie mit dem Rad.
3. Rollen klären (sofort), Datenanforderung an Lieferanten (Verträge), Seriennummernverfolgung (B·7) einführen, Systemanbieter für den Pass wählen, Probeläufe, Go-live vor dem 18. Februar 2027. Ohne Seriennummernverfolgung ist der Pass nicht zu befüllen.

## E·6

1. Heute vorhanden: Shop und Katalog (gemietet), Zahlung, Versand. Fehlend oder schwach: PIM, Bestand und Verfügbarkeit in Echtzeit, Bestellabwicklung, Retourenprozess, Kundenservice mit CRM.
2. Kunde bestellt online, wählt einen Händler, der Händler erhält die Bestellung und eine Provision, übergibt das Rad mit Einstellung und Probefahrt. Daten: Bestellung und Kunde an den Händler, Bestand beim Händler oder Velora, Status an den Kunden, Abrechnung zwischen Velora und Händler.
3. Gute Beratung vor dem Kauf (Größenrechner, Probefahrt beim Händler), Übergabe mit Einstellung, klare Produktdaten, Gründe für Retouren auswerten.

## E·7

1. Marktplatz: Reichweite, aber Provision, Preisdruck, Kundendaten beim Betreiber und Konflikt mit den Händlern. Gute Antworten schlagen eine begrenzte Präsenz vor (z. B. Zubehör), statt alles zu verlagern.
2. Seiten: Verkäufer gebrauchter Räder und Käufer, ggf. Werkstätten. Henne-Ei: mit eigenem Angebot starten (geprüfte Rückläufer, Leasingrückgaben), Händler als erste Anbieter, Batteriepass und Seriennummernhistorie als Vertrauensvorteil.
3. Kontaktstelle, Melde- und Abhilfeverfahren für rechtswidrige Inhalte, transparente Bedingungen, Nachverfolgbarkeit gewerblicher Anbieter, Gestaltung ohne Dark Patterns, Informationen zur Moderation und, außer für Klein- und Kleinstunternehmen, Transparenzberichte.

## E·8

1. Kundensegmente (Händler, Leasingnehmer, Direktkunden), Wertangebot (hochwertige E-Bikes), Kanäle (Fachhandel, Shop, Leasing), Beziehung (über Händler), Einnahmen (Verkauf), Ressourcen (Marke, Werk, Varianten), Aktivitäten (Entwicklung, Montage), Partner (Lieferanten, Händler, Leasing), Kosten (Material, Montage, Vertrieb).
2. Kunde: Unternehmen mit Dienstradflotte. Wert: Mobilität ohne Aufwand. Einnahmen: monatliche Gebühr. Partner: Händler für Wartung, Versicherer. Ressourcen: Flottenverwaltung, Seriennummerndaten.
3. Vertrags- und Flottenverwaltung, wiederkehrende Abrechnung, Wartungsplanung mit Händlern, Schadensabwicklung. Kennzahlen: aktive Verträge, Kündigungsquote, Auslastung, Wartungskosten je Rad, Deckungsbeitrag je Vertrag.

## E·9

1. Produktbilder, Texte, Explosionszeichnungen, Handbücher, Konfiguratordaten, Schulungsvideos. Mehrfach verwertbar in Shop, Händlershops, Marktplätzen, Service und Schulung.
2. Basis kostenlos (Produktwissen online), Plus (Werkstattschulungen mit Zertifikat), Premium (Diagnosezugang, Technikhotline). Unterscheidung über Tiefe, Zertifikat und Support.
3. Kennzeichnungspflichten nach der KI-Verordnung bei täuschend echten Inhalten (Transparenz ab August 2026), Urheber- und Nutzungsrechte, Wettbewerbsrecht (keine irreführenden Darstellungen), Produktdaten müssen trotzdem stimmen.

## E·10

1. Bei 3.000 bis 8.000 €: Vorkasse per Überweisung bzw. Echtzeitüberweisung, Kreditkarte, Ratenkauf und Finanzierung, gängige Wallets. Kauf auf Rechnung nur mit Bonitätsprüfung oder über einen Anbieter.
2. SEPA-Lastschrift mit Mandat oder hinterlegte Karte. Bei Rücklastschrift: Benachrichtigung, erneuter Einzug, Mahnstufen, Sperre der Leistung nach Vertrag, Kosten der Rücklastschrift weiterberechnen.
3. Zahlungseingang auf dem eigenen Konto bestätigt, Betrag und Verwendungszweck stimmen, Plausibilität von Kunde und Lieferadresse (Betrugsmuster), Abgleich des Empfängernamens; erst dann Freigabe für den Versand.

## E·11

1. Checkliste: Pflichtinformationen vor der Bestellung, Bestellbutton „zahlungspflichtig bestellen“, Bestätigung, Widerrufsbelehrung und Widerrufsfunktion ab 19. Juni 2026, Gewährleistung, Cookie-Einwilligung mit gleichwertigem Ablehnen, Newsletter mit Double Opt-in, Preisangaben mit 30-Tage-Bezug, Produktsicherheitsangaben, Barrierefreiheit, Kündigungsbutton bei Abos.
2. Der Händler muss Aktualisierungen für den Zeitraum bereitstellen, den Kunden erwarten können (§ 475b BGB); der Cyber Resilience Act verlangt Sicherheitsupdates über den Unterstützungszeitraum, in der Regel mindestens fünf Jahre. Organisation: festgelegter Unterstützungszeitraum, Updateprozess, Information von Händlern und Kunden.
3. Bedienung per Tastatur, ausreichende Kontraste, Alternativtexte, verständliche Fehlermeldungen im Bestellablauf, eine Erklärung zur Barrierefreiheit.

## E·12

1. Quellen: Handbücher, Ersatzteilkatalog, Garantiebedingungen, Auftragsstatus. Aktionen: Status abfragen, Ersatzteil vorschlagen, Garantiefall vorbereiten. Übergabe an Menschen bei Kulanz, Unfällen, Unzufriedenheit oder unsicherer Antwort.
2. Darf: informieren, Termine und Status nennen. Darf nicht: Preise, Rabatte, Liefertermine oder Garantieleistungen verbindlich zusagen. Prüfung mit Testfragen, Stichproben und Kennzeichnung als KI.
3. Strukturierte, maschinenlesbare Produktdaten (Preis, Reichweite nach Norm, Verfügbarkeit), aktuelle Feeds und Schnittstellen, Angaben, die zu den Fragen passen. Was ein Assistent nicht lesen kann, findet er nicht.
