# Probeklausur · A · Grundlagen der Wirtschaftsinformatik

90 Minuten, 100 Punkte, keine Hilfsmittel. Die Klausur prüft Verständnis und Übertragung auf einen neuen Fall, nicht das Auswendiglernen der Termine. Der Erwartungshorizont steht am Ende; lies ihn erst nach deinem Versuch.

## Fall: Kessler Haustechnik GmbH

> Kessler ist erfunden. Der Großhändler für Heizungs- und Sanitärtechnik hat 140 Beschäftigte, zwei Lager und beliefert rund 1.800 Handwerksbetriebe. Bestellungen kommen per Telefon, Fax, E-Mail und über einen kleinen Webshop. Die Warenwirtschaft läuft auf einem eigenen Server, die Handwerker bekommen Lieferzeiten „nach Gefühl“. Wärmepumpen sind knapp, die Nachfrage schwankt stark mit Förderprogrammen.

## Teil 1: Grundlagen (30 Punkte)

1. Erkläre den Unterschied zwischen Daten-, Funktions- und Prozessintegration mit je einem Beispiel aus dem Fall. (9 P.)
2. Nenne die vier Arten betrieblicher Anwendungssysteme und ordne je ein System von Kessler zu. (8 P.)
3. Was unterscheidet eine relationale Datenbank von einer Tabellenkalkulation, wenn mehrere Personen gleichzeitig Bestände pflegen? (6 P.)
4. Nenne die drei Schutzziele der Informationssicherheit und für jedes eine typische Bedrohung bei Kessler. (7 P.)

## Teil 2: Anwendung (45 Punkte)

5. Entwirf ein ER-Modell für Kunde, Auftrag, Auftragsposition, Artikel und Lager. Gib die Kardinalitäten an und begründe eine davon. (15 P.)
6. Modelliere den Ablauf „Bestellung per E-Mail bis Lieferung“ grob in BPMN mit Lanes. Markiere zwei Medienbrüche und schlage für einen davon eine Lösung vor. (15 P.)
7. Kessler überlegt, die Warenwirtschaft als SaaS zu beziehen. Nenne drei Fragen, die Kessler dem Anbieter stellen muss, und begründe sie. (15 P.)

## Teil 3: Urteil (25 Punkte)

8. Der Geschäftsführer will Bestellungen aus E-Mails vollautomatisch mit KI erfassen lassen. Beurteile das mit den drei Kriterien sinnhafter Vollautomation und schlage einen Zuschnitt vor, der Nutzen bringt und Risiken begrenzt. (25 P.)

---

## Erwartungshorizont

1. Daten: ein gemeinsamer Artikelstamm für Webshop und Warenwirtschaft. Funktionen: dieselbe Verfügbarkeitsprüfung für Telefon und Shop. Prozesse: Bestellung bis Rechnung ohne erneute Erfassung. Je 3 P. für richtige Unterscheidung mit passendem Beispiel.
2. Administrationssysteme (Warenwirtschaft, Buchhaltung), Dispositionssysteme (Bestellvorschläge), Planungs- und Kontrollsysteme (fehlen weitgehend), Querschnittssysteme (E-Mail). 2 P. je Art mit Zuordnung.
3. Transaktionen und Sperren, Integrität durch Schlüssel und Regeln, Rechte, Protokoll, eine einzige Wahrheit statt Kopien. Volle Punktzahl für Mehrbenutzerbetrieb und Integrität.
4. Vertraulichkeit (Kundenpreise an Wettbewerber), Integrität (manipulierte Bankdaten von Lieferanten), Verfügbarkeit (Serverausfall, Ransomware). Je 2 P., 1 P. für eine passende Maßnahme.
5. Kunde 1:n Auftrag, Auftrag 1:n Position, Artikel 1:n Position, Artikel n:m Lager (Bestand als Beziehung mit Menge). Abzug, wenn Bestand als Attribut des Artikels modelliert ist (zwei Lager).
6. Lanes Kunde, Innendienst, Lager, Versand, Buchhaltung. Medienbrüche: Abtippen der E-Mail, telefonische Lieferzeit, Fax. Lösung etwa strukturiertes Bestellportal oder automatische Erfassung mit Prüfung.
7. Verfügbarkeit und Entschädigung, Datenstandort und Zugriff, Exportformat und Ausstieg, Anpassbarkeit für Sonderpreise. Punkte für die Begründung, nicht für die Aufzählung.
8. Wirtschaftlich: viele gleichartige Bestellungen, also lohnend. Fachlich: Artikel und Mengen sind prüfbar, Preise und Sonderwünsche nicht immer. Menschlich und rechtlich: unkritisch, solange Preise aus dem System kommen. Zuschnitt: automatische Erfassung mit festen Prüfungen, Vollautomation nur bei bekannten Kunden und vollständig geprüften Bestellungen, sonst Freigabe durch den Innendienst. Spitzenbewertung für Begründung über alle drei Kriterien und eine messbare Erfolgsgröße.
