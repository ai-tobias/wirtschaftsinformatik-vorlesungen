# E·3 Die E-Rechnung

> Vorlesung E · Termin 3 von 12

## Lernziele

- Du kennst die Pflichten zur E-Rechnung in Deutschland und ihre Fristen.
- Du unterscheidest die Formate XRechnung und ZUGFeRD und die Norm EN 16931.
- Du gestaltest Rechnungseingang und -ausgang so, dass der Nutzen der Pflicht entsteht.

## 1. Erzwungene Integration

Die elektronische Rechnung ist ein Beispiel dafür, wie der Gesetzgeber zwischenbetriebliche Integration erzwingt. Mit dem Wachstumschancengesetz gilt in Deutschland für Rechnungen zwischen inländischen Unternehmen stufenweise:

| Seit / ab | Pflicht |
|---|---|
| **1. Januar 2025** | Alle Unternehmen müssen E-Rechnungen **empfangen** und verarbeiten können. |
| **1. Januar 2027** | Unternehmen mit mehr als 800.000 € Vorjahresumsatz müssen E-Rechnungen **ausstellen**. |
| **1. Januar 2028** | Die Pflicht zum Ausstellen gilt grundsätzlich für alle Unternehmen. |

Ausnahmen gelten etwa für Kleinbetragsrechnungen bis 250 € und Fahrausweise. Gegenüber Verbrauchern bleibt die Papier- oder PDF-Rechnung zulässig. An öffentliche Auftraggeber des Bundes müssen Lieferanten schon seit 2020 E-Rechnungen schicken (BMF, FAQ zur E-Rechnung).

## 2. Was eine E-Rechnung ist

Eine E-Rechnung ist **kein PDF**, sondern ein strukturierter Datensatz, der eine automatische Verarbeitung ermöglicht. Grundlage ist die europäische Norm **EN 16931**, die festlegt, welche Angaben eine Rechnung in welcher Struktur enthält. Gängige Formate in Deutschland:

- **XRechnung:** ein reines XML-Format, die deutsche Ausprägung der Norm, Standard für Rechnungen an die öffentliche Verwaltung,
- **ZUGFeRD** (ab Profil EN 16931): eine hybride Datei, ein PDF für Menschen mit eingebettetem XML für Maschinen. Die französische Entsprechung heißt Factur-X.

Ein PDF, das nur aus einem Bild oder Text besteht, ist im Sinne des Gesetzes eine „sonstige Rechnung“ und genügt der Pflicht ab den genannten Fristen nicht mehr.

Übertragen werden E-Rechnungen per E-Mail, über Portale oder über das **Peppol**-Netz (E·2), das Rechnungen sicher zwischen Zugangsdienstleistern vermittelt.

## 3. Der Nutzen liegt danach

Der Nutzen der E-Rechnung liegt nicht im Format, sondern in dem, was danach möglich wird:

**Rechnungseingang:**

1. Die Rechnung kommt als Datensatz an und wird gegen das Format geprüft,
2. sie wird automatisch der Bestellung und dem Wareneingang zugeordnet (Dreifachabgleich, B·4),
3. stimmen Menge und Preis, wird sie ohne Zutun freigegeben und gebucht,
4. nur Abweichungen landen bei einem Menschen,
5. die Zahlung erfolgt zum optimalen Zeitpunkt mit Skonto.

**Rechnungsausgang:** Die Rechnung entsteht aus Auftrag und Lieferung (B·8), wird im richtigen Format erzeugt und an den Kanal geschickt, den der Kunde hinterlegt hat.

Wer die E-Rechnung empfängt, um sie dann auszudrucken, hat die Pflicht erfüllt und den Nutzen verschenkt. Unternehmen, die den Rechnungseingang konsequent automatisieren, berichten von deutlich kürzeren Durchlaufzeiten und weniger Aufwand je Rechnung. Wie hoch der Effekt ist, hängt vom Anteil der Rechnungen mit Bestellbezug und von der Stammdatenqualität ab.

## 4. Aufbewahrung und Prüfung

Die E-Rechnung muss im **Originalformat** aufbewahrt werden, also das XML, nicht nur ein Ausdruck. Die Aufbewahrung muss unveränderbar, vollständig und maschinell auswertbar sein (GoBD, B·8). Bei hybriden Formaten gilt der XML-Teil als maßgeblich. Weichen PDF und XML voneinander ab, ist das ein Fehler, der vermieden werden muss.

## 5. Die europäische Perspektive

Deutschland ist Teil einer größeren Entwicklung. Viele EU-Staaten haben E-Rechnungen eingeführt oder bereiten sie vor, teils mit Meldung an die Steuerbehörden in Echtzeit, etwa Italien, wo E-Rechnungen über eine staatliche Plattform laufen. Mit dem Paket **ViDA** (VAT in the Digital Age), 2025 beschlossen, werden ab Juli 2030 E-Rechnungen und digitale Meldungen für Lieferungen zwischen Unternehmen in verschiedenen EU-Staaten verpflichtend. Für Deutschland ist ein Meldesystem für inländische Umsätze in der Diskussion. Wer heute auf strukturierte Rechnungen umstellt, ist für diese Schritte vorbereitet.

## Velora

1. Velora hat 120 Mio. € Umsatz. Ab wann muss Velora E-Rechnungen ausstellen? Was muss bis dahin im ERP und in den Stammdaten der Händler vorhanden sein?
2. Entwirf den automatisierten Rechnungseingang für Akku- und Rahmenlieferanten. Welcher Anteil der Rechnungen kann ohne Menschen durchlaufen, und wovon hängt das ab?
3. Ein Lieferant schickt weiterhin PDFs ohne Datensatz. Wie gehst du ab 2027 damit um?

Erwartungshorizont: [Lösungshinweise zu E·3](../loesungshinweise.md#e3)

## Kontrollfragen

1. Ist eine PDF-Rechnung eine E-Rechnung?
   <details><summary>Lösungshinweis</summary>Nein. Eine E-Rechnung ist ein strukturierter Datensatz nach EN 16931. Ein reines PDF ist eine sonstige Rechnung. Hybride Formate wie ZUGFeRD enthalten den Datensatz zusätzlich zum PDF.</details>
2. Was muss aufbewahrt werden?
   <details><summary>Lösungshinweis</summary>Die Rechnung im Originalformat, also der strukturierte Datensatz, unveränderbar und maschinell auswertbar.</details>
3. Wo liegt der eigentliche Nutzen der E-Rechnung?
   <details><summary>Lösungshinweis</summary>In der automatischen Prüfung, Zuordnung und Buchung ohne Abtippen, nicht im Format selbst.</details>

## Literatur

- Bundesministerium der Finanzen. *Fragen und Antworten zur Einführung der obligatorischen E-Rechnung*. [bundesfinanzministerium.de](https://www.bundesfinanzministerium.de/Content/DE/FAQ/e-rechnung.html)
- KoSIT. *XRechnung*. [xeinkauf.de](https://xeinkauf.de/xrechnung/)
- FeRD. *ZUGFeRD*. [ferd-net.de](https://www.ferd-net.de)
- Rat der EU (2025). *VAT in the Digital Age (ViDA)*. [consilium.europa.eu](https://www.consilium.europa.eu)

[← E·2](02-edi-apis-und-standards.md) · [Übersicht](../README.md) · [Weiter: E·4 →](04-lieferketten-und-peitscheneffekt.md)
