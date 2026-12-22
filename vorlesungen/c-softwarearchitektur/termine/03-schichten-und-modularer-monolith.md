# C·3 Schichten und modularer Monolith

> Vorlesung C · Termin 3 von 12

## Lernziele

- Du kennst die Schichtenarchitektur und ihre Varianten.
- Du erklärst Kopplung und Kohäsion als Grundprinzipien der Modularisierung.
- Du kannst einen modularen Monolithen entwerfen und begründen, wann er die richtige Wahl ist.

## 1. Schichten

Die klassische Gliederung betrieblicher Anwendungen trennt drei Schichten:

- **Präsentation:** Oberfläche, Eingabe, Darstellung,
- **Anwendungslogik:** fachliche Regeln, etwa Preisfindung oder Verfügbarkeitsprüfung,
- **Datenhaltung:** Speichern und Lesen.

Jede Schicht nutzt nur die darunterliegende. Das ist leicht zu verstehen und trennt Belange: Man kann die Oberfläche erneuern, ohne die Logik anzufassen. Die Schwäche: Eine fachliche Änderung wie ein neues Feld für die Akkukapazität wandert durch alle Schichten. Und in der Praxis „sickert“ Logik in die Oberfläche oder in die Datenbank.

**Hexagonale Architektur** (Ports and Adapters, Cockburn) dreht den Blick: Die Fachlogik steht in der Mitte und kennt keine Technik. Datenbank, Oberfläche, Schnittstellen zu anderen Systemen und Sprachmodelle sind **Adapter** am Rand, angeschlossen über definierte **Ports**. Dadurch lässt sich die Fachlogik ohne Datenbank testen, und technische Teile lassen sich tauschen, etwa ein KI-Anbieter gegen einen anderen.

## 2. Kopplung und Kohäsion

Zwei Begriffe sind der Kern guter Modularisierung:

- **Kohäsion:** Wie eng gehören die Teile eines Moduls zusammen? Hohe Kohäsion heißt, ein Modul hat einen klaren Zweck, und was sich gemeinsam ändert, liegt zusammen.
- **Kopplung:** Wie stark hängen Module voneinander ab? Niedrige Kopplung heißt, eine Änderung in einem Modul erzwingt keine Änderungen in anderen.

Das Ziel ist **hohe Kohäsion, niedrige Kopplung**. Parnas (1972) hat dafür das **Geheimnisprinzip** (information hiding) formuliert: Ein Modul verbirgt seine Entscheidungen hinter einer Schnittstelle. Wie die Preisfindung intern rechnet, geht andere Module nichts an. Sie fragen nur nach dem Preis.

## 3. Der modulare Monolith

Ein **Monolith** ist ein einziges, gemeinsam ausgeliefertes Programm. Das Wort klingt nach Altlast, zu Unrecht. Schlecht ist nicht der Monolith, sondern der unstrukturierte Monolith.

Ein **modularer Monolith** zerfällt intern in fachlich geschnittene Module mit klaren Grenzen:

```
velora-app/
  auftrag/      ← Aufträge, Positionen, Preisfindung
  bestand/      ← Lager, Verfügbarkeit
  produktion/   ← Fertigungsaufträge, Rückmeldungen
  haendler/     ← Händlerstamm, Konditionen
  rechnung/     ← Fakturierung, Übergabe an Finanzbuchhaltung
  gemeinsam/    ← nur wirklich Gemeinsames: Geld, Datum, Benutzer
```

Regeln, die ihn modular halten:

- Module sprechen nur über ihre öffentlichen Schnittstellen miteinander, nie über die Tabellen der anderen.
- Jedes Modul besitzt seine Daten. Auch in einer gemeinsamen Datenbank gehören Tabellen genau einem Modul.
- Abhängigkeiten laufen in eine Richtung, ohne Zyklen. Werkzeuge prüfen das automatisch bei jedem Build.

**Vorteile:**

- einfache Auslieferung und einfacher Betrieb: ein Programm, eine Datenbank,
- Transaktionen über Module hinweg ohne verteilte Koordination,
- einfache Fehlersuche, Aufrufe statt Netzwerkkommunikation,
- später kann man ein Modul herauslösen, wenn es wirklich nötig wird.

Für die meisten mittelgroßen Anwendungen und kleine Teams ist das ein guter Ausgangspunkt. Manche Unternehmen haben verteilte Dienste nach Jahren wieder zusammengeführt, weil der Betriebsaufwand den Nutzen überstieg. Ein viel beachtetes Beispiel war 2023 ein Überwachungsdienst bei Amazon Prime Video, dessen Kosten nach der Zusammenführung stark sanken.

## 4. Wann ein Monolith an Grenzen kommt

- Sehr viele Teams arbeiten an derselben Codebasis und behindern sich bei Auslieferungen,
- Teile haben stark unterschiedliche Lastprofile, etwa ein Webshop mit Spitzen am Wochenende neben einer gleichmäßigen Buchhaltung,
- Teile brauchen unterschiedliche Technik oder Sicherheitszonen,
- ein Teil muss unabhängig verfügbar sein, wenn der Rest ausfällt.

Dann lohnt es sich, einzelne Module herauszulösen (C·4). Ein guter modularer Schnitt macht das möglich, ein schlechter macht es zur Neuentwicklung.

## 5. Moderne Werkzeuge für Modularität

- **Architekturtests:** Regeln wie „Modul Rechnung darf nicht auf Modul Produktion zugreifen“ werden als Tests formuliert und bei jeder Änderung geprüft. Damit erodiert die Architektur nicht unbemerkt.
- **KI-gestützte Entwicklung:** Programmierassistenten erzeugen in kurzer Zeit viel Code. Sie halten sich an die Struktur, die sie vorfinden. In einem klar modularisierten System produzieren sie passenden Code, in einem unstrukturierten vervielfältigen sie das Durcheinander. Klare Modulgrenzen und Architekturtests sind dadurch wichtiger geworden, nicht unwichtiger.

## Velora

1. Velora will das Händlerportal neu entwickeln lassen. Entwirf die Module eines modularen Monolithen für das Portal. Welches Modul besitzt welche Daten?
2. Formuliere drei Architekturregeln als Tests, die bei jeder Auslieferung geprüft werden.
3. Unter welchen Bedingungen würdest du ein Modul später herauslösen?

Erwartungshorizont: [Lösungshinweise zu C·3](../loesungshinweise.md#c3)

## Kontrollfragen

1. Was bedeuten hohe Kohäsion und niedrige Kopplung?
   <details><summary>Lösungshinweis</summary>Hohe Kohäsion: Was zusammengehört und sich gemeinsam ändert, liegt in einem Modul. Niedrige Kopplung: Module hängen wenig voneinander ab.</details>
2. Was ist der Vorteil der hexagonalen Architektur?
   <details><summary>Lösungshinweis</summary>Die Fachlogik kennt keine Technik. Sie ist ohne Datenbank testbar, und technische Adapter lassen sich austauschen.</details>
3. Warum sollen Module nicht auf die Tabellen anderer Module zugreifen?
   <details><summary>Lösungshinweis</summary>Sonst wird die Tabellenstruktur zur Schnittstelle. Jede Änderung betrifft alle Zugreifenden, und das Geheimnisprinzip ist verletzt.</details>

## Literatur

- Parnas, D. L. (1972). On the Criteria To Be Used in Decomposing Systems into Modules. *Communications of the ACM*, 15(12), 1053–1058. [doi.org/10.1145/361598.361623](https://doi.org/10.1145/361598.361623)
- Cockburn, A. (2005). *Hexagonal Architecture*. [alistair.cockburn.us](https://alistair.cockburn.us/hexagonal-architecture/)
- Bass, L., Clements, P. & Kazman, R. (2021). *Software Architecture in Practice* (4. Aufl.). Addison-Wesley.

[← C·2](02-qualitaetsziele-und-szenarien.md) · [Übersicht](../README.md) · [Weiter: C·4 →](04-microservices-und-ereignisgetriebene-systeme.md)
