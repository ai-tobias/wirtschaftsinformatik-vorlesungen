# Vorlesung C · Softwarearchitektur betrieblicher Anwendungssysteme

**Worum es geht:** Wie man betriebliche Anwendungssysteme so strukturiert, dass sie ihre Qualitätsziele erfüllen, sich integrieren lassen und über Jahre veränderbar bleiben. Architektur ist die technische Seite der Integration: Vorlesung A fragt, *was* integriert wird, diese Vorlesung, *wie*. Sie behandelt Stile von Schichten bis zu Ereignissen, fachliches Schneiden, Schnittstellen und Integrationsmuster, verteilte Daten, Sicherheit, Betrieb, die Architektur KI-gestützter Systeme und die Dokumentation von Entscheidungen.

| | |
|---|---|
| **Umfang** | 12 Termine à 90 Minuten, dazu Selbststudium, insgesamt etwa 150 Stunden (5 ECTS) |
| **Voraussetzungen** | Vorlesung A, insbesondere A·4–A·8; Grundkenntnisse einer Programmiersprache helfen, sind aber nicht nötig (siehe den [Python-Selbstlernkurs](https://github.com/ai-tobias/python-selbstlernkurs)) |
| **Fallstudie** | [Velora GmbH](../../FALLSTUDIE.md) |
| **Abschluss** | Projekt „Architektur für Velora“ (siehe unten) |
| **Üben und prüfen** | [Lösungshinweise](loesungshinweise.md) zu allen Velora-Aufgaben, [Probeklausur](pruefung.md) mit neuem Fall |

## Lernziele

Nach der Vorlesung kannst du

- Qualitätsziele als prüfbare Szenarien formulieren und Architekturentscheidungen danach treffen,
- Architekturstile vergleichen und für eine Organisation passend wählen,
- ein System fachlich schneiden, Schnittstellen entwerfen und Integrationsmuster begründet einsetzen,
- Konsistenz, Sicherheit und Betrieb in verteilten Systemen planen,
- verlässliche Architekturen für KI-gestützte Abläufe entwerfen,
- Architekturentscheidungen dokumentieren und eine Landschaft schrittweise modernisieren.

## Termine

| Nr. | Termin | Kernfrage |
|---|---|---|
| 1 | [Was Architektur ist](termine/01-was-architektur-ist.md) | Was ist teuer zu ändern, und wer entscheidet es? |
| 2 | [Qualitätsziele und Szenarien](termine/02-qualitaetsziele-und-szenarien.md) | Was muss das System außer seinen Funktionen können? |
| 3 | [Schichten und modularer Monolith](termine/03-schichten-und-modularer-monolith.md) | Wie ordnet man ein System intern? |
| 4 | [Verteilte Systeme: Microservices und Ereignisse](termine/04-microservices-und-ereignisgetriebene-systeme.md) | Wann lohnt sich Verteilung? |
| 5 | [Fachlich schneiden](termine/05-fachlich-schneiden.md) | Wo liegen die Grenzen? |
| 6 | [Schnittstellen entwerfen](termine/06-schnittstellen-entwerfen.md) | Wie sieht ein guter Vertrag zwischen Systemen aus? |
| 7 | [Integrationsmuster](termine/07-integrationsmuster.md) | Wie verbindet man Systeme? |
| 8 | [Daten in verteilten Systemen](termine/08-daten-in-verteilten-systemen.md) | Wie bleibt ein verteilter Datenbestand stimmig? |
| 9 | [Sicherheit in der Architektur](termine/09-sicherheit-in-der-architektur.md) | Wie baut man Sicherheit ein statt an? |
| 10 | [Betrieb: Auslieferung und Beobachtbarkeit](termine/10-betrieb-auslieferung-und-beobachtbarkeit.md) | Wie kommt Software sicher in Betrieb und bleibt dort? |
| 11 | [Architektur KI-gestützter Systeme](termine/11-architektur-ki-gestuetzter-systeme.md) | Wie wird ein unsicheres Modell Teil eines verlässlichen Systems? |
| 12 | [Dokumentieren und weiterentwickeln](termine/12-dokumentieren-und-weiterentwickeln.md) | Wie bleibt Architektur nachvollziehbar und veränderbar? |

## Abschlussprojekt: Architektur für Velora

Entwirf die Zielarchitektur der Velora-Landschaft, höchstens zwölf Seiten plus Diagramme:

1. **Qualitätsziele:** fünf priorisierte Qualitätsszenarien (Termin 2).
2. **Struktur:** Kontext- und Containerdiagramm nach C4, mit fachlichem Schnitt (Termine 3–5, 12).
3. **Integration:** für jede Verbindung Muster, Schnittstelle und Fehlerbehandlung (Termine 6–8).
4. **Querschnitt:** Sicherheits- und Betriebskonzept, ein KI-gestützter Ablauf mit Prüfungen (Termine 9–11).
5. **Entscheidungen:** fünf ADRs und ein Migrationspfad vom Ist zum Soll (Termin 12).

## Grundlegende Literatur

- Bass, L., Clements, P. & Kazman, R. (2021). *Software Architecture in Practice* (4. Aufl.). Addison-Wesley.
- Ford, N., Richards, M., Sadalage, P. & Dehghani, Z. (2021). *Software Architecture: The Hard Parts*. O'Reilly.
- Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O’Reilly.
- Starke, G. *Effektive Softwarearchitekturen* (aktuelle Auflage). Hanser.
