# E·12 KI im Kundenkontakt

> Vorlesung E · Termin 12 von 12

## Lernziele

- Du kennst Einsatzformen von KI im Kundenkontakt, vom Assistenten für Beschäftigte bis zum handelnden Agenten.
- Du beurteilst empirische Befunde zu Produktivität und Qualität.
- Du gestaltest Grenzen, Übergaben an Menschen und Pflichten für KI im Kundenkontakt.

## 1. Einsatzformen

| Form | Was die KI tut | Wer verantwortet das Ergebnis |
|---|---|---|
| **Assistent für Beschäftigte** | schlägt Antworten vor, fasst Vorgänge zusammen, sucht in Handbüchern | der Mensch, der die Antwort abschickt |
| **Selbstbedienung für Kunden** | beantwortet Fragen im Chat oder am Telefon aus geprüften Quellen | das Unternehmen, mit Übergabe an Menschen |
| **Handelnder Agent** | führt Vorgänge aus: Termin buchen, Retoure anlegen, Ersatzteil bestellen | das Unternehmen, mit festen Grenzen für Aktionen |
| **Agent des Kunden** | ein Assistent sucht, vergleicht und kauft im Auftrag des Kunden | offen, rechtlich und praktisch in Entwicklung |

Die Formen unterscheiden sich vor allem darin, wie viel Wirkung die KI ohne menschliche Prüfung hat. Je weiter unten in der Tabelle, desto wichtiger sind feste Grenzen, Protokolle und ein Weg zurück zum Menschen.

## 2. Was Studien zeigen

Brynjolfsson, Li und Raymond (2025) haben die Einführung eines KI-Assistenten bei über 5.000 Beschäftigten im Kundenservice untersucht. Die Zahl der gelösten Anfragen je Stunde stieg im Durchschnitt um etwa 15 %. Den größten Nutzen hatten unerfahrene und weniger produktive Beschäftigte; bei den erfahrensten war der Effekt gering. Die Kunden reagierten freundlicher, und weniger Beschäftigte kündigten. Die Autoren deuten das so: Der Assistent gibt das Wissen der besten Beschäftigten an die übrigen weiter.

Andere Befunde mahnen zur Vorsicht. Kunden reagieren schlecht, wenn sie den Menschen nicht erreichen oder wenn ein Bot Fragen falsch beantwortet. Bekannt wurde ein Fall, in dem eine Fluggesellschaft für die falsche Auskunft ihres Chatbots zu einem Tarif haften musste (Moffatt v. Air Canada, 2024): Das Gericht wies das Argument zurück, der Chatbot sei für seine Aussagen selbst verantwortlich. Was ein Bot dem Kunden sagt, sagt das Unternehmen.

## 3. Architektur und Grenzen

Ein verlässlicher Service-Assistent folgt den Mustern aus C·11:

- **Antworten aus geprüften Quellen** (Retrieval): Handbücher, Garantiebedingungen, Produktdaten, Auftragsstatus. Der Assistent nennt die Quelle.
- **Werkzeuge statt freier Aktionen:** Der Agent darf nur fest definierte Funktionen aufrufen, etwa „Retoure anlegen“, mit Prüfungen im System dahinter, nicht freie Datenbankzugriffe.
- **Grenzen nach Wirkung:** Auskünfte frei, Aktionen bis zu einer Grenze, etwa Gutschriften bis 50 €, darüber Freigabe durch einen Menschen.
- **Übergabe an Menschen:** jederzeit auf Wunsch, automatisch bei Unsicherheit, Verärgerung oder heiklen Themen, mit dem bisherigen Gesprächsverlauf.
- **Schutz vor Missbrauch:** Kunden oder fremde Inhalte können versuchen, den Assistenten zu unerlaubten Aktionen zu bringen (Prompt Injection, C·9). Rechte, Grenzen und Prüfungen müssen außerhalb des Modells liegen.
- **Messen:** Lösungsquote, Übergabequote, Kundenzufriedenheit, Fehlerquote in Stichproben, Kosten je Fall.

## 4. Pflichten

- **Transparenz:** Nach Art. 50 der KI-Verordnung müssen Menschen ab dem 2. August 2026 erkennen können, dass sie mit einem KI-System sprechen, sofern das nicht offensichtlich ist.
- **Datenschutz:** Gesprächsinhalte sind personenbezogene Daten. Zweck, Speicherdauer, Auftragsverarbeitung mit dem Modellanbieter und gegebenenfalls Drittlandübermittlung müssen geregelt sein (D·11).
- **Barrierefreiheit:** Kundenkanäle fallen unter das Barrierefreiheitsstärkungsgesetz (E·11). Ein Chatbot darf den einzigen Weg zum Unternehmen nicht versperren.
- **Verbraucherrecht:** Aussagen des Bots binden das Unternehmen. Kündigungen und Widerrufe müssen auch dann einfach möglich sein, wenn ein Bot vorgeschaltet ist.
- **Beschäftigte:** Werden Gespräche der Mitarbeitenden ausgewertet, ist der Betriebsrat zu beteiligen (B·8).

## 5. Agenten der Kunden

Die nächste Verschiebung kommt von der anderen Seite: Kunden lassen Assistenten für sich suchen, vergleichen und zunehmend auch bestellen. Anbieter von Assistenten und Zahlungsdienste arbeiten an Protokollen, mit denen ein Agent im Auftrag eines Kunden sicher bezahlen kann, mit vorab gesetzten Grenzen. Für Händler und Hersteller heißt das:

- **Maschinenlesbare Angebote:** vollständige, korrekte Produktdaten, Preise, Verfügbarkeit und Lieferzeiten über Schnittstellen (E·2, E·6),
- **Vertrauen:** Bewertungen, Garantien und Rückgabebedingungen, die ein Agent auswerten kann,
- **Neue Abhängigkeit:** Wer den Assistenten betreibt, entscheidet, welche Angebote der Kunde sieht, ähnlich wie bei Plattformen (E·7).

Damit schließt sich der Bogen dieser Vorlesung: Zwischenbetriebliche Integration, früher eine Sache von EDI zwischen Firmen, reicht über Agenten bis zum einzelnen Kunden. Was zählt, sind dieselben Grundlagen: gemeinsame Begriffe, saubere Daten, klare Regeln für Verantwortung.

## Velora

1. Entwirf einen KI-Assistenten für Veloras Händler-Hotline. Welche Quellen nutzt er, welche Aktionen darf er ausführen, wann übergibt er an einen Menschen?
2. Lege die Grenzen für einen Endkunden-Chatbot fest: Was darf er zusagen, was nicht? Wie wird er geprüft?
3. Ein Kunde lässt einen Assistenten ein E-Bike bis 4.000 € mit 100 km Reichweite suchen. Was muss Velora bereitstellen, damit seine Räder gefunden und korrekt dargestellt werden?

**Zum Ausprobieren:** [Production Guardrails](https://vinhoven.de/lab/guardrails), ein Assistent mit und ohne Schutz gegen Manipulation und unbelegte Aussagen.

Erwartungshorizont: [Lösungshinweise zu E·12](../loesungshinweise.md#e12)

## Kontrollfragen

1. Wer profitierte in der Studie von Brynjolfsson et al. am meisten vom KI-Assistenten?
   <details><summary>Lösungshinweis</summary>Unerfahrene und weniger produktive Beschäftigte. Bei den erfahrensten war der Effekt gering.</details>
2. Warum müssen Grenzen für Aktionen außerhalb des Modells liegen?
   <details><summary>Lösungshinweis</summary>Weil ein Modell durch Eingaben manipuliert werden kann. Nur Rechte und Prüfungen im System verhindern unerlaubte Aktionen zuverlässig.</details>
3. Was folgt aus dem Fall Moffatt v. Air Canada?
   <details><summary>Lösungshinweis</summary>Auskünfte eines Chatbots werden dem Unternehmen zugerechnet. Es haftet für falsche Aussagen wie für die eines Mitarbeiters oder der eigenen Website.</details>

## Literatur

- Brynjolfsson, E., Li, D. & Raymond, L. (2025). Generative AI at Work. *Quarterly Journal of Economics*, 140(2), 889–942. [doi.org/10.1093/qje/qjae044](https://doi.org/10.1093/qje/qjae044)
- Moffatt v. Air Canada, 2024 BCCRT 149 (Civil Resolution Tribunal, British Columbia).
- Verordnung (EU) 2024/1689 (KI-Verordnung), Art. 50. [eur-lex.europa.eu](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)

[← E·11](11-recht-im-onlinehandel.md) · [Übersicht](../README.md) · Zurück zum [Curriculum](../../../README.md)
