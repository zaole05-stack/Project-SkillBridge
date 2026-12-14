# [Design Decision zum Chat]

| Property | Value |
|--:|:--|
| **Status** | 🟢 Decided  |
| **Updated** | 13 DEC 2026 |
| **Lead** | [Björn Ole Zanzig](https://github.com/zaole05-stack/Project-SkillBridge/blob/18ed9057ba5088e15ed564e8cd78933ce1be4659/docs/contributors/Bjoern_Ole_Zanzig.md) |

## Problem Statement

Unternehmen und Freelancer benötigen auf SkillBridge eine direkte Kommunikationsmöglichkeit die über den einfachen Button zur Bewerbung hinaus geht, damit offene Fragen zu Projektausschreibungen vor einer verbindlichen Beauftragung geklärt werden können und Unternehmen Bewerber nicht ohne Rücksprache annehmen müssen.

Daraus ergaben sich folgende Architekturfragen:

* **Kommunikationsform:** Wie lässt sich ein Direktnachrichtensystem in Flask und SQLite umsetzen. Es muss aber im Rahmen unserer Möglichkeiten bleiben
* **Auslöser für eine neue Unterhaltung:** Kann jeder jeden zu allen Zeiten kontaktiern. Was genau löst den Chat aus. Wer kontaktiert wen als erstes.
* **Einbindung in die bestehende Oberfläche:** Wie erhalten Nutzer sowohl über das Dashboard als auch über eine eigene Postfachansicht schnellen Zugriff auf laufende Gespräche.

## Decision

Ich habe entschieden, eine asynchrone Chatfunktion auf Basis klassischer HTTP Anfragen umzusetzen, die automatisch bei jeder Projektbewerbung gestartet wird und sowohl über das Dashboard als auch über ein zweispaltiges Postfach erreichbar ist.

Die Entscheidung stützt sich auf folgende Festlegungen:

* **Asynchroner Nachrichtenverlauf über SQLite und Flask Routen:** Neue Nachrichten werden über ein reguläres HTML Formular gesendet (`POST`) und gespeichert. Aktualisierungen werden beim erneuten Laden der Seite aus den Tabellen `conversation` und `message` abgerufen.
* **Automatischer Gesprächsstart inklusive Anschreiben:** Sobald sich ein Freelancer auf ein offenes Projekt bewirbt, legt eine gemeinsame Datenbanktransaktion neben der Bewerbung direkt die zugehörige Unterhaltung an und speichert das Anschreiben als erste Nachricht, diese Nachricht wird dann im Chatfenster angezeigt sobald das Unternehmen die Seite neu lädt.
* **Zweispaltiges Postfach und Dashboard Vorschau:** Unter chat.html werden links alle bestehenden Gespräche mit Partnername und Projekttitel und rechts der ausgewählte Nachrichtenverlauf angezeigt. Zusätzlich blendet dashboar.html die drei zuletzt aktiven Unterhaltungen als direkten Einstieg ein.

## Regarded Options

| Option | Vorteile (Pro) | Nachteile (Con) | Belege und Commits |
| :--- | :--- | :--- | :--- |
| **Option 1: Echtzeitchat (live-Chat)** (verworfen) | Sofortige Anzeige neuer Nachrichten ohne manuelles Neuladen der Seite, optimal für den Endnutzer. | Erfordert zusätzliche Bibliotheken (wie Flask SocketIO) oder wiederkehrende Hintergrundanfragen an SQLite und dadurch wird die  Komplexität deutlich über den Rahmen des Moduls hinaus erhöht. In dem Fall war der Aufwand der Entscheidungsbringer nicht die Funktion | ([8839eb3](https://github.com/zaole05-stack/Project-SkillBridge/commit/8839eb37bc37dbca680b3ec783d9b6429d1923a0)) |
| **Option 2: Gesprächseröffnung erst nach Projektannahme oder über manuellen Startbutton** (verworfen) | Verhindert offene Unterhaltungen bei abgelehnten Bewerbungen oder erlaubt freie Kontaktaufnahme unabhängig von Projekten. | Bei Start erst nach Annahme sind vorab keine Rückfragen durch Unternehmen möglich; ein manueller Startbutton erfordert zusätzliche Routen, Dublettenprüfungen und Template Anpassungen. Außerdem wollte ich die Funktion eines offizellen Anschreibens so optimal nutzen |  [ed3b708](https://github.com/zaole05-stack/Project-SkillBridge/commit/ed3b70818248ce313a72381533670c4de6fb0674) |
| **Option 3: Asynchroner Chat mit automatischem Gesprächsstart bei Bewerbung und zweispaltigem Postfach** (gewählt) | leichteste  Umsetzung mit Flask, Jinja2 und SQLite. Unmittelbarer Gesprächskontext durch Übernahme des Anschreibens als erste Nachricht.  | Neue Nachrichten erscheinen erst nach dem Neuladen der Seite, und jede Projektbewerbung erzeugt automatisch eine Unterhaltung. | [ccce7f7](https://github.com/zaole05-stack/Project-SkillBridge/commit/ccce7f7a8dbc34720393675b09ea3f3ae370efda), [48db1a6](https://github.com/zaole05-stack/Project-SkillBridge/commit/48db1a684988c34d773346cb4743cc4912db76f7); [ed3b708](https://github.com/zaole05-stack/Project-SkillBridge/commit/ed3b70818248ce313a72381533670c4de6fb0674), [7a2a4de](https://github.com/zaole05-stack/Project-SkillBridge/commit/7a2a4deb631dad3992e1e89c6503e5bd3f2d1cf0) |