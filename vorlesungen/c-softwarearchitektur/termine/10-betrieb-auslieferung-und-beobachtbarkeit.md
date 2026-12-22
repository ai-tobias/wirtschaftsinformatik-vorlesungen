# C·10 Betrieb: Auslieferung und Beobachtbarkeit

> Vorlesung C · Termin 10 von 12

## Lernziele

- Du kennst DevOps und die Kennzahlen, mit denen man Auslieferungsfähigkeit misst.
- Du beschreibst eine Auslieferungspipeline und sichere Auslieferungsstrategien.
- Du unterscheidest Überwachung und Beobachtbarkeit und kannst Service-Level-Ziele festlegen.

## 1. Architektur endet nicht beim Code

Eine Architektur ist erst dann gut, wenn sich das System sicher ausliefern, betreiben und reparieren lässt. Lange waren Entwicklung und Betrieb getrennte Abteilungen mit gegensätzlichen Zielen: Die eine wollte Änderungen, die andere Stabilität. **DevOps** verbindet beide: Teams verantworten ihre Systeme von der Entwicklung bis zum Betrieb, und Automatisierung ersetzt Übergaben.

## 2. Auslieferung messen

Das DORA-Forschungsprogramm (DevOps Research and Assessment) hat über ein Jahrzehnt untersucht, was leistungsfähige Softwareorganisationen auszeichnet (Forsgren et al., 2018). Es misst die Auslieferungsfähigkeit mit wenigen Kennzahlen:

- **Auslieferungshäufigkeit:** Wie oft geht eine Änderung in Betrieb?
- **Durchlaufzeit von Änderungen:** Wie lange von der fertigen Änderung bis zum Betrieb?
- **Fehlerquote bei Änderungen:** Welcher Anteil der Auslieferungen verursacht eine Störung?
- **Wiederherstellungszeit:** Wie schnell ist eine Störung behoben?

Ein zentraler Befund: Geschwindigkeit und Stabilität sind kein Gegensatz. Organisationen, die häufig in kleinen Schritten ausliefern, haben im Mittel auch weniger und kürzere Störungen. Kleine Änderungen sind leichter zu prüfen und leichter zurückzunehmen.

Die DORA-Berichte der letzten Jahre untersuchen auch den Einsatz von KI in der Entwicklung. Ein wiederkehrender Befund: KI-Assistenten steigern die gefühlte Produktivität, können aber die Stabilität verschlechtern, wenn sie zu größeren, weniger geprüften Änderungen verleiten. Kleine Änderungen, gute Tests und Prüfung bleiben die Grundlage.

## 3. Die Auslieferungspipeline

**Kontinuierliche Integration** (CI): Jede Änderung wird automatisch gebaut und getestet, mehrmals täglich. **Kontinuierliche Auslieferung** (CD): Jede Änderung, die die Prüfungen besteht, kann jederzeit per Knopfdruck oder automatisch in Betrieb gehen.

Eine typische Pipeline:

```
Änderung → Build → Tests (Einheit, Integration, Architekturregeln) → Sicherheitsprüfungen
        → Testumgebung → Abnahmetests → Betrieb (schrittweise) → Überwachung
```

Die **Testpyramide** empfiehlt viele schnelle Einheitstests, weniger Integrationstests und wenige langsame Tests über die Oberfläche. Infrastruktur, Datenbankänderungen und Konfiguration werden genauso versioniert und ausgeliefert wie Code (A·4).

**Sichere Auslieferungsstrategien:**

- **Blue-Green:** Die neue Version läuft parallel zur alten, der Verkehr wird umgeschaltet, ein Zurückschalten geht sofort.
- **Canary:** Die neue Version bekommt zunächst einen kleinen Teil des Verkehrs. Erst wenn die Kennzahlen gut bleiben, folgt der Rest.
- **Feature Flags:** Neue Funktionen sind ausgeliefert, aber abgeschaltet, und werden gezielt für Nutzergruppen freigeschaltet. Auslieferung und Freischaltung werden so getrennt.

## 4. Überwachung und Beobachtbarkeit

**Überwachung** (Monitoring) prüft bekannte Größen: Ist der Dienst erreichbar? Ist die Festplatte voll? **Beobachtbarkeit** (Observability) geht weiter: Man soll auch Fragen beantworten können, die man vorher nicht kannte, etwa warum Bestellungen eines bestimmten Händlers seit gestern langsam sind. Dafür braucht es drei Arten von Daten:

- **Metriken:** Zahlenreihen wie Antwortzeiten, Fehlerraten, Auslastung,
- **Protokolle:** strukturierte Einträge zu einzelnen Ereignissen,
- **Traces:** der Weg einer einzelnen Anfrage durch alle beteiligten Dienste, mit Zeiten je Schritt.

Der offene Standard **OpenTelemetry** vereinheitlicht, wie Anwendungen diese Daten erzeugen, unabhängig vom Werkzeug, das sie auswertet.

## 5. Service-Level-Ziele

Wie zuverlässig muss ein Dienst sein? Das Site-Reliability-Engineering (Beyer et al., 2016) beantwortet das mit klaren Begriffen:

- **Service Level Indicator** (SLI): eine Messgröße, etwa der Anteil der Verfügbarkeitsprüfungen, die in unter zwei Sekunden erfolgreich antworten,
- **Service Level Objective** (SLO): das Ziel dafür, etwa 99,5 % über 30 Tage,
- **Fehlerbudget:** die erlaubte Abweichung, hier 0,5 %. Ist das Budget aufgebraucht, haben Stabilisierung und Fehlerbehebung Vorrang vor neuen Funktionen.

Alarme sollen auf drohende Verletzungen eines SLO reagieren, nicht auf jede einzelne Auffälligkeit. Sonst gewöhnt sich die Bereitschaft an Fehlalarme und übersieht den echten.

Nach Störungen hilft eine **Nachbetrachtung ohne Schuldzuweisung**: Was ist passiert, warum haben die Schutzmechanismen nicht gegriffen, was ändern wir? Ziel ist Lernen, nicht ein Schuldiger.

## 6. Betrieb und Regulierung

NIS2, DORA und Cyber Resilience Act verlangen Meldungen bei erheblichen Vorfällen, teils innerhalb von 24 Stunden für eine Frühwarnung. Das setzt voraus, dass Vorfälle schnell erkannt, eingeordnet und dokumentiert werden. Beobachtbarkeit, Protokollierung und eingeübte Notfallabläufe sind damit nicht nur gute Technik, sondern Pflicht. Auch Wiederherstellungsübungen gehören dazu: Eine Datensicherung, deren Wiederherstellung nie geprüft wurde, ist eine Hoffnung, kein Plan.

## Velora

1. Entwirf die Auslieferungspipeline für das neue Händlerportal. Welche Prüfungen laufen automatisch, welche Auslieferungsstrategie wählst du?
2. Lege drei SLIs und SLOs für das Händlerportal fest und begründe die Werte.
3. Das Team hat vier Personen. Wie organisierst du Bereitschaft und Alarme, ohne die Leute zu verschleißen?

Erwartungshorizont: [Lösungshinweise zu C·10](../loesungshinweise.md#c10)

## Kontrollfragen

1. Welche vier Kennzahlen misst DORA?
   <details><summary>Lösungshinweis</summary>Auslieferungshäufigkeit, Durchlaufzeit von Änderungen, Fehlerquote bei Änderungen und Wiederherstellungszeit.</details>
2. Was unterscheidet Beobachtbarkeit von Überwachung?
   <details><summary>Lösungshinweis</summary>Überwachung prüft bekannte Größen. Beobachtbarkeit erlaubt mit Metriken, Protokollen und Traces auch unbekannte Fragen zu beantworten.</details>
3. Was ist ein Fehlerbudget?
   <details><summary>Lösungshinweis</summary>Die nach dem SLO erlaubte Abweichung. Ist sie aufgebraucht, hat Stabilität Vorrang vor neuen Funktionen.</details>

## Literatur

- Forsgren, N., Humble, J. & Kim, G. (2018). *Accelerate: The Science of Lean Software and DevOps*. IT Revolution.
- Google Cloud. *DORA Research* (jährliche Berichte). [dora.dev](https://dora.dev)
- Beyer, B., Jones, C., Petoff, J. & Murphy, N. R. (Hrsg.) (2016). *Site Reliability Engineering*. O'Reilly. [sre.google](https://sre.google/books/)
- OpenTelemetry. [opentelemetry.io](https://opentelemetry.io)

[← C·9](09-sicherheit-in-der-architektur.md) · [Übersicht](../README.md) · [Weiter: C·11 →](11-architektur-ki-gestuetzter-systeme.md)
