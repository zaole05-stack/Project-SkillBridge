# Profil: Hüsgen, Lior Elouan

> **Arbeitsfassung zur persönlichen Prüfung.** Erstellt mit ChatGPT im Codex/Work-Modus. Die Verwendung für die Abgabe ist mit der Lehrperson zu klären.

**Projekt-Repository** – [zaole05-stack/StudyBees](https://github.com/zaole05-stack/StudyBees.git)

**Anwendung** – SkillBridge

**Stand der Arbeitsfassung** – 11.12.2026

Der Funktionsstand beruht auf meinen Angaben und den besprochenen Codeausschnitten. Der finale Git-Stand wurde noch nicht abgeglichen.

## Allgemeine Informationen

- **Matrikelnummer** – 77206090745
- **GitHub Username** – elouanhsg
- **Portfolio (Aufteilung)** – C
- **Target Grade** – 1.0
- **Teamgröße** – 4

## Meta-Goals

- Ich arbeite in einem IT-Unternehmen, bin dort jedoch nicht in der IT-Abteilung tätig. Durch dieses Projekt möchte ich die Entwicklung von Webanwendungen besser verstehen und einen tieferen Einblick in die Arbeit der IT-Abteilung gewinnen. Dieses Wissen möchte ich nutzen, um meine Aufgaben künftig effizienter und effektiver zu bearbeiten.

- Ich möchte üben, Anwendungslogik strukturiert zu entwerfen und anschließend selbstständig in Code umzusetzen. Dadurch möchte ich mein logisches Denken stärken, meine Programmierkenntnisse verbessern und mich auf die Anforderungen des nächsten Semesters vorbereiten.

Am Beispiel der Suche habe ich den Weg von einer Anforderung über ein Jinja-Formular und eine Flask-Route bis zur SQLite-Abfrage nachvollzogen. Beim gemeinsamen Layout habe ich mich damit beschäftigt, wie Grundstile, Templates und einzelne Seiten zusammenwirken.

### Eidesstattliche Erklärung

**Offen.** Der verbindliche Wortlaut der Modulvorlage fehlt. Diese Arbeitsfassung wurde mit ChatGPT im Codex/Work-Modus erstellt. Vor einer Erklärung ist mit der Lehrperson zu klären, wie die im AI Directory beschriebenen Nutzungen zu behandeln sind. Diese Datei enthält keine unterschriebene Erklärung.

## Vertical Feature Ownership

Meine beiden vertikalen Features sind die **rollenabhängige Suche** und die **Bewerbung auf ein Projekt**. Sie verbinden zwei Schritte der Vermittlung auf SkillBridge. Freelancer finden passende Projekte und können sich direkt bewerben. Unternehmen können ihrerseits nach geeigneten Freelancern suchen.

### 1. Rollenabhängige Suche

Ich habe die Suche für beide Rollen umgesetzt. Die angemeldete Rolle entscheidet, ob die Ergebnisliste Projekte oder Freelancer zeigt. Ein Beispiel verdeutlicht den Unterschied zwischen Vorschlag und Filterung. Bei der Eingabe von `Berln` kann die Oberfläche `Berlin` vorschlagen. Erst wenn der Nutzer den Ort übernimmt und filtert, wird der gewählte Stadtname für die Trefferabfrage verwendet.

| Ebene | Mein Beitrag | Nachweis im Projekt |
| --- | --- | --- |
| Oberfläche | Ich habe Eingabefelder für Standort und Skills, Vorschläge, entfernbare Skill-Chips und die Trefferkarten umgesetzt. | `search.html`, `parts/filter.html` |
| Geschäftslogik | In `/search` verarbeite ich GET-Parameter. Die Aktionen `suggest` und `filter` trennen Vorschläge von der eigentlichen Suche. Ich behalte die Auswahl bei, prüfe Skill-IDs und begrenze sie auf drei verschiedene Skills. | `app.py`, Route `/search` |
| Standortvorschläge | Für die Vorschläge verwende ich RapidFuzz mit `WRatio`, einer Mindestpunktzahl von 80 und höchstens drei Vorschlägen. Ole stellte die Städte-CSV bereit. | `location.stadt`, Vorschlagsfunktion |
| Datenabfrage | Für Freelancer frage ich offene Projekte und die zugehörigen Unternehmen ab. Für Unternehmen liefert die Suche passende Freelancerprofile. | `project_logic.py`, `filter_projects()` und Abfrage für Freelancer |

Bei der Projektsuche ergänze ich die SQL-Bedingungen abhängig von der Auswahl. Der Stadtvergleich verwendet `TRIM` und `COLLATE NOCASE`. Für jeden gewählten Skill prüft eine eigene `EXISTS`-Bedingung die Zuordnung in `project_skill`. Die Bedingungen sind mit `AND` verbunden. Wer beispielsweise Python und SQL auswählt, erhält nur Projekte mit beiden Anforderungen. Die Werte werden als SQL-Parameter übergeben.

### 2. Bewerbung auf ein Projekt

Für die Projektdetailansicht habe ich das HTML-/Jinja-Template entworfen. Es zeigt Titel, Unternehmen, Beschreibung und je nach Projekt den Standort oder die Remote-Angabe. Mein Anteil an der allgemeinen Detailansicht beschränkt sich auf dieses Template. Den Bewerbungsprozess habe ich über alle drei Ebenen umgesetzt.

| Ebene | Mein Beitrag | Nachweis im Projekt |
| --- | --- | --- |
| Oberfläche | Auf der Detailseite können Freelancer das Bewerbungsformular öffnen und ein Anschreiben eingeben. Bei einer vorhandenen Bewerbung erscheint ein entsprechender Hinweis. | Projekt-Template, Feld `cover_letter` |
| Geschäftslogik | Ich habe die Verarbeitung der Bewerbung per POST eingebunden. Die Anwendung prüft Rolle, Projektstatus und Anschreiben. Das Anschreiben ist erforderlich und darf höchstens 1.000 Zeichen enthalten. Die Prüfung erfolgt über `request.form` ohne WTForms. | Bewerbungszweig in `project_detail` |
| Datenverarbeitung | Ich prüfe, ob bereits eine Bewerbung vorliegt, und speichere neue Bewerbungen für offene Projekte. Die Kombination aus Freelancer und Projekt identifiziert eine Bewerbung eindeutig. | `has_application()`, `save_application()`, Tabelle `application` |

Die Prüfung vor der Anzeige steuert, ob das Formular sichtbar ist. Beim Speichern greift zusätzlich die Eindeutigkeitsbedingung der Datenbank. Das ist wichtig, wenn ein Formular aus einem älteren Browser-Tab erneut abgeschickt wird. Die Entwicklung des Datenbankschemas gehörte nicht zu meinem Aufgabenbereich.

### Walkthrough für die Prüfung

Der beschriebene Ablauf bezieht sich auf die Beispieldaten der Anwendung. Die Suche für beide Rollen und der Bewerbungsablauf funktionieren laut meinem letzten Stand. Die folgenden Schritte nennen die erwarteten Ergebnisse. Einzelne Grenzfälle sind noch am Abgabestand zu protokollieren.

#### A. Als Freelancer ein Projekt finden und sich bewerben

1. Anwendung nach der README starten und mit einem Freelancer-Testkonto anmelden. Ein offenes Projekt wählen, für das dieses Konto noch keine Bewerbung hat.
2. In der Sidebar die Suche öffnen. Den Standort des Projekts eingeben, den passenden Vorschlag übernehmen und einen zugeordneten Skill auswählen.
3. **Filtern** wählen. Das erwartete Projekt erscheint in der Trefferliste. Den Skill mit dem Kreuz entfernen und prüfen, ob der Ort erhalten bleibt.
4. Die Projektkarte öffnen. Titel und Unternehmen mit der Trefferkarte vergleichen.
5. Das Bewerbungsformular öffnen. Zuerst ein leeres Anschreiben absenden und die Rückmeldung prüfen. Anschließend ein gültiges Anschreiben eingeben und absenden.
6. Das Projekt erneut öffnen. Die Seite soll auf die vorhandene Bewerbung hinweisen. Im Dashboard die letzten Bewerbungen prüfen.

#### B. Als Unternehmen Freelancer finden

1. Abmelden und ein Unternehmens-Testkonto verwenden.
2. Die Suche öffnen. Einen Standort und einen Skill aus einem vorhandenen Freelancerprofil auswählen.
3. **Filtern** wählen. Das passende Profil soll mit Anzeigename und Berufsbezeichnung erscheinen.
4. Einen weiteren Skill ergänzen und die Treffer vergleichen. Bei einer Kombination ohne Treffer die Rückmeldung prüfen.

#### C. Gemeinsame Navigation prüfen

1. Über das Logo zum Dashboard wechseln. Als Unternehmen den Schnellzugriff zur Projekterstellung prüfen.
2. In den Einstellungen das Theme wechseln und eine weitere Seite öffnen. Datenschutz und Impressum über die jeweiligen Links aufrufen.
3. Vorhandene Beispielchats können für die Navigation genutzt werden. Die Chatfunktion gehört zum Beitrag anderer Teammitglieder.

**Offene Testdaten** – Für A und B jeweils Testkonto oder README-Verweis, konkreten Standort, Skill und erwarteten Treffer ergänzen. Die bisherige Suchlogik verwendet Städte. Ob zusätzliche Länderfilter verfügbar sind, ist noch zu bestätigen.

### Nachweise für die vertikalen Features

| Kürzel | Was der Nachweis zeigen soll | Beleg |
| --- | --- | --- |
| S1 | Sucheingaben, Vorschläge, Chips und beide Ergebnisansichten | Offen – Template-Commit |
| S2 | Verarbeitung in Flask und rollenabhängige Abfragen | Offen – Commits zur Suche und SQL-Logik |
| B1 | HTML der Projektdetails und Einbindung des Formulars | Offen – Template-Commit |
| B2 | Validierung, Prüfung und Speicherung der Bewerbung | Offen – Commits zur Formularverarbeitung und zu den Hilfsfunktionen |

## Portfolio Ownership

Ich übernehme in unserem vierköpfigen Team **Portfolio C**. Ich habe das Frontend-Design in Absprache mit meinen Teamkollegen festgelegt. Für die Orientierung ist besonders wichtig, dass die Navigation beim Wechsel zwischen Dashboard, Suche, Detailansicht und Einstellungen erhalten bleibt.

### Eigene Beiträge und Arbeitsteilung

| Bereich | Mein Anteil | Abgrenzung und Stand |
| --- | --- | --- |
| Gemeinsames Layout | Ich habe am Aufbau mit `base.html` und `layoutApp.html` gearbeitet und die Gestaltung von Typografie, Karten, Buttons und Abständen festgelegt. | Die Gestaltungsregeln für Karten und Sidebar sehen `rounded-4` vor und sind in `Design_rules.md` dokumentiert. |
| Sidebar | Ich habe die Sidebar umgesetzt und das Logo mit dem Dashboard verlinkt. | Navigation und Logo-Link funktionieren. Das Aufklappen bei Hover wurde nicht umgesetzt. |
| Dashboard | Ich habe die rollenabhängigen Dashboard-Inhalte und Schnellzugriffe umgesetzt. Freelancer sehen unter anderem ihre letzten Bewerbungen, Unternehmen ihre Ausschreibungen. | Die Inhalte funktionieren. Chat und Scrollfunktion sind ausgenommen. |
| Einstellungen | Ich habe Einstellungen, Theme-Wechsel und die Verlinkung zu Datenschutz und Impressum umgesetzt. | Diese Funktionen sind erreichbar. Der API-Bereich ist ausgenommen. |
| Skillkatalog | Ich habe das Konzept und die fachliche Gruppierung des Katalogs entworfen. | ChatGPT erzeugte auf Basis meiner Vorgaben eine Ausarbeitung mit 16 Gruppen und 400 Skills sowie einen SQL-Entwurf. Siehe AI Directory 08–10. |
| Datenbank | Ich habe in der Design-Thinking-Phase erste Anforderungen an Konten, Rollenprofile, Projekte und Bewerbungen skizziert. | Die Implementierung des Schemas und die Erstellung der neuen Unternehmens- und Projekt-CSV waren keine eigenen Beiträge. Der CSV-Import funktioniert inzwischen. |

### Gemeinsame Design- und Codekonventionen

Ich habe dem Team Vorgaben für die Gestaltung und die Entwicklung der Seiten gegeben. Die folgenden Beispiele zeigen, wie ich diese Regeln in meinen eigenen Beiträgen angewendet habe.

| Bereich | Meine Vorgabe für das Team | Beispiel aus SkillBridge |
| --- | --- | --- |
| Farben und Schriften | Ich habe die Farbpalette sowie Nunito für Überschriften und Inter für Fließtext festgelegt. | Die Farbwerte stehen zentral in `styles.css`. Die Schriftarten werden lokal über `fonts.css` eingebunden. |
| Seitenaufbau | Für die HTML-Seiten habe ich die Verwendung von Jinja-Templates vorgegeben. | Das Dashboard und die Projektdetailansicht erben von `layoutApp.html`. Damit verwenden beide Seiten dieselbe Navigation. |
| Code-Sprache | Ich habe Englisch als einheitliche Sprache für den Quellcode festgelegt. | Im Bewerbungsprozess heißen die Variablen beispielsweise `already_applied`, `is_freelancer` und `cover_letter_text`. Die sichtbaren Hinweise können auf Deutsch bleiben. |
| Formulare | Ich habe vorgegeben, auf WTForms zu verzichten. | Beim Bewerbungsformular lese ich das Anschreiben über `request.form` aus und prüfe in Python, ob es ausgefüllt ist und die maximale Länge einhält. |

**Datenbankzugriff** – Im Projekt verwenden wir kein SQLAlchemy. Bei der Suche arbeite ich direkt mit parametrisierten SQL-Abfragen für SQLite. Mein Beitrag betrifft hier die Abfragelogik. Die technische Umsetzung des Datenbankschemas lag bei anderen Teammitgliedern.

### Integration im Team

Beim Rebase von `feature/sidebar` habe ich einen Konflikt in `styles.css` bearbeitet. Bei der Integration der Beispieldaten habe ich untersucht, warum nach einer Erfolgsmeldung neue Datensätze fehlten. Die Ursache und den abschließenden Fix ordne ich ohne weiteren Nachweis keiner Person zu.

**Offen P1** – Eigene Designregeln, Dashboard-Skizze und endgültige Commits zu Layout, Sidebar, Dashboard und Einstellungen verlinken.

**Offen P2** – Die vereinbarten Konventionen durch ein Beispiel aus einer weiteren Teamseite oder eine dokumentierte Absprache belegen. Für die Integration einen erreichbaren Commit oder Pull Request nach dem Rebase verlinken.

### Laufende Dokumentation der Portfolio-Arbeit

Die Daten bezeichnen Bearbeitungszeiträume aus den Projektgesprächen. Die Git-Nachweise folgen separat.

| Zeitraum 2026 | Tätigkeit | Ergebnis oder Bezug |
| --- | --- | --- |
| 05.–07.11. | Farbpalette, Schriftarten und Jinja-Vererbung ausgearbeitet | Gemeinsames Basistemplate und Grundstile |
| 12.11. | Sidebar-Branch auf den gemeinsamen Stand gebracht | Konflikt in `styles.css` bearbeitet |
| 15.11. | Fachbereiche für Skills gruppiert und Katalogentwurf konkretisiert | Gemeinsame Begriffe für Projektanforderungen und Profile |
| 29.11. | Standortvorschläge, Skill-Chips und Filteraktion verbunden | Budgetregler ohne Filterwirkung aus dem Entwurf entfernt |
| 30.11.–02.12. | Goodnotes-Skizze des Dashboards in ein Bootstrap-Raster übertragen | Kacheln und Schnellzugriff zur Projekterstellung |
| 05.–06.12. | Schriftpfade, Icons, Logo, Rundungen und Einstellungen bearbeitet | Gestaltungsregeln zusammengeführt |
| 07.–08.12. | Bewerbungsformular in die Detailseite eingebunden und die Verarbeitung überarbeitet | Validierung und Speicherung der Bewerbung |
| 09.–10.12. | Rollenabhängige Dashboard-Inhalte und Formularabhängigkeiten geprüft | Fehlende Inhalte untersucht und auf verbliebene WTForms-Nutzung geprüft |
| 11.12. | Flächennutzung des Dashboards beurteilt und Importprobleme untersucht | Anpassungsmöglichkeiten für Kacheln und Buttons verglichen. CSV-Import inzwischen funktionsfähig. |

## Design Decisions that I led

### 01 – Welche Suchkriterien gehören in die erste Version?

#### Meta

- **Status** – Decided
- **Updated** – 11-Dec-2026
- **Verantwortung** – Ich habe den Umfang bei der Umsetzung der Suche eingegrenzt.

#### Problem statement

Freelancer sollen offene Projekte nach Ort und Fähigkeiten eingrenzen können. Unternehmen benötigen vergleichbare Kriterien für die Suche nach Freelancern. Im ersten Entwurf waren auch Freitext, Vergütung und Arbeitsmodell vorgesehen.

#### Decision

Ich habe die erste Version auf Standort und höchstens drei Skills begrenzt. Die Vorschläge erleichtern die Eingabe. Die eigentliche Abfrage verwendet den übernommenen Ort und eindeutige Skill-IDs. Den Budgetregler habe ich aus dem Entwurf entfernt, weil seine Bedienung die Ergebnisliste noch nicht veränderte.

#### Regarded options

| Variante | Vorteil | Nachteil |
| --- | --- | --- |
| Freie Suche in Titel und Beschreibung | Individuelle Suchbegriffe möglich | Mehrere Wörter und Schreibvarianten erschweren eine nachvollziehbare Trefferlogik. |
| Freitext und zusätzliche Filter | Mehr Kriterien für die Eingrenzung | Freitext und Filter müssen konsistent zusammenwirken. Der frühe Regler hatte noch keine Wirkung. |
| Standort und Skills mit Vorschlägen | Katalogwerte lassen sich direkt prüfen und als aktive Auswahl zeigen. | Andere Kriterien wie das Budget bleiben vorerst außerhalb der Suche. |

**Offen D1** – Eigene Notizen „Design Thinking – Search Page“, frühen Entwurf mit Budgetregler und umgesetzte Filteransicht verlinken.

### 02 – Wie viel Platz soll die Sidebar einnehmen?

#### Meta

- **Status** – Decided für die aktuelle Version
- **Updated** – 11-Dec-2026
- **Verantwortung** – Ich habe die Sidebar umgesetzt und das Frontend-Design im Team abgestimmt.

#### Problem statement

Die Navigation soll auf den internen Seiten verständlich bleiben. Auf dem Dashboard konkurriert sie mit den Kacheln um die verfügbare Breite.

#### Decision

In der aktuellen Version bleibt die Navigation ohne Hover-Mechanismus nutzbar. Das Logo führt zum Dashboard. Der frühere Entwurf, Beschriftungen erst beim Überfahren mit der Maus anzuzeigen, wurde nicht umgesetzt.

#### Regarded options

| Variante | Vorteil | Nachteil |
| --- | --- | --- |
| Sichtbare Icons und Beschriftungen | Die Bedeutung der Einträge ist unmittelbar erkennbar. | Die Sidebar beansprucht dauerhaft Breite. |
| Kompakte Sidebar mit Beschriftungen bei Hover | Mehr Platz für Inhalte im Ruhezustand | Bei Touch- und Tastaturbedienung wäre ein weiterer Zugang zu den Beschriftungen erforderlich. |

**Offen D2** – Frühe Sidebar-Version und aktuellen Screenshot verlinken. Den tatsächlichen Grund für den Verzicht auf Hover ergänzen. Die Tabelle beschreibt die Abwägung und belegt keinen durchgeführten Nutzertest.

### Gemeinsame Entscheidung zum Skillkatalog

Ich habe in der Entwurfsphase Fachbereiche wie Frontend, Backend, Datenanalyse und UI/UX vorgeschlagen. Im Team fiel die Entscheidung für gemeinsame Katalogwerte. Freie Eingaben hätten neue Fähigkeiten sofort zugelassen, aber auch unterschiedliche Schreibweisen wie „JS“ und „JavaScript“. Ein gemeinsamer Katalog ermöglicht die Zuordnung über dieselbe ID und muss bei neuen Skills gepflegt werden. Meine Rolle lag im Entwurf des Katalogs. Die Ausarbeitung mit KI ist in den Einträgen 08–10 dokumentiert.

---

## Offene Prüfung vor der Abgabe

- **Eigenanteil** – Commit-Links für S1, S2, B1, B2 und P1–P2 ergänzen. Die Zuordnung von Scrollfunktion und API-Bereich bestätigen.
- **Walkthrough** – Mit neuen Beispieldaten je einen reproduzierbaren Test für beide Rollen festhalten. Eine erneute Bewerbung gesondert testen.
- **Designentscheidungen** – D1 und D2 durch eigene Entwürfe und Versionsstände belegen. Den Grund für die Sidebar-Variante präzisieren.
- **KI-Nutzung** – Das ursprüngliche Verzeichnis ist unvollständig. Weitere Nutzungen einschließlich der Bearbeitung dieser Datei im Codex/Work-Modus vor der Abgabe mit der Lehrperson klären und vollständig dokumentieren.
- **Erklärung** – Verbindliche Modulvorlage und Rückmeldung der Lehrperson berücksichtigen.

[Bewertung und KI-Richtlinie der HWR](https://hwrberlin.github.io/fswd/assessment.html) · [Vorlage für Designentscheidungen](https://hwrberlin.github.io/fswd/design-decisions.html)

## AI Directory

Jede Nutzung ist konkret zu dokumentieren. Die folgenden offenen Einträge sind anhand der tatsächlichen Chatverläufe zu vervollständigen; sie bilden noch kein vollständiges Verzeichnis aller früheren Nutzungen. Zu weiteren eingesetzten Tools sind zusätzliche Einträge anzulegen.

| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :-- | :-- | :-- | :-- |
| 01 | ChatGPT, 14.11.2026 | Eine persönliche Arbeitsfassung dieser Contributor-Dokumentation anhand einer bereitgestellten Beispieldatei und früher besprochener Beiträge erstellen. | Diese Markdown-Datei: Profil, Lernzielvorschläge, Beitragsbeschreibungen, offene Nachweise und AI Directory. | Nutzerauftrag sinngemäß: „Ich muss alles, was ich implementiere, dokumentieren. Hilf mir, die Contributor-Vorlage für mich umzusetzen.“ Das System recherchierte frühere Projektgespräche und Modulvorgaben und erstellte diese Datei mit Werkzeugunterstützung. Das Projekt-Repository wurde dabei nicht verändert. Persönliche Prüfung und Freigabe stehen aus. Die Zulässigkeit dieses Einsatzes ist wegen des ausdrücklichen Verbots von Codex/agentischer KI zu klären. |
| 02 | ChatGPT, 14.11.2026 | Vom Nutzer gelieferte persönliche Angaben übernehmen und seine beiden Meta-Goals sprachlich überarbeiten. | Profilüberschrift, Allgemeine Informationen, Meta-Goals, Namensangabe unter Eidesstattliche Erklärung und Portfolio-Zuordnung. | Der Nutzer lieferte den Namen Lior Elouan Hüsgen, seine Matrikelnummer, den GitHub-Namen elouanhsg, Portfolio C, die Zielnote 1.0 und zwei selbst formulierte Lernziele. Diese Angaben wurden eingetragen und die Lernziele sprachlich überarbeitet. Die bestehende Datei wurde aktualisiert. |
| 03 | ChatGPT, 05.11.2026 | Globale Farben und Schriftgrößen für SkillBridge festlegen und Nunito für Überschriften sowie Inter für Fließtext einbinden. | Codebeispiele für `static/css/styles.css`, lokale Schriftdateien unter `static/fonts/` und den Stylesheet-Link in `templates/base.html`. `templates/login.html` diente als Beispiel für die Jinja-Vererbung. | Ich fragte sinngemäß „Wie setze ich die Farbpalette aus dem Bild nach der HWR-Vorlage für HTML und CSS um? Wo gehören die globalen Stile hin, und wie binde ich Nunito und Inter aus meiner ZIP ein?“ ChatGPT zog das Kurskapitel zum Branch `html+css` heran und lieferte Beispielcode für die sechs Farben der Palette „Deep Petrol“ in `:root`, ihre Verwendung mit `var()` und Schriftgrößen in `rem`. Für die Fonts zeigte es zunächst einen Google-Fonts-Link und anschließend die lokale Einbindung der entpackten TTF-Dateien mit `@font-face` in `styles.css`. Welche Regeln ich übernommen, angepasst oder in `static/css/fonts.css` ausgelagert habe, ist anhand meiner Projektänderungen zu ergänzen. |
| 04 | ChatGPT, 07.11.2026 | Die Funktion von Jinja2 anhand der Modulvorgaben verstehen und auf SkillBridge übertragen. | Kick-off-PDF, insbesondere Folien 6 und 8. Lernbeispiele für eine Flask-Route, `templates/main.html` und `templates/projekte.html`. | „Lies die PDF und erkläre mir, wie Jinja2 funktioniert und wie ich es in meinem Projekt nutzen werde.“ ChatGPT wertete die PDF aus und zog die HWR-Kursmaterialien sowie die Flask- und Jinja-Dokumentation heran. An einer Projektliste mit Beispieldaten zeigte es, wie `render_template()` Daten übergibt und wie eine Vorlage diese mit einer Schleife und einer Bedingung darstellt. |
| 05 | ChatGPT, 07.11.2026 | Die Titelzeile des Basistemplates verstehen. | `<title>{% block title %}SkillBridge{% endblock %}</title>` im Basistemplate. | „Warum sieht die Titelzeile genau so aus?“ ChatGPT erklärte die Funktion des HTML-Elements `<title>`, des Jinja-Blocks `title` und des Standardwerts `SkillBridge`. Ein Beispiel zeigte, wie eine Unterseite den Titel im Browser-Tab überschreibt. |
| 06 | ChatGPT, 07.11.2026 | Codebeispiel für ein gemeinsames Basistemplate mit Jinja2-Vererbung erstellen lassen. | Beispielcode für `templates/base.html`, `templates/index.html` und die Flask-Route `index()`. Verknüpfung mit `static/css/styles.css`. | „Ich nutze Inheritance. Zeige mir, was für meine `base.html` notwendig ist, und erstelle ein entsprechendes Codebeispiel.“ ChatGPT generierte ein vollständiges Basistemplate mit Header, Navigation, Footer und den Blöcken `title`, `content` und `extra_css`. Zusätzlich lieferte es eine erbende Startseite und die zugehörige Beispielroute. |
| 07 | ChatGPT im Codex/Work-Modus, 07.11.2026 | Den Terminalbefehl für den Zugriff auf die „Webversion“ erfragen. | Lokaler Start der Flask-Anwendung. | „Mit welchem Befehl kann ich auf die Webversion zugreifen?“ ChatGPT deutete die Frage zunächst als lokale Vorschau und nannte `python -m flask --app app run --debug` sowie die Browseradresse `http://127.0.0.1:5000`. Anschließend präzisierte ich, dass ich Git meinte. |
| 08 | ChatGPT, 15.11.2026 | Geeignete Skillgruppen für Freelancerprofile und die Anforderungen von Unternehmensprojekten festlegen. | Fachliches Konzept der Skillgruppen für SkillBridge; Grundlage für die Tabelle `skill_group`. | Ich schlug unter anderem Frontend, Backend, IT-Sicherheit, Cloud, Mobile Entwicklung, Datenanalyse, KI, UI/UX und Projektmanagement vor. ChatGPT überarbeitete die Gruppierung und ergänzte beispielsweise Datenbanken, Data Engineering, Softwaretests, Systemintegration und Anforderungsanalyse. Daraus entstanden 16 Skillgruppen. |
| 09 | ChatGPT, 15.11.2026 | Einen gemeinsamen Skillkatalog erstellen, aus dem Freelancer ihre Kenntnisse und Unternehmen ihre Projektanforderungen auswählen können. | Dateien `SkillBridge-Skillkatalog-400.md` und `SkillBridge-Skillkatalog-400.json`; inhaltliche Grundlage für die Tabelle `skill`. | Ich verlangte mindestens 300 konkrete Skills passend zu den zuvor festgelegten Gruppen. ChatGPT erstellte 400 Skills mit Beschreibungen, eindeutigen IDs und Schlüsseln. Auf meine anschließende Vorgabe wurden alternative Schreibweisen und zusätzliche Gruppenzuordnungen entfernt. Die überarbeitete Fassung enthält genau eine Gruppe pro Skill und jeweils 25 Skills pro Gruppe. Anzahl, eindeutige Einträge und gültige Gruppenzuordnungen wurden programmatisch geprüft. |
| 10 | ChatGPT, 15.11.2026 | SQL-Code zum Eintragen der Skillgruppen und Skills erstellen und dessen Ausführbarkeit prüfen. | Datei `SkillBridge-Skills-Import.sql`; INSERT-Anweisungen für `skill_group (id, name)` und `skill (id, name, group_id)`. | Ich stellte beispielhafte INSERT-Anweisungen bereit und bat um entsprechenden Code für den vollständigen Katalog. ChatGPT erzeugte eine SQL-Datei mit 16 Skillgruppen und 400 Skills sowie den passenden Fremdschlüsselzuordnungen. Der Import wurde in einer separaten SQLite-Testdatenbank ausgeführt und auf vollständige Datensätze, jeweils 25 Skills pro Gruppe und gültige Fremdschlüssel geprüft. Die Datei setzt bereits angelegte, leere Zieltabellen voraus. Eine Übernahme in das Projekt-Repository oder die eigentliche Projektdatenbank ist im Chat nicht dokumentiert. |
| 11 | ChatGPT, 02.12.2026 | Einen Schnellzugriff zum Erstellen eines Projekts in das SkillBridge-Dashboard einbauen und die Verlinkung mit Flask und Jinja verstehen. | HTML- und Jinja-Codebeispiel für den Schnellzugriff „Projekt erstellen“ in der vorhandenen Bootstrap-Karte. | Ich schlug vor, für den Schnellzugriff ein `div` für „Projekt erstellen“ anzulegen und darin einen Button mit einem Jinja-Ausdruck einzufügen. Anschließend zeigte ich meine vorhandene Bootstrap-Karte. ChatGPT griff meinen Vorschlag auf, setzte einen als Button gestalteten Link in den vorhandenen `card-body` ein und erklärte, wie Flask über `url_for('project_new')` den Pfad zum Projektformular liefert und Jinja ihn in das `href` einsetzt. |
| 12 | ChatGPT, 11.12.2026 | Schwächen des bestehenden Dashboard-Designs identifizieren und Möglichkeiten zur Verbesserung der Benutzeroberfläche nachvollziehen. | Codebeispiele für `templates/dashboard.html`, insbesondere Bootstrap-Klassen, Panelgrößen, Abstände und Buttons. | Ich stellte meinen bestehenden Dashboard-Code bereit und beschrieb die aus meiner Sicht vorhandenen Schwächen hinsichtlich der Flächennutzung, Panelgrößen, Abstände und uneinheitlichen Buttons. Außerdem schlug ich vor, die Schnellzugriffe durch kurze Beschreibungstexte zu ergänzen. Ich fragte, an welchen Stellen des Codes und mit welchen Bootstrap-Klassen beziehungsweise CSS-Eigenschaften ich diese Anpassungen vornehmen kann. ChatGPT erklärte die entsprechenden Gestaltungsmöglichkeiten und lieferte Codebeispiele bis hin zu einer vollständigen beispielhaften Überarbeitung des Templates. |