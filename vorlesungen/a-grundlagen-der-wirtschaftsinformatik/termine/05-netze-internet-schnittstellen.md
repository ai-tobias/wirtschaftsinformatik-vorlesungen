# A·5 Netze, Internet, Schnittstellen

> Vorlesung A · Termin 5 von 12

## Lernziele

- Du kannst erklären, wie Systeme über Netze miteinander sprechen: Client und Server, Protokolle, Schichten.
- Du verstehst, was eine Programmierschnittstelle (API) ist und warum sie ein Vertrag ist.
- Du unterscheidest synchrone und asynchrone Kommunikation und kennst ihre Folgen für Verfügbarkeit und Integration.

## 1. Client und Server

Anwendungssysteme sind fast nie allein. Sie sprechen über Netze miteinander, und dafür braucht es Vereinbarungen, **Protokolle**. Das Grundmuster ist Client und Server: Ein Client stellt eine Anfrage, ein Server antwortet. Der Browser ist Client, der Webshop Server. Der Webshop ist seinerseits Client, wenn er beim ERP-System den Bestand abfragt. Rollen hängen also von der einzelnen Verbindung ab, nicht vom Gerät.

## 2. Schichten der Kommunikation

Netzkommunikation ist in Schichten organisiert, jede löst ein Teilproblem:

| Schicht | Aufgabe | Beispiele |
|---|---|---|
| **Anwendung** | die eigentliche Sprache der Anwendung | HTTP, SMTP (E-Mail), DNS (Namensauflösung) |
| **Sicherheit** | Verschlüsselung und Echtheit | TLS |
| **Transport** | zuverlässige Verbindung zwischen Programmen | TCP, UDP |
| **Vermittlung** | Rechner adressieren und Pakete weiterleiten | IP |
| **Übertragung** | Bits über Kabel oder Funk | Ethernet, WLAN, Mobilfunk |

Für betriebliche Anwendungen ist die oberste Schicht die interessante. Fast alle Integration läuft heute über **HTTP**, gesichert mit TLS (erkennbar an `https://`). Das **Domain Name System** übersetzt Namen wie `velora.example` in Adressen. Fällt es aus, sind Systeme nicht mehr erreichbar, obwohl sie laufen.

Die Vorstellung eines sicheren Firmennetzes mit fester Außengrenze trägt nicht mehr, weil Anwendungen in der Cloud liegen und Beschäftigte von überall arbeiten. Das Prinzip **Zero Trust** prüft deshalb jede Verbindung einzeln, nach Identität, Gerät und Kontext, auch innerhalb des eigenen Netzes.

## 3. Programmierschnittstellen

Eine **API** (Application Programming Interface) ist eine definierte Schnittstelle, über die ein System Funktionen oder Daten bereitstellt. Heute meist als HTTP-Schnittstelle mit Daten im Format JSON:

```
GET https://erp.velora.example/api/bestand/EB-500
→ 200 OK
  {"artikel": "EB-500", "verfuegbar": 37, "naechster_zugang": "2027-01-14"}
```

Eine Schnittstelle ist ein **Vertrag**. Sie legt fest, welche Daten in welcher Form fließen, welche Fehler möglich sind und wer was zusichert. Beide Seiten bauen darauf. Ändert ein Partner den Vertrag einseitig, bricht die Integration. Deshalb beschreibt man Schnittstellen maschinenlesbar, etwa mit der OpenAPI-Spezifikation, und versioniert sie. Wie man gute Schnittstellen entwirft, behandelt C·6.

Viele Unternehmen bieten Partnern bewusst Schnittstellen an, etwa für Bestandsabfragen, Sendungsverfolgung oder Zahlungen. Eine gute Schnittstelle ist dann ein Produkt und ein Wettbewerbsvorteil, weil sie Partnern die Integration erleichtert. Auch KI-Assistenten greifen über Schnittstellen auf Unternehmenssysteme zu: Ein Sprachmodell ruft Werkzeuge auf, etwa „Bestand abfragen“ oder „Auftrag anlegen“. Offene Protokolle wie das Model Context Protocol standardisieren diesen Zugriff. Die Schnittstelle wird damit zur Sicherheitsgrenze: Was ein Assistent über sie tun darf, muss genauso festgelegt werden wie für einen menschlichen Nutzer.

## 4. Synchron und asynchron

- **Synchron:** Der Aufrufer wartet auf die Antwort, wie bei einem Telefonat. Einfach und aktuell, aber der Aufrufer hängt davon ab, dass der andere gerade erreichbar und schnell ist.
- **Asynchron:** Der Absender legt eine Nachricht ab und arbeitet weiter, wie bei einem Brief. Eine **Nachrichtenwarteschlange** hält die Nachricht, bis der Empfänger sie verarbeitet. Fällt das ERP-System kurz aus, gehen Bestellungen aus dem Webshop nicht verloren, sondern warten.

Die Wahl hat betriebswirtschaftliche Folgen. Eine synchrone Kette aus fünf Systemen mit je 99,5 % Verfügbarkeit ist insgesamt nur zu rund 97,5 % verfügbar, denn alle fünf müssen gleichzeitig funktionieren. Asynchrone Entkopplung verhindert, dass ein Ausfall alle anderen mitreißt.

Eine Weiterentwicklung sind **Ereignisströme**. Statt einander abzufragen, melden Systeme laufend, was geschehen ist („Auftrag angelegt“, „Rad versandt“), und andere abonnieren diese Ereignisse. Der Absender muss nicht wissen, wer zuhört. Plattformen für Ereignisströme sind in größeren Unternehmen zur zentralen Integrationsinfrastruktur geworden (C·4 und C·7).

## Velora

Der Webshop sieht Bestände mit bis zu vier Stunden Verzögerung. Skizziere eine synchrone und eine asynchrone Lösung. Was passiert jeweils, wenn das ERP-System zwei Stunden ausfällt? Welche würdest du wählen?

Erwartungshorizont: [Lösungshinweise zu A·5](../loesungshinweise.md#a5)

## Kontrollfragen

1. Warum ist eine Schnittstelle ein Vertrag?
   <details><summary>Lösungshinweis</summary>Sie legt verbindlich fest, welche Daten in welcher Form fließen. Beide Seiten bauen darauf, eine einseitige Änderung bricht die Integration.</details>
2. Wie verfügbar ist eine synchrone Kette aus drei Systemen mit je 99 %?
   <details><summary>Lösungshinweis</summary>0,99³ ≈ 0,970, also rund 97 %.</details>
3. Was ist der Vorteil einer Nachrichtenwarteschlange?
   <details><summary>Lösungshinweis</summary>Sie entkoppelt Absender und Empfänger. Nachrichten gehen bei einem Ausfall nicht verloren, sondern werden später verarbeitet.</details>

## Literatur

- Tanenbaum, A. S., Feamster, N. & Wetherall, D. (2021). *Computer Networks* (6. Aufl.). Pearson.
- OpenAPI Initiative. *OpenAPI Specification*. [spec.openapis.org](https://spec.openapis.org/oas/latest.html)
- Model Context Protocol. *Specification*. [modelcontextprotocol.io](https://modelcontextprotocol.io)

[← A·4](04-rechner-betriebssysteme-virtualisierung.md) · [Übersicht](../README.md) · [Weiter: A·6 →](06-cloud-und-betriebsmodelle.md)
