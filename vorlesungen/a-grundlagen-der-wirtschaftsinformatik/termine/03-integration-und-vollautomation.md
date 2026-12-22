# A·3 Integration nach Mertens und sinnhafte Vollautomation

> Vorlesung A · Termin 3 von 12

## Lernziele

- Du kannst das Integrationsraster nach Mertens auf ein konkretes Unternehmen anwenden.
- Du erklärst, warum Integration Nutzen stiftet und wo sie an Grenzen stößt.
- Du kannst das Leitbild der sinnhaften Vollautomation erklären und kritisch einordnen.

## 1. Was Integration heißt

„Integration“ heißt Wiederherstellung eines Ganzen. Ein Unternehmen ist ein Ganzes, seine Software historisch oft nicht: Vertrieb, Lager und Buchhaltung bekamen nacheinander eigene Programme, und zwischen ihnen übertragen Menschen Daten von Hand. Integrierte Informationsverarbeitung will diese **Medienbrüche** schließen. Daten sollen einmal erfasst und überall genutzt werden. Abläufe sollen über Abteilungsgrenzen hinweg zusammenpassen.

## 2. Das Integrationsraster

Um zu beschreiben, *was* integriert wird, hat sich ein Raster bewährt, das auf Mertens zurückgeht (Mertens, 2013; Linß & Schumann, 1995):

**Gegenstand: Was wird verbunden?**

- **Daten:** Mehrere Funktionen nutzen denselben Datenbestand, statt Kopien zu pflegen.
- **Funktionen:** Aufgaben sind so auf Programme verteilt, dass sie zusammenspielen, ohne Doppelungen.
- **Prozesse:** Arbeitsschritte über Abteilungen hinweg bilden einen zusammenhängenden Ablauf, etwa vom Auftrag bis zur Zahlung.
- **Methoden:** Verfahren werden abgestimmt eingesetzt, etwa dieselbe Prognose für Absatz- und Produktionsplanung.
- **Programme:** Programmteile werden gemeinsam genutzt oder über Schnittstellen verbunden.

**Richtung**

- **horizontal** entlang der Wertschöpfung: Vertrieb → Produktion → Versand → Rechnung,
- **vertikal** über die Führungsebenen: Aus operativen Daten wird verdichtete Information für Planung und Kontrolle.

**Reichweite:** innerhalb eines Bereichs, bereichsübergreifend im Unternehmen oder zwischenbetrieblich mit Kunden und Lieferanten (Vorlesung E).

**Automationsgrad:** Vollautomation ohne menschliches Zutun oder Teilautomation, bei der Mensch und Maschine sich die Arbeit teilen.

Das Raster ist ein Werkzeug zum Fragen. Wer Prozesse integrieren will, aber nur Daten synchronisiert, wird enttäuscht. Wer zwischenbetrieblich integrieren will, braucht Partner, die mitziehen.

## 3. Nutzen und Grenzen

Integration bringt **Nutzeffekte**: weniger Erfassungsaufwand, weniger Fehler, schnellere Abläufe, aktuellere Information und neue Möglichkeiten, die erst durch verbundene Daten entstehen. Matthias Schumann hat diese Nutzeffekte früh systematisch untersucht und gezeigt, wie sie über Wirkungsketten entstehen und sich bewerten lassen (Schumann, 1992). Vorlesung D·4 vertieft das.

Integration hat aber auch Kosten und Risiken:

- **Kopplung:** Eng verbundene Systeme hängen voneinander ab. Ein Fehler oder eine Änderung pflanzt sich fort.
- **Komplexität:** Je mehr verbunden ist, desto schwerer ist das Ganze zu verstehen und zu ändern.
- **Organisation:** Gemeinsame Daten verlangen gemeinsame Begriffe und Zuständigkeiten, also Einigung zwischen Abteilungen.

Gute Integration ist deshalb nicht maximale, sondern **angemessene** Integration. Vorlesung C zeigt, wie Architektur hilft, eng zu verbinden, wo es nützt, und lose, wo Unabhängigkeit wichtiger ist.

## 4. Das Leitbild: sinnhafte Vollautomation

Peter Mertens hat 1995 auf der Tagung Wirtschaftsinformatik ein langfristiges Ziel für das Fach vorgeschlagen: die **sinnhafte Vollautomation** betrieblicher Abläufe, ein Ziel, das über technische Moden hinweg Bestand haben sollte (Beck et al., 2022). Der Computer übernimmt, was er besser kann, der Mensch konzentriert sich auf das, was nur er kann.

Das Gewicht liegt auf „sinnhaft“. Es verlangt eine Begründung im Einzelfall:

- **wirtschaftlich:** Die Automation lohnt sich über die gesamte Lebensdauer.
- **fachlich:** Die Aufgabe ist strukturiert genug, oder Fehler der Maschine sind seltener und billiger als die des Menschen.
- **menschlich und rechtlich:** Wo Verantwortung, Einfühlung oder Rechenschaft gefragt sind, bleibt der Mensch beteiligt. Das Datenschutzrecht begrenzt ausschließlich automatisierte Entscheidungen mit erheblicher Wirkung für Personen (Art. 22 DSGVO).

Die These wurde lebhaft diskutiert. Ist ein Gestaltungsziel wissenschaftlich begründbar, oder ist es eine Wertentscheidung? Die Frage ist offen und lohnt die Diskussion.

## 5. Vollautomation mit Sprachmodellen und Agenten

Mit Sprachmodellen ist die Debatte zurück. Aufgaben mit unstrukturierten Eingaben, etwa E-Mails, Fotos von Lieferscheinen oder Verträge, galten lange als nicht automatisierbar. Jetzt sind sie es teilweise. Im Interview 2022 haben Mertens und Wolfgang König den Bogen von der sinnhaften Automation zu autonomen Systemen geschlagen (Beck et al., 2022). Agentensysteme, die selbstständig mehrere Schritte planen, Werkzeuge aufrufen und ausführen, sind die konsequente Fortsetzung.

Damit verschiebt sich auch das Integrationsraster. Ein Agent, der eine Bestellung aus einer E-Mail liest, im ERP anlegt und dem Händler antwortet, integriert Daten, Funktionen und Prozesse zugleich, aber mit einem Verfahren, dessen Ergebnisse schwanken. Der Automationsgrad wird deshalb feiner abgestuft: vollautomatisch bei einfachen und prüfbaren Fällen, Vorschlag mit menschlicher Freigabe bei mittleren, reine Unterstützung bei schwierigen. Die Frage nach dem Sinn wird dadurch dringlicher, nicht überflüssig. C·11 und D·11 greifen das auf.

## Velora

1. Beschreibe die Verbindung zwischen Händlerportal und ERP mit dem Integrationsraster. Was ist das eigentliche Problem am nächtlichen Dateiexport?
2. Nenne eine Aufgabe bei Velora, bei der Vollautomation sinnhaft wäre, und eine, bei der sie es nicht wäre. Begründe beides mit den drei Kriterien.

Erwartungshorizont: [Lösungshinweise zu A·3](../loesungshinweise.md#a3)

## Kontrollfragen

1. Warum reicht Datenintegration allein oft nicht aus?
   <details><summary>Lösungshinweis</summary>Gemeinsame Daten verhindern Doppelerfassung, aber nicht unabgestimmte Abläufe. Dafür braucht es Prozess- und Funktionsintegration.</details>
2. Was ist der Unterschied zwischen horizontaler und vertikaler Integration?
   <details><summary>Lösungshinweis</summary>Horizontal verbindet Bereiche entlang der Wertschöpfung, vertikal verdichtet operative Daten für Planung und Kontrolle.</details>
3. Was macht Vollautomation „sinnhaft“?
   <details><summary>Lösungshinweis</summary>Eine Begründung im Einzelfall: wirtschaftlich, fachlich, menschlich und rechtlich.</details>

## Literatur

- Beck, R., Dibbern, J. & Wiener, M. (2022). Interview with Peter Mertens and Wolfgang König: „From Reasonable Automation to (Sustainable) Autonomous Systems“. *Business & Information Systems Engineering*, 64(3), 311–315. [doi.org/10.1007/s12599-022-00753-z](https://doi.org/10.1007/s12599-022-00753-z)
- Linß, H. & Schumann, M. (1995). Ein Vorgehensmodell zur integrationsabhängigen Nutzeffektbetrachtung von IV-Systemen. In F. Schweiggert & E. Stickel (Hrsg.), *Informationstechnik und Organisation* (Berichte des German Chapter of the ACM, Bd. 47).
- Mertens, P. (2013). *Integrierte Informationsverarbeitung 1: Operative Systeme in der Industrie* (18. Aufl.). Springer Gabler.
- Schumann, M. (1992). *Betriebliche Nutzeffekte und Strategiebeiträge der großintegrierten Informationsverarbeitung*. Springer. [doi.org/10.1007/978-3-642-77036-4](https://doi.org/10.1007/978-3-642-77036-4)

[← A·2](02-information-und-informationssysteme.md) · [Übersicht](../README.md) · [Weiter: A·4 →](04-rechner-betriebssysteme-virtualisierung.md)
