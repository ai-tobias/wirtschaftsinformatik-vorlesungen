# A·9 Stammdaten und Datenqualität

> Vorlesung A · Termin 9 von 12

## Lernziele

- Du unterscheidest Stamm-, Bewegungs- und Bestandsdaten.
- Du kannst Datenqualität in Dimensionen beschreiben und messen.
- Du erklärst, wie Stammdatenmanagement und Data Governance organisiert werden.

## 1. Arten betrieblicher Daten

| Art | Eigenschaft | Beispiele |
|---|---|---|
| **Stammdaten** | ändern sich selten, werden oft verwendet | Kunden, Lieferanten, Artikel, Stücklisten, Mitarbeitende |
| **Bewegungsdaten** | entstehen bei jedem Vorgang | Bestellungen, Lieferungen, Rechnungen, Buchungen |
| **Bestandsdaten** | Zustand zu einem Zeitpunkt, durch Bewegungen fortgeschrieben | Lagerbestand, Kontostand, offene Posten |

Stammdaten sind das Rückgrat der Integration. Jede Bestellung verweist auf einen Kunden und Artikel. Ist ein Kunde doppelt angelegt, sind seine Umsätze auf zwei Datensätze verteilt, die Kreditlinie wird zweimal gewährt, und Werbung kommt doppelt an. Fehler in Stammdaten vervielfältigen sich in jedem Vorgang.

## 2. Was Datenqualität heißt

Datenqualität bedeutet **Eignung für den Zweck**. Dieselben Daten können für eine Auswertung gut genug und für eine Rechnung zu schlecht sein. Gängige Dimensionen (Wang & Strong, 1996):

- **Richtigkeit:** Stimmen die Werte mit der Wirklichkeit überein?
- **Vollständigkeit:** Fehlen Werte, die gebraucht werden?
- **Konsistenz:** Widersprechen sich Daten in verschiedenen Systemen?
- **Aktualität:** Sind sie rechtzeitig verfügbar?
- **Eindeutigkeit:** Gibt es Dubletten?

Messbar wird Qualität über Regeln: „Jeder Händler hat eine gültige Umsatzsteuer-Identifikationsnummer“, „Jede Variante hat ein Gewicht“, „Keine zwei Händler mit gleicher Adresse und ähnlichem Namen“. Der Anteil der Datensätze, die eine Regel erfüllen, ist eine Kennzahl, die man laufend beobachten kann.

## 3. Ursachen schlechter Daten

Schlechte Daten sind fast immer ein Organisationsproblem, kein Technikproblem:

- Erfassung unter Zeitdruck, ohne Prüfung,
- mehrere Systeme, in denen dieselben Daten getrennt gepflegt werden,
- niemand ist für einen Datenbestand verantwortlich,
- unklare Begriffe: Was genau ist ein „aktiver Kunde“?
- Altdaten aus Migrationen, die nie bereinigt wurden.

## 4. Stammdatenmanagement und Data Governance

**Stammdatenmanagement** (Master Data Management) sorgt dafür, dass zentrale Stammdaten an einer führenden Stelle gepflegt und von dort an alle Systeme verteilt werden. Dafür braucht es:

- ein **führendes System** je Datenobjekt: Wo wird ein neuer Händler angelegt, und nur dort?
- **Rollen:** Ein *Data Owner* aus dem Fachbereich verantwortet Bedeutung und Qualität, ein *Data Steward* pflegt im Alltag.
- **Prozesse:** Wer darf anlegen, ändern, sperren? Welche Prüfungen laufen dabei?
- **Regeln und Messung:** Qualitätsregeln, Kennzahlen, regelmäßige Bereinigung.

**Data Governance** ist der übergeordnete Rahmen: Wer entscheidet über Daten, nach welchen Grundsätzen, mit welchen Verantwortlichkeiten?

## 5. Datenqualität als Voraussetzung für KI und Berichtspflichten

- **KI macht Datenqualität sichtbar.** Ein KI-Assistent, der Fragen an Unternehmensdaten beantwortet, gibt Widersprüche in den Daten ungefiltert weiter, nur überzeugender formuliert. Viele KI-Projekte werden deshalb zu Datenqualitätsprojekten.
- **KI hilft bei der Bereinigung.** Modelle erkennen Dubletten mit unterschiedlicher Schreibweise, ergänzen fehlende Kategorien und lesen Daten aus Dokumenten. Die Ergebnisse brauchen Stichproben und Regeln zur Kontrolle.
- **Regulierung verlangt Daten.** Batteriepass, Lieferkettensorgfalt und Nachhaltigkeitsberichterstattung verlangen Daten über Materialien, Herkunft und Emissionen. Ohne Stammdatenmanagement sind sie nicht zu liefern (Vorlesung E).
- **Datenkataloge.** Werkzeuge, die verzeichnen, welche Daten es gibt, was sie bedeuten und woher sie kommen, werden in größeren Unternehmen Standard.

## Velora

1. Velora pflegt Händler im ERP und im Händlerportal getrennt. Welche Probleme entstehen daraus? Welches System sollte führend sein, und warum?
2. Formuliere fünf Qualitätsregeln für Händlerstammdaten und fünf für Varianten.
3. Wer sollte bei Velora Data Owner für Händler sein, wer für Artikel?

Erwartungshorizont: [Lösungshinweise zu A·9](../loesungshinweise.md#a9)

## Kontrollfragen

1. Warum wirken sich Fehler in Stammdaten stärker aus als in Bewegungsdaten?
   <details><summary>Lösungshinweis</summary>Stammdaten werden in vielen Vorgängen verwendet. Ein Fehler wiederholt sich in jedem davon.</details>
2. Was heißt „Eignung für den Zweck“?
   <details><summary>Lösungshinweis</summary>Qualität ist relativ zur Verwendung. Dieselben Daten können für eine Auswertung genügen und für eine Rechnung nicht.</details>
3. Was unterscheidet Data Owner und Data Steward?
   <details><summary>Lösungshinweis</summary>Der Owner verantwortet Bedeutung und Qualität und entscheidet, der Steward pflegt und prüft im Alltag.</details>

## Literatur

- Wang, R. Y. & Strong, D. M. (1996). Beyond Accuracy: What Data Quality Means to Data Consumers. *Journal of Management Information Systems*, 12(4), 5–33.
- Otto, B. & Österle, H. (2016). *Corporate Data Quality: Prerequisite for Successful Business Models*. Springer Gabler.

[← A·8](08-relationale-datenbanken-und-sql.md) · [Übersicht](../README.md) · [Weiter: A·10 →](10-geschaeftsprozesse-modellieren.md)
