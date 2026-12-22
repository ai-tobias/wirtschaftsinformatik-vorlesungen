# E·10 Zahlungsverkehr

> Vorlesung E · Termin 10 von 12

## Lernziele

- Du kennst die Zahlungsverfahren im Onlinehandel und zwischen Unternehmen.
- Du erklärst, wie eine Kartenzahlung abläuft und welche Rolle Zahlungsdienstleister spielen.
- Du kennst starke Kundenauthentifizierung, Echtzeitüberweisungen und europäische Initiativen im Zahlungsverkehr.

## 1. Verfahren

| Verfahren | Ablauf | Für den Händler |
|---|---|---|
| **Überweisung, Vorkasse** | Kunde überweist vor Versand | günstig, kein Ausfallrisiko, aber Abbrüche |
| **Lastschrift** (SEPA) | Händler zieht mit Mandat ein | günstig, aber Rückgabe möglich |
| **Kreditkarte, Debitkarte** | über Kartennetz und Zahlungsdienstleister | verbreitet, Gebühren, Rückbuchungen möglich |
| **Wallets** | Zahlung über eine App, oft mit hinterlegter Karte | bequem, hohe Abschlussquote |
| **Kauf auf Rechnung, Ratenzahlung** | oft über spezialisierte Anbieter, die das Risiko übernehmen | beliebt in Deutschland, Gebühren |
| **Echtzeitüberweisung** | Geld in Sekunden auf dem Konto | zunehmend auch an der Kasse und im Shop |

Für Unternehmen untereinander dominieren Überweisung auf Rechnung mit Zahlungsziel und Lastschrift. Für Leasing und Abonnements ist die Lastschrift Standard.

## 2. Eine Kartenzahlung

```
Kunde ─► Shop ─► Zahlungsdienstleister ─► Kartennetz ─► Bank des Kunden (Issuer)
                        ▲                                      │
                        └──── Freigabe oder Ablehnung ◄────────┘
später: Abrechnung über die Bank des Händlers (Acquirer) an den Händler, abzüglich Gebühren
```

Ein **Zahlungsdienstleister** (Payment Service Provider) bündelt viele Verfahren hinter einer Schnittstelle, prüft Betrugsrisiken und übernimmt die Abrechnung. Für einen Händler ist das fast immer sinnvoller als eigene Verbindungen. Kartendaten sollte ein Händler nie selbst speichern. Der Sicherheitsstandard **PCI DSS** stellt hohe Anforderungen an jeden, der Kartendaten verarbeitet. Zahlungsdienstleister ersetzen Kartennummern durch Platzhalter (Tokenisierung), sodass der Shop sie nie sieht.

## 3. Starke Kundenauthentifizierung

Die zweite Zahlungsdiensterichtlinie (PSD2) verlangt für die meisten elektronischen Zahlungen eine **starke Kundenauthentifizierung**: zwei von drei Faktoren aus Wissen (PIN), Besitz (Smartphone) und Inhärenz (Fingerabdruck). Im Onlinehandel geschieht das meist über die Banking-App des Kunden (3-D Secure). Ausnahmen gibt es etwa für Kleinbeträge, wiederkehrende Zahlungen gleicher Höhe und Transaktionen mit geringem Risiko. PSD2 hat außerdem Drittanbietern den Zugriff auf Konten über Schnittstellen eröffnet, mit Zustimmung der Kunden (**Open Banking**). Die EU arbeitet an Nachfolgeregeln (PSD3 und eine Zahlungsdiensteverordnung), die unter anderem Betrugsbekämpfung und Haftung neu regeln.

## 4. Echtzeit und europäische Initiativen

- **Echtzeitüberweisungen:** Nach der Verordnung (EU) 2024/886 müssen Banken im Euroraum seit Januar 2025 Echtzeitüberweisungen empfangen und seit Oktober 2025 auch senden können, zum Preis normaler Überweisungen. Vor jeder Überweisung wird geprüft, ob Name und IBAN des Empfängers zusammenpassen (Empfängerüberprüfung). Für Händler bedeutet das: Zahlungseingang in Sekunden, sofortiger Versand möglich, aber Prüfungen müssen ebenso schnell laufen.
- **Wero:** Die European Payments Initiative, getragen von europäischen Banken, hat 2024 mit Wero ein Zahlverfahren auf Basis von Echtzeitüberweisungen gestartet, zunächst für Zahlungen zwischen Privatpersonen, schrittweise auch für den Onlinehandel. Ziel ist eine europäische Alternative zu Kartennetzen und Wallets außereuropäischer Anbieter.
- **Digitaler Euro:** Die Europäische Zentralbank bereitet einen digitalen Euro als Zentralbankgeld für Zahlungen vor; die Gesetzgebung dazu läuft. Ob und wann er kommt, ist offen.

Für Händler sind diese Entwicklungen eine Frage der Kosten und der Abhängigkeit: Kartenzahlungen kosten Gebühren, die bei kleinen Margen ins Gewicht fallen.

## 5. Abgleich und Betrug

Hinter jeder Zahlung steht ein **Abgleich**: Welche Zahlung gehört zu welcher Bestellung oder Rechnung? Bei Überweisungen mit unvollständigem Verwendungszweck ist das aufwendig. Strukturierte Zahlungsdaten im Format ISO 20022, Zahlungsreferenzen und gelernte Zuordnungsregeln automatisieren ihn (B·8).

**Betrugsprüfung** bewertet jede Zahlung nach Risikomerkmalen wie Lieferadresse, Gerät, Bestellmuster. Lernende Modelle sind hier seit Langem Standard. Sie müssen mit niedrigen Fehlalarmquoten arbeiten, denn jede zu Unrecht abgelehnte Bestellung kostet Umsatz und Kundenvertrauen.

## Velora

1. Welche Zahlungsarten soll Velora im eigenen Shop anbieten? Berücksichtige Bestellwerte von 3.000 bis 8.000 €.
2. Velora bietet Räder im Abonnement an (E·8). Welches Zahlungsverfahren eignet sich, und was passiert bei einer fehlgeschlagenen Abbuchung?
3. Welche Prüfungen müssen laufen, bevor ein Rad nach einer Echtzeitüberweisung sofort versandt wird?

Erwartungshorizont: [Lösungshinweise zu E·10](../loesungshinweise.md#e10)

## Kontrollfragen

1. Warum sollte ein Händler Kartendaten nicht selbst speichern?
   <details><summary>Lösungshinweis</summary>Wegen der hohen Sicherheitsanforderungen nach PCI DSS und des Schadens bei einem Abfluss. Zahlungsdienstleister ersetzen Kartendaten durch Platzhalter.</details>
2. Was ist starke Kundenauthentifizierung?
   <details><summary>Lösungshinweis</summary>Die Bestätigung einer Zahlung mit zwei von drei Faktoren aus Wissen, Besitz und Inhärenz.</details>
3. Was ist die Empfängerüberprüfung?
   <details><summary>Lösungshinweis</summary>Vor einer Überweisung prüft die Bank, ob Name und IBAN des Empfängers zusammenpassen, und warnt bei Abweichungen.</details>

## Literatur

- Verordnung (EU) 2024/886 (Echtzeitüberweisungen). [eur-lex.europa.eu](https://eur-lex.europa.eu/eli/reg/2024/886/oj)
- Richtlinie (EU) 2015/2366 (PSD2). [eur-lex.europa.eu](https://eur-lex.europa.eu/eli/dir/2015/2366/oj)
- Deutsche Bundesbank. *Zahlungsverkehr*. [bundesbank.de](https://www.bundesbank.de/de/aufgaben/unbarer-zahlungsverkehr)
- Europäische Zentralbank. *Digitaler Euro*. [ecb.europa.eu](https://www.ecb.europa.eu/euro/digital_euro/html/index.de.html)

[← E·9](09-digitale-gueter-und-medien.md) · [Übersicht](../README.md) · [Weiter: E·11 →](11-recht-im-onlinehandel.md)
