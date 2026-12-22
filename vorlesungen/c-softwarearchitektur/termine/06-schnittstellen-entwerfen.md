# C·6 Schnittstellen entwerfen

> Vorlesung C · Termin 6 von 12

## Lernziele

- Du kennst die gängigen Schnittstellenstile REST, GraphQL, gRPC und ereignisbasierte Schnittstellen.
- Du entwirfst eine HTTP-Schnittstelle mit sinnvollen Ressourcen, Statuscodes und Fehlermeldungen.
- Du planst Versionierung und Weiterentwicklung so, dass Partner nicht brechen.

## 1. Die Schnittstelle als Vertrag

Eine Schnittstelle ist ein **Vertrag** (A·5). Sie legt fest, welche Daten in welcher Form fließen, welche Fehler möglich sind und was zugesichert wird. Sie überlebt meist die Implementierung dahinter. Deshalb verdient ihr Entwurf mehr Sorgfalt als die meisten anderen Entscheidungen: Ein schlechter interner Code lässt sich umbauen, eine schlechte Schnittstelle, die 600 Händler nutzen, nicht.

Ein bewährter Ansatz ist **API first**: Erst wird die Schnittstelle beschrieben und mit den Nutzern abgestimmt, dann gebaut. Die Beschreibung in OpenAPI erlaubt, früh Testumgebungen und Beispielclients zu erzeugen.

## 2. Stile

| Stil | Idee | Gut für |
|---|---|---|
| **REST über HTTP** | Ressourcen mit Adressen, Standardoperationen GET, POST, PUT, PATCH, DELETE | öffentliche und Partnerschnittstellen, breite Werkzeugunterstützung |
| **GraphQL** | der Client beschreibt in einer Abfrage, welche Daten er braucht | Oberflächen mit vielen verschiedenen Datenbedarfen |
| **gRPC** | stark typisierte Aufrufe über ein kompaktes Binärformat | schnelle interne Kommunikation zwischen Diensten |
| **Ereignisse** | asynchrone Nachrichten über einen Broker, beschrieben mit AsyncAPI | Benachrichtigungen, Entkopplung (C·4, C·7) |

Für Partnerschnittstellen ist REST mit JSON der verbreitete Standard, weil jede Plattform es kann.

## 3. Eine REST-Schnittstelle entwerfen

**Ressourcen statt Funktionen.** Adressen benennen Dinge, die Methode sagt, was passiert:

```
GET    /haendler/1042/bestellungen?status=offen     offene Bestellungen eines Händlers
POST   /bestellungen                                neue Bestellung anlegen
GET    /bestellungen/2026-118833                    eine Bestellung lesen
PATCH  /bestellungen/2026-118833                    Teile einer Bestellung ändern
GET    /varianten/EB-500-L/verfuegbarkeit?menge=20  Verfügbarkeitsprüfung
```

**Statuscodes ehrlich verwenden.** `200` erfolgreich, `201` angelegt, `400` fehlerhafte Anfrage, `401` nicht angemeldet, `403` nicht berechtigt, `404` nicht gefunden, `409` Konflikt (etwa doppelte Bestellung), `422` fachlich ungültig, `429` zu viele Anfragen, `5xx` Fehler auf Serverseite.

**Fehler verständlich machen.** Ein einheitliches Fehlerformat (RFC 9457, *Problem Details*) sagt Partnern, was schiefging und was sie tun können:

```json
{
  "type": "https://api.velora.example/fehler/kreditlimit",
  "title": "Kreditlimit überschritten",
  "status": 422,
  "detail": "Die Bestellung über 48.200 € überschreitet das freie Limit von 30.000 €.",
  "instance": "/bestellungen/2026-118833"
}
```

**Doppelte Anfragen abfangen.** Wiederholt ein Partner eine Bestellung nach einem Zeitlimit, darf sie nicht zweimal angelegt werden. Ein **Idempotenzschlüssel** im Kopf der Anfrage erlaubt dem Server, Wiederholungen zu erkennen.

**Große Listen seitenweise liefern**, mit Filtern und einer stabilen Sortierung.

## 4. Versionierung und Weiterentwicklung

Schnittstellen müssen sich ändern können, ohne Partner zu brechen:

- **Abwärtskompatible Änderungen** sind jederzeit möglich: neue optionale Felder, neue Ressourcen. Partner müssen unbekannte Felder ignorieren können (*tolerant reader*).
- **Brechende Änderungen**, wie ein umbenanntes oder entferntes Feld, brauchen eine neue Version, etwa `/v2/`, und eine Übergangszeit, in der beide Versionen laufen.
- **Abkündigung** mit festem Datum, angekündigt in der Dokumentation und in Antwortköpfen.
- **Vertragstests** (consumer-driven contracts) prüfen automatisch, ob eine Änderung die Erwartungen bekannter Nutzer verletzt.

## 5. Schnittstellen als Produkt

Eine Partnerschnittstelle braucht mehr als Endpunkte: Dokumentation mit Beispielen, eine Testumgebung, Zugangsschlüssel mit Rechten, Nutzungsgrenzen, Überwachung, einen Ansprechpartner und eine Änderungshistorie. Ein **API-Gateway** bündelt Anmeldung, Nutzungsgrenzen und Protokollierung für alle Schnittstellen.

Schnittstellen werden zunehmend auch von **KI-Agenten** genutzt. Ein Agent braucht, was ein Mensch braucht, nur strenger: eindeutige Namen und Beschreibungen, maschinenlesbare Schemas, verständliche Fehlermeldungen und eng begrenzte Rechte. Protokolle wie das Model Context Protocol beschreiben Werkzeuge so, dass Sprachmodelle sie aufrufen können. Eine gut entworfene REST-Schnittstelle mit OpenAPI-Beschreibung lässt sich mit wenig Aufwand als solches Werkzeug bereitstellen. Ob ein Agent nur lesen oder auch Bestellungen anlegen darf, ist eine Rechtefrage wie für jeden anderen Nutzer (C·9, C·11).

## Velora

1. Entwirf die Händlerschnittstelle von Velora: Ressourcen, Methoden, drei Beispielanfragen mit Antwort, das Fehlerformat.
2. Velora will das Feld `lieferwoche` durch `liefertermin` (Datum) ersetzen. Plane die Umstellung so, dass kein Händlersystem bricht.
3. Ein Händler möchte seinen KI-Assistenten an die Schnittstelle anbinden. Welche Rechte gibst du ihm, welche nicht?

Erwartungshorizont: [Lösungshinweise zu C·6](../loesungshinweise.md#c6)

## Kontrollfragen

1. Warum sollten Adressen Ressourcen benennen statt Funktionen?
   <details><summary>Lösungshinweis</summary>Die HTTP-Methode beschreibt die Operation. Ressourcen-Adressen bleiben stabil und verständlich, Werkzeuge und Zwischenspeicher können sie einheitlich behandeln.</details>
2. Was ist eine abwärtskompatible Änderung?
   <details><summary>Lösungshinweis</summary>Eine Änderung, die bestehende Nutzer nicht bricht, etwa ein neues optionales Feld. Nutzer müssen unbekannte Felder ignorieren.</details>
3. Wozu dient ein Idempotenzschlüssel?
   <details><summary>Lösungshinweis</summary>Er erlaubt dem Server, wiederholte Anfragen zu erkennen und nur einmal auszuführen, etwa bei Wiederholungen nach einem Zeitlimit.</details>

## Literatur

- OpenAPI Initiative. *OpenAPI Specification*. [spec.openapis.org](https://spec.openapis.org/oas/latest.html)
- Nottingham, M., Wilde, E. & Dalal, S. (2023). *RFC 9457: Problem Details for HTTP APIs*. [rfc-editor.org](https://www.rfc-editor.org/rfc/rfc9457)
- Lauret, A. (2019). *The Design of Web APIs*. Manning.
- AsyncAPI Initiative. *AsyncAPI Specification*. [asyncapi.com](https://www.asyncapi.com)

[← C·5](05-fachlich-schneiden.md) · [Übersicht](../README.md) · [Weiter: C·7 →](07-integrationsmuster.md)
