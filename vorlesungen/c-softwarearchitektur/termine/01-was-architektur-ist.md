# C·1 Was Architektur ist

> Vorlesung C · Termin 1 von 12

## Lernziele

- Du kannst Softwarearchitektur definieren und von Entwurf im Kleinen abgrenzen.
- Du erklärst, warum Architektur die technische Seite der Integration ist.
- Du kennst die Rolle von Architektinnen und Architekten und das Gesetz von Conway.

## 1. Eine Definition

Softwarearchitektur beschreibt die **grundlegende Struktur** eines Systems: aus welchen Teilen es besteht, wie diese zusammenarbeiten und welche Prinzipien seine Entwicklung leiten. Bass, Clements und Kazman fassen sie als die Menge der Strukturen, die man braucht, um über ein System nachzudenken (Bass et al., 2021). Eine praktische Faustregel lautet: **Architektur ist das, was teuer zu ändern ist.** Die Farbe eines Knopfes ist keine Architektur. Ob Aufträge in einer gemeinsamen Datenbank oder über Nachrichten zwischen Systemen ausgetauscht werden, schon.

Architektur entsteht immer, ob man sie plant oder nicht. Ohne bewusste Entscheidungen entsteht sie zufällig, aus vielen kleinen Abkürzungen. Das Ergebnis heißt in der Fachsprache treffend *Big Ball of Mud*: ein System, in dem alles mit allem verbunden ist und jede Änderung unvorhersehbare Folgen hat.

## 2. Architektur und Integration

Das Integrationsraster aus A·3 fragt, *was* integriert werden soll: Daten, Funktionen, Prozesse. Die Architektur entscheidet, *wie*:

- über eine **gemeinsame Datenbank** (stark gekoppelt, sofort konsistent),
- über **Schnittstellen** (klarer Vertrag, Abhängigkeit von der Erreichbarkeit),
- über **Nachrichten und Ereignisse** (entkoppelt, mit Verzögerung),
- über ein **gemeinsames Programm** (alles in einem, einfach, aber unflexibel).

Mertens' Ideal der integrierten Informationsverarbeitung und das Architekturprinzip der **losen Kopplung** stehen in einer produktiven Spannung. Integration will verbinden, lose Kopplung will Teile unabhängig halten. Gute Architektur verbindet eng, wo gemeinsame Daten und Abläufe nötig sind, und lose, wo Teile sich unabhängig ändern müssen.

## 3. Sichten auf eine Architektur

Ein System lässt sich nicht in einem Bild erklären. Man beschreibt es in **Sichten**:

- **Kontextsicht:** Welche Nutzer und Nachbarsysteme gibt es, was fließt über die Grenze?
- **Bausteinsicht:** Aus welchen Teilen besteht das System, wie hängen sie zusammen?
- **Laufzeitsicht:** Was passiert bei einem wichtigen Ablauf, etwa einer Bestellung, Schritt für Schritt?
- **Verteilungssicht:** Was läuft wo: welcher Server, welcher Cloud-Dienst, welches Rechenzentrum?

Das C4-Modell (Brown) ordnet Diagramme in vier Zoomstufen: Kontext, Container (auslieferbare Einheiten wie Anwendung und Datenbank), Komponenten und Code. Für die meisten Gespräche reichen die ersten beiden. C·12 vertieft die Dokumentation.

## 4. Wer Architektur macht

Architektur ist eine Rolle, nicht unbedingt eine Stelle. In kleinen Teams verantwortet sie oft die erfahrenste Entwicklerin, in großen Organisationen gibt es Architekturteams auf mehreren Ebenen:

- **Unternehmensarchitektur** (Enterprise Architecture): die gesamte Landschaft aus Geschäftsfähigkeiten, Anwendungen, Daten und Technik, ihre Ziele und Standards (D·2),
- **Lösungsarchitektur:** die Architektur eines Vorhabens, etwa der ERP-Einführung,
- **Softwarearchitektur:** die innere Struktur eines Systems.

Architekturarbeit ist zu einem großen Teil Kommunikation. Wer entscheidet, muss die Ziele des Fachbereichs verstehen, Abwägungen erklären und Entscheidungen so festhalten, dass andere sie nachvollziehen können.

## 5. Das Gesetz von Conway

Melvin Conway beobachtete 1968, dass Systeme die Kommunikationsstruktur der Organisation spiegeln, die sie baut (Conway, 1968). Drei Teams, die wenig miteinander sprechen, bauen ein System aus drei Teilen mit schlechten Schnittstellen. Daraus folgt zweierlei:

- Wer eine Architektur entwirft, entwirft auch Zuständigkeiten.
- Man kann das Gesetz bewusst nutzen: Teams so schneiden, wie das System geschnitten sein soll. Das *Team-Topologies*-Modell (Skelton & Pais, 2019) unterscheidet Teams entlang eines fachlichen Stroms, Plattformteams und unterstützende Teams.

## 6. Architektur in einer Landschaft aus gekaufter Software

Für viele Unternehmen besteht die Landschaft überwiegend aus gekaufter Software und Cloud-Diensten. Architekturarbeit verschwindet dadurch nicht, sie verschiebt sich: von der inneren Struktur eines Systems zur Struktur der Landschaft. Welches System ist für welche Daten führend? Wie werden die Systeme verbunden? Wo laufen Erweiterungen, damit der Kern eines ERP-Systems im Standard bleibt (B·9)? Wie kommt man aus einem Dienst wieder heraus? Hinzu kommen KI-Dienste als neue Bausteine, deren Verhalten sich mit jeder Modellversion ändern kann (C·11). Gerade Unternehmen, die „nur kaufen“, brauchen deshalb klare Architekturentscheidungen.

## Velora

1. Zeichne ein Kontextdiagramm der heutigen Velora-Landschaft: Nutzergruppen, Systeme, Partner und die wichtigsten Datenflüsse.
2. Welche drei Entscheidungen in der heutigen Landschaft sind „teuer zu ändern“ und damit Architektur?
3. Velora hat vier IT-Beschäftigte und zwei externe Dienstleister. Was folgt aus dem Gesetz von Conway für die Zielarchitektur?

Erwartungshorizont: [Lösungshinweise zu C·1](../loesungshinweise.md#c1)

## Kontrollfragen

1. Warum ist „das, was teuer zu ändern ist“ eine brauchbare Definition von Architektur?
   <details><summary>Lösungshinweis</summary>Sie lenkt den Blick auf Entscheidungen mit langfristiger Wirkung, die man bewusst treffen sollte, und grenzt sie von leicht änderbaren Details ab.</details>
2. Wie hängen Integration und lose Kopplung zusammen?
   <details><summary>Lösungshinweis</summary>Integration verbindet, lose Kopplung hält Teile unabhängig. Gute Architektur entscheidet je Verbindung, wie eng sie sein muss.</details>
3. Was besagt das Gesetz von Conway?
   <details><summary>Lösungshinweis</summary>Systeme spiegeln die Kommunikationsstruktur der Organisation, die sie baut.</details>

## Literatur

- Bass, L., Clements, P. & Kazman, R. (2021). *Software Architecture in Practice* (4. Aufl.). Addison-Wesley.
- Brown, S. *The C4 model for visualising software architecture*. [c4model.com](https://c4model.com)
- Conway, M. E. (1968). How Do Committees Invent? *Datamation*, 14(4), 28–31.
- Skelton, M. & Pais, M. (2019). *Team Topologies*. IT Revolution.

[Übersicht](../README.md) · [Weiter: C·2 →](02-qualitaetsziele-und-szenarien.md)
