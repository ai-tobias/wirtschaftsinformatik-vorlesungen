# A·8 Relationale Datenbanken und SQL

> Vorlesung A · Termin 8 von 12

## Lernziele

- Du übersetzt ein ER-Modell in Tabellen mit Primär- und Fremdschlüsseln.
- Du erkennst Anomalien und erklärst, wozu Normalisierung dient.
- Du schreibst einfache SQL-Abfragen mit Filtern, Verknüpfungen und Gruppierungen.
- Du weißt, was Transaktionen garantieren und warum das für betriebliche Systeme unverzichtbar ist.

## 1. Das relationale Modell

Das relationale Modell (Codd, 1970) speichert Daten in **Tabellen** (Relationen). Jede Zeile ist ein Datensatz, jede Spalte ein Attribut. Ein **Primärschlüssel** identifiziert jede Zeile eindeutig. Ein **Fremdschlüssel** verweist auf den Primärschlüssel einer anderen Tabelle und bildet so Beziehungen ab. Aus dem ER-Modell aus A·7 werden:

```
haendler       (haendler_nr PK, name, ort, kreditlinie)
bestellung     (bestell_nr PK, haendler_nr FK, datum, status)
variante       (varianten_nr PK, modell, rahmengroesse, akku_wh, listenpreis)
bestellposition(bestell_nr FK, varianten_nr FK, menge, preis,  PK = beide)
```

Die m:n-Beziehung wird zur eigenen Tabelle, deren Schlüssel aus beiden Fremdschlüsseln besteht.

## 2. Normalisierung

Steht dieselbe Tatsache an mehreren Stellen, entstehen **Anomalien**. Speichert man den Händlernamen in jeder Bestellung, muss eine Umfirmierung in Hunderten Zeilen geändert werden. Wird eine vergessen, widersprechen sich die Daten. **Normalisierung** zerlegt Tabellen so, dass jede Tatsache genau einmal gespeichert ist. Für die Praxis reichen drei Faustregeln:

1. **1. Normalform:** Jedes Feld enthält einen einzelnen Wert, keine Listen.
2. **2. Normalform:** Jedes Attribut hängt vom ganzen Schlüssel ab. Der Modellname gehört zur Variante, nicht zur Bestellposition.
3. **3. Normalform:** Kein Attribut hängt von einem anderen Nicht-Schlüssel-Attribut ab. Der Ort hängt vom Händler ab, nicht von der Bestellung.

Für Auswertungen wird später bewusst **denormalisiert** (B·11), weil dort Lesegeschwindigkeit wichtiger ist als Änderungsfreundlichkeit.

## 3. SQL

SQL ist die Standardsprache relationaler Datenbanken. Die wichtigsten Muster:

```sql
-- Alle offenen Bestellungen eines Händlers
SELECT bestell_nr, datum
FROM bestellung
WHERE haendler_nr = 1042 AND status = 'offen';

-- Bestellmengen je Modell im Jahr 2026
SELECT v.modell, SUM(p.menge) AS stueck
FROM bestellposition p
JOIN variante v   ON v.varianten_nr = p.varianten_nr
JOIN bestellung b ON b.bestell_nr  = p.bestell_nr
WHERE b.datum >= '2026-01-01' AND b.datum < '2027-01-01'
GROUP BY v.modell
ORDER BY stueck DESC;

-- Händler ohne Bestellung in diesem Jahr
SELECT h.name
FROM haendler h
WHERE NOT EXISTS (
  SELECT 1 FROM bestellung b
  WHERE b.haendler_nr = h.haendler_nr AND b.datum >= '2026-01-01'
);
```

`JOIN` verbindet Tabellen über ihre Schlüssel, `GROUP BY` fasst zusammen, `WHERE` filtert. Wer diese drei beherrscht, kann die meisten betrieblichen Fragen selbst beantworten.

**Zum Ausprobieren:** Installiere [SQLite](https://sqlite.org) oder nutze [DB Browser for SQLite](https://sqlitebrowser.org). Lege die vier Tabellen an, füge je fünf erfundene Zeilen ein und führe die Abfragen aus.

## 4. Transaktionen

Eine Buchung, die Lagerbestand verringert und Forderung erhöht, darf nicht halb passieren. **Transaktionen** fassen mehrere Änderungen zu einer Einheit zusammen und garantieren die **ACID**-Eigenschaften:

- **Atomarität:** ganz oder gar nicht,
- **Konsistenz:** danach gelten alle Regeln, etwa „Bestand nie negativ“,
- **Isolation:** gleichzeitige Transaktionen stören sich nicht,
- **Dauerhaftigkeit:** Bestätigtes bleibt gespeichert, auch nach einem Absturz.

Das ist der Grund, warum operative Systeme fast immer auf relationalen Datenbanken laufen.

## 5. Über das klassische relationale Modell hinaus

- **PostgreSQL als Standard.** Die quelloffene Datenbank PostgreSQL ist in Umfragen unter Entwicklern seit Jahren die meistgenutzte Datenbank und Grundlage vieler Cloud-Datenbankdienste.
- **Neben relational: andere Modelle.** Dokumentdatenbanken für flexible Strukturen, Schlüssel-Wert-Speicher für schnelle Zwischenspeicher, Graphdatenbanken für Netze. Viele relationale Datenbanken speichern inzwischen auch JSON-Dokumente.
- **Vektorsuche.** Für KI-Anwendungen werden Texte als Zahlenvektoren gespeichert, um ähnliche Inhalte zu finden. Erweiterungen wie pgvector bringen das in bestehende Datenbanken, statt eine neue einzuführen.
- **Text zu SQL.** Sprachmodelle übersetzen Fragen in natürlicher Sprache in SQL. Das senkt die Hürde, verlangt aber Kontrolle: Eine plausibel aussehende Abfrage kann falsch rechnen. Wer SQL lesen kann, erkennt das.

## Velora

1. Übersetze dein ER-Modell aus A·7 in Tabellen. Wo liegen die Seriennummern?
2. Schreibe die Abfrage: „Welche zehn Händler haben 2026 den höchsten Umsatz?“
3. Schreibe die Abfrage für den Rückruf: „Welche Händler haben Räder mit Akkus der Charge X erhalten?“ Was fehlt Velora heute, um sie beantworten zu können?

Erwartungshorizont: [Lösungshinweise zu A·8](../loesungshinweise.md#a8)

## Kontrollfragen

1. Wozu dient ein Fremdschlüssel?
   <details><summary>Lösungshinweis</summary>Er verweist auf den Primärschlüssel einer anderen Tabelle und bildet damit eine Beziehung ab. Die Datenbank kann prüfen, dass der Verweis gültig ist.</details>
2. Welche Anomalie entsteht, wenn der Händlername in jeder Bestellung steht?
   <details><summary>Lösungshinweis</summary>Eine Änderungsanomalie: Eine Umfirmierung muss in allen Zeilen nachgezogen werden, sonst widersprechen sich die Daten.</details>
3. Was bedeutet Atomarität?
   <details><summary>Lösungshinweis</summary>Eine Transaktion wird ganz oder gar nicht ausgeführt.</details>

## Literatur

- Codd, E. F. (1970). A Relational Model of Data for Large Shared Data Banks. *Communications of the ACM*, 13(6), 377–387. [doi.org/10.1145/362384.362685](https://doi.org/10.1145/362384.362685)
- Kemper, A. & Eickler, A. (2015). *Datenbanksysteme: Eine Einführung* (10. Aufl.). De Gruyter Oldenbourg.

[← A·7](07-datenmodellierung.md) · [Übersicht](../README.md) · [Weiter: A·9 →](09-stammdaten-und-datenqualitaet.md)
