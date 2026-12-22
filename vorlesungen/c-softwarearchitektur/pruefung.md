# Probeklausur · C · Softwarearchitektur

90 Minuten, 100 Punkte, keine Hilfsmittel. Die Klausur prüft Verständnis und Übertragung auf einen neuen Fall. Der Erwartungshorizont steht am Ende; lies ihn erst nach deinem Versuch.

## Fall: Lindner Mobilitätsdienste GmbH

> Lindner ist erfunden. Das Unternehmen vermietet Transporter an Handwerksbetriebe in 30 Städten. Kunden buchen per App, die Fahrzeuge melden Standort und Kilometerstand. Die IT hat zwei Teams mit je sechs Personen. Buchungen, Abrechnung und Fahrzeugdaten liegen heute in einer gemeinsamen Datenbank, jede Änderung braucht Absprachen beider Teams.

## Teil 1: Grundlagen (30 Punkte)

1. Was ist ein Qualitätsszenario? Formuliere eines für die Buchung in der App mit allen sechs Teilen. (9 P.)
2. Erkläre den Unterschied zwischen modularem Monolithen und Microservices und nenne je eine Voraussetzung für den sinnvollen Einsatz. (8 P.)
3. Was besagt das Gesetz von Conway, und was folgt daraus für Lindner? (6 P.)
4. Erkläre, warum ein Text aus einer Kundennachricht in einem KI-gestützten System als Daten und nicht als Anweisung behandelt werden muss. (7 P.)

## Teil 2: Anwendung (45 Punkte)

5. Teile die Domäne in Subdomänen (Kern, unterstützend, generisch) und zeichne eine Context Map mit vier Kontexten. (15 P.)
6. Entwirf die Saga „Transporter buchen“ über Verfügbarkeit, Zahlung und Fahrzeugfreigabe mit Ausgleichsaktionen. (15 P.)
7. Lege für die Buchungs-App drei SLIs mit SLOs fest und begründe einen Wert. (15 P.)

## Teil 3: Urteil (25 Punkte)

8. Das Management will die gemeinsame Datenbank in einem Schritt durch zwölf Microservices ersetzen. Beurteile den Vorschlag und schlage einen Weg vor, der die Blockade der Teams löst, ohne den Betrieb zu überfordern. (25 P.)

---

## Erwartungshorizont

1. Quelle, Auslöser, Umgebung, Artefakt, Reaktion, Messgröße; z. B. „Ein Kunde bucht am Montagmorgen in der Spitzenlast einen Transporter; die Buchung ist in unter zwei Sekunden für 99 % der Fälle bestätigt.“
2. Monolith: eine Auslieferung, klare Module, einfacher Betrieb; Voraussetzung: Modulgrenzen werden durchgesetzt. Microservices: unabhängige Auslieferung und Skalierung; Voraussetzung: Teams beherrschen Automatisierung, Überwachung und Bereitschaft.
3. Systeme spiegeln die Kommunikationsstruktur. Zwei Teams sollten zwei Bereiche mit eigener Datenhoheit besitzen, statt eine gemeinsame Datenbank.
4. Sprachmodelle können eingebettete Anweisungen befolgen (Prompt Injection). Aktionen und Werte müssen aus geprüften Systemdaten kommen und durch deterministische Prüfungen abgesichert sein.
5. Kern: Buchung und Flottendisposition. Unterstützend: Fahrzeugtelemetrie, Schadensabwicklung. Generisch: Abrechnung, Identität. Context Map mit Beziehungen (z. B. Kunde-Lieferant, Antikorruptionsschicht zum Abrechnungssystem).
6. Verfügbarkeit reservieren → Zahlung autorisieren → Fahrzeug freigeben → bestätigen. Ausgleich: Autorisierung stornieren, Reservierung freigeben, Kunde informieren.
7. Etwa Verfügbarkeit 99,9 %, Antwortzeit der Buchung (p95 unter 2 s), Anteil erfolgreicher Fahrzeugöffnungen 99,5 %. Begründung über Folgen für Kunden.
8. Ein Schritt mit zwölf Diensten ist riskant: hoher Betriebsaufwand für zwölf Personen, verteilte Daten, unklare Grenzen. Besser: erst modularer Monolith mit getrennten Schemata je Team, dann gezielt herauslösen, wo Lastprofil oder Auslieferungstakt es verlangen (etwa Telemetrie), Strangler-Fig. Spitzenbewertung für Bezug auf Teamgrenzen, Betriebsfähigkeit und schrittweisen Weg.
