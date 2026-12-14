# Profil: Salem, Jassin

**Projekt-Repository:** [zaole05-stack/Project-SkillBridge](https://github.com/zaole05-stack/Project-SkillBridge)

## Allgemeine Informationen

- **Matrikelnummer** – 77206907054
- **GitHub Username** – Jumikage
- **Portfolio (Aufteilung)** – B
- **Target Grade** – 1.0
- **Teamgröße** – 4

## Meta-Goals

- Ich möchte mein Verständnis erweitern und mir Zusammenhänge aneignen, die für eine gute Web-Applikation benötigt werden.
- Ich möchte mit diesem Projekt mein Code-Bewusstsein stärken und Schwächen abtrainieren, sodass ich für den Arbeitsmarkt ein runderes Skillset bieten kann.

## Eidesstattliche Erklärung

**[Jassin Salem, Matrikelnr.: 77206907054]**

Ich erkläre an Eides statt:

Diese Arbeit habe ich selbständig und eigenhändig erstellt. Die den benutzten Quellen wörtlich oder inhaltlich entnommenen Stellen habe ich als solche kenntlich gemacht. Diese Erklärung gilt für jeglichen als Projektergebnis eingereichten Inhalt, einschließlich Quellcode, Texte und Illustrationen.

KI-Systeme (z.B. LLM-basierte Werkzeuge) habe ich ausschließlich als Hilfsmittel gemäß der Vorgaben im Modul eingesetzt. Insbesondere habe ich zu keiner Zeit und in keiner Weise agentische Systeme ("Agentic AI") genutzt. Jegliche Nutzung habe ich vollständig und gemäß der geltenden Regeln und Vorgaben an HWR Berlin und Fachbereich 1 dokumentiert.

Mir ist bewusst, dass folgendes als Täuschungsversuch gewertet wird und zu einer Beurteilung der Modulleistung mit "nicht ausreichend" führt:

- Die wörtliche oder nahezu wörtliche Wiedergabe von fremden Inhalten - einschließlich KI-generierte Inhalte - ohne Quellenangabe;
- Die nicht vollständige Offenlegung genutzter KI-Systeme;
- Jegliche Nutzung von Agentic AI ohne Absprache mit der Lehrperson.

Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage.

---

## Vertical Feature Ownership

Meine Aufgabe im Team war die **Projekt-Funktion**. Sie bildet den Weg eines Projekts auf SkillBridge ab. Ein Unternehmen legt ein Projekt an, behält seine Projekte im Überblick und entscheidet über eingegangene Bewerbungen. Freelancer sehen auf derselben Seite, an welchen Projekten sie arbeiten und wie es um ihre Bewerbungen steht. Damit deckt die Projekt-Funktion einen Kern unseres Wertversprechens ab: Unternehmen schreiben Projekte klar aus, und Freelancer behalten ihre Bewerbungen im Blick (siehe [Value Proposition](../01-value-proposition.md)).

### 1. Projekt anlegen

Unternehmen können über ein Formular ein neues Projekt ausschreiben. Pflicht sind nur Titel und Beschreibung. Zeitraum, Stadt, Remote-Möglichkeit, Vergütung, Budget und gesuchte Skills sind optional.

| Ebene | Mein Beitrag | Nachweis im Projekt |
| --- | --- | --- |
| Oberfläche | Ich habe die erste Version des Formulars gebaut, damit das Team Projekte anlegen und die Suche damit testen konnte. Die gesuchten Skills lassen sich nach Fachbereichen aufklappen und ankreuzen. Elouan hat die Seite danach umbenannt und an die gemeinsame Gestaltung angepasst, für die er die Richtung im Projekt vorgegeben hatte. | `create_new_project.html` |
| Geschäftslogik | Nur Unternehmen können die Seite öffnen. Freelancer werden zur Projektübersicht weitergeleitet. Vor dem Speichern prüfe ich die Eingaben: Titel und Beschreibung müssen ausgefüllt sein, das Ende darf nicht vor dem Start liegen, und das Budget muss eine Zahl sein, bei der der Höchstbetrag nicht unter dem Mindestbetrag liegt. Fehler erscheinen gesammelt über dem Formular. | `app.py`, Route zum Anlegen |
| Datenverarbeitung | Ich speichere das Projekt zusammen mit den gewählten Skills. Budgets lege ich in Cent ab, weil Kommazahlen beim Rechnen kleine Rundungsfehler verursachen können. Leer gelassene Felder speichere ich als „kein Wert“. So greifen die Prüfregeln der Datenbank nur bei echten Angaben. | `project_logic.py`, `create_project()` |

Ein Beispiel: Gibt ein Unternehmen ein Budget von „75,50“ € ein, wird es als 7550 Cent gespeichert und später wieder korrekt angezeigt. Gibt es „abc“ ein, erscheint der Hinweis, dass das Budget eine Zahl sein muss. Am 08.12. habe ich außerdem das Feld „Land“ aus dem Formular entfernt, weil SkillBridge auf Deutschland begrenzt ist.

### 2. Projekte verwalten

Die Seite „Projekte“ in der Sidebar zeigt je nach Rolle einen anderen Inhalt. Beide Rollen nutzen dafür dieselbe Seite (siehe Design Decision 01).

| Ebene | Mein Beitrag | Nachweis im Projekt |
| --- | --- | --- |
| Oberfläche | Unternehmen sehen ihre Projekte getrennt nach „Laufende Projekte“ und „Alte Projekte“. Ein Klick auf ein offenes Projekt öffnet seine Detailseite. Freelancer sehen die drei Bereiche „Aktuelle Projekte“, „Bewerbungen“ und „Abgeschlossene Projekte“, jeweils mit Firmenname und Status. Beide Rollen können ihre Projekte über ein Suchfeld nach dem Titel durchsuchen. Der Button oben rechts führt Unternehmen zu „Projekt anlegen“ und Freelancer zur Projektsuche. | `projects.html` |
| Geschäftslogik | Die Seite erkennt, ob ein Unternehmen oder ein Freelancer angemeldet ist, und ordnet die Projekte dem passenden Bereich zu. Bei Freelancern entscheidet der Stand der Bewerbung darüber: Angenommene Bewerbungen landen bei „Aktuelle Projekte“ oder, wenn das Projekt beendet ist, bei „Abgeschlossene Projekte“. Alle anderen stehen unter „Bewerbungen“. | `app.py`, Route `/projects` |
| Datenverarbeitung | Für Unternehmen frage ich die eigenen Projekte ab. Für Freelancer habe ich eine eigene Abfrage geschrieben, die über ihre Bewerbungen die zugehörigen Projekte und Unternehmen findet. | `project_logic.py`, `get_company_projects()`, `get_freelancer_projects()` |

Ein Beispiel: Der Freelancer Jonas Richter ist beim „Kundenportal“ angenommen und hat seine Bewerbung für das „UX-Redesign“ zurückgezogen. Er sieht deshalb das Kundenportal unter „Aktuelle Projekte“ und das UX-Redesign unter „Bewerbungen“ mit dem Status „Zurückgezogen“.

Die Logik zum Abschließen und Löschen von Projekten ist vorhanden, aber noch nicht über einen Button erreichbar. Die Abfrage der Unternehmensprojekte wurde später im Team für das Dashboard erweitert.

### 3. Bewerbungen annehmen oder ablehnen

Bisher konnten Unternehmen eingegangene Bewerbungen weder sehen noch beantworten. Diese Lücke habe ich geschlossen. Die Projektdetailseite und das Bewerbungsformular für Freelancer stammen von Elouan. Mein Teil ist der Bereich, den nur das Unternehmen sieht, dem das Projekt gehört.

| Ebene | Mein Beitrag | Nachweis im Projekt |
| --- | --- | --- |
| Oberfläche | Unter der Projektbeschreibung sieht das Unternehmen alle Bewerbungen mit Name, Berufsbezeichnung, Status und Anschreiben. Ein Klick auf den Namen öffnet das Profil des Freelancers. Bei offenen Bewerbungen gibt es die Buttons „Annehmen“ und „Ablehnen“. | `project_details.html` |
| Geschäftslogik | Nur das Unternehmen, dem das Projekt gehört, darf entscheiden. Freelancer und fremde Unternehmen werden abgewiesen. Nach der Entscheidung erscheint eine kurze Bestätigung, z. B. „Die Bewerbung wurde angenommen.“ | `app.py`, Route `decide_application` |
| Datenverarbeitung | Ich lade die Bewerbungen eines Projekts zusammen mit den Daten der Freelancer und speichere die Entscheidung als neuen Status. Eine Entscheidung ist endgültig. Nur noch offene Bewerbungen lassen sich ändern. | `application_logic.py`, `get_project_applications()`, `update_application_status()` |

Ein Beispiel: TechNova nimmt die Bewerbung von Anna Weber für das Kundenportal an. Die Buttons verschwinden, und Anna sieht das Projekt danach in ihrer Projektübersicht unter „Aktuelle Projekte“. Der Freelancer sieht also direkt das Ergebnis der Entscheidung des Unternehmens.

Nach meinem Commit wurde der Code an die Code-Regeln des Teams angepasst, mit englischen Variablennamen und ohne WTForms ([Code-Regeln](../design-decisions/code_rules)).

### Walkthrough für die Prüfung

**Voraussetzung:** Anwendung nach der README starten und `flask init-db` ausführen, damit die Beispieldaten aus `sql/insert_sample.sql` geladen sind. Das Passwort aller Testkonten ist `Demo123!`.

#### A. Als Unternehmen ein Projekt anlegen und verwalten

1. Mit `kontakt@technova.example` (TechNova GmbH) anmelden und in der Sidebar **Projekte** öffnen.
2. Unter „Laufende Projekte“ steht „Kundenportal mit Flask entwickeln“ (`open`), unter „Alte Projekte“ steht „Interne Reporting-Prozesse automatisieren“.
3. Im Suchfeld `Kundenportal` eingeben und **Suchen** wählen. Nur das passende Projekt bleibt sichtbar.
4. **+ Projekt anlegen** wählen. Titel und Beschreibung ausfüllen, als Start ein späteres Datum als das Ende eintragen und als Budget `abc` eingeben. Nach dem Absenden erscheint eine Fehlermeldung.
5. Gültige Werte eintragen, z. B. Budget von `50` bis `80,50`, und einige Skills aus den Gruppen wählen. Nach dem Absenden führt die Seite zurück, und das neue Projekt steht unter „Laufende Projekte“.

#### B. Als Unternehmen über eine Bewerbung entscheiden

1. Weiterhin als TechNova in „Laufende Projekte“ auf „Kundenportal mit Flask entwickeln“ klicken.
2. Unter „Bewerbungen (2)“ steht Anna Weber mit dem Status „Offen“ und den Buttons „Annehmen“ und „Ablehnen“. Jonas Richter ist bereits „Angenommen“ und hat keine Buttons.
3. Bei Anna Weber **Annehmen** wählen. Die Meldung „Die Bewerbung wurde angenommen.“ erscheint, der Status wechselt und die Buttons verschwinden. Eine zweite Entscheidung ist nicht möglich.

#### C. Als Freelancer die eigenen Projekte sehen

1. Abmelden und mit `anna.weber@example.com` anmelden. **Projekte** öffnen.
2. Nach Schritt B steht „Kundenportal mit Flask entwickeln“ (TechNova GmbH) unter „Aktuelle Projekte“ mit „Angenommen“. Unter „Bewerbungen“ steht „Interne Reporting-Prozesse automatisieren“ mit „Abgelehnt“.
3. Der Button oben rechts heißt hier „+ Projekte finden“ und führt zur Suche. Der direkte Aufruf von `/create_new_project` leitet zurück auf `/projects`.
4. Zum Vergleich mit `jonas.richter@example.com` anmelden: „Kundenportal“ unter „Aktuelle Projekte“, „UX-Redesign eines Online-Shops“ unter „Bewerbungen“ mit „Zurückgezogen“.

**Hinweis:** Die Beispieldaten enthalten keine angenommene Bewerbung auf ein abgeschlossenes Projekt. Die Kachel „Abgeschlossene Projekte“ bleibt deshalb ohne eigene Testdaten leer.

### Nachweise für die vertikalen Features

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Datei für die Projektlogik angelegt (16.11.) | [e926bab](https://github.com/zaole05-stack/Project-SkillBridge/commit/e926bab) | – |
| Projektlogik eingebunden und Projekt-API überarbeitet (22.11.) | [046dcaa](https://github.com/zaole05-stack/Project-SkillBridge/commit/046dcaa), [PR #40](https://github.com/zaole05-stack/Project-SkillBridge/pull/40) | AI Directory 01, 05 |
| Schreibweise `Project_logic` → `project_logic` und Fehler in `drop_tables.sql` behoben (29.11.) | [eb04a50](https://github.com/zaole05-stack/Project-SkillBridge/commit/eb04a50) | AI Directory 06 |
| `project_logic` in `app.py` eingebunden und Route `/projects` überarbeitet (29.11.) | [1b82dd7](https://github.com/zaole05-stack/Project-SkillBridge/commit/1b82dd7), [28ae729](https://github.com/zaole05-stack/Project-SkillBridge/commit/28ae729) | AI Directory 07 |
| Seite „Projekt anlegen“ mit Route und Template erstellt (29.11.) | [e0423c5](https://github.com/zaole05-stack/Project-SkillBridge/commit/e0423c5), [7f6e67a](https://github.com/zaole05-stack/Project-SkillBridge/commit/7f6e67a), [PR #45](https://github.com/zaole05-stack/Project-SkillBridge/pull/45) | AI Directory 07 |
| Funktion für die Projekte eines Freelancers über Bewerbungen (05.12.) | [9755b91](https://github.com/zaole05-stack/Project-SkillBridge/commit/9755b91) | AI Directory 08 |
| Route `/projects` für Freelancer erweitert (05.12.) | [7a8a75f](https://github.com/zaole05-stack/Project-SkillBridge/commit/7a8a75f) | AI Directory 08 |
| Projekte-Seite für Freelancer mit Bewerbungsstatus (05.12.) | [2b0261b](https://github.com/zaole05-stack/Project-SkillBridge/commit/2b0261b) | AI Directory 08 |
| Freelancer-Projekte auf drei Kacheln aufgeteilt (05.12.) | [e9580f3](https://github.com/zaole05-stack/Project-SkillBridge/commit/e9580f3) | AI Directory 08 |
| Merge-Konflikte mit `main` gelöst (beide Funktionen in `project_logic.py` behalten, Kachel-Design übernommen) (05.12.) | [6ddc02d](https://github.com/zaole05-stack/Project-SkillBridge/commit/6ddc02d), [PR #64](https://github.com/zaole05-stack/Project-SkillBridge/pull/64) | AI Directory 08 |
| Unternehmen können Bewerbungen annehmen oder ablehnen (07.12.) | [51293f4](https://github.com/zaole05-stack/Project-SkillBridge/commit/51293f4), [PR #68](https://github.com/zaole05-stack/Project-SkillBridge/pull/68), [PR #70](https://github.com/zaole05-stack/Project-SkillBridge/pull/70) | AI Directory 09 |
| Land-Feld aus „Projekt anlegen“ entfernt (08.12.) | [3131c1b](https://github.com/zaole05-stack/Project-SkillBridge/commit/3131c1b), [PR #71](https://github.com/zaole05-stack/Project-SkillBridge/pull/71) | – |

---

## Portfolio Ownership

Ich übernehme in unserem vierköpfigen Team **Portfolio B**. Dazu gehören laut Modul die Bereiche **App Scope** (Discovery-Ergebnisse zusammenführen, Value Proposition pflegen, Umfang steuern, auf Feedback reagieren) und **Data Integration** (Datenmodell einbinden, Datenregeln abstimmen, Schemaänderungen prüfen, Datenbank lauffähig halten).

### App Scope

| Portfolio Task | Mein Beitrag | Proof |
| :-- | :-- | :-- |
| Synthesize discovery findings | Ich habe unsere Personas für Freelancer und Unternehmen ins Repository übertragen und überarbeitet. Später habe ich die Ergebnisse der Product Discovery nach der Kursvorlage geordnet und die Seiten zu Design Challenge, Zielgruppen, Lösungsideen und Tests angelegt und befüllt. | [3fb8dfe](https://github.com/zaole05-stack/Project-SkillBridge/commit/3fb8dfe), [a93ebb7](https://github.com/zaole05-stack/Project-SkillBridge/commit/a93ebb7), [d37d83b](https://github.com/zaole05-stack/Project-SkillBridge/commit/d37d83b), [e4b631a](https://github.com/zaole05-stack/Project-SkillBridge/commit/e4b631a), [bce0db7](https://github.com/zaole05-stack/Project-SkillBridge/commit/bce0db7), [5712919](https://github.com/zaole05-stack/Project-SkillBridge/commit/5712919), [d5ab5fe](https://github.com/zaole05-stack/Project-SkillBridge/commit/d5ab5fe), AI Directory 02, 03 |
| Maintain the value proposition | Ich habe die erste Fassung von `01-value-proposition.md` aus unseren Personas und Canvases erstellt und sie später zu einem kompakten Fließtext („Mini-Paper“) mit Hinführung zum Projekt verdichtet. | [7397cde](https://github.com/zaole05-stack/Project-SkillBridge/commit/7397cde), [2b37129](https://github.com/zaole05-stack/Project-SkillBridge/commit/2b37129), [Value Proposition](../01-value-proposition.md), AI Directory 04, 10 |
| Maintain feedback response | Ich habe das erhaltene Feedback zur Struktur der Value Proposition umgesetzt und sie als kompakten Fließtext mit Hinführung überarbeitet (siehe oben). Außerdem habe ich anhand der Kursvorlage geklärt, dass nur die Value Proposition als Fließtext geschrieben sein muss und unser Rohmaterial als Stichpunkte und Bilder bleiben darf. | [2b37129](https://github.com/zaole05-stack/Project-SkillBridge/commit/2b37129), AI Directory 10 |
| Control project scope | Ich habe unsere Wireframes mit dem aktuellen Stand der App verglichen und festgehalten, was noch fehlt. Daraus entstand die Projektübersicht für Freelancer, die in unserer Feature-Liste vorgesehen war. Den Umfang habe ich bewusst klein gehalten und zuerst eine schlichte Version gebaut, die ich dem Team gezeigt habe. Die Begrenzung auf Deutschland habe ich im Projektformular umgesetzt. | [PR #64](https://github.com/zaole05-stack/Project-SkillBridge/pull/64), [3131c1b](https://github.com/zaole05-stack/Project-SkillBridge/commit/3131c1b) |

### Data Integration

| Portfolio Task | Mein Beitrag | Proof |
| :-- | :-- | :-- |
| Integrate the data model | Die Projekt-Funktion nutzt unser gemeinsames Datenmodell: Budgets in Cent, den Status eines Projekts (offen, in Arbeit, abgeschlossen) und die Bewerbungen als Verbindung zwischen Freelancer und Projekt. | `project_logic.py`, `application_logic.py`, Commits siehe oben |
| Coordinate data constraints | Ich habe darauf geachtet, dass die Eingaben zu den Regeln der Datenbank passen. Leere Felder werden als „kein Wert“ gespeichert, damit z. B. die Regel „Ende nach Start“ nur bei echten Daten greift. Beim Annehmen und Ablehnen sorgen die Eigentümerprüfung in der Route und die Bedingung `AND status = 'pending'` im `UPDATE` dafür, dass nur offene Bewerbungen des eigenen Projekts geändert werden können. | `create_project()`, `update_application_status()` |
| Review schema changes | Beim Zurücksetzen der Datenbank brach der Vorgang beim zweiten Mal ab, und die Datenbank blieb halb leer. Ursache war ein falsch geschriebener Tabellenname in `drop_tables.sql`. Den Fehler habe ich behoben. Nachdem das Land aus der Datenbank entfernt wurde, habe ich das Projektformular angepasst. | [eb04a50](https://github.com/zaole05-stack/Project-SkillBridge/commit/eb04a50), [3131c1b](https://github.com/zaole05-stack/Project-SkillBridge/commit/3131c1b), AI Directory 06 |
| Verify database readiness | Ich habe geprüft, ob sich die Datenbank über `flask init-db` fehlerfrei aufsetzen lässt, den Fehler in `drop_tables.sql` behoben und die Datenbankzugriffe meiner Projekt-Funktionen mit den Testkonten von Anna Weber, Jonas Richter und TechNova getestet. | [eb04a50](https://github.com/zaole05-stack/Project-SkillBridge/commit/eb04a50), Walkthrough A–C |

### Laufende Dokumentation der Portfolio-Arbeit

Die Daten stammen aus meinem Git-Verlauf.

| Zeitraum 2026 | Tätigkeit | Ergebnis oder Bezug |
| --- | --- | --- |
| 24.–26.10. | Team-Seite und README-Links bearbeitet, erste Testversion im Prototyp-Ordner | [4cab4c5](https://github.com/zaole05-stack/Project-SkillBridge/commit/4cab4c5), [37ff805](https://github.com/zaole05-stack/Project-SkillBridge/commit/37ff805), [PR #7](https://github.com/zaole05-stack/Project-SkillBridge/pull/7) |
| 27.–28.10. | Personas für Freelancer und Unternehmen in Markdown erstellt, Bilder der Erarbeitungsphase hochgeladen und verlinkt | [3fb8dfe](https://github.com/zaole05-stack/Project-SkillBridge/commit/3fb8dfe), [a93ebb7](https://github.com/zaole05-stack/Project-SkillBridge/commit/a93ebb7), [5bd76ce](https://github.com/zaole05-stack/Project-SkillBridge/commit/5bd76ce) |
| 16.11. | Product Discovery in die Struktur der Kursvorlage gebracht und befüllt, erste Value Proposition, Contributor-Seite angepasst | [d5ab5fe](https://github.com/zaole05-stack/Project-SkillBridge/commit/d5ab5fe), [7397cde](https://github.com/zaole05-stack/Project-SkillBridge/commit/7397cde), [ff5611c](https://github.com/zaole05-stack/Project-SkillBridge/commit/ff5611c), [PR #29](https://github.com/zaole05-stack/Project-SkillBridge/pull/29), [PR #30](https://github.com/zaole05-stack/Project-SkillBridge/pull/30), [PR #31](https://github.com/zaole05-stack/Project-SkillBridge/pull/31), [PR #33](https://github.com/zaole05-stack/Project-SkillBridge/pull/33), [PR #34](https://github.com/zaole05-stack/Project-SkillBridge/pull/34), [PR #35](https://github.com/zaole05-stack/Project-SkillBridge/pull/35) |
| 16.–22.11. | Projektlogik angelegt und eingebunden, Projekt-API überarbeitet | [e926bab](https://github.com/zaole05-stack/Project-SkillBridge/commit/e926bab), [046dcaa](https://github.com/zaole05-stack/Project-SkillBridge/commit/046dcaa), [PR #40](https://github.com/zaole05-stack/Project-SkillBridge/pull/40) |
| 23.11. | AI Directory ergänzt | [07a0aa7](https://github.com/zaole05-stack/Project-SkillBridge/commit/07a0aa7) |
| 29.11. | Schreibweise und `drop_tables.sql` korrigiert, Seiten „Projekte verwalten“ und „Projekt anlegen“ gebaut | [eb04a50](https://github.com/zaole05-stack/Project-SkillBridge/commit/eb04a50), [28ae729](https://github.com/zaole05-stack/Project-SkillBridge/commit/28ae729), [e0423c5](https://github.com/zaole05-stack/Project-SkillBridge/commit/e0423c5), [PR #45](https://github.com/zaole05-stack/Project-SkillBridge/pull/45) |
| 05.12. | Wireframes mit dem Code verglichen, Freelancer-Ansicht von „Projekte verwalten“ gebaut, Merge-Konflikte gelöst | [9755b91](https://github.com/zaole05-stack/Project-SkillBridge/commit/9755b91) bis [e9580f3](https://github.com/zaole05-stack/Project-SkillBridge/commit/e9580f3), [PR #64](https://github.com/zaole05-stack/Project-SkillBridge/pull/64) |
| 07.12. | Value Proposition als Fließtext überarbeitet, Annehmen und Ablehnen von Bewerbungen umgesetzt | [2b37129](https://github.com/zaole05-stack/Project-SkillBridge/commit/2b37129), [51293f4](https://github.com/zaole05-stack/Project-SkillBridge/commit/51293f4), [PR #68](https://github.com/zaole05-stack/Project-SkillBridge/pull/68), [PR #70](https://github.com/zaole05-stack/Project-SkillBridge/pull/70) |
| 08.12. | Land-Feld aus dem Projektformular entfernt | [3131c1b](https://github.com/zaole05-stack/Project-SkillBridge/commit/3131c1b), [PR #71](https://github.com/zaole05-stack/Project-SkillBridge/pull/71) |

---

## Design Decisions that I led

### 01 – Eine rollenabhängige Seite „Projekte“ für beide Rollen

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

### 02 – „Projekt anlegen“ als eigene Seite statt Pop-up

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

### 03 – Eine Entscheidung über eine Bewerbung ist endgültig

#### Meta

- **Status** – Decided
- **Updated** – 07-Dec-2026

#### Problem statement

Unternehmen sollen Bewerbungen annehmen oder ablehnen können. Offen war, ob eine Entscheidung später geändert werden darf und ob das Annehmen weitere Folgen haben soll, z. B. das Projekt auf „in Arbeit“ setzen.

#### Decision

Ich (Jassin Salem) habe entschieden, dass nur Bewerbungen mit dem Status `pending` geändert werden können. Eine Entscheidung ist damit endgültig. Der wichtigste Grund: Der Freelancer sieht seinen Status in „Projekte verwalten“ und soll sich darauf verlassen können. Die Regel steht direkt im `UPDATE` (`AND status = 'pending'`) und gilt damit auch, wenn ein Formular aus einem alten Browser-Tab erneut abgeschickt wird. Das Projekt bleibt beim Annehmen bewusst auf `open`, damit Unternehmen bei Bedarf mehrere Freelancer annehmen können und bei einem Absprung weiterhin Zugriff auf die übrigen Bewerbungen behalten.

#### Regarded options

| Variante | Vorteil | Nachteil |
| --- | --- | --- |
| **Nur `pending` änderbar, Entscheidung endgültig** | Klarer, verlässlicher Status für Freelancer. Doppelte Klicks bleiben ohne Wirkung. | Ein versehentlicher Klick lässt sich nicht rückgängig machen. |
| Status jederzeit änderbar | Fehler lassen sich korrigieren | Ein Freelancer kann eine Zusage verlieren, ohne es zu merken. |
| Beim Annehmen Projekt auf `in_progress` setzen und andere Bewerbungen ablehnen | Bildet den echten Ablauf für Einzelvergaben direkt ab | Unternehmen können nicht mehrere Freelancer für ein Projekt annehmen, und bei einem Absprung sind alle anderen Bewerber bereits automatisch abgelehnt. |

**Nachweis:** [51293f4](https://github.com/zaole05-stack/Project-SkillBridge/commit/51293f4).

---

## AI Directory

| #   | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :--     | :--            | :--                             | :--                         |
| 01 | Gemini | Unterstützung bei der Speicherung von Projektbudgets in Cent zur Vermeidung von Rundungsfehlern. | project_logic.py | Prompt: „Für unsere Datenbank wollen wir Projektbudgets lieber als Zahl in Cent speichern. Wie gehen wir da am besten vor? Weil es ja zu Rundungsfehlern kommen kann, z. B. bei ‚75,50‘.“ Die Vorgabe, Beträge in Cent zu speichern, kam aus unserem Datenmodell. Gemini erklärte das Vorgehen bei der Umrechnung. |
| 02 | Claude | Feedback zu unseren Personas und Value Proposition Canvases. | docs/product-discovery/material/02-up, docs/product-discovery/material/03-se | Die Personas und Canvases haben wir im Team selbst erarbeitet. Ich fragte, was sich an Formulierung und Darstellung verbessern lässt. Claude gab Hinweise zu Formulierung und Struktur. Welche Hinweise ich übernehme, habe ich selbst entschieden. Die Inhalte blieben unsere eigenen. |
| 03 | Claude | Unterstützung bei der Übertragung unseres Discovery-Materials in die Struktur der Kursvorlage. | docs/product-discovery | Ich habe unser selbst erarbeitetes Discovery-Material (Personas, Canvases) in die Struktur der Kursvorlage (Branch docs) übertragen. Zur Einordnung fragte ich Claude (sinngemäß: „Wie gehört unser Material in die Struktur der Kursvorlage?“) und nutzte den Vorschlag zur Zuordnung zu den Seiten 01 bis 04 und den Ordnern 01-dc bis 04-te als Orientierung. Die Ordnerstruktur habe ich anschließend selbst angelegt, die Dateien verschoben und die Seiten befüllt. |
| 04 | Claude | Unterstützung bei der ersten Fassung der Value Proposition. | docs/01-value-proposition.md | Ich habe die erste Fassung der Value Proposition auf Basis unserer eigenen Personas und Canvases erstellt. Claude nutzte ich dabei unterstützend für eine Gliederung und verbindende Sätze mit der Vorgabe, ausschließlich unsere Inhalte zu verwenden und nichts dazuzuerfinden. Anschließend habe ich die Datei angelegt, den Text geprüft und eingefügt sowie die README der Product Discovery angepasst. |
| 05 | Claude | Unterstützung bei der Datenbanklogik der Projekt-Funktion (Projekte anlegen, auflisten und verwalten). | project_logic.py | Die Grundlage habe ich selbst gelegt: Ich habe die Datei angelegt und vorgegeben, welche Funktionen die Projekt-Funktion braucht. Bei der Umsetzung unterstützte mich Claude mit Codevorschlägen auf Basis unseres Datenbankschemas. |
| 06 | Claude | Fehlersuche beim Zurücksetzen der Datenbank und beim Import der Projektlogik. | sql/drop_tables.sql, app.py | Beim Zurücksetzen der Datenbank und beim Import der Projektlogik traten Fehler auf (sinngemäßer Prompt: „flask init-db bricht beim zweiten Mal mit ‚table location already exists‘ ab, und ich bekomme ‚No module named Project_logic‘. Woran liegt das?“). Claude half mir bei der Fehlersuche und wies auf den Tippfehler „locations“ statt „location“ in drop_tables.sql sowie auf die Groß- und Kleinschreibung beim Python-Import hin. Die Korrekturen habe ich anschließend selbst eingetragen und getestet. |
| 07 | Claude | Unterstützung bei der Umsetzung der Seiten „Projekte verwalten“ und „Projekt anlegen“. | app.py, templates/projects.html, templates/project_new.html | Ich habe die Seiten „Projekte verwalten“ und „Projekt anlegen“ selbst umgesetzt, die Anforderungen vorgegeben und den Code eigenständig in die entsprechenden Dateien eingebaut. Claude nutzte ich dabei als schrittweise Unterstützung für Codevorschläge zu Route und Templates sowie für Erklärungen zu einzelnen Stellen. Nach dem Einbau habe ich die Funktionen aus Unternehmenssicht selbst getestet und geprüft. Bei der Gestaltung entschied ich mich bewusst für eine schlichte Variante ohne eigenes CSS, um sie zunächst mit dem Team abzustimmen. Auch die Entscheidung für eine eigene Seite statt eines Pop-ups traf ich selbst, nachdem ich mir von Claude die Vor- und Nachteile beider Optionen hatte erläutern lassen (siehe Design Decision 02). |
| 08 | Claude | Unterstützung bei der Umsetzung der Ansicht „Projekte verwalten“ für Freelancer. | project_logic.py, app.py, templates/projects.html | Ich habe die Freelancer-Ansicht auf Basis unserer Wireframes selbst umgesetzt. Ich entschied mich dazu, die Ansicht in die bestehende Seite zu integrieren (siehe Design Decision 01), und legte die Aufteilung in „Aktuelle Projekte“, „Bewerbungen“ und „Abgeschlossene Projekte“ fest. Bei der schrittweisen Umsetzung holte ich mir von Claude Unterstützung, baute jeden Schritt selbst ein, testete alles mit den Testkonten von Anna, Jonas und TechNova und committete die Änderungen einzeln. Die anschließenden Merge-Konflikte mit main löste ich selbstständig im GitHub-Web-Editor. |
| 09 | Claude | Unterstützung bei der Umsetzung des Annehmens und Ablehnens von Bewerbungen durch Unternehmen. | application_logic.py, app.py, templates/project_details.html, templates/projects.html | Ich habe die Funktion zum Ansehen, Annehmen und Ablehnen von Bewerbungen durch Unternehmen selbst umgesetzt und dabei vorgegeben, keine neuen Dateien anzulegen, sondern die bestehenden Dateien zu erweitern. Als Ausgangspunkt schilderte ich Claude das Problem (sinngemäß: „Unternehmen können eingegangene Bewerbungen nicht sehen und nicht annehmen“) und holte mir unterstützend Codevorschläge für Logik, Route und Templates ein. Den Code habe ich anschließend selbst an den passenden Stellen eingebaut, mit beiden Nutzerrollen getestet und committet. Außerdem habe ich nach kurzer Abwägung im Chat entschieden, dass nur offene Bewerbungen geändert werden können (siehe Design Decision 03). |
| 10 | Claude | Unterstützung bei der Überarbeitung der Value Proposition. | docs/01-value-proposition.md | Ich habe die Value Proposition auf Basis unserer bestehenden Personas und Canvases überarbeitet, mit dem Ziel, sie als kompaktes „Mini-Paper“ mit Hinführung zum Projekt und verdichtetem Fließtext aufzubauen. Dabei gab ich Claude diese Anforderungen sowie die strikte Vorgabe mit, ausschließlich unsere eigenen Inhalte zu nutzen, um mir als Unterstützung einen ersten Fließtext-Entwurf erstellen zu lassen. Diesen Entwurf habe ich anschließend geprüft und in die Datei übernommen. |
| 11 | Claude | Unterstützung bei der Strukturierung und Ausformulierung meiner Contributor-Dokumentation. | docs/contributors/Jassin_Salem.md | Ich habe meine Contributor-Dokumentation selbst erstellt und dafür vorab die inhaltliche Grundlage vorbereitet, indem ich meine bisherigen Arbeitsstände zusammengefasst und meinen Commit-Verlauf über git log ausgelesen habe. Claude nutzte ich anschließend unterstützend, um erste Formulierungsvorschläge zu erhalten. Die Texte habe ich danach selbst überarbeitet, meine eigenen Beiträge verständlicher beschrieben, das AI Directory gekürzt und alle Inhalte abschließend geprüft. |