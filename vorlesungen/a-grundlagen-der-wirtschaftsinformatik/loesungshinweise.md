# Lösungshinweise · A · Grundlagen der Wirtschaftsinformatik

Die Hinweise sind ein Erwartungshorizont, keine Musterlösung. Sie nennen, was eine gute Antwort enthält und wo typische Fehler liegen. Versuch die Aufgabe erst selbst, dann vergleiche. Abweichende Antworten sind richtig, wenn sie gut begründet sind.

## A·1

- ERP (2009, stark angepasst): 1990er, Geschäftsprozesse und Standardsoftware. Händlerportal und Webshop: 2000er/2010er, Vernetzung und Plattformen. Produktionsplanung in Tabellen und handgebaute Berichte: 1980er, persönliche Datenverarbeitung. Nächtlicher Dateiexport: Stapelverarbeitung der 1960er. Lohn beim Dienstleister: Massendaten, ausgelagert. Ticketsystem und Seriennummern-Datenbank: Insellösungen ohne Leitbild.
- Gute Antworten erkennen: Velora betreibt Systeme aus vier, fünf Epochen nebeneinander, und keines entspricht dem Leitbild der 2020er. Die IT-Abteilung verwaltet Altlasten, statt zu gestalten; das erklärt, warum sie mit vier Leuten kaum vorankommt.

## A·2

- Administrationssysteme: ERP (Buchhaltung, Lager), Lohn, Seriennummern-Datenbank. Dispositionssysteme: Teile des ERP (Bestellvorschläge), Produktionsplanung in Tabellen (schwach). Querschnittssysteme: Ticketsystem, E-Mail. Händlerportal und Webshop sind nach außen gerichtete operative Systeme.
- Es fehlen fast ganz die Planungs- und Kontrollsysteme; die Monatsberichte von Hand sind ein Notbehelf. Darunter leidet Ziel 3 (wöchentliche Steuerung) am stärksten.

## A·3

1. Gegenstand: nur Daten, und auch die als Kopie, keine gemeinsamen Funktionen (Preise, Verfügbarkeit) und kein durchgehender Prozess. Richtung: horizontal, aber einseitig vom Portal ins ERP. Reichweite: zwischenbetrieblich mit den Händlern. Automationsgrad: technisch automatisch, fachlich bleibt der Liefertermin Handarbeit. Das eigentliche Problem ist die Zeit: Der Händler bekommt keine Bestätigung mit Termin, Fehler fallen erst am nächsten Morgen auf.
2. Sinnhaft: Übernahme einer gültigen Portalbestellung ins ERP. Wirtschaftlich (häufig), fachlich (regelbasiert, Fehler leicht prüfbar), menschlich unkritisch. Nicht sinnhaft: Kulanzentscheidung bei Garantiefällen. Selten, ermessensabhängig, und die Händlerbeziehung verlangt Verantwortung und Einfühlung.

## A·4

- Risiken: Ausfall der Hardware ohne Ersatz, Brand oder Wasser im Keller, Ausfall bei Stromausfall, unklare Datensicherung, Abhängigkeit von einer Person.
- Maßnahmen ohne Cloud: Virtualisierung mit Ausfallsicherung auf zwei Hosts, Sicherung nach 3-2-1-Regel mit einer Kopie außer Haus und regelmäßig geübter Wiederherstellung, USV und Brandschutz, Wartungsvertrag mit Reaktionszeit, Betriebshandbuch.
- Fehler: nur „Backup machen“ ohne Wiederherstellungstest.

## A·5

- Synchron: Webshop fragt bei jeder Produktseite den Bestand per API ab. Fällt das ERP aus, zeigt der Shop nichts oder Fehler, Bestellungen brechen ab.
- Asynchron: ERP veröffentlicht Bestandsänderungen als Ereignisse, der Shop hält eine Kopie. Fällt das ERP aus, verkauft der Shop mit leicht veraltetem Stand weiter; Überverkäufe werden später geklärt.
- Gute Antworten wählen asynchron mit Sicherheitspuffer bei knappen Varianten und begründen das mit der Verfügbarkeit des Shops.

## A·6

- Eigenes Rechenzentrum: volle Kontrolle und Anpassbarkeit, aber Betrieb, Updates und Sicherheit lasten auf vier Leuten.
- SaaS: Betrieb und Updates beim Anbieter, planbare Kosten, aber weniger Anpassung, Abhängigkeit vom Anbieter, Zwang zu dessen Release-Takt.
- Fragen an den Anbieter: zugesicherte Verfügbarkeit und Entschädigung, Standort der Daten und Unterauftragnehmer, Exportformat und Ausstiegsunterstützung, Kündigungsfristen, Datenlöschung, Notfallplan des Anbieters, Zugriffe aus Drittstaaten.

## A·7

- Entitäten: Händler, Bestellung, Bestellposition, Modell, Variante, Rad (Seriennummer), Akku (eigene Seriennummer).
- Eine Seriennummer gehört genau zu einer Bestellposition, eine Bestellposition kann mehrere Räder umfassen. Händler 1:n Bestellung, Modell 1:n Variante, Variante 1:n Rad.
- Akkutausch: Akku als eigene Entität mit Zuordnung Rad–Akku über eine Beziehung mit Gültigkeitszeitraum (von, bis). So bleibt nachvollziehbar, welcher Akku wann in welchem Rad war.

## A·8

1. Tabellen aus den Entitäten; die Seriennummern liegen in `rad` und `akku`, die Zuordnung in `rad_akku(rad_id, akku_id, von, bis)`.
2. Umsatz: `SELECT h.name, SUM(p.menge * p.preis) AS umsatz FROM haendler h JOIN bestellung b ON … JOIN position p ON … WHERE b.datum >= '2026-01-01' AND b.datum < '2027-01-01' GROUP BY h.name ORDER BY umsatz DESC LIMIT 10;`
3. Rückruf: Join von `akku` (Charge X) über `rad_akku` zu `rad`, `position`, `bestellung` und `haendler`. Velora fehlt heute die Verbindung zwischen Seriennummern-Datenbank und Aufträgen, die Abfrage ist daher nicht möglich.

## A·9

1. Probleme: doppelte und abweichende Adressen, falsche Konditionen, Rechnungen an alte Anschriften, keine einheitliche Händlernummer für Auswertungen. Führend sollte das ERP sein, weil dort Konditionen, Kreditlimit und Buchhaltung hängen; das Portal liest.
2. Händler: Pflichtfelder, eindeutige USt-IdNr., geprüfte Adresse, gültige Bankverbindung, Dublettenprüfung. Varianten: eindeutige Nummer, vollständige Stückliste, Gewicht und Maße, Preis vorhanden, gültige GTIN.
3. Data Owner Händler: Vertriebsleitung. Artikel: Produktmanagement bzw. Entwicklung. Nicht die IT, die nur verwaltet.

## A·10

1. Pools Händler und Velora; Lanes Vertrieb (Auftrag prüfen), Produktion (einplanen, montieren), Versand (kommissionieren, liefern), Buchhaltung (fakturieren, Zahlung überwachen). Medienbrüche: nächtlicher Dateiexport, Liefertermin per Telefon oder E-Mail, Seriennummern in getrennter Datenbank, Berichte von Hand.
2. Zeitstempel: Bestelleingang, Auftragsanlage, Einplanung, Montagestart und -ende, Versand, Rechnung, Zahlungseingang, je mit Auftragsnummer als Fall-ID. Heute verteilt auf Portal, ERP, Tabellen und Ticketsystem, teils gar nicht vorhanden (Montage per Strichliste).

## A·11

1. ERP: Integrität und Verfügbarkeit. Webshop: Verfügbarkeit. Händlerportal: Vertraulichkeit (Konditionen) und Verfügbarkeit. Seriennummern-Datenbank: Integrität, wegen Rückrufen.
2. Endkunden (Name, Adresse, Rad-Seriennummer über Garantie), Leasingnehmer (Arbeitgeber, Vertragsdaten), Beschäftigte (Lohn, Arbeitszeit, ggf. Gesundheitsdaten), Ansprechpartner bei Händlern und Lieferanten.
3. Mehrfaktor-Anmeldung, geprüfte Wiederherstellung aus Sicherungen, zügige Updates, Rechte nach dem Minimalprinzip, Sensibilisierung gegen Phishing. Wer teure Werkzeuge vor diesen Grundlagen nennt, setzt falsche Prioritäten.

## A·12

- Methode: Feldexperiment mit zufälliger Zuteilung von Fällen oder Teams, ersatzweise ein gestaffelter Rollout mit Vergleichsgruppe.
- Messen: Durchlaufzeit je Garantiefall, Anteil Fälle mit Rückfrage, Fehlerquote, Zufriedenheit der Händler, nicht nur die Selbsteinschätzung der Beschäftigten.
- Selbstselektion verhindern: Zuteilung nicht freiwillig, Vergleich auf Ebene der Fälle, Vorher-Nachher-Messung in beiden Gruppen, Ausgangsunterschiede statistisch berücksichtigen.
