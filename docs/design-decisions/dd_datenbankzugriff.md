[← Design Decisions](README.md)

# Datenbankzugriff – SQL oder SQLAlchemy

| Property | Value |
|--:|:--|
| **Status** | 🟢 Decided |
| **Updated** | 23 Nov 2026 |
| **Lead** | [Florian Maximilian Goletz](../contributors/Florian_Maximilian_Goletz.md) |

## Problem Statement

Für den Zugriff auf unsere SQLite-Datenbank mussten wir entscheiden, ob wir klassische SQL-Statements oder SQLAlchemy als Object-Relational Mapper (ORM) verwenden.

Dabei waren insbesondere unsere bisherigen Kenntnisse, der Implementierungsaufwand und die Größe unseres Projekts zu berücksichtigen.

## Decision

Wir verwenden klassische SQL-Statements in Verbindung mit dem Python-Modul `sqlite3`.

Da wir bereits über SQL-Kenntnisse verfügen und unser Datenbankschema erstellt wurde, bietet SQLAlchemy für unseren aktuellen Projektumfang keinen ausreichenden Mehrwert. Durch den Verzicht auf eine zusätzliche Technologie reduzieren wir den Einarbeitungs- und Implementierungsaufwand.

*Decision was taken by:* Florian Maximilian Goletz

## Regarded options

Wir haben zwei Alternativen betrachtet:

- Klassische SQL-Statements
- SQLAlchemy

| Criterion | SQL | SQLAlchemy |
|---|---|---|
| **Vorkenntnisse** | ✔️ SQL-Kenntnisse vorhanden | ❌ Zusätzliche Einarbeitung notwendig |
| **Implementierungsaufwand** | ✔️ Bestehende Datenbankstruktur direkt nutzbar | ❌ Zusätzliche Einrichtung und Anpassungen |
| **Komplexe Datenbankoperationen** | ❌ Höherer manueller Aufwand | ✔️ Objektorientierter Zugriff |
| **Datenbankwechsel** | ❌ SQL-Statements müssen ggf. angepasst werden | ✔️ Wechsel wird durch Abstraktion erleichtert |
| **Abhängigkeiten** | ✔️ Keine zusätzliche Bibliothek | ❌ Zusätzliche Bibliothek erforderlich |
