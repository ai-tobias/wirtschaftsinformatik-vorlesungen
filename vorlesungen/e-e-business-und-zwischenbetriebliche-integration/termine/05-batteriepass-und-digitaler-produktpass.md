# E·5 Batteriepass und digitaler Produktpass

> Vorlesung E · Termin 5 von 12

## Lernziele

- Du kennst die Pflichten zum Batteriepass nach der EU-Batterieverordnung.
- Du kennst den Rahmen der Ökodesign-Verordnung für digitale Produktpässe.
- Du entwirfst den Datenfluss für einen Produktpass über mehrere Stufen der Lieferkette.

## 1. Daten, die das Produkt begleiten

Ein besonderer Fall zwischenbetrieblicher Integration ist der Datenfluss, der ein physisches Produkt durch seinen Lebenszyklus begleitet: Herkunft der Materialien, Prüfergebnisse, Seriennummern, Reparaturen, Recycling. Lange war das freiwillig und schwer umzusetzen, weil jede Stufe eigene Systeme hat. Die EU schreibt solche Datenflüsse inzwischen vor, um Kreislaufwirtschaft, Reparatur und Marktüberwachung zu ermöglichen.

## 2. Der Batteriepass

Nach der **EU-Batterieverordnung** (Verordnung (EU) 2023/1542, Art. 77) brauchen ab dem **18. Februar 2027** einen elektronischen **Batteriepass**:

- Batterien für **leichte Verkehrsmittel** wie E-Bikes und E-Scooter,
- **Industriebatterien** mit mehr als 2 kWh Kapazität,
- **Batterien für Elektrofahrzeuge**.

Der Pass ist über einen QR-Code auf der Batterie erreichbar und enthält, gestaffelt nach Zugriffsrechten:

- **öffentlich:** Hersteller, Modell, Chemie, Gewicht, Kapazität, gefährliche Stoffe, CO₂-Fußabdruck, Anteil recycelter Materialien, Informationen zu Sammlung und Recycling,
- **für Berechtigte** wie Werkstätten, Wiederaufbereiter und Behörden: detaillierte Zusammensetzung, Anleitungen zum Ausbau, Prüfergebnisse,
- **dynamische Daten:** Zustand der Batterie (State of Health), Ladezyklen, Ereignisse wie Unfälle.

Verantwortlich ist der Wirtschaftsakteur, der die Batterie in Verkehr bringt. Wer Akkus zukauft und in eigene Räder einbaut, muss klären, ob er selbst oder der Akkuhersteller diese Rolle hat. Die Verordnung enthält weitere Pflichten, etwa zur Entnehmbarkeit und Austauschbarkeit von Batterien in Geräten und leichten Verkehrsmitteln sowie zu Sorgfaltspflichten bei Rohstoffen, deren Fristen teils verschoben wurden.

## 3. Der digitale Produktpass

Die **Ökodesign-Verordnung** (Verordnung (EU) 2024/1781, ESPR) schafft den Rahmen, digitale Produktpässe schrittweise auf weitere Produktgruppen auszudehnen. Welche Gruppen wann folgen und welche Angaben verlangt werden, legen delegierte Rechtsakte fest. Der Arbeitsplan der Kommission nennt unter anderem Eisen und Stahl, Aluminium, Textilien, Möbel, Reifen und Matratzen sowie Elektronik. Ein zentrales Register der EU soll die Kennungen der Pässe verwalten.

Grundsätze des Produktpasses:

- eindeutige Kennung für Produkt, Charge oder Einzelstück, verbunden mit einem Datenträger wie einem QR-Code (etwa nach GS1 Digital Link, E·2),
- dezentrale Datenhaltung: Die Daten liegen beim Verantwortlichen oder einem beauftragten Dienstleister, nicht in einer zentralen EU-Datenbank,
- offene Standards für Formate und Schnittstellen, damit Werkstätten, Recycler und Behörden die Daten lesen können,
- Zugriffsrechte nach Rolle.

## 4. Die Integrationsaufgabe

Für Anwendungssysteme heißt das: Daten, die bisher beim Lieferanten blieben, müssen über die Kette weitergereicht, verknüpft und über die Lebensdauer des Produkts, oft zehn Jahre und mehr, verfügbar gehalten werden. Für Velora:

```
Zellhersteller:  Zellchemie, Herkunft der Rohstoffe, CO₂ je Zelle, Charge
      ↓  (Datenaustausch, ggf. Datenraum)
Akkuhersteller:  Akku-Seriennummer, verbaute Zellchargen, Prüfwerte, CO₂ des Akkus
      ↓
Velora:          Rad-Seriennummer, verbauter Akku (B·7), Händler, Datum
      ↓
Pass-Dienst:     öffentliche und geschützte Daten, QR-Code, Zugriffsrechte
      ↑
Werkstatt/Nutzer: Zustandsdaten, Reparaturen, Akkutausch
```

Herausforderungen:

- **Datenqualität und Nachweis:** Der CO₂-Fußabdruck muss nach vorgegebenen Regeln berechnet und belegt werden.
- **Lieferantendaten:** Kleinere Lieferanten haben die Daten oft nicht strukturiert.
- **Langlebigkeit:** Was passiert mit dem Pass, wenn der Hersteller nicht mehr existiert? Die Verordnung verlangt eine Sicherungskopie bei einem Dienstleister.
- **Kosten:** Für Hersteller mit vielen Varianten ist der Aufwand erheblich, für Anbieter von Pass-Diensten entsteht ein neuer Markt.

## 5. Pflicht und Chance

Der Produktpass wirkt wie eine Pflicht, schafft aber eine Datenbasis, die neue Leistungen erlaubt: Ein Händler sieht den Zustand eines gebrauchten Akkus und kann ihn sicher bewerten; Velora kann Akkus gezielt zurückholen und aufbereiten; Kunden vergleichen Produkte nach Haltbarkeit und Umweltwirkung. Es ist dieselbe Logik wie bei der E-Rechnung: Wer nur die Pflicht erfüllt, hat Kosten, wer die Daten nutzt, hat Nutzen.

## Velora

1. Wer bringt bei Velora die Akkus im Sinne der Verordnung in Verkehr? Was folgt daraus für die Verantwortung für den Batteriepass?
2. Erstelle eine Liste der Daten, die Velora von den Akkulieferanten braucht, und entwirf den technischen Datenfluss.
3. Plane die Umsetzung bis Februar 2027: Welche Schritte müssen wann erledigt sein? Welche Abhängigkeiten zur Seriennummernverfolgung (B·7) bestehen?

Erwartungshorizont: [Lösungshinweise zu E·5](../loesungshinweise.md#e5)

## Kontrollfragen

1. Für welche Batterien gilt der Batteriepass ab Februar 2027?
   <details><summary>Lösungshinweis</summary>Für Batterien leichter Verkehrsmittel, Industriebatterien über 2 kWh und Batterien für Elektrofahrzeuge.</details>
2. Wo liegen die Daten eines digitalen Produktpasses?
   <details><summary>Lösungshinweis</summary>Dezentral beim Verantwortlichen oder einem beauftragten Dienstleister. Ein EU-Register verwaltet die Kennungen.</details>
3. Warum ist der Produktpass eine zwischenbetriebliche Integrationsaufgabe?
   <details><summary>Lösungshinweis</summary>Die Daten entstehen auf mehreren Stufen der Lieferkette und müssen über Firmengrenzen weitergereicht, verknüpft und lange verfügbar gehalten werden.</details>

## Literatur

- Verordnung (EU) 2023/1542 (Batterieverordnung). [eur-lex.europa.eu](https://eur-lex.europa.eu/eli/reg/2023/1542/oj)
- Verordnung (EU) 2024/1781 (Ökodesign-Verordnung). [eur-lex.europa.eu](https://eur-lex.europa.eu/eli/reg/2024/1781/oj)
- Battery Pass Consortium. *Battery Passport Content Guidance*. [thebatterypass.eu](https://thebatterypass.eu)

[← E·4](04-lieferketten-und-peitscheneffekt.md) · [Übersicht](../README.md) · [Weiter: E·6 →](06-onlinehandel-systeme-und-prozesse.md)
