### Eine rollenabhängige Seite „Projekte“ für beide Rollen

#### Meta

- **Status** – Decided
- **Updated** – 05-Dec-2026

#### Problem statement

Der Menüpunkt „Projekte“ in der Sidebar ist für beide Rollen sichtbar. Zuerst gab es dort nur eine Ansicht für Unternehmen. Freelancer sahen nur den Hinweis „Diese Seite ist nur für Unternehmen.“ Laut unserer Feature-Tabelle sollen aber auch Freelancer unter „Projekte verwalten“ ihre aktiven Projekte sehen.

#### Decision

Ich (Jassin Salem) habe entschieden, die vorhandene Route `/projects` und das Template `projects.html` für beide Rollen zu nutzen. Die Route prüft mit `is_company()` die Rolle und holt die passenden Daten. Das Template zeigt mit `{% if is_company %}` die passenden Kacheln. Der wichtigste Grund: Der Sidebar-Link, das Suchfeld und der Seitenaufbau bleiben für beide Rollen gleich, und es entsteht kein doppelter Code. Die Freelancer-Daten kommen aus einer eigenen Funktion (`get_freelancer_projects()`), weil sie über die Tabelle `application` laufen.

#### Regarded options

| Variante | Vorteil | Nachteil |
| --- | --- | --- |
| Seite nur für Unternehmen, Hinweis für Freelancer (vorheriger Stand) | Kein zusätzlicher Code | Freelancer haben keinen Überblick über ihre Bewerbungen, obwohl das zu unserem Wertversprechen gehört. |
| Eigene Route und eigenes Template für Freelancer | Beide Ansichten klar getrennt | Suchfeld, Kopfzeile und Kachel-Layout wären doppelt. Die Sidebar bräuchte je nach Rolle einen anderen Link. |
| **Eine Route, ein Template, Inhalt je nach Rolle** | Gleicher Link und gleiches Layout für alle, Logik an einer Stelle | Route und Template enthalten eine Fallunterscheidung und werden etwas länger. |

**Nachweis:** Den vorherigen Stand mit dem Hinweis für Freelancer zeigt [28ae729](https://github.com/zaole05-stack/Project-SkillBridge/commit/28ae729). Die Umsetzung zeigen [7a8a75f](https://github.com/zaole05-stack/Project-SkillBridge/commit/7a8a75f) und [e9580f3](https://github.com/zaole05-stack/Project-SkillBridge/commit/e9580f3).