[← Design Decisions](README.md)

# Session-Verwaltung und Secret Key

| Property | Value |
|--:|:--|
| **Status** | 🟢 Decided |
| **Updated** | 21 Nov 2026 |
| **Lead** | [Florian Maximilian Goletz](../contributors/Florian_Maximilian_Goletz.md) |

## Problem Statement

Benutzer sollen nach erfolgreicher Anmeldung beim Wechsel zwischen verschiedenen Seiten angemeldet bleiben.

Hierfür benötigen wir eine Möglichkeit, den Anmeldestatus über mehrere HTTP-Anfragen hinweg zu speichern und vor Manipulation zu schützen.

## Decision

Wir verwenden die integrierte Session-Verwaltung von Flask. Nach erfolgreicher Anmeldung wird die Benutzer-ID in der Session hinterlegt.

Flask verwendet standardmäßig signierte Session-Cookies, deren Integrität durch einen Secret Key geschützt wird. Der Secret Key wird außerhalb des Quellcodes in einer `.env`-Datei gespeichert und nicht in das Git-Repository aufgenommen.

Die Entscheidung wurde durch eine Untersuchung der Funktionsweise von Flask-Sessions mithilfe von ChatGPT unterstützt (siehe AI Directory, Eintrag 02).

*Decision was taken by:* Florian Maximilian Goletz

## Regarded options

Die integrierte Session-Verwaltung von Flask wurde aufgrund ihrer einfachen Integration und ihrer Eignung für unsere HTML-basierte Webanwendung gewählt. Eine weitergehende Untersuchung alternativer Authentifizierungsmethoden erfolgte nicht.
