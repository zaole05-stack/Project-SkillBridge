### „Projekt anlegen“ als eigene Seite statt Pop-up

#### Meta

- **Status** – Decided
- **Updated** – 29-Nov-2026

#### Problem statement

Unternehmen brauchen ein Formular, um Projekte anzulegen. In unseren UI-Entwürfen gibt es dafür keinen eigenen Screen, nur den Plus-Button auf „Projekte verwalten“. Das Formular hat viele Felder (Zeitraum, Budget, Vergütung, 400 Skills in 16 Gruppen) und muss bei falschen Eingaben Fehler anzeigen.

#### Decision

Ich (Jassin Salem) habe entschieden, „Projekt anlegen“ als eigene Seite mit eigener Route umzusetzen. Der wichtigste Grund: Die Seite funktioniert ohne JavaScript nach dem Muster aus dem Kurs. GET zeigt das Formular, POST verarbeitet es, danach folgt ein Redirect. Bei Fehlern rendert die Route einfach dieselbe Seite mit der Fehlerliste. Bei einem Pop-up wäre gerade diese Fehleranzeige nach dem Absenden umständlicher.

#### Regarded options

| Variante | Vorteil | Nachteil |
| --- | --- | --- |
| **Eigene Seite** | Kein JavaScript nötig, einfache Fehleranzeige, genug Platz für die Skill-Gruppen | Der Nutzer verlässt kurz die Projektübersicht. |
| Pop-up mit `<dialog>` und etwas JavaScript | Der Nutzer bleibt auf der Übersicht | Nach dem Absenden lädt die Seite neu. Um Fehler im Pop-up anzuzeigen, muss es per JavaScript wieder geöffnet werden. |
| Bootstrap-Modal | Fertige Gestaltung | Braucht ebenfalls JavaScript, gleiches Problem mit der Fehleranzeige, wenig Platz für 400 Skills. |

**Nachweis:** Umsetzung als eigene Seite in [e0423c5](https://github.com/zaole05-stack/Project-SkillBridge/commit/e0423c5) und [7f6e67a](https://github.com/zaole05-stack/Project-SkillBridge/commit/7f6e67a).