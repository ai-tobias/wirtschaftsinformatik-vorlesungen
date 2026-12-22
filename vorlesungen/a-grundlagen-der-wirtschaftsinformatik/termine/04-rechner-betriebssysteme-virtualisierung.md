# A·4 Rechner, Betriebssysteme, Virtualisierung

> Vorlesung A · Termin 4 von 12

## Lernziele

- Du kennst die Schichten einer betrieblichen IT-Infrastruktur und weißt, was auf welcher Schicht passiert.
- Du erklärst, was Virtualisierung und Container leisten und warum sie den Betrieb verändert haben.
- Du kannst Infrastrukturentscheidungen nach Kosten, Risiken und Abhängigkeiten beurteilen.

## 1. Warum Infrastruktur ein WI-Thema ist

Für die Wirtschaftsinformatik ist Infrastruktur kein Selbstzweck. Sie interessiert, weil sie Kosten verursacht, Risiken birgt und festlegt, was mit Anwendungssystemen möglich ist. Wo das ERP-System läuft, entscheidet über Investitionen, Personalbedarf, Ausfallrisiken und darüber, wer im Zweifel Zugriff auf die Daten hat.

## 2. Die Schichten

| Schicht | Was dort passiert | Beispiele |
|---|---|---|
| **Anwendung** | fachliche Funktionen | ERP, Webshop, Lohnabrechnung |
| **Laufzeit und Plattform** | Programme ausführen, Daten speichern | Datenbank, Anwendungsserver, Container-Plattform |
| **Betriebssystem** | Hardware verwalten, Programme voneinander trennen | Linux, Windows Server |
| **Virtualisierung** | eine physische Maschine in viele logische teilen | Hypervisor |
| **Hardware** | rechnen, speichern, verbinden | Server, Speichersysteme, Netzkomponenten |
| **Rechenzentrum** | Strom, Kühlung, Zutrittsschutz | eigenes Rechenzentrum, Kolokation, Cloud-Anbieter |

Mit diesem Modell lassen sich Gespräche mit Technikern und Anbietern sortieren. Die erste Frage lautet immer: Über welche Schicht reden wir, und wer ist dort zuständig?

## 3. Rechnen und Speichern

Ein Rechner besteht aus Prozessor (rechnet), Arbeitsspeicher (hält, was gerade gebraucht wird), dauerhaftem Speicher (hält alles andere) und Anschlüssen ans Netz. Für betriebliche Anwendungen ist selten die reine Rechenleistung der Engpass. Häufiger bremsen Speicherzugriffe, schlecht formulierte Datenbankabfragen oder Netzlaufzeiten. Ein Bericht, der zehn Minuten braucht, ist meist schlecht abgefragt, nicht zu schwach gerechnet.

Eine Ausnahme sind **Grafikprozessoren** (GPUs): Sie rechnen viele einfache Operationen parallel und sind deshalb die Grundlage für das Training und den Betrieb von KI-Modellen. Ihre Verfügbarkeit und ihr Energiebedarf sind ein strategisches Thema. Rechenzentren brauchen viel Strom, KI-Anwendungen besonders viel. Effizienz, Standortwahl und Abwärmenutzung sind deshalb betriebswirtschaftliche und regulatorische Fragen; in Deutschland stellt das Energieeffizienzgesetz Anforderungen an Rechenzentren. Wer ein KI-Modell im eigenen Haus betreiben will, plant zuerst GPU-Kapazität und Stromkosten.

## 4. Betriebssysteme

Das Betriebssystem verwaltet Hardware und teilt sie zwischen Programmen auf. Es sorgt dafür, dass Programme sich nicht gegenseitig stören, verwaltet Dateien und Rechte und bietet Programmen einheitliche Schnittstellen. Im Serverbereich dominiert Linux, in Büros Windows und macOS, auf mobilen Geräten Android und iOS. Für Unternehmen zählt vor allem die **Pflege**: Betriebssysteme müssen regelmäßig aktualisiert werden, weil Sicherheitslücken laufend entdeckt werden. Systeme, deren Hersteller keine Updates mehr liefert, sind ein Sicherheitsrisiko. Viele Unternehmen betreiben solche Altlasten, weil eine darauf laufende Fachanwendung nicht ohne Weiteres umziehen kann. Die Ablösung ist teuer, das Weiterbetreiben riskant, und die Entscheidung gehört deshalb in die IT-Planung, nicht in den Keller.

## 5. Virtualisierung und Container

**Virtualisierung.** Ein Hypervisor teilt einen physischen Server in mehrere virtuelle Maschinen, jede mit eigenem Betriebssystem. Das hat den Betrieb grundlegend verändert: Server werden besser ausgelastet, neue Maschinen entstehen in Minuten statt Wochen, und eine virtuelle Maschine lässt sich auf andere Hardware verschieben.

**Container.** Sie gehen einen Schritt weiter. Container teilen sich den Betriebssystemkern und packen nur Anwendung und Abhängigkeiten zusammen. Sie starten in Sekunden und machen Auslieferungen **wiederholbar**: Was auf dem Entwicklerrechner läuft, läuft im Betrieb genauso. Container-Plattformen wie Kubernetes starten, verteilen und überwachen viele Container automatisch.

**Infrastruktur als Code.** Server, Netze und Container-Konfigurationen werden in Textdateien beschrieben und automatisch angelegt. Dadurch ist Infrastruktur versioniert, prüfbar und reproduzierbar, wie Programmcode.

**Serverless.** Noch eine Stufe weiter liefern Unternehmen nur noch Funktionen oder Container aus, und die Plattform eines Anbieters kümmert sich um alles darunter, auch um das Skalieren bei Last. Die Schichten aus Abschnitt 2 gibt es trotzdem, nur trägt jemand anders die Verantwortung dafür. A·6 behandelt, was das für Kosten und Abhängigkeit bedeutet.

## Velora

Velora betreibt das ERP-System auf zwei physischen Servern im Keller des Verwaltungsgebäudes. Nenne drei Risiken dieses Aufbaus und für jedes eine Maßnahme, ohne gleich in die Cloud zu wechseln.

Erwartungshorizont: [Lösungshinweise zu A·4](../loesungshinweise.md#a4)

## Kontrollfragen

1. Was unterscheidet eine virtuelle Maschine von einem Container?
   <details><summary>Lösungshinweis</summary>Eine virtuelle Maschine hat ein eigenes Betriebssystem, ein Container teilt sich den Kern mit anderen und packt nur Anwendung und Abhängigkeiten. Container sind leichter und starten schneller.</details>
2. Warum sind Systeme ohne Herstellerpflege ein Risiko?
   <details><summary>Lösungshinweis</summary>Neu entdeckte Sicherheitslücken werden nicht mehr geschlossen.</details>
3. Was bringt „Infrastruktur als Code“?
   <details><summary>Lösungshinweis</summary>Versionierte, prüfbare und reproduzierbare Infrastruktur, automatisch angelegt statt von Hand konfiguriert.</details>

## Literatur

- Mertens, P. et al. (2023). *Grundzüge der Wirtschaftsinformatik* (13. Aufl.), Teil zu vernetzten Systemen. Springer Gabler.
- Tanenbaum, A. S. & Bos, H. (2023). *Modern Operating Systems* (5. Aufl.). Pearson.

[← A·3](03-integration-und-vollautomation.md) · [Übersicht](../README.md) · [Weiter: A·5 →](05-netze-internet-schnittstellen.md)
