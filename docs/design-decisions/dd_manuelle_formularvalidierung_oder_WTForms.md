[← Design Decisions](README.md)

# Manuelle Formularvalidierung oder WTForms

| Property | Value |
|--:|:--|
| **Status** | 🟢 Decided |
| **Updated** | 12 Dec 2026 |
| **Lead** | [Florian Maximilian Goletz](../contributors/Florian_Maximilian_Goletz.md) |

## Problem Statement

Für die Verarbeitung und Validierung von Formulareingaben mussten wir entscheiden, ob wir WTForms verwenden oder die Formulare selbst in HTML erstellen und die Eingaben manuell in Python validieren.

## Decision

Wir verzichten auf WTForms und erstellen unsere Formulare direkt in HTML. Die übermittelten Daten werden über `request.form` ausgelesen und serverseitig validiert.

Dadurch behalten wir die direkte Kontrolle über die Formulare, die Validierung und die Fehlermeldungen. Außerdem vermeiden wir den Einarbeitungsaufwand in eine zusätzliche Bibliothek.

Wiederkehrende Validierungsfunktionen werden zur Vermeidung von Codeduplikation ausgelagert und wiederverwendet.

*Decision was taken by:* Florian Maximilian Goletz

## Regarded options

- Manuelle Formularverarbeitung und Validierung
- WTForms

| Criterion | Manuelle Validierung | WTForms |
|---|---|---|
| **Einarbeitungsaufwand** | ✔️ Vorhandene HTML- und Python-Kenntnisse | ❌ Zusätzliche Bibliothek erlernen |
| **Flexibilität** | ✔️ Direkte Kontrolle über Formulare und Validierung | ✔️ Individuelle Anpassungen möglich |
| **Validierungsaufwand** | ❌ Prüfungen müssen selbst implementiert werden | ✔️ Vorgefertigte Validatoren |
| **Abhängigkeiten** | ✔️ Keine zusätzliche Bibliothek erforderlich | ❌ Zusätzliche Bibliothek erforderlich |
| **Wiederverwendbarkeit** | ❔ Eigene Hilfsfunktionen erforderlich | ✔️ Wiederverwendbare Formularklassen |

## Reflection

Rückblickend wäre die Verwendung von WTForms wahrscheinlich die einfachere Lösung gewesen. Insbesondere mit zunehmender Anzahl an Formularen und Validierungsregeln ist der Aufwand für die manuelle Implementierung deutlich gestiegen.

Durch WTForms hätten wir bereits vorhandene Validatoren und wiederverwendbare Formularklassen nutzen und dadurch eigenen Implementierungsaufwand reduzieren können.

Für zukünftige Projekte würde ich daher die Verwendung von WTForms stärker in Betracht ziehen.