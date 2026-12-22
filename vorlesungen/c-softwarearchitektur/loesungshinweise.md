# Lösungshinweise · C · Softwarearchitektur

Die Hinweise sind ein Erwartungshorizont, keine Musterlösung. Sie nennen, was eine gute Antwort enthält und wo typische Fehler liegen. Versuch die Aufgabe erst selbst, dann vergleiche. Abweichende Antworten sind richtig, wenn sie gut begründet sind.

## C·1

1. Nutzergruppen: Händler, Endkunden, Innendienst, Planung, Montage, Service, Controlling, Geschäftsführung. Systeme: ERP, Händlerportal, Webshop, Planungstabellen, Seriennummern-Datenbank, Ticketsystem, Lohn extern. Partner: Lieferanten, Leasinggesellschaften, Paketdienste, Steuerbüro.
2. Das stark angepasste ERP als Mittelpunkt, der Dateiexport als einzige Verbindung zum Portal, die Seriennummern als eigene Datenbank ohne Auftragsbezug.
3. Die Architektur muss so wenige Teile haben, wie vier Leute verstehen und betreiben können; Schnittstellen zu Dienstleistern werden zu Organisationsgrenzen und brauchen klare Verträge.

## C·2

1. Jedes Szenario mit Quelle, Auslöser, Umgebung, Artefakt, Reaktion, Messgröße. Beispiel: „Ein Händler (Quelle) bestellt in der Saisonspitze (Umgebung) über das Portal (Artefakt); die Bestellung (Auslöser) wird mit Liefertermin bestätigt (Reaktion) in unter fünf Sekunden für 95 % der Fälle (Messgröße).“
2. Plausibel: ERP RTO 4 h, RPO 15 min; Webshop RTO 1 h, RPO 5 min; Händlerportal RTO 2 h, RPO 15 min. Begründung mit Umsatz pro Stunde in der Saison und den Kosten verlorener Aufträge.
3. Beispiel: Verfügbarkeit, Änderbarkeit, Sicherheit. Konflikte: Verfügbarkeit gegen Kosten, Sicherheit gegen Bedienbarkeit für Händler, Änderbarkeit gegen Einfachheit.

## C·3

1. Module: Katalog und Preise, Bestellung, Verfügbarkeit, Händlerkonto und Rechte, Garantie und Service, Dokumente. Jedes Modul besitzt seine Daten; andere lesen nur über dessen Schnittstelle.
2. Kein Modul greift auf Tabellen eines anderen zu; die Domänenschicht hängt nicht von der Datenbank ab; zyklische Abhängigkeiten zwischen Modulen sind verboten. Geprüft mit Architekturtests in der Pipeline.
3. Wenn ein Modul ganz anders skalieren muss, ein eigenes Team bekommt, einen anderen Freigaberhythmus oder eine eigene Sicherheitszone braucht.

## C·4

1. Teamgröße: ein Team von vier, also keine Blockaden. Lastprofil: kaum Unterschiede. Verfügbarkeit: mit Ausnahme des Shops gering. Sicherheit: keine getrennten Zonen nötig. Betriebsfähigkeit: fehlt. Ergebnis: 25 Microservices sind für Velora falsch, ein modularer Monolith mit wenigen herausgelösten Teilen passt.
2. Bestand, Auftragsstatus und Seriennummern profitieren am meisten. Ereignisse etwa `BestellungAngenommen` (Auftrags-ID, Händler, Positionen; Abnehmer: Lager, Planung, Portal), `RadMontiert` (Seriennummer, Akku, Auftrag; Abnehmer: Rückverfolgung, Portal), `BestandGeaendert` (Variante, Menge; Abnehmer: Shop, Portal).
3. Zeitlimit, Wiederholung mit Begrenzung, Schutzschalter (Circuit Breaker), zwischengespeicherter Wert als Rückfall. Der Kunde sieht „Lieferzeit wird geprüft“ statt eines Fehlers und kann trotzdem bestellen.

## C·5

1. Kern: Variantenkonfiguration, Händlerbeziehung und -portal, Rückverfolgung und Service. Unterstützend: Produktionsplanung, Garantieabwicklung. Generisch: Buchhaltung, Lohn, Lager.
2. Kontexte etwa Vertrieb, Katalog, Produktion, Rückverfolgung, Finanzen, Service. Das neue Portal braucht eine Antikorruptionsschicht zum alten ERP, damit dessen Begriffe und Datenmodell nicht ins Portal durchschlagen.
3. Ereignisse: Garantiefall gemeldet, Fall geprüft, Ersatzteil bestellt, Reparatur durchgeführt, Kosten erstattet, Fall abgeschlossen. Im Raum: Service, Händlerbetreuung, Lager, Buchhaltung, Qualitätssicherung, ein Händler.

## C·6

1. Ressourcen `/bestellungen`, `/bestellungen/{id}`, `/artikel`, `/bestand/{variante}`, `/rechnungen`. GET, POST, PATCH. Beispielanfragen mit JSON-Antwort, Fehlerformat nach RFC 9457 (Problem Details) mit Typ, Titel, Status und Detail.
2. Neues Feld `liefertermin` zusätzlich ausliefern, `lieferwoche` als veraltet kennzeichnen (Deprecation-Header), Händler informieren, Nutzung messen, nach einer angekündigten Frist das alte Feld entfernen oder eine neue Version anbieten.
3. Lesen von Bestand, Preisen und eigenen Bestellungen sowie das Anlegen von Bestellungen bis zu einer Wertgrenze, mit eigenem, widerrufbarem Schlüssel und engem Scope. Keine Änderung von Konditionen, keine Daten anderer Händler, kein Storno ohne Bestätigung.

## C·7

1. Webshop ↔ Bestand: Ereignisse mit lokaler Kopie. Händlerportal → Aufträge: API mit Nachrichtenwarteschlange. Akku-Lieferant → Seriennummern: EDI bzw. Datei mit Prüfung. Lohn → Steuerbüro: gesicherter Dateitransfer. ERP → Data Warehouse: Stapel oder Änderungserfassung (CDC).
2. Bei neun Systemen sind 9 × 8 / 2 = **36** Verbindungen möglich. Für Velora lohnt sich eine leichtgewichtige Integrationsplattform, wenn mehr als eine Handvoll Verbindungen dauerhaft betrieben werden muss; vier Leute können 36 Einzellösungen nicht pflegen.
3. Änderungserfassung auf der Datenbank (CDC), regelmäßiges Abfragen mit Zeitstempel oder eine Fassade, die Statusänderungen erkennt und als Ereignisse veröffentlicht.

## C·8

1. Schritte: Bestellung anlegen → Bestand reservieren → Kreditlimit prüfen → in Produktion einplanen → bestätigen. Ausgleich: Reservierung freigeben, Einplanung löschen, Bestellung ablehnen mit Begründung.
2. Bestandsanzeige: Verfügbarkeit. Kreditlimit: Konsistenz. Preisliste: Konsistenz bei der Bestellung, Verfügbarkeit bei der Anzeige. Seriennummernzuordnung: Konsistenz.
3. Index bei jeder Handbuchänderung neu aufbauen (Ereignis), Dokumente mit Version und Gültigkeit speichern, alte Stände aus dem Index entfernen und Antworten mit Quelle und Version ausgeben.

## C·9

1. Rollen: Händler-Admin, Händler-Mitarbeiter, Velora-Innendienst, Service. Attributregeln: Händler sieht nur eigene Aufträge, Rabatt nur bis zur Freigabegrenze. Maschinenzugänge: eigene Clients mit eng begrenzten Scopes, kurzlebigen Tokens und Rotation.
2. Spoofing (gefälschter Händler: starke Authentifizierung), Tampering (veränderte Bestellung: TLS, Signatur, Prüfungen), Repudiation (Protokolle), Information Disclosure (fremde Daten: Rechteprüfung pro Datensatz), Denial of Service (Ratenbegrenzung), Elevation of Privilege (Scopes, Eingabeprüfung).
3. Velora ist Hersteller eines Produkts mit digitalen Elementen: Sicherheit ab Entwurf, Umgang mit Schwachstellen und deren Meldung, Software-Stückliste, Sicherheitsupdates über den Unterstützungszeitraum, Konformitätsbewertung und CE-Kennzeichnung. Meldepflichten für aktiv ausgenutzte Schwachstellen gelten seit September 2026, der Rest ab Dezember 2027.

## C·10

1. Build, Tests, Architekturtests, Sicherheitsscan der Abhängigkeiten, Container-Scan, Auslieferung auf Staging, automatische Abnahme, Blue-Green oder Canary in Produktion mit automatischem Rücksprung.
2. Verfügbarkeit (99,5 % pro Monat), Antwortzeit der Bestellung (95 % unter einer Sekunde), Anteil erfolgreicher Bestellungen (99,9 %). Begründung über Händlererwartung und das Fehlerbudget.
3. Wenige, handlungsrelevante Alarme; Bereitschaft nur in Geschäftszeiten plus Saisonwochenenden; Rotation; Runbooks; Vertrag mit einem Dienstleister für die Nacht.

## C·11

1. Klassifikation aller Mails: vollautomatisch nur für Standardbestellungen, die alle Prüfungen bestehen; Vorschlag zur Freigabe bei Garantiefällen; Unterstützung (Zusammenfassung, Antwortentwurf) bei Rückfragen.
2. Händler und Absender bekannt, Artikelnummern existieren, Mengen und Summen plausibel, Preise aus dem System, Duplikatprüfung, Kreditlimit, Schwellenwert für die Sicherheit des Modells.
3. Testfälle aus echten, anonymisierten Mails mit bekannter Erfassung (Goldstandard), ergänzt um schwierige und böswillige Fälle. Gemessen werden Genauigkeit je Feld, Anteil der Fälle ohne Eingriff und Fehler, die durchrutschen.
4. Der Text wird als Daten behandelt, nicht als Anweisung. Der Rabatt kommt aus dem System, nicht aus der Mail; die deterministische Preisprüfung verhindert ihn, und der Fall wird zur Prüfung markiert.

## C·12

1. Je ADR: Kontext, Entscheidung, Alternativen, Konsequenzen. Beispiele: modularer Monolith für das Portal, Ereignisse für den Bestand, SaaS-ERP mit Clean Core.
2. Fassade vor dem alten ERP, dann Katalog und Bestand im neuen Portal, dann Bestellung über API mit Warteschlange, dann Seriennummern und Status, am Ende Umstellung der Fassade auf das neue ERP.
3. Antwortzeit der Bestellung unter Grenzwert, keine zyklischen Abhängigkeiten zwischen Modulen, kein Modul liest fremde Tabellen, alle Abhängigkeiten ohne kritische Schwachstellen.
