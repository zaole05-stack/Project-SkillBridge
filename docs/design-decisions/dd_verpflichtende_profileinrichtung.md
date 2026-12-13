[← Design Decisions](README.md)

# Verpflichtende Profileinrichtung

| Property | Value |
|--:|:--|
| **Status** | 🟢 Decided |
| **Updated** | 30 Nov 2026 |
| **Lead** | [Florian Maximilian Goletz](../contributors/Florian_Maximilian_Goletz.md) |

## Problem Statement

Für die Vermittlung zwischen Freelancern und Unternehmen benötigt SkillBridge grundlegende Profilinformationen beider Benutzergruppen.

Daher mussten wir entscheiden, ob Benutzer ihr Profil direkt nach der Registrierung verpflichtend einrichten müssen oder die Anwendung bereits ohne vollständiges Profil nutzen können.

## Decision

Nach erfolgreicher Registrierung werden Benutzer direkt zur verpflichtenden Profileinrichtung weitergeleitet.

Erst nachdem die erforderlichen Profilinformationen hinterlegt wurden, können die weiteren Anwendungsbereiche genutzt werden. Dies wird serverseitig durch den Decorator `@profile_required` sichergestellt.

Dadurch stellen wir sicher, dass für die Suche, die Projekterstellung und weitere Funktionen die erforderlichen Profilinformationen vorhanden sind. Zusätzliche Angaben bleiben freiwillig.

*Decision was taken by:* Florian Maximilian Goletz, Lior Elouan Hüsgen, Björn Ole Zanzig, Jassin Salem

## Regarded options

- Freiwillige Profileinrichtung
- Verpflichtende Profileinrichtung

| Criterion | Freiwillig | Verpflichtend |
|---|---|---|
| **Registrierungsaufwand** | ✔️ Schneller Einstieg | ❌ Zusätzlicher Einrichtungsschritt |
| **Datenqualität** | ❌ Unvollständige Profile möglich | ✔️ Grundlegende Profilinformationen vorhanden |
| **Benutzerfreundlichkeit** | ✔️ Flexible Profileinrichtung | ❔ Einrichtung vor erstmaliger Nutzung notwendig |
| **Anwendungslogik** | ❌ Zusätzliche Behandlung fehlender Profile | ✔️ Vorhandene Profildaten können vorausgesetzt werden |
| **Mehrwert der Plattform** | ❌ Weniger aussagekräftige Profile möglich | ✔️ Bessere Informationsgrundlage für beide Benutzergruppen |
