[← Design Decisions](README.md)

# Datenmodellierung der Benutzerrollen

| Property | Value |
|--:|:--|
| **Status** | 🟢 Decided |
| **Updated** | 09 Nov 2026 |
| **Lead** | [Florian Maximilian Goletz](../contributors/Florian_Maximilian_Goletz.md) |

## Problem Statement

Unsere Anwendung unterscheidet zwischen zwei Benutzerrollen: Freelancern und Unternehmen.

Beide benötigen Zugangsdaten für die Anmeldung, besitzen jedoch unterschiedliche Profilinformationen. Daher mussten wir entscheiden, wie diese beiden Benutzerrollen in der Datenbank abgebildet werden sollen.

## Decision

Wir verwenden eine gemeinsame Tabelle `user` für die Zugangsdaten und Benutzerrollen sowie zwei separate Tabellen `freelancer` und `company` für die jeweiligen Profilinformationen.

Dadurch können Registrierung und Anmeldung einheitlich umgesetzt werden. Gleichzeitig bleiben die rollenspezifischen Profilinformationen voneinander getrennt und wir vermeiden unnötige leere Felder in der Datenbank.

*Decision was taken by:* Florian Maximilian Goletz, Lior Elouan Hüsgen, Björn Ole Zanzig, Jassin Salem

## Regarded options

Wir haben drei Möglichkeiten betrachtet:

- Eine gemeinsame Tabelle für alle Benutzer- und Profildaten
- Zwei vollständig getrennte Benutzertabellen
- Eine gemeinsame Benutzertabelle mit separaten Profiltabellen

| Criterion | Eine Tabelle | Zwei getrennte Tabellen | Gemeinsame Benutzertabelle mit Profiltabellen |
|---|---|---|---|
| **Authentifizierung** | ✔️ Einheitlich | ❌ Unterschiedliche Tabellen | ✔️ Einheitlich |
| **Profildaten** | ❌ Viele ungenutzte Felder | ✔️ Rollenspezifisch getrennt | ✔️ Rollenspezifisch getrennt |
| **Redundanz** | ✔️ Keine doppelten Tabellenstrukturen | ❌ Doppelte Struktur für Zugangsdaten | ✔️ Gemeinsame Zugangsdatenstruktur |
| **SQL-Abfragen** | ✔️ Einfach | ❔ Rollenabhängig | ❌ Teilweise JOINs erforderlich |
| **Erweiterbarkeit** | ❌ Tabelle wird zunehmend umfangreich | ❔ Weitere Benutzertabellen notwendig | ✔️ Weitere Profiltabellen möglich |
