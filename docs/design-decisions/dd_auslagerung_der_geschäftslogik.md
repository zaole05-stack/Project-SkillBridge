[← Design Decisions](README.md)

# Auslagerung der Geschäftslogik

| Property | Value |
|--:|:--|
| **Status** | 🟢 Decided |
| **Updated** | 05 Dec 2026 |
| **Lead** | [Florian Maximilian Goletz](../contributors/Florian_Maximilian_Goletz.md) |

## Problem Statement

Mit zunehmendem Funktionsumfang unserer Anwendung wurde die `app.py` immer umfangreicher und unübersichtlicher.

Zudem wurde bei der Entwicklung der Profilbearbeitung deutlich, dass bereits vorhandene Funktionen aus der initialen Profileinrichtung erneut benötigt werden.

## Decision

Wir trennen die Geschäftslogik von der Routenlogik und lagern sie in thematisch getrennte Python-Dateien aus:

- `profile_logic.py`
- `project_logic.py`
- `application_logic.py`
- `chat_logic.py`

Dadurch bleibt die `app.py` übersichtlicher, Funktionen können wiederverwendet und Änderungen an der Geschäftslogik zentral vorgenommen werden. Zudem wird die parallele Entwicklung innerhalb des Teams erleichtert.

*Decision was taken by:* Florian Maximilian Goletz, Lior Elouan Hüsgen, Björn Ole Zanzig, Jassin Salem

## Regarded options

- Zentrale Implementierung in der `app.py`
- Auslagerung in separate Logikmodule

| Criterion | Zentrale Implementierung | Separate Logikmodule |
|---|---|---|
| **Implementierungsaufwand** | ✔️ Keine zusätzliche Struktur notwendig | ❌ Zusätzlicher Refactoring-Aufwand |
| **Übersichtlichkeit** | ❌ Zunehmend unübersichtlich | ✔️ Thematische Trennung |
| **Wiederverwendbarkeit** | ❔ Möglich, aber weniger übersichtlich | ✔️ Funktionen zentral verfügbar |
| **Wartbarkeit** | ❌ Erschwert bei wachsendem Funktionsumfang | ✔️ Gezielte Änderungen möglich |
| **Zusammenarbeit** | ❌ Höheres Risiko von Merge-Konflikten | ✔️ Bessere Aufteilung der Entwicklungsarbeit |
