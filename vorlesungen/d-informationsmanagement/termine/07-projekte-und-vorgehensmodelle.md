# D·7 Projekte und Vorgehensmodelle

> Vorlesung D · Termin 7 von 12

## Lernziele

- Du vergleichst sequenzielle, agile und hybride Vorgehensmodelle und wählst begründet.
- Du formulierst prüfbare Anforderungen und User Stories.
- Du kennst Grundlagen der Schätzung, Planung und Risikosteuerung von IT-Projekten.

## 1. Sequenzielle Modelle

Das klassische **Wasserfallmodell** durchläuft Analyse, Entwurf, Umsetzung, Test und Einführung nacheinander. Schon Royce (1970), auf den es meist zurückgeführt wird, hat vor dem streng linearen Ablauf gewarnt und Rückkopplungen empfohlen. Das **V-Modell** ordnet jeder Entwurfsstufe eine Teststufe zu; das **V-Modell XT** ist für IT-Vorhaben des Bundes verbreitet.

Sequenzielle Modelle passen, wenn die Anforderungen stabil und gut bekannt sind, Verträge feste Leistungen verlangen und Nachweise wichtig sind, etwa in regulierten Umfeldern.

## 2. Agile Modelle

Agile Modelle gehen davon aus, dass sich Anforderungen erst im Lauf des Projekts klären. Das *Agile Manifest* (2001) stellt Menschen und Zusammenarbeit, funktionierende Software, Zusammenarbeit mit dem Kunden und Reagieren auf Veränderung in den Vordergrund.

**Scrum** (Schwaber & Sutherland, 2020) organisiert die Arbeit in **Sprints** von höchstens einem Monat, meist zwei Wochen. Am Ende jedes Sprints steht ein nutzbares Ergebnis, das mit den Beteiligten geprüft wird. Rollen sind der **Product Owner** (verantwortet, was gebaut wird, und pflegt die geordnete Liste der Anforderungen), die **Entwickler** und der **Scrum Master** (sorgt für wirksame Arbeitsweise). **Kanban** steuert die Arbeit ohne feste Zyklen über eine sichtbare Tafel und Grenzen für gleichzeitig laufende Arbeit; es passt gut zu Betrieb und Weiterentwicklung.

Agiles Vorgehen ohne einen Product Owner, der Zeit hat und entscheiden darf, erzeugt viele Sprints ohne Richtung. Und Agilität ist keine Ausrede für fehlende Ziele, Budgets oder Architektur.

## 3. Hybride Modelle und die Wahl

In der Praxis überwiegen **Mischformen**: grobe Planung mit festen Meilensteinen, Budget und Rahmenvertrag, darunter agile Umsetzung in Sprints. Gerade bei ERP-Einführungen sind Phasen wie Vorbereitung, Konzeption, Realisierung, Test und Produktivsetzung üblich, innerhalb derer iterativ gearbeitet wird.

Die Wahl hängt ab von:

- **Unsicherheit der Anforderungen:** hoch → agil, niedrig → sequenziell möglich,
- **Größe und Abhängigkeiten:** viele Teams und Partner verlangen mehr übergreifende Planung,
- **Vertrag:** Festpreis verlangt feste Leistung, agile Zusammenarbeit eher Aufwandsverträge mit Budgetgrenze,
- **Verfügbarkeit der Fachbereiche:** Agil funktioniert nur, wenn sie regelmäßig mitarbeiten.

## 4. Anforderungen

Anforderungen beschreiben, was ein System leisten soll: **funktionale Anforderungen**, **Qualitätsanforderungen** (C·2) und **Randbedingungen** (Recht, vorhandene Systeme, Budget). Gute Anforderungen sind eindeutig, prüfbar und begründet. „Das System soll benutzerfreundlich sein“ ist ein Wunsch. Prüfbar wird es als Szenario: „Ein Händler ohne Schulung legt eine Bestellung über drei Positionen in unter drei Minuten an.“

In agilen Projekten werden Anforderungen als **User Stories** mit Abnahmekriterien formuliert:

> *Als* Händler *möchte ich* bei der Bestellung einen verbindlichen Liefertermin sehen, *damit* ich ihn meinem Kunden zusagen kann.
> *Abnahmekriterien:* Termin erscheint in unter zwei Sekunden; bei Teilverfügbarkeit werden Teillieferungen mit Terminen angeboten; der Termin entspricht der Verfügbarkeitsprüfung im ERP.

Sprachmodelle helfen beim Formulieren, Prüfen auf Lücken und Widersprüche und beim Ableiten von Testfällen aus Anforderungen. Die Entscheidung, was wirklich gebraucht wird, bleibt bei Fachbereich und Product Owner.

## 5. Schätzen, planen, steuern

**Schätzen.** Große Vorhaben werden systematisch unterschätzt. Hilfreich sind Schätzungen in Bandbreiten statt Punktwerten, relative Schätzungen im Team (etwa in Story Points), der Vergleich mit abgeschlossenen ähnlichen Projekten (Referenzklassen, D·5) und kurze Zyklen, die die Schätzung laufend mit der Wirklichkeit abgleichen.

**Planen.** Ein Projekt braucht einen Auftrag mit Zielen, Umfang und Grenzen, eine verantwortliche Leitung, ein Lenkungsgremium mit Entscheidungsbefugnis und einen Plan mit Meilensteinen und Abhängigkeiten.

**Risiken steuern.** Eine Risikoliste mit Eintrittswahrscheinlichkeit, Auswirkung, Gegenmaßnahme und verantwortlicher Person, regelmäßig im Lenkungsgremium besprochen. Typische Risiken in IT-Projekten: unklare Ziele, fehlende Zeit der Fachbereiche, unterschätzte Datenmigration und Schnittstellen, Abhängigkeit von Schlüsselpersonen, Lieferantenrisiken.

**Klein schneiden.** Das wirksamste Mittel gegen Projektrisiken ist, Vorhaben in kleinere Stufen zu zerlegen, die jeweils für sich Nutzen bringen. Ein Projekt, das nach drei Monaten ein nutzbares Ergebnis liefert, lässt sich korrigieren. Eines, das erst nach drei Jahren etwas liefert, nicht.

## Velora

1. Wähle ein Vorgehensmodell für die ERP-Erneuerung und begründe die Wahl mit Team, Fachbereichen, Vertrag und dem festen Termin des Wartungsendes.
2. Schreibe fünf User Stories mit Abnahmekriterien für das Händlerportal.
3. Erstelle eine Risikoliste mit den sieben größten Risiken der ERP-Erneuerung und je einer Gegenmaßnahme.
4. Wie würdest du das Vorhaben in Stufen schneiden, die jeweils eigenen Nutzen bringen?

Erwartungshorizont: [Lösungshinweise zu D·7](../loesungshinweise.md#d7)

## Kontrollfragen

1. Wann passt ein sequenzielles Vorgehensmodell besser als ein agiles?
   <details><summary>Lösungshinweis</summary>Bei stabilen, gut bekannten Anforderungen, festen Verträgen und hohem Nachweisbedarf.</details>
2. Welche Rolle hat der Product Owner?
   <details><summary>Lösungshinweis</summary>Er verantwortet, was gebaut wird, pflegt und ordnet die Anforderungen und entscheidet über Prioritäten.</details>
3. Warum ist „klein schneiden“ ein Mittel gegen Projektrisiken?
   <details><summary>Lösungshinweis</summary>Kleine Stufen liefern früh Nutzen und Erkenntnisse, Fehler werden früh sichtbar und lassen sich korrigieren, bevor viel investiert ist.</details>

## Literatur

- Schwaber, K. & Sutherland, J. (2020). *The Scrum Guide*. [scrumguides.org](https://scrumguides.org)
- Beck, K. et al. (2001). *Manifesto for Agile Software Development*. [agilemanifesto.org](https://agilemanifesto.org/iso/de/manifesto.html)
- Royce, W. W. (1970). Managing the Development of Large Software Systems. *Proceedings of IEEE WESCON*, 1–9.
- Die Beauftragte der Bundesregierung für Informationstechnik. *V-Modell XT*. [cio.bund.de](https://www.cio.bund.de)

[← D·6](06-it-controlling.md) · [Übersicht](../README.md) · [Weiter: D·8 →](08-standard-oder-individual-und-sourcing.md)
