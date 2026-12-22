# A·6 Cloud und Betriebsmodelle

> Vorlesung A · Termin 6 von 12

## Lernziele

- Du unterscheidest On-Premises, IaaS, PaaS und SaaS und kannst für eine Anwendung begründet wählen.
- Du behandelst Verfügbarkeit, Abhängigkeit und Datenhoheit als betriebswirtschaftliche Größen.
- Du vergleichst Betriebsmodelle über die Gesamtkosten, nicht über Listenpreise.
- Du kennst die rechtlichen Rahmenbedingungen, die Cloud-Entscheidungen heute prägen.

## 1. Betriebsmodelle

Das National Institute of Standards and Technology (NIST) hat die heute übliche Einteilung geprägt (Mell & Grance, 2011):

| Modell | Wer betreibt was | Typische Eignung |
|---|---|---|
| **On-Premises** | alles selbst, im eigenen Rechenzentrum | besondere Anforderungen an Kontrolle, Latenz oder Abschottung |
| **IaaS** | Anbieter stellt virtuelle Maschinen, Netz und Speicher; Betriebssystem und Anwendung beim Kunden | flexible Kapazität, eigene Software |
| **PaaS** | Anbieter betreibt auch Datenbank und Laufzeit, Kunde liefert Code | Eigenentwicklungen ohne Plattformbetrieb |
| **SaaS** | Anbieter betreibt die ganze Anwendung | Standardaufgaben: E-Mail, CRM, Personal, zunehmend ERP |

Je weiter unten in der Tabelle, desto weniger muss man selbst betreiben, und desto weniger kann man selbst bestimmen. NIST nennt fünf Merkmale echter Cloud-Dienste: Selbstbedienung nach Bedarf, Zugang über das Netz, gemeinsam genutzte Ressourcen, schnelle Anpassung der Kapazität und Abrechnung nach Nutzung.

## 2. Drei Größen, die immer dazugehören

**Verfügbarkeit.** Eine Zusage von 99,9 % erlaubt rund 8,8 Stunden Ausfall im Jahr. Wichtiger als die Zahl ist, was ein Ausfall um 10 Uhr an einem Montag kostet und was der Vertrag dann leistet. Oft ist es eine Gutschrift auf die Monatsgebühr, die den Schaden bei Weitem nicht deckt. Das Risiko bleibt also beim Kunden.

**Abhängigkeit.** Wie schwer ist ein Wechsel? Entscheidend sind Datenformate, Exportmöglichkeiten, anbieterspezifische Dienste und das Wissen der eigenen Leute. Je mehr Spezialdienste eines Anbieters man nutzt, desto bequemer ist es heute und desto teurer der Ausstieg morgen.

**Datenhoheit.** Wo liegen die Daten, welchem Recht unterliegt der Anbieter, wer kann Zugriff erzwingen? Für personenbezogene Daten verlangt die DSGVO bei Übermittlungen in Drittländer eine Rechtsgrundlage. Anbieter mit Sitz in den USA unterliegen zudem US-Recht, das Behörden unter bestimmten Voraussetzungen Zugriff auf Daten erlaubt, auch wenn diese in Europa gespeichert sind.

## 3. Gesamtkosten statt Listenpreis

Vergleichbar werden Betriebsmodelle erst über die **Gesamtkosten der Nutzung** (Total Cost of Ownership) über mehrere Jahre:

- Anschaffung oder Abonnement, Lizenzen, Wartung,
- Personal für Betrieb, Aktualisierung, Sicherheit und Bereitschaft,
- Rechenzentrum, Strom, Kühlung, Notfallvorsorge,
- Einführung, Migration, Schulung und später der Ausstieg.

Cloud-Dienste verschieben Kosten von Investitionen zu laufenden Ausgaben und machen schwankenden Bedarf billiger. Bei gleichmäßig hoher Last kann eigener Betrieb günstiger sein. Ohne Kostenkontrolle wachsen Cloud-Rechnungen schnell. Die Disziplin **FinOps** verbindet Technik, Finanzen und Fachbereiche, damit Verbrauch und Nutzen im Blick bleiben.

## 4. Recht und digitale Souveränität

- **Data Act.** Die EU-Datenverordnung (Verordnung (EU) 2023/2854) gilt seit dem 12. September 2025. Sie verpflichtet Cloud-Anbieter, Kunden den Wechsel zu anderen Anbietern oder in den Eigenbetrieb zu ermöglichen, und schafft Wechselentgelte schrittweise ab. Abhängigkeit wird damit auch eine Rechtsfrage.
- **NIS2.** Die Umsetzung der NIS-2-Richtlinie in Deutschland ist seit dem 6. Dezember 2025 in Kraft. Viele mittelgroße Unternehmen müssen Risikomanagement für ihre IT nachweisen, einschließlich ihrer Dienstleister (D·10).
- **Digitale Souveränität.** Nach politischen Spannungen und Fällen, in denen Dienste aus rechtlichen Gründen gesperrt wurden, fragen Unternehmen und Verwaltungen stärker nach europäischen Anbietern, offenen Standards und Ausstiegsplänen.
- **Hybride Landschaften.** Die Realität ist selten „alles Cloud“ oder „alles eigen“, sondern eine Mischung. Die Herausforderung verschiebt sich dadurch zur Integration und Steuerung über mehrere Umgebungen.

## Velora

Velora muss das ERP-System in drei Jahren ersetzen. Stelle für „neues ERP im eigenen Rechenzentrum“ und „ERP als SaaS“ je drei Vor- und Nachteile gegenüber, mit Blick auf die vier Leute der IT-Abteilung. Welche Fragen musst du einem SaaS-Anbieter zu Verfügbarkeit, Ausstieg und Datenhoheit stellen?

Erwartungshorizont: [Lösungshinweise zu A·6](../loesungshinweise.md#a6)

## Kontrollfragen

1. Was ist der Unterschied zwischen PaaS und SaaS?
   <details><summary>Lösungshinweis</summary>Bei PaaS liefert der Kunde eigenen Code, der Anbieter betreibt Plattform und Infrastruktur. Bei SaaS betreibt der Anbieter auch die Anwendung.</details>
2. Wie viele Stunden Ausfall pro Jahr erlauben 99,5 % Verfügbarkeit?
   <details><summary>Lösungshinweis</summary>0,5 % von 8.760 Stunden = 43,8 Stunden.</details>
3. Wie verändert der Data Act die Abhängigkeit von Cloud-Anbietern?
   <details><summary>Lösungshinweis</summary>Er verpflichtet Anbieter, den Wechsel zu ermöglichen, und schafft Wechselentgelte schrittweise ab. Abhängigkeit wird damit auch rechtlich begrenzt.</details>

## Literatur

- Mell, P. & Grance, T. (2011). *The NIST Definition of Cloud Computing* (NIST SP 800-145). [doi.org/10.6028/NIST.SP.800-145](https://doi.org/10.6028/NIST.SP.800-145)
- Verordnung (EU) 2023/2854 (Data Act). [eur-lex.europa.eu](https://eur-lex.europa.eu/eli/reg/2023/2854/oj)
- Bundesnetzagentur. *Data Act*. [bundesnetzagentur.de](https://www.bundesnetzagentur.de/SharedDocs/A_Z_Glossar_DataAct/D/Data%20Act.html)

[← A·5](05-netze-internet-schnittstellen.md) · [Übersicht](../README.md) · [Weiter: A·7 →](07-datenmodellierung.md)
