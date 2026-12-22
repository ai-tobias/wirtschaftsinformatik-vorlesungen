# B·11 Data Warehouse und Analytik

> Vorlesung B · Termin 11 von 12

## Lernziele

- Du erklärst, warum Analysen eine eigene Datenhaltung brauchen, und kennst Data Warehouse, Data Lake und Lakehouse.
- Du kannst ein einfaches Sternschema entwerfen.
- Du unterscheidest beschreibende, diagnostische, vorhersagende und empfehlende Analytik.
- Du kennst Möglichkeiten und Grenzen von KI in der Datenanalyse.

## 1. Warum eine eigene Datenhaltung?

Operative Systeme sind für viele kleine, schnelle Änderungen gebaut: einen Auftrag anlegen, eine Buchung erfassen. Analysen stellen andere Anforderungen:

- Sie lesen große Datenmengen über lange Zeiträume,
- sie verbinden Daten aus mehreren Systemen,
- sie brauchen stabile, abgestimmte Definitionen,
- sie dürfen den operativen Betrieb nicht ausbremsen.

Ein **Data Warehouse** (Inmon, 2005) ist eine eigene Datenhaltung, die Daten aus den operativen Systemen sammelt, bereinigt, vereinheitlicht und dauerhaft mit ihrer Historie speichert. Der Ladevorgang heißt **ETL** (Extract, Transform, Load) oder, wenn erst geladen und dann im Zielsystem transformiert wird, **ELT**.

## 2. Das Sternschema

Für Auswertungen wird bewusst **denormalisiert** (A·8). Das verbreitetste Muster ist das **Sternschema** (Kimball & Ross, 2013):

- Eine **Faktentabelle** in der Mitte enthält Messgrößen: Menge, Umsatz, Rabatt, je Bestellposition.
- **Dimensionstabellen** rundherum beschreiben die Fakten: Zeit, Händler, Variante, Region, Vertriebskanal.

```
              Zeit (Tag, Woche, Monat, Saison)
                          │
Händler ──── Fakt Absatz (Menge, Umsatz, Rabatt) ──── Variante (Modell, Größe, Akku)
                          │
                  Kanal (Händler, Shop, Leasing)
```

Damit lassen sich Fragen in alle Richtungen beantworten: Umsatz je Modell und Monat, Rabatt je Region und Kanal, Absatz einer Variante in der Saison. Weil sich Händler im Lauf der Zeit ändern, etwa beim Umzug in eine andere Region, muss die Dimension festhalten, welcher Stand zu welchem Zeitpunkt galt (*slowly changing dimensions*).

## 3. Data Lake und Lakehouse

Ein **Data Lake** speichert Daten in Rohform, auch unstrukturierte wie Texte, Bilder und Sensordaten, kostengünstig in Objektspeichern. Er ist flexibel, wird ohne Ordnung aber schnell zum Datensumpf, in dem niemand mehr weiß, was welche Daten bedeuten.

Das **Lakehouse** verbindet beides: Daten liegen in offenen Tabellenformaten wie Apache Iceberg oder Delta Lake im Objektspeicher, und darüber bieten Abfrage-Engines die Verwaltbarkeit eines Data Warehouse, mit Transaktionen, Schemas und Versionen. Cloud-Datenplattformen setzen sich als Standard für Analytik durch. Sie trennen Speicher und Rechenleistung, sodass man für große Auswertungen kurzzeitig viel Rechenleistung nutzen und danach wieder abgeben kann.

Wichtiger als die Technik ist die **semantische Schicht**: eine verbindliche Definition von Kennzahlen und Begriffen (B·10), die alle Werkzeuge nutzen. Sonst rechnet jede Abteilung „Umsatz“ anders.

## 4. Stufen der Analytik

| Stufe | Frage | Beispiel |
|---|---|---|
| **Beschreibend** | Was ist passiert? | Absatz je Modell im letzten Quartal |
| **Diagnostisch** | Warum ist es passiert? | Rückgang im Süden durch einen Wettbewerber mit kürzeren Lieferzeiten |
| **Vorhersagend** | Was wird passieren? | Absatzprognose je Variante für die Saison |
| **Empfehlend** | Was sollen wir tun? | Vorschlag für Produktionsmengen und Bestände je Variante |

Je weiter rechts, desto höher der Nutzen und desto höher die Anforderungen an Datenqualität, Methodik und Vertrauen. Empfehlende Analytik verbindet Prognose mit Optimierung und berührt wieder die Frage nach dem sinnvollen Automationsgrad (A·3).

**Self-Service-Analytik** gibt Fachbereichen Werkzeuge, um selbst Berichte und Auswertungen zu erstellen. Das entlastet die IT und braucht trotzdem Regeln: geprüfte Datenquellen, gemeinsame Definitionen und Rechte.

## 5. KI in der Analytik

Sprachmodelle verändern die Arbeit mit Daten auf drei Wegen:

- **Fragen in natürlicher Sprache:** „Welche Händler im Süden haben seit Oktober weniger bestellt?“ Das Modell übersetzt die Frage in eine Abfrage. Das funktioniert gut, wenn eine semantische Schicht die Begriffe festlegt, und schlecht, wenn das Modell raten muss, was „Umsatz“ bedeutet.
- **Erklärungen:** Das System beschreibt Auffälligkeiten in Worten und verweist auf die Zahlen dahinter.
- **Unstrukturierte Daten:** Texte aus Servicefällen, Händlerfeedback oder Bewertungen werden kategorisiert und auswertbar.

Grenzen: Ein Modell kann eine falsche Abfrage erzeugen, die ein plausibles Ergebnis liefert. Gute Systeme zeigen deshalb die erzeugte Abfrage, nutzen geprüfte Kennzahldefinitionen und lassen Ergebnisse nachvollziehen. Wer SQL lesen kann (A·8), ist hier klar im Vorteil.

## Velora

1. Entwirf ein Sternschema für den Absatz von Velora mit mindestens vier Dimensionen.
2. Welche Datenquellen müssen in das Data Warehouse, um die sieben Kennzahlen aus B·10 zu liefern? Welche Datenqualitätsprobleme erwartest du?
3. Die Geschäftsführung will einen KI-Assistenten für Fragen an die Absatzdaten. Was muss vorher vorhanden sein?

Erwartungshorizont: [Lösungshinweise zu B·11](../loesungshinweise.md#b11)

## Kontrollfragen

1. Warum werden Analysen nicht direkt auf den operativen Systemen ausgeführt?
   <details><summary>Lösungshinweis</summary>Große Leseabfragen belasten den Betrieb, Daten aus mehreren Systemen müssen verbunden und vereinheitlicht werden, und Analysen brauchen die Historie.</details>
2. Was ist der Unterschied zwischen Fakten und Dimensionen?
   <details><summary>Lösungshinweis</summary>Fakten sind Messgrößen wie Menge und Umsatz, Dimensionen beschreiben sie, etwa nach Zeit, Händler oder Variante.</details>
3. Warum braucht ein KI-Assistent für Daten eine semantische Schicht?
   <details><summary>Lösungshinweis</summary>Damit er Begriffe wie Umsatz oder aktiver Händler nach verbindlicher Definition übersetzt, statt zu raten.</details>

## Literatur

- Inmon, W. H. (2005). *Building the Data Warehouse* (4. Aufl.). Wiley.
- Kimball, R. & Ross, M. (2013). *The Data Warehouse Toolkit* (3. Aufl.). Wiley.
- Armbrust, M., Ghodsi, A., Xin, R. & Zaharia, M. (2021). Lakehouse: A New Generation of Open Platforms that Unify Data Warehousing and Advanced Analytics. *CIDR 2021*.
- Mertens, P. & Meier, M. C. (2009). *Integrierte Informationsverarbeitung 2* (10. Aufl.). Gabler.

[← B·10](10-planungs-und-kontrollsysteme.md) · [Übersicht](../README.md) · [Weiter: B·12 →](12-dienstleistung-handel-und-medien.md)
