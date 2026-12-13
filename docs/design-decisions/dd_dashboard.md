# Was soll das Dashboard nach dem Login zeigen?

## Meta

- **Status** – Decided
- **Updated** – 13-Dec-2026
- **Decision taken by** – Lior Elouan Hüsgen für die finale Gestaltung. Die inhaltliche Grundlage erarbeitete ich mit Björn Ole Zanzig, Florian Maximilian Goletz und Jassin Salem.

## Problem statement

Mein erster Entwurf war eine Willkommensseite mit Schnellzugriffen. Unternehmen wollen beispielsweise ein Projekt anlegen. Freelancer möchten passende Projekte finden und ihre letzten Bewerbungen wiedersehen.

## Decision

Ich habe die Kacheln bereits beim Zeichnen der UI-Screens festgelegt. Die Idee stammt aus meinem beruflichen Umfeld. Die Aufgaben beider Rollen besprachen wir gemeinsam. Ich konkretisierte die Inhalte und legte die endgültige Anordnung fest.

**Übersichten und Aktionen.** Links oben ist Platz für mehrere Bewerbungen oder Ausschreibungen. Der rechte Bereich erstreckt sich über beide Zeilen, weil auch eine Nachrichtenliste mit der Zeit wachsen kann. So sind die beiden Übersichten räumlich von den Schnellzugriffen getrennt.

**Rollenabhängige Schnellzugriffe.** Freelancer suchen regelmäßig neue Projekte und können ihr Profil aktualisieren. Dafür habe ich zwei kleinere Kacheln vorgesehen. Unternehmen können bereits Bewerbungen auf laufende Ausschreibungen erhalten. Eine aktive Suche nach Freelancern ist deshalb nicht immer ihr nächster Schritt. Ich nutzte die gesamte untere Breite der linken Spalte für „Neues Projekt“ und ordnete „Projekte verwalten“ den bestehenden Ausschreibungen zu.

**Gestaltung.** Ich verglich mit einem Farbpalettengenerator mehrere Kombinationen und wählte die Grundtöne für SkillBridge aus. Hellblaue Hintergründe heben die Kacheln vom weißen Seitenhintergrund ab. Ich überarbeitete Abstände und Rundungen und ergänzte kurze Erklärungen, damit Nutzer die Aktion vor dem Klick einschätzen können und der freie Platz innerhalb der Kacheln sinnvoll genutzt wird.

## Regarded options

| Variante | Vorteil | Nachteil |
| --- | --- | --- |
| Willkommensseite mit Schnellzugriffen | Häufige Aktionen sind sofort erreichbar. | Für einen Überblick über bestehende Vorgänge ist ein Seitenwechsel nötig. |
| Kacheln mit rollenabhängigen Inhalten und Schnellzugriffen | Nutzer sehen ihre letzten Vorgänge und können direkt weiterarbeiten. | Unterschiedlich lange Listen erfordern eine passende Flächenaufteilung. |

## Entwurf und Umsetzung

Seite 3 der [Goodnotes-Entwürfe](../assets/pdf/Full%20Stack_ScreensV1%20.pdf) zeigt bereits eine Projektübersicht, zwei unbeschriftete Kacheln darunter und eine rechte Spalte für Mitteilungen. Die Freelanceransicht übernimmt diese Aufteilung. Für die Unternehmensansicht habe ich die beiden unteren Kacheln zusammengefasst.

| Freelancer | Unternehmen |
| --- | --- |
| ![Letzte Bewerbungen, Projekte finden und Mein Profil](../assets/images/ui/dashboard_freelancer.png) | ![Meine Ausschreibungen, Projekte verwalten und Neues Projekt](../assets/images/ui/dashboard_company.png) |

Beide Ansichten enthalten rechts „Letzte Nachrichten“ und den Zugriff auf das Postfach. Der Vergleich zeigt den Entwurf und die Umsetzung vom 13.12.2026. Weitere Zwischenstände liegen mir nicht als Screenshots vor.

**Git-Nachweis** – [P5](../contributors/Lior_Elouan_Huesgen.md#git-nachweise-zu-portfolio-c).
