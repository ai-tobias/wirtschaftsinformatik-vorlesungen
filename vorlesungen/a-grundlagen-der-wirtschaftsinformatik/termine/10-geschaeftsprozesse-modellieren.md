# A·10 Geschäftsprozesse modellieren

> Vorlesung A · Termin 10 von 12

## Lernziele

- Du kannst einen Geschäftsprozess abgrenzen und seine Bestandteile benennen.
- Du modellierst einfache Abläufe mit BPMN und kennst die EPK als deutsche Tradition.
- Du misst Prozesse mit Kennzahlen und weißt, was Process Mining leistet.

## 1. Was ein Geschäftsprozess ist

Ein **Geschäftsprozess** ist eine Folge von Tätigkeiten, die ein Ergebnis für einen Kunden erzeugt, intern oder extern. Er hat einen Auslöser (eine Händlerbestellung geht ein), ein Ergebnis (das Rad ist geliefert und bezahlt) und läuft meist quer durch Abteilungen. Genau darin liegt das Problem: Jede Abteilung optimiert ihren Teil, für das Ganze ist niemand zuständig. Prozessorientierung, in den 1990ern stark gemacht (Hammer & Champy, 1993), setzt dem den Blick auf den gesamten Ablauf entgegen.

Typische Hauptprozesse eines Industrieunternehmens:

- **Order to Cash:** vom Auftrag bis zum Zahlungseingang,
- **Procure to Pay:** von der Bedarfsmeldung bis zur Bezahlung des Lieferanten,
- **Plan to Produce:** von der Absatzplanung bis zum fertigen Produkt,
- **Idea to Market:** von der Idee bis zur Markteinführung.

## 2. Modellierungssprachen

**Ereignisgesteuerte Prozessketten (EPK)** stammen aus der ARIS-Methode von August-Wilhelm Scheer und waren in Deutschland lange Standard, nicht zuletzt durch ihre Nutzung in SAP-Referenzmodellen. Sie verbinden Ereignisse und Funktionen abwechselnd mit logischen Verknüpfungen (UND, ODER, XOR).

**BPMN 2.0** (Business Process Model and Notation) ist heute der internationale Standard (ISO/IEC 19510). Die wichtigsten Elemente:

| Element | Bedeutung |
|---|---|
| **Pool und Lanes** | Beteiligte: ein Unternehmen, darin Abteilungen oder Rollen |
| **Aufgabe** (abgerundetes Rechteck) | eine Tätigkeit |
| **Ereignis** (Kreis) | Start, Zwischenereignis, Ende; etwa „Bestellung eingegangen“ |
| **Gateway** (Raute) | Verzweigung: exklusiv (X), parallel (+) |
| **Sequenzfluss** (Pfeil) | Reihenfolge innerhalb eines Pools |
| **Nachrichtenfluss** (gestrichelt) | Kommunikation zwischen Pools |

Ein Ausschnitt in Textform:

```
[Händler]   (Start: Bedarf) → Bestellung im Portal ─ ─ ─ ┐
                                                         ▼
[Velora     (Bestellung eingegangen) → Verfügbarkeit prüfen → <X verfügbar?>
 Vertrieb]        ja → Auftrag bestätigen → (Ende)
                  nein → Liefertermin mit Produktion klären → Auftrag bestätigen
```

Zum Modellieren eignen sich kostenlose Werkzeuge wie [bpmn.io](https://demo.bpmn.io).

## 3. Gute Prozessmodelle

- **Zweck klären:** Ein Modell zur Diskussion mit dem Fachbereich ist einfacher als eines, das eine Prozess-Engine ausführt.
- **Den Normalfall zuerst:** erst der glückliche Pfad, dann die wichtigsten Ausnahmen.
- **Medienbrüche und Wartezeiten markieren:** Dort liegen meist die Verbesserungen.
- **Verständlich bleiben:** Ein Modell auf einer Seite mit 10–20 Elementen wird gelesen, eines mit 200 nicht.

## 4. Prozesse messen

Kennzahlen machen Prozesse vergleichbar und steuerbar:

- **Durchlaufzeit:** von Auslöser bis Ergebnis, davon oft der größte Teil Wartezeit,
- **Termintreue:** Anteil pünktlich erledigter Fälle,
- **Erstlösungsquote:** Anteil der Fälle ohne Rückfrage oder Nacharbeit,
- **Kosten je Fall.**

## 5. Process Mining und ausführbare Prozesse

- **Process Mining.** Statt Prozesse in Workshops zu erfragen, rekonstruiert man sie aus den Ereignisprotokollen der Systeme: Jeder Auftrag hinterlässt Zeitstempel für Anlage, Bestätigung, Versand, Rechnung. Process Mining (van der Aalst, 2016) zeigt, wie Prozesse tatsächlich laufen, mit allen Umwegen, Schleifen und Wartezeiten. Das Ergebnis weicht fast immer vom Soll-Modell ab.
- **Objektzentriertes Process Mining.** Neuere Ansätze betrachten nicht nur einen Fall wie den Auftrag, sondern alle beteiligten Objekte zugleich: Aufträge, Positionen, Lieferungen, Rechnungen. Das bildet ERP-Abläufe realistischer ab.
- **Ausführbare Prozesse.** BPMN-Modelle können von Prozess-Engines direkt ausgeführt werden und steuern dann Aufgaben, Fristen und Schnittstellen.
- **KI im Prozess.** Sprachmodelle übernehmen einzelne Schritte, etwa das Lesen eingehender Dokumente, und Werkzeuge erzeugen Prozessentwürfe aus Beschreibungen. Ein Modell, das ein Werkzeug vorschlägt, ist ein Entwurf, kein Ergebnis.

## Velora

1. Modelliere den Order-to-Cash-Prozess von Velora für Händlerbestellungen in BPMN, mit Pools für Händler und Velora und Lanes für Vertrieb, Produktion, Versand und Buchhaltung. Markiere alle Medienbrüche.
2. Welche Zeitstempel bräuchte Velora, um diesen Prozess mit Process Mining zu untersuchen? In welchen Systemen liegen sie heute?

Erwartungshorizont: [Lösungshinweise zu A·10](../loesungshinweise.md#a10)

## Kontrollfragen

1. Was unterscheidet Sequenz- und Nachrichtenfluss in BPMN?
   <details><summary>Lösungshinweis</summary>Sequenzfluss verbindet Schritte innerhalb eines Pools, Nachrichtenfluss die Kommunikation zwischen Pools.</details>
2. Warum besteht die Durchlaufzeit oft vor allem aus Wartezeit?
   <details><summary>Lösungshinweis</summary>Zwischen Schritten wartet der Fall auf Bearbeitung, Freigabe oder Übertragung, etwa auf den nächtlichen Export. Die eigentliche Bearbeitung dauert meist nur Minuten.</details>
3. Was leistet Process Mining, was Workshops nicht leisten?
   <details><summary>Lösungshinweis</summary>Es zeigt den tatsächlichen Ablauf aller Fälle aus Systemdaten, einschließlich Varianten und Abweichungen, die niemand im Workshop nennt.</details>

## Literatur

- Dumas, M., La Rosa, M., Mendling, J. & Reijers, H. A. (2018). *Fundamentals of Business Process Management* (2. Aufl.). Springer. [doi.org/10.1007/978-3-662-56509-4](https://doi.org/10.1007/978-3-662-56509-4)
- Hammer, M. & Champy, J. (1993). *Reengineering the Corporation*. HarperBusiness.
- van der Aalst, W. M. P. (2016). *Process Mining: Data Science in Action* (2. Aufl.). Springer. [doi.org/10.1007/978-3-662-49851-4](https://doi.org/10.1007/978-3-662-49851-4)
- Object Management Group. *BPMN 2.0.2*. [omg.org/spec/BPMN](https://www.omg.org/spec/BPMN/2.0.2/)

[← A·9](09-stammdaten-und-datenqualitaet.md) · [Übersicht](../README.md) · [Weiter: A·11 →](11-informationssicherheit-und-datenschutz.md)
