# Lösungshinweise · D · Informationsmanagement

Die Hinweise sind ein Erwartungshorizont, keine Musterlösung. Sie nennen, was eine gute Antwort enthält und wo typische Fehler liegen. Versuch die Aufgabe erst selbst, dann vergleiche. Abweichende Antworten sind richtig, wenn sie gut begründet sind.

## D·1

1. Informationswirtschaft: Wochenzahlen fehlen, Stammdaten doppelt, Liefertermine nach Erfahrung. Informationssysteme: ERP veraltet, Dateiexport, Seriennummern ohne Auftragsbezug, Planung in Tabellen. Technik: Server im Keller, Bestände mit Verzögerung. Führungsaufgaben: knappes Budget, Wartungsende in drei Jahren, vier Leute ohne Vertretung.
2. IT-Leitung: Strategie, Governance, Portfolio, Controlling. Je eine Person für Anwendungen (ERP, Portal), Infrastruktur und Sicherheit, Daten und Analytik. Nach außen: Rechenzentrumsbetrieb oder SaaS, Lohn, Teile der Entwicklung, Penetrationstests, Bereitschaft in der Nacht.
3. Nicht verbieten und wegsehen, sondern regeln: Händlerdaten und Konditionen sind vertraulich, also ein freigegebener Dienst mit Vertrag, Schulung (KI-Kompetenz nach Art. 4 KI-VO), klare Regeln, was eingegeben werden darf, Eintrag ins KI-Register.

## D·2

1. Beispiele: Daten einmal erfassen und überall nutzen; Standard vor Eigenbau außer in Konfiguration, Händlerportal und Rückverfolgung; Schnittstellen vor Kopien; Echtzeit für Lieferfähigkeit, Stapel nur, wo es reicht; Sicherheit und Ausstiegsfähigkeit als K.-o.-Kriterien bei jeder Beschaffung.
2. Zwölf Fähigkeiten etwa: Produkt entwickeln, Varianten konfigurieren, einkaufen, lagern, planen, montieren, verkaufen an Händler, direkt verkaufen, ausliefern, Service leisten, rückverfolgen, steuern. Die Lücken sind dort, wo keine oder nur Tabellen zugeordnet werden können.
3. Invest: Händlerportal (wertvoll, technisch erneuerungsbedürftig, eher Migrate). Migrate: ERP. Tolerate: Lohn beim Dienstleister. Eliminate: Planungstabellen und separate Seriennummern-Datenbank (in neue Systeme überführen). Begründung je mit Wert und Zustand.

## D·3

1. Entscheidungen wie IT-Budget, ERP-Auswahl, Projektpriorität, Sicherheitsrichtlinie, neue SaaS-Dienste, KI-Einsatz, Datenzugriffe für Händler. Je R, A, C, I klar zuordnen; pro Entscheidung genau ein A.
2. Zentrale IT mit Fachverantwortlichen (Key-User, Data Owner) in den Bereichen. Bei 380 Beschäftigten und vier IT-Leuten ist eine dezentrale IT nicht tragfähig.
3. Spalten: Name, Zweck, Verantwortliche, Anbieter und Modell, Daten, Risikoklasse nach KI-VO, Rolle (Anbieter oder Betreiber), menschliche Aufsicht, Prüfdatum. Einträge etwa Auftragserfassung aus E-Mails (minimales Risiko) und Chatbot für Endkunden (Transparenzpflicht).

## D·4

1. Beispiel: ERP mit Verfügbarkeitsprüfung → verbindliche Termine (direkt messbar) → weniger Rückfragen und Stornos (messbar) → höhere Händlerbindung (schwer messbar) → Umsatz (strategisch). Zweite Kette: integrierte Daten → Wochenbericht ohne Handarbeit → schnellere Entscheidungen.
2. Liefertermin bei Bestellung, Auftragsstatus für Händler ohne Anruf, keine Doppelerfassung, Konditionen überall gleich. Diese Effekte entstehen nur aus der Verbindung.
3. Vorher-Nachher-Messung mit Vergleichsgruppe, Kennzahlen vorher festlegen (Bearbeitungszeit, Fehlerquote, Rückfragen), Zeitraum über die Lernphase hinaus, Kosten vollständig erfassen. Selbstauskunft allein reicht nicht.

## D·5

1. Kosten über sieben Jahre: Einführung (Beratung, Migration, Schulung), laufende Kosten (Abo bzw. Lizenz und Hosting), interner Aufwand, Änderungen, Ausstieg. Gute Antworten trennen einmalige und laufende Kosten und rechnen den eigenen Aufwand mit.
2. Kapitalwert = Summe der abgezinsten Zahlungsüberschüsse mit Faktor 1/1,08^t. Am stärksten wirken meist Einführungsaufwand, Nutzungsdauer und die Annahme zum Nutzen; eine Sensitivitätsanalyse zeigt das.
3. Kriterien wie Funktionsabdeckung, Integrationsfähigkeit, Betriebsaufwand, Ausstiegsfähigkeit, Kosten, Anbieterstabilität. Gewichte vor der Bewertung festlegen, sonst wird das Ergebnis zurechtgerechnet.

## D·6

1. Plausible Größenordnung: 2 bis 3 % des Umsatzes, also 2,4 bis 3,6 Mio. €. Gliederung nach Personal, Software und Abos, Infrastruktur, Dienstleister; davon etwa zwei Drittel Betrieb, ein Drittel Veränderung.
2. Bei Velora eine einfache Umlage nach Nutzern für den Grundbetrieb und eine projektbezogene Zuordnung für Veränderungen. Ziel ist Transparenz, nicht interner Markt.
3. Anteil Portalbestellungen, Rückfragen pro 100 Bestellungen, Durchlaufzeit Bestellung bis Bestätigung, Verfügbarkeit, Kosten pro Bestellung.

## D·7

1. Hybrid: fester Rahmen mit Meilensteinen und Stichtag (Wartungsende), darin iterative Umsetzung in Wellen. Begründung: kleines Team, Fachbereiche mit wenig Zeit, Vertrag mit Integrator braucht feste Leistungen.
2. Format „Als Händler möchte ich …, damit …“ mit prüfbaren Abnahmekriterien, etwa: „Der Liefertermin wird innerhalb von fünf Sekunden angezeigt und entspricht dem im ERP.“
3. Datenmigration unterschätzt, zu viele Anpassungen, fehlende Zeit der Fachbereiche, Abhängigkeit vom Integrator, Saisonkonflikt beim Go-live, Schnittstellen, Akzeptanz. Je eine konkrete Gegenmaßnahme.
4. Stufe 1: Stammdaten bereinigen. Stufe 2: Händlerportal mit API am alten ERP. Stufe 3: Finanzen und Einkauf im neuen ERP. Stufe 4: Produktion und Rückverfolgung. Jede Stufe bringt eigenen Nutzen.

## D·8

1. Standard: ERP, Lohn, Webshop-Plattform, Ticketsystem. Individual oder stark eigen: Variantenkonfiguration, Händlerportal, Rückverfolgung. Begründung mit der Leitlinie „Standard für das, was alle gleich machen“.
2. Leistungsumfang und Termine, Qualitätskennzahlen, Datenschutz (Auftragsverarbeitung), Sicherheitsanforderungen, Haftung, Prüfrechte, Datenrückgabe und Übergang beim Ende, Vertretung im Krankheitsfall.
3. Prozess- und Datenwissen, Vertragssteuerung, Architekturentscheidungen, Berechtigungen und Sicherheit, die Fähigkeit, den Dienstleister zu prüfen und notfalls zu wechseln.

## D·9

1. Stufenweise, Start außerhalb der Saison (Herbst), Finanzen zum Jahreswechsel möglichst vermeiden, ausreichend Probeläufe. Ein Stichtag mitten im Frühjahr gefährdet die umsatzstärkste Zeit.
2. Bereinigen, abbilden, Probemigrationen, Abgleich. Übernommen werden offene Posten und Aufträge, aktive Stammdaten, Seriennummern vollständig (Garantie, Rückruf); Historie der Umsätze verdichtet oder im Archiv lesbar.
3. Ehrlich informieren, früh einbinden, Aufgaben neu zuschneiden (Beratung, Sonderfälle, Händlerbetreuung), Qualifizierung anbieten, Betriebsrat beteiligen.

## D·10

1. Hersteller von Fahrzeugen bzw. sonstigem Fahrzeugbau gehören zu den Sektoren; Velora liegt mit 380 Beschäftigten und 120 Mio. € Umsatz über den Schwellen und ist damit voraussichtlich wichtige Einrichtung. Prüfen: genaue Wirtschaftszweigzuordnung, Beschäftigte und Umsatz, Konzernzugehörigkeit; die Betroffenheitsprüfung des BSI nutzen.
2. Geltungsbereich (gesamtes Unternehmen oder ausgewählte Prozesse), Rollen (Geschäftsleitung, Sicherheitsbeauftragte, Data Owner), Maßnahmen: Registrierung, Mehrfaktor-Anmeldung, Sicherung und Wiederherstellung, Patchmanagement, Inventar, Lieferkettensicherheit, Notfallplan, Meldeprozess, Schulungen, jährliche Wirksamkeitsprüfung.
3. Wer entscheidet, wer meldet in 24 und 72 Stunden, wie lange hält die Produktion ohne ERP durch, wie wird wiederhergestellt, wie werden Händler und Beschäftigte informiert, wird bezahlt.

## D·11

1. Auftragserfassung aus E-Mails: minimales Risiko (KI-Kompetenz, eigene Prüfungen). Vorauswahl von Bewerbungen: Hochrisiko nach Anhang III; als Betreiber Aufsicht, Protokolle, Information der Bewerber und des Betriebsrats; Pflichten ab 2. Dezember 2027. Chatbot für Endkunden: Transparenzpflicht ab 2. August 2026, Nutzer müssen erkennen, dass sie mit KI sprechen.
2. Für die Vorauswahl von Bewerbungen, weil systematisch und automatisiert Personen bewertet werden; ebenso für eine App, die Standortdaten von Endkunden verarbeitet.
3. Data Act (Zugang zu Daten der vernetzten Räder), Cyber Resilience Act (Sicherheit der App und Firmware, Updates), Produkthaftung (Software als Produkt). Im Produkt: Datenzugang und Schnittstellen, Updatefähigkeit, Schwachstellenmanagement, Dokumentation.

## D·12

1. Größte Risiken: zu großes Vorhaben auf einmal mit festem Stichtag durch das Wartungsende, unterschätzte Datenmigration (Seriennummern, Varianten), zu wenig Zeit der Fachbereiche. Weitere: Sonderwünsche, fehlende Entscheidungsbefugnis.
2. Mit der ERP-Erneuerung erreicht Velora die zweite Stufe, die Digitalisierung von Prozessen. Für die dritte braucht es neue Leistungen wie vernetzte Räder, Wartungsabos und Daten für Händler, dazu neue Fähigkeiten in Produkt, Daten und Partnerschaften.
3. Gute Seiten sind kurz, nennen drei bis fünf Lehren aus dokumentierten Fällen (etwa Prüfberichten der Rechnungshöfe) und leiten je eine Entscheidung für Velora ab.
