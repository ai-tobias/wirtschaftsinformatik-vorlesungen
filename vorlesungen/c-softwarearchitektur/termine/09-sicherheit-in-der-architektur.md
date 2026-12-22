# C·9 Sicherheit in der Architektur

> Vorlesung C · Termin 9 von 12

## Lernziele

- Du kennst Grundprinzipien sicherer Architektur: minimale Rechte, gestaffelte Verteidigung, Zero Trust.
- Du entwirfst Anmeldung und Berechtigungen für ein System mit internen Nutzern, Partnern und Maschinen.
- Du führst eine einfache Bedrohungsanalyse durch und kennst Anforderungen an die Software-Lieferkette.

## 1. Sicherheit einbauen statt anbauen

Sicherheit, die nachträglich an ein fertiges System angebaut wird, bleibt lückenhaft und teuer. **Security by Design** heißt, Sicherheitsanforderungen von Anfang an als Qualitätsziele zu behandeln (C·2) und die Struktur danach zu wählen. Der Cyber Resilience Act macht das für Hersteller von Produkten mit digitalen Elementen zur Pflicht: Ab dem 11. Dezember 2027 müssen solche Produkte grundlegende Sicherheitsanforderungen über ihren Lebenszyklus erfüllen, und seit dem 11. September 2026 gilt bereits die Pflicht, aktiv ausgenutzte Schwachstellen zu melden (A·11).

## 2. Grundprinzipien

- **Minimale Rechte:** Jeder Nutzer, Dienst und Agent bekommt nur die Rechte, die er für seine Aufgabe braucht.
- **Gestaffelte Verteidigung:** Mehrere unabhängige Schutzschichten, damit ein einzelnes Versagen nicht alles öffnet: Anmeldung, Berechtigung, Netztrennung, Verschlüsselung, Überwachung.
- **Zero Trust:** Kein Zugriff gilt als vertrauenswürdig, nur weil er aus dem internen Netz kommt. Jede Anfrage wird nach Identität, Gerät und Kontext geprüft.
- **Sichere Voreinstellungen:** Ohne ausdrückliche Freigabe ist alles verboten, nicht erlaubt.
- **Angriffsfläche klein halten:** Was nicht erreichbar sein muss, ist es nicht. Jede offene Schnittstelle, jeder Administrationszugang ist ein möglicher Eingang.

## 3. Identität und Berechtigung

**Anmeldung (Authentifizierung)** klärt, wer jemand ist. Unternehmen bündeln sie in einem zentralen **Identitätsanbieter** mit Einmalanmeldung (Single Sign-on), Mehr-Faktor-Anmeldung und zunehmend **Passkeys**, die Phishing von Zugangsdaten wirkungslos machen. Anwendungen prüfen nur noch, was der Identitätsanbieter bestätigt. Standards dafür sind **OpenID Connect** für die Anmeldung und **OAuth 2.0** für delegierte Berechtigungen, etwa wenn ein Händlersystem im Namen eines Händlers die Velora-Schnittstelle nutzt.

**Berechtigung (Autorisierung)** klärt, was jemand darf:

- **Rollenbasiert** (RBAC): Rechte hängen an Rollen wie „Innendienst“ oder „Händler-Admin“. Einfach, aber grob.
- **Attributbasiert** (ABAC): Regeln über Eigenschaften, etwa „ein Händler sieht nur Aufträge mit seiner Händlernummer“ oder „Rabatte über 15 % nur mit Freigabe der Vertriebsleitung“.

Der häufigste Fehler in Webanwendungen ist nach den OWASP Top 10 seit Jahren **fehlerhafte Zugriffskontrolle**: Ein Händler ändert die Auftragsnummer in der Adresse und sieht den Auftrag eines anderen. Jede Anfrage muss serverseitig prüfen, ob der Anfragende genau dieses Objekt sehen darf.

**Maschinen und Agenten** brauchen eigene Identitäten mit eng begrenzten Rechten, kurzlebigen Zugangsschlüsseln und Protokollierung. Ein KI-Agent, der im Namen eines Mitarbeiters handelt, sollte nie mehr dürfen als dieser Mitarbeiter, und bei kritischen Aktionen eine Bestätigung einholen.

## 4. Bedrohungen analysieren

Eine **Bedrohungsanalyse** fragt systematisch, was schiefgehen kann. Das Schema **STRIDE** gibt sechs Fragen vor:

| Bedrohung | Frage | Beispiel |
|---|---|---|
| **S**poofing | Kann sich jemand als ein anderer ausgeben? | gefälschte Händleranmeldung |
| **T**ampering | Kann jemand Daten verfälschen? | Preis in der Anfrage verändert |
| **R**epudiation | Kann jemand eine Handlung abstreiten? | „Diese Bestellung habe ich nie aufgegeben“ |
| **I**nformation disclosure | Können Daten abfließen? | Händler sieht fremde Konditionen |
| **D**enial of service | Kann jemand das System lahmlegen? | Flut von Anfragen an die Verfügbarkeitsprüfung |
| **E**levation of privilege | Kann jemand mehr Rechte erlangen? | Händlerkonto erhält Administratorrechte |

Man geht dafür das Kontextdiagramm (C·1) entlang aller Datenflüsse über Vertrauensgrenzen durch und legt für jede relevante Bedrohung eine Maßnahme fest.

## 5. Daten schützen

- **Verschlüsselung** bei der Übertragung (TLS) und bei der Speicherung,
- **Geheimnisse** wie Passwörter für Datenbanken und Zugangsschlüssel gehören in einen Geheimnisspeicher, nie in Code oder Konfigurationsdateien im Repository,
- **Protokollierung** sicherheitsrelevanter Ereignisse, manipulationssicher und ohne personenbezogene Daten, wo sie nicht nötig sind,
- **Datenschutz durch Technikgestaltung** (Art. 25 DSGVO): Pseudonymisierung, Datenminimierung und Löschfristen sind Architekturentscheidungen.

## 6. Software-Lieferkette

Moderne Anwendungen bestehen zum größten Teil aus fremden Bibliotheken. Angriffe auf die Lieferkette, also manipulierte Pakete oder kompromittierte Build-Systeme, haben stark zugenommen. Gegenmaßnahmen:

- eine **Software-Stückliste** (Software Bill of Materials, SBOM), die alle Komponenten und Versionen auflistet. Der Cyber Resilience Act verlangt, dass Hersteller eine SBOM erstellen,
- automatische Prüfung der Abhängigkeiten auf bekannte Schwachstellen und zügige Updates,
- signierte Builds und nachvollziehbare Herkunft der Artefakte,
- Vorsicht bei KI-generiertem Code: Assistenten schlagen gelegentlich Pakete vor, die es nicht gibt. Angreifer registrieren solche Namen gezielt.

Für Sprachmodelle kommen eigene Angriffe hinzu, vor allem die **Prompt-Injektion**: Anweisungen, die in Dokumenten, E-Mails oder Webseiten versteckt sind und das Modell zu unerwünschten Handlungen verleiten. C·11 behandelt die Architektur dagegen.

## Velora

1. Entwirf das Berechtigungskonzept für das Händlerportal: Rollen, attributbasierte Regeln, Rechte für Maschinenzugänge der Händlersysteme.
2. Führe eine STRIDE-Analyse für den Datenfluss „Händlersystem sendet Bestellung über die Schnittstelle“ durch.
3. Velora entwickelt eine App, die mit dem E-Bike kommuniziert. Was verlangt der Cyber Resilience Act von Velora?

Erwartungshorizont: [Lösungshinweise zu C·9](../loesungshinweise.md#c9)

## Kontrollfragen

1. Was ist der Unterschied zwischen Authentifizierung und Autorisierung?
   <details><summary>Lösungshinweis</summary>Authentifizierung klärt, wer jemand ist. Autorisierung klärt, was er darf.</details>
2. Warum ist fehlerhafte Zugriffskontrolle so verbreitet?
   <details><summary>Lösungshinweis</summary>Weil die Prüfung für jedes einzelne Objekt und jede Anfrage serverseitig erfolgen muss. Eine vergessene Prüfung genügt, und Oberflächen verbergen das Problem nur.</details>
3. Was ist eine SBOM?
   <details><summary>Lösungshinweis</summary>Eine Software-Stückliste mit allen enthaltenen Komponenten und Versionen, Grundlage, um betroffene Systeme bei neuen Schwachstellen schnell zu finden.</details>

## Literatur

- OWASP. *Top 10 Web Application Security Risks*. [owasp.org](https://owasp.org/www-project-top-ten/)
- OWASP. *Top 10 for Large Language Model Applications*. [genai.owasp.org](https://genai.owasp.org)
- Shostack, A. (2014). *Threat Modeling: Designing for Security*. Wiley.
- BSI. *Technische Richtlinie TR-03183: Cyber-Resilienz-Anforderungen*. [bsi.bund.de](https://www.bsi.bund.de)
- Verordnung (EU) 2024/2847 (Cyber Resilience Act). [eur-lex.europa.eu](https://eur-lex.europa.eu/eli/reg/2024/2847/oj)

[← C·8](08-daten-in-verteilten-systemen.md) · [Übersicht](../README.md) · [Weiter: C·10 →](10-betrieb-auslieferung-und-beobachtbarkeit.md)
