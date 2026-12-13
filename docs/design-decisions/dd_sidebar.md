# Wie bleiben Navigation und Abmeldung erreichbar?

## Meta

- **Status** – Decided
- **Updated** – 13-Dec-2026
- **Decision taken by** – Lior Elouan Hüsgen für den Entwurf und die Hover-Entscheidung. Über die Abmeldung stimmten Lior Elouan Hüsgen, Björn Ole Zanzig, Florian Maximilian Goletz und Jassin Salem gemeinsam ab.

## Problem statement

Die Navigation soll zwischen Suche, Dashboard und Einstellungen wiedererkennbar bleiben. Gleichzeitig benötigt das Dashboard Platz für mehrere Kacheln. Bei der Abmeldung mussten wir entscheiden, ob sie zum Profil oder direkt ins Menü gehört.

## Decision

In der ersten Besprechung konnten wir uns zwischen horizontaler und vertikaler Navigation noch nicht entscheiden. Für meine UI-Screens wählte ich eine Sidebar. Als Vorbild diente mir eine Webanwendung aus meinem Arbeitsumfeld. Der Entwurf überzeugte die anderen Teammitglieder, und wir übernahmen ihn.

Wer die Symbole kennt, kann sich schnell daran orientieren. Wer bei einem Symbol unsicher ist, kann die Beschriftung direkt lesen. Nach Rücksprache mit Florian Goletz entschied ich mich deshalb für dauerhaft sichtbare Texte. Auch die verbleibende Zeit sprach gegen die zusätzliche Hover-Funktion.

Nach unserer Abstimmung platzierte ich „Abmelden“ direkt unter „Profil“ am unteren Ende der Sidebar. Der Abstand zu den häufig verwendeten Menüpunkten soll versehentliche Abmeldungen vermeiden. Das Logo führt zum Dashboard, dem Einstiegspunkt nach dem Login.

## Regarded options

| Variante | Vorteil | Nachteil |
| --- | --- | --- |
| Horizontale Navigation | Die gesamte Breite bleibt für Inhalte verfügbar. | Sie entsprach weniger dem von mir angestrebten Erscheinungsbild der Webanwendung. |
| Icons mit Text bei Hover | Die Navigation benötigt im Ruhezustand weniger Platz. | Die Namen sind erst nach einer Interaktion sichtbar. |
| Ausgeklappte Sidebar | Die Menüpunkte sind jederzeit lesbar. | Für die Kacheln bleibt weniger Breite. |
| Abmeldung im Profil | Ein Eintrag weniger in der Sidebar | Vor dem Abmelden muss das Profil geöffnet werden. |
| Abmeldung in der Sidebar | Direkter Zugriff von den internen Seiten | Ein zusätzlicher Menüpunkt ist dauerhaft sichtbar. |

## Entwurf und Umsetzung

Auf Seite 3 der [UI-Screens](../assets/pdf/Full%20Stack_ScreensV1%20.pdf) ist die schmale Symbolleiste mit einem Profilsymbol am unteren Rand zu sehen. In der Umsetzung sind die Menüpunkte beschriftet und die Abmeldung hat einen eigenen Button. Die Hover-Variante wurde besprochen und nie implementiert.

[Aktuelle Sidebar mit Profil und Abmeldung ansehen](../assets/images/ui/sidebar.png) · **Git-Nachweis** [P4](../contributors/Lior_Elouan_Huesgen.md#git-nachweise-zu-portfolio-c)
