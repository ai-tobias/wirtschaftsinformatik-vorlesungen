# B·8 Rechnungswesen, Finanzen und Personal

> Vorlesung B · Termin 8 von 12

## Lernziele

- Du erklärst, wie operative Vorgänge automatisch zu Buchungen werden.
- Du kennst die Teilsysteme von Finanzbuchhaltung, Kostenrechnung und Finanzmanagement.
- Du kennst die Aufgaben von Personalsystemen und ihre besonderen Datenschutzanforderungen.
- Du weißt, welche gesetzlichen Anforderungen an buchhaltungsrelevante Systeme gelten.

## 1. Vom Vorgang zur Buchung

In einem integrierten System erfasst die Buchhaltung kaum noch selbst. Buchungen entstehen aus den operativen Vorgängen:

| Vorgang | Buchung |
|---|---|
| Wareneingang Akkus | Vorräte an Verbindlichkeiten aus Wareneingang |
| Lieferantenrechnung geprüft | Verbindlichkeit Wareneingang an Kreditor, Vorsteuer |
| Materialentnahme Montage | Materialaufwand an Vorräte, Kostenstelle Montage |
| Versand an Händler | Umsatzkosten, Bestandsminderung Fertigerzeugnisse |
| Ausgangsrechnung | Debitor an Umsatzerlöse und Umsatzsteuer |
| Zahlungseingang | Bank an Debitor |

Die **Belegkette** von Auftrag über Lieferung und Rechnung bis zur Zahlung ist durchgängig nachvollziehbar. Das ist der Kern dessen, was Mertens als Integration von operativen Systemen und Rechnungswesen beschreibt: Mengen- und Wertefluss laufen parallel, ohne doppelte Erfassung.

## 2. Teilsysteme

**Finanzbuchhaltung:** Hauptbuch, Debitoren (Kunden), Kreditoren (Lieferanten), Anlagenbuchhaltung. Sie erzeugt den Jahresabschluss nach Handelsrecht, bei Konzernen auch nach internationalen Standards.

**Kostenrechnung (Controlling):** Kostenarten (Was ist angefallen?), Kostenstellen (Wo?), Kostenträger (Wofür, also welches Produkt?). Sie beantwortet Fragen wie: Was kostet ein Rad „Cargo 750“ in der Herstellung? Welcher Deckungsbeitrag bleibt je Händler? Die Daten kommen aus Betriebsdatenerfassung (Zeiten, Verbräuche) und Beschaffung (Preise).

**Finanzmanagement:** Liquiditätsplanung, Zahlungsverkehr, Forderungsmanagement mit Mahnwesen, Kreditlimits. Das **Forderungsmanagement** ist eng mit dem Vertrieb verbunden: Ein Händler über dem Kreditlimit bekommt keine Auftragsbestätigung ohne Freigabe.

Moderne Systeme speichern Buchhaltungs- und Kostenrechnungsdaten in einer gemeinsamen Tabelle von Einzelposten, statt sie getrennt zu führen und abzustimmen. Das beschleunigt Abschlüsse und macht Auswertungen bis zum einzelnen Beleg möglich.

## 3. Rechtliche Anforderungen

Buchhaltungsrelevante Systeme unterliegen strengen Regeln:

- Die **GoBD** (Grundsätze zur ordnungsmäßigen Führung und Aufbewahrung von Büchern, Aufzeichnungen und Unterlagen in elektronischer Form) verlangen Nachvollziehbarkeit, Unveränderbarkeit, Vollständigkeit und eine Verfahrensdokumentation.
- **Aufbewahrungsfristen:** Buchungsbelege und Rechnungen in der Regel acht Jahre, Bücher und Jahresabschlüsse zehn Jahre.
- **E-Rechnung:** Seit dem 1. Januar 2025 müssen Unternehmen in Deutschland strukturierte elektronische Rechnungen im B2B-Bereich empfangen können. Ab 2027 müssen Unternehmen mit mehr als 800.000 € Vorjahresumsatz sie ausstellen, ab 2028 alle (E·3). Eine Rechnung im Format XRechnung oder ZUGFeRD lässt sich ohne Abtippen automatisch gegen Bestellung und Wareneingang prüfen.
- **Nachhaltigkeitsberichterstattung:** Größere Unternehmen müssen nach der europäischen CSRD über Umwelt-, Sozial- und Governance-Themen berichten. Durch das Omnibus-Verfahren der EU wurden Anwendungsbereich und Fristen 2025 deutlich verändert; ob und ab wann ein Unternehmen berichtspflichtig ist, muss im Einzelfall geprüft werden. Wo die Pflicht greift, braucht das Rechnungswesen Daten zu Energie, Emissionen und Lieferketten, die es bisher nicht erfasst hat.

## 4. Personal

Personalsysteme (Human Capital Management) umfassen:

- **Stammdaten und Organisation:** Verträge, Stellen, Qualifikationen,
- **Zeitwirtschaft:** Arbeitszeit, Urlaub, Schichtpläne. Arbeitgeber müssen die Arbeitszeit ihrer Beschäftigten systematisch erfassen (Bundesarbeitsgericht, 13. September 2022, 1 ABR 22/21),
- **Lohn- und Gehaltsabrechnung:** komplex durch Steuer, Sozialversicherung und Tarifverträge, deshalb oft ausgelagert wie bei Velora,
- **Bewerbermanagement, Weiterbildung, Leistungsbeurteilung.**

Personaldaten sind besonders schützenswert. Neben der DSGVO hat der Betriebsrat ein **Mitbestimmungsrecht** bei technischen Einrichtungen, die geeignet sind, Verhalten oder Leistung der Beschäftigten zu überwachen (§ 87 Abs. 1 Nr. 6 BetrVG). Das gilt für Zeiterfassung, Betriebsdatenerfassung und auch für viele KI-Werkzeuge. KI-Systeme, die über Einstellung, Beförderung oder Kündigung mitentscheiden, gelten nach der KI-Verordnung als hochriskant (D·11).

## 5. Automatisierung im Rechnungswesen

Das Rechnungswesen ist ein klassisches Feld der Vollautomation nach Mertens: hochstrukturiert, regelbasiert, mit großen Mengen. Automatisierbar sind etwa:

- Rechnungseingang mit Dreifachabgleich (B·4), bei E-Rechnungen fast vollständig,
- Zuordnung von Zahlungseingängen zu offenen Posten, auch bei unvollständigem Verwendungszweck, mit gelernten Zuordnungsregeln,
- Abschlussarbeiten wie Abgrenzungen und Abstimmungen,
- Erkennung von Auffälligkeiten, etwa doppelte Rechnungen oder ungewöhnliche Buchungen.

Sprachmodelle helfen bei unstrukturierten Belegen und bei Erläuterungen von Abweichungen. Für Buchungen selbst gilt: Nachvollziehbarkeit nach GoBD verlangt, dass jede Buchung auf einen Beleg und eine Regel zurückgeht. Ein KI-Vorschlag braucht deshalb eine Freigabe oder eine prüfbare Regel, bevor er gebucht wird.

## Velora

1. Velora übergibt Lohndaten an einen externen Dienstleister per Datei. Welche Daten fließen dabei, welche Schutzmaßnahmen sind nötig, und welcher Vertrag muss bestehen?
2. Welche Daten braucht Velora, um den Deckungsbeitrag je Händler zu berechnen? Woher kommen sie?
3. Velora erhält ab 2027 strukturierte E-Rechnungen von fast allen Lieferanten. Welche Schritte im Rechnungseingang lassen sich dadurch automatisieren?

Erwartungshorizont: [Lösungshinweise zu B·8](../loesungshinweise.md#b8)

## Kontrollfragen

1. Was ist eine Belegkette?
   <details><summary>Lösungshinweis</summary>Die durchgängige Verbindung von Auftrag, Lieferung, Rechnung, Buchung und Zahlung, bei der jeder Beleg auf seinen Vorgänger verweist.</details>
2. Welche drei Fragen beantworten Kostenarten-, Kostenstellen- und Kostenträgerrechnung?
   <details><summary>Lösungshinweis</summary>Welche Kosten angefallen sind, wo sie angefallen sind und wofür.</details>
3. Warum braucht die Einführung einer Zeiterfassung den Betriebsrat?
   <details><summary>Lösungshinweis</summary>Sie ist eine technische Einrichtung, die geeignet ist, Verhalten oder Leistung zu überwachen. Dafür hat der Betriebsrat nach § 87 Abs. 1 Nr. 6 BetrVG ein Mitbestimmungsrecht.</details>

## Literatur

- Bundesministerium der Finanzen. *GoBD* (aktuelle Fassung). [bundesfinanzministerium.de](https://www.bundesfinanzministerium.de)
- Bundesministerium der Finanzen. *Fragen und Antworten zur E-Rechnung*. [bundesfinanzministerium.de](https://www.bundesfinanzministerium.de/Content/DE/FAQ/e-rechnung.html)
- Mertens, P. (2013). *Integrierte Informationsverarbeitung 1* (18. Aufl.), Kapitel Finanzen, Rechnungswesen und Personal. Springer Gabler.

[← B·7](07-versand-kundendienst-und-rueckverfolgbarkeit.md) · [Übersicht](../README.md) · [Weiter: B·9 →](09-erp-systeme.md)
