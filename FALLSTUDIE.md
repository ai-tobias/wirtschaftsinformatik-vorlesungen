# Fallstudie: Velora GmbH

Alle Vorlesungen arbeiten mit demselben Unternehmen. So siehst du, wie die Themen ineinandergreifen: Eine Entscheidung zur Datenbank in A·8 taucht als Integrationsproblem in B·9 und als Kostenfrage in D·5 wieder auf.

> **Velora ist erfunden.** Unternehmen, Zahlen und Personen sind ausgedacht und dienen nur dem Lernen. Ähnlichkeiten mit echten Firmen sind nicht beabsichtigt.

## Das Unternehmen

Die Velora GmbH baut E-Bikes und Lastenräder. Sie wurde 1994 als Fahrradmanufaktur gegründet und hat heute rund 380 Beschäftigte, ein Werk mit Endmontage und Lackiererei sowie ein kleines Entwicklungszentrum. Rahmen, Motoren und Akkus kauft Velora zu, montiert, prüft und lackiert aber selbst.

| Kennzahl | Wert |
|---|---|
| Umsatz | rund 120 Mio. Euro |
| Fahrräder pro Jahr | rund 45.000, davon 60 % E-Bikes |
| Vertriebswege | 600 Fachhändler (70 %), eigener Webshop (20 %), Dienstrad-Leasing über Partner (10 %) |
| Lieferanten | rund 250, davon 12 strategische (Motoren, Akkus, Rahmen) |
| Varianten | 40 Modelle, durch Rahmengröße, Farbe, Akku und Ausstattung rund 3.000 bestellbare Varianten |

## Die IT-Landschaft heute

Die Landschaft ist gewachsen, nicht geplant:

- **ERP-System** aus dem Jahr 2009, stark angepasst. Es führt Aufträge, Lager, Einkauf und Finanzbuchhaltung. Ein Upgrade wurde zweimal verschoben.
- **Händlerportal**, 2016 von einer Agentur gebaut. Händler bestellen dort, die Aufträge gehen einmal pro Nacht per Dateiexport ins ERP.
- **Webshop** auf einer gemieteten Shop-Plattform. Bestände sieht er mit bis zu vier Stunden Verzögerung.
- **Produktionsplanung** in Tabellenkalkulationen, gepflegt von zwei Planern.
- **Personal und Lohn** bei einem externen Dienstleister.
- **Service:** Garantiefälle laufen über E-Mail und ein Ticketsystem, Seriennummern der Akkus stehen in einer eigenen Datenbank.
- **Berichte** baut das Controlling monatlich von Hand aus Exporten zusammen.

## Die Lage

Die Geschäftsführung hat drei Ziele für die nächsten drei Jahre:

1. **Lieferfähigkeit:** Händler sollen verbindliche Liefertermine bekommen, keine Schätzungen.
2. **Service:** Jedes Rad soll über seine Seriennummer nachverfolgbar sein, vom Akku-Lieferanten bis zur Reparatur beim Händler.
3. **Steuerung:** Die Geschäftsführung will wöchentlich wissen, wie Absatz, Marge und Lieferzeiten stehen, nicht erst zum Monatsende.

Die IT-Leiterin hat vier Leute, ein knappes Budget und ein ERP, dessen Hersteller die Wartung in drei Jahren einstellt.

## Wie du die Fallstudie nutzt

Jeder Termin enthält Aufgaben zu Velora, jede Vorlesung endet mit einem Abschlussprojekt. Schreib deine Antworten in eine eigene Datei, etwa `meine-velora-notizen.md` in deinem Fork. Nach allen fünf Vorlesungen hast du ein vollständiges Konzept für die Erneuerung der Velora-IT: von der Datenbasis über die Architektur bis zur Wirtschaftlichkeitsrechnung.
