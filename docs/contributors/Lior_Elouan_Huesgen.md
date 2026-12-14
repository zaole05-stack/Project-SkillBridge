[← Documentation Home](../README.md) · [Contributors](README.md)

# SkillBridge – Lior Elouan Hüsgen

*Contributor-Dokumentation · Portfolio C · Endfassung vom 14.12.2026*

**Projekt-Repository** – [zaole05-stack/Project-SkillBridge](https://github.com/zaole05-stack/Project-SkillBridge)

## Allgemeine Informationen

- **Matrikelnummer** – 77206090745
- **GitHub Username** – elouanhsg
- **Portfolio (Aufteilung)** – C
- **Target Grade** – 1.0
- **Teamgröße** – 4

[Features](#vertical-feature-ownership) · [Walkthrough](#walkthrough) · [Portfolio C](#portfolio-ownership) · [Arbeitsprotokoll](#arbeitsprotokoll) · [Designentscheidungen](#design-decisions-that-i-led) · [Reflexion](#reflexion) · [AI Directory](#ai-directory)

## Meta-Goals

Formulierung der Lernziele · KI [07](#ai-07)

Als Werkstudent in einem IT-Unternehmen möchte ich besser einschätzen können, wie viel Entwicklungsarbeit hinter einer Änderung der Oberfläche steckt. Außerdem möchte ich lernen, eine Anforderung selbstständig in Anwendungslogik zu übersetzen und in Python und SQL umzusetzen.

## Eigenleistung und KI-Nutzung

Die folgenden Abschnitte beschreiben meine Beiträge und die Arbeitsteilung im Team. Für die Ausarbeitung der Dokumentation nutzte ich ChatGPT und Codex. Codex verglich die Contributor-Dateien, bearbeitete meine Markdown-Datei und verknüpfte die Nachweise. Die einzelnen Arbeitsschritte sind im [AI Directory](#ai-directory) unter [06](#ai-06), [15](#ai-15) und [18](#ai-18) beschrieben.

## Vertical Feature Ownership

Die [Design Challenge](../product-discovery/01-design-challenge.md) fragt, wie IT-Freelancer und KMU mit weniger Aufwand zueinanderfinden. Für die [Persona Peter Silie](../product-discovery/02-users-problems.md) habe ich den Weg von der Projektsuche bis zur Bewerbung umgesetzt. Unternehmen können über dieselbe Suche passende Freelancer finden. Die Suche unterstützt Stadt und Skills. Die in der [Value Proposition](../01-value-proposition.md) genannten Filter für Vergütung und Arbeitsmodell gehören nicht zum umgesetzten Funktionsumfang.

Für Peter ist die Akquise zeitaufwendig. Der Weg von der Trefferliste zur Detailseite verbindet die Informationen zum ausschreibenden Unternehmen mit der Möglichkeit, direkt ein Anschreiben einzureichen. Ein KMU kann umgekehrt selbst nach Personen mit den benötigten Kenntnissen suchen. Für beide Wege verwenden wir denselben Skillkatalog. Wie viel Zeit die beiden Zielgruppen dadurch tatsächlich sparen, haben wir bislang nicht gemessen.

<a name="nachweise-für-die-vertikalen-features"></a>

### 1. Rollenabhängige Suche

Bei der Eingabe von `Berln` kann die Suche `Berlin` vorschlagen. Erst wenn der Nutzer die Stadt übernimmt und **Filtern** wählt, erscheint die passende Trefferliste. So kann er weitere Skills auswählen, ohne die Stadt erneut eingeben zu müssen.

| Ebene | Meine Umsetzung | Commits (Auswahl) |
| --- | --- | --- |
| Oberfläche (S1) | In `search.html` und `parts/filter.html` habe ich Vorschläge, entfernbare Skill-Chips und Trefferkarten für beide Rollen umgesetzt. | [`8c1f69b`](https://github.com/zaole05-stack/Project-SkillBridge/commit/8c1f69b) [`7b343b9`](https://github.com/zaole05-stack/Project-SkillBridge/commit/7b343b9) [`ab2fc46`](https://github.com/zaole05-stack/Project-SkillBridge/commit/ab2fc46) |
| Flask (S2) | In `/search` trenne ich `suggest` und `filter`, erhalte die Auswahl über GET-Parameter und begrenze sie auf drei verschiedene Skills. RapidFuzz liefert mit `WRatio` ab 80 Punkten bis zu drei Stadtvorschläge. | [`43332a8`](https://github.com/zaole05-stack/Project-SkillBridge/commit/43332a8) [`12b858c`](https://github.com/zaole05-stack/Project-SkillBridge/commit/12b858c) [`18e8ec0`](https://github.com/zaole05-stack/Project-SkillBridge/commit/18e8ec0) |
| SQLite (S2) | Freelancer sehen offene Projekte, Unternehmen passende Profile. In `filter_projects()` vergleiche ich die Stadt mit `TRIM` und `COLLATE NOCASE`. Pro Skill ergänze ich eine parametrisierte `EXISTS`-Bedingung. Durch `AND` müssen alle gewählten Skills passen. | [`ede2afe`](https://github.com/zaole05-stack/Project-SkillBridge/commit/ede2afe) [`b9d6fff`](https://github.com/zaole05-stack/Project-SkillBridge/commit/b9d6fff) [`f414888`](https://github.com/zaole05-stack/Project-SkillBridge/commit/f414888) |

#### Wie die Auswahl erhalten bleibt

Die größte Herausforderung war für mich, mehrere aufeinanderfolgende Eingaben auseinanderzuhalten. Wenn jemand Hamburg und React ausgewählt hat und nun nach Python sucht, enthält das Formular sowohl eine bestehende Auswahl als auch einen neuen Suchtext. Für die Abfrage verwende ich nur die bestätigten Werte. Die ausgewählten Skills übergebe ich als Liste von IDs. Beim Entfernen eines Chips nehme ich die betreffende ID aus der Liste und behalte die Stadt und die übrigen Skills bei.

Die Unterscheidung zwischen Vorschlag und Filter war auch für die Datenbank wichtig. Für die Vorschläge darf der eingegebene Stadtname einen Tippfehler enthalten. Die Abfrage der Projekte verwendet anschließend den übernommenen Namen. So entscheidet der Nutzer, welcher Ort gemeint ist. Die Städte für die Vorschläge stellte Ole als CSV bereit.

**Beispiel für die Verknüpfung der Skills.** Bei der Auswahl von Python und SQL prüfe ich für jedes offene Projekt getrennt, ob beide Zuordnungen in `project_skill` existieren. Ein Projekt mit Python und JavaScript fällt damit aus der Trefferliste. Ein Projekt mit Python, SQL und JavaScript bleibt sichtbar, weil es beide ausgewählten Anforderungen erfüllt.

### 2. Bewerbung auf ein Projekt

Konzeption und Validierungsbeispiele · KI [12](#ai-12)

Ich habe die Projektdetailseite in HTML und Jinja entworfen, die Projekt-ID angebunden und die Bewerbung für Freelancer umgesetzt. Jassin Salem ergänzte die Annahme und Ablehnung durch das Unternehmen. Björn Ole Zanzig setzte den automatischen Chatstart mit dem Anschreiben als erster Nachricht um.

| Ebene | Meine Umsetzung | Commits (Auswahl) |
| --- | --- | --- |
| Oberfläche | Die Detailseite zeigt das Formular für berechtigte Freelancer oder den Hinweis auf eine bereits eingereichte Bewerbung. | [`6609436`](https://github.com/zaole05-stack/Project-SkillBridge/commit/6609436) [`239e423`](https://github.com/zaole05-stack/Project-SkillBridge/commit/239e423) |
| Flask | Bei einem POST prüfe ich Rolle, Projektstatus und das über `request.form` gelesene Anschreiben. Es ist verpflichtend und auf 1.000 Zeichen begrenzt. | [`01eb228`](https://github.com/zaole05-stack/Project-SkillBridge/commit/01eb228) [`d1fbf42`](https://github.com/zaole05-stack/Project-SkillBridge/commit/d1fbf42) |
| SQLite | `has_application()` prüft vorhandene Bewerbungen. `save_application()` speichert nur für offene Projekte. Die Eindeutigkeitsregel im [Datenmodell](../02-data-model.md) verhindert Duplikate auch beim erneuten Absenden aus einem zweiten Tab. | [`239e423`](https://github.com/zaole05-stack/Project-SkillBridge/commit/239e423) |

#### Was beim Absenden passiert

Auf der Detailseite kann der Freelancer zunächst Titel, Unternehmen, Beschreibung und Standort beziehungsweise Remote-Angabe prüfen. Ob die Aktion **Bewerben** erscheint, hängt von der Rolle, dem Projektstatus und einer eventuell schon vorhandenen Bewerbung ab. Dafür müssen die Werte aus der Flask-Route unter denselben Namen im Jinja-Template ankommen. Bei der Fehlersuche habe ich insbesondere `is_freelancer` und `already_applied` abgeglichen.

Die Seite kann zwischen dem Öffnen und dem Absenden veralten. Schließt das Unternehmen währenddessen die Ausschreibung, darf die Bewerbung nicht mehr gespeichert werden. Deshalb ist die Bedingung `status = 'open'` auch Teil der SQL-Anweisung in `save_application()`. Bei einer zweiten Einsendung für dasselbe Projekt greift dagegen die eindeutige Kombination aus Freelancer-ID und Projekt-ID. So lassen sich zwei unterschiedliche Fehlerfälle getrennt prüfen.

### Walkthrough

Lokaler Start der Anwendung · KI [05](#ai-05)

Die Prüfschritte und erwarteten Ergebnisse beziehen sich auf die ursprünglichen Beispieldaten. Abschnitt C setzt zusätzlich den CSV-Import voraus. Beide Testkonten verwenden das Passwort `Demo123!`.

#### A. Projekt finden und Bewerbung einreichen

1. Als Anna Weber (`anna.weber@example.com`) anmelden und in der Sidebar die Suche öffnen. Hamburg als Stadt übernehmen und über **Skill suchen** React auswählen.
2. **Filtern** wählen. Erwarteter Treffer ist „UX-Redesign eines Online-Shops“ von Nordlicht Digital GmbH. React entfernen und prüfen, ob Hamburg ausgewählt bleibt.
3. React erneut auswählen, filtern und Projekt 2 öffnen. Bei einer frischen Initialisierung ist für Anna die Schaltfläche **Bewerben** zu erwarten.
4. Das Anschreiben zunächst leer lassen und die Pflichtfeldmeldung prüfen. Danach ein Anschreiben eingeben und absenden.
5. Die Seite erneut öffnen und prüfen, ob der Bewerbungshinweis das Formular ersetzt. Über das Logo zum Dashboard wechseln und die letzten Bewerbungen prüfen. Bei einer Wiederholung mit demselben Konto ist der Hinweis bereits zu Beginn zu erwarten.

#### B. Freelancer finden und leere Trefferliste prüfen

1. Abmelden und als TechNova GmbH (`kontakt@technova.example`) erneut Hamburg und React auswählen. Prüfen, ob die Ergebnisse Freelancerprofile zeigen.
2. Das Profil von Jonas Richter öffnen und die Berufsbezeichnung „Frontend-Entwickler“ prüfen.
3. Zur Suche zurückkehren, Hamburg beibehalten und React durch HTML ersetzen. Keines der vier ursprünglichen Profile erfüllt diese Kombination. Die Rückmeldung zur leeren Trefferliste prüfen.
4. Im Dashboard den Schnellzugriff zur Projekterstellung öffnen. In den Einstellungen das Theme wechseln und prüfen, ob es auf der nächsten Seite erhalten bleibt.

#### C. Projektstatus mit den zusätzlichen CSV-Daten prüfen

Als Freelancer anmelden, nur nach Köln filtern und die Skill-Auswahl leer lassen. Prüfen, ob „Lagerverwaltungssystem: Backend mit Spring Boot“ (ID 6, `open`) erscheint und „Sendungsverfolgung: Mobile App mit Flutter“ (ID 5, `in_progress`) fehlt. Beide Projekte liegen in Köln. Damit lässt sich der Statusfilter unabhängig von den Skill-Zuordnungen testen.

## Portfolio Ownership

Für **Portfolio C** habe ich die gemeinsame Oberfläche entworfen und die Gestaltung mit dem Team abgestimmt. Die Tabelle ordnet den Aufgaben die jeweiligen Commits und KI-Verweise zu.

<a name="git-nachweise-zu-portfolio-c"></a>

| Aufgabe | Mein Beitrag | Nachweise |
| --- | --- | --- |
| UI-Entwurf | Aus den gemeinsam gesammelten Funktionen zeichnete ich die [Screens in Goodnotes](../assets/pdf/Full%20Stack_ScreensV1%20.pdf). Login und Registrierung stimmte ich mit Florian ab, die Projektseiten mit Jassin. | [`1bd24bc`](https://github.com/zaole05-stack/Project-SkillBridge/commit/1bd24bc) |
| Gemeinsames Layout | Ich legte Farben, Nunito für Überschriften und Inter für Fließtext fest und arbeitete an `base.html` und `layoutApp.html`. | [`28a5ae9`](https://github.com/zaole05-stack/Project-SkillBridge/commit/28a5ae9) [`f4b2b7d`](https://github.com/zaole05-stack/Project-SkillBridge/commit/f4b2b7d) · KI [01](#ai-01), [02](#ai-02), [03](#ai-03), [04](#ai-04) |
| Navigation (P4) | Ich setzte die Sidebar mit dauerhaft sichtbaren Beschriftungen um und verlinkte das Logo mit dem Dashboard. | [`0705277`](https://github.com/zaole05-stack/Project-SkillBridge/commit/0705277) [`810bc3f`](https://github.com/zaole05-stack/Project-SkillBridge/commit/810bc3f) |
| Dashboard (P5) | Ich setzte die Schnellzugriffe und die Anzeige der letzten Bewerbungen bzw. eigenen Ausschreibungen um. Dabei nutzte ich Projektabfragen von Jassin. Ole ergänzte den Chatbereich. | [`9d329cf`](https://github.com/zaole05-stack/Project-SkillBridge/commit/9d329cf) [`f61c630`](https://github.com/zaole05-stack/Project-SkillBridge/commit/f61c630) [`ba7c30a`](https://github.com/zaole05-stack/Project-SkillBridge/commit/ba7c30a) · KI [11](#ai-11), [13](#ai-13) |
| Einstellungen | Ich setzte den Theme-Wechsel und die Links zu Datenschutz und Impressum um. Ole übernahm die API-Schlüssel. | [`f10210e`](https://github.com/zaole05-stack/Project-SkillBridge/commit/f10210e) [`b10c31f`](https://github.com/zaole05-stack/Project-SkillBridge/commit/b10c31f) |
| Design und Code | Ich dokumentierte die [Designregeln](../design-decisions/design_rules.md) und [Coderegeln](../design-decisions/code_rules) und glich Bezeichner in Flask und Jinja ab. | [`b3a1346`](https://github.com/zaole05-stack/Project-SkillBridge/commit/b3a1346) [`932614d`](https://github.com/zaole05-stack/Project-SkillBridge/commit/932614d) [`d1fbf42`](https://github.com/zaole05-stack/Project-SkillBridge/commit/d1fbf42) · KI [16](#ai-16), [17](#ai-17) |

### Vom ersten Entwurf zur gemeinsamen Oberfläche

Aus der gemeinsamen Sammlung am Whiteboard leitete ich die Wege vom Dashboard zur Suche, zur Bewerbung und zur Projektverwaltung ab. Die jeweilige Rolle bestimmt, welche Inhalte im Dashboard erscheinen. Der Rahmen bleibt für beide Rollen gleich. Dashboard und Projektdetailseite erben von `layoutApp.html`, sodass die Sidebar beim Seitenwechsel an derselben Stelle bleibt. Für Karten und Sidebar haben wir die Bootstrap-Klasse `rounded-4` festgelegt. Farben stehen zentral in `styles.css`, die lokalen Schriftarten werden über `fonts.css` eingebunden. Damit können Teammitglieder eine neue Seite auf Grundlage der bestehenden Gestaltung aufbauen.

### Navigation und Einstellungen

Beim Wechsel von der Suche in die Projektdetails bleibt das gemeinsame Menü sichtbar. Über das Logo gelangen beide Rollen zurück zu ihrer jeweiligen Dashboard-Ansicht. Nach der Abstimmung mit Florian stellte ich die Sidebar auf Bootstrap um ([`b973215`](https://github.com/zaole05-stack/Project-SkillBridge/commit/b973215), [`6350d97`](https://github.com/zaole05-stack/Project-SkillBridge/commit/6350d97)). So konnte ich beim Anordnen der Symbole und Texte dieselben Klassen für Abstände und Ausrichtung wie auf den übrigen Seiten verwenden.

In den Einstellungen wählt der Nutzer das Theme aus. Die Darstellung habe ich im Basistemplate angebunden, damit die Auswahl auch beim Wechsel auf eine andere Seite gilt. Außerdem korrigierte ich die Verlinkungen zu Datenschutz und Impressum ([`d2c27ee`](https://github.com/zaole05-stack/Project-SkillBridge/commit/d2c27ee), [`6c2fe2d`](https://github.com/zaole05-stack/Project-SkillBridge/commit/6c2fe2d)).

### Formulare und Rückmeldungen

Bei der Suche und der Bewerbung habe ich die Rückmeldungen auf den jeweils nächsten Schritt abgestimmt. Eine leere Trefferliste bedeutet zum Beispiel, dass die gewählte Kombination keine Ergebnisse liefert. Wer in Hamburg nach HTML sucht, kann den Skill über den Chip entfernen und mit derselben Stadt weitersuchen.

Beim Bewerben unterscheide ich zwischen einem fehlenden Anschreiben und einer bereits eingereichten Bewerbung. Im ersten Fall kann der Freelancer die Eingabe direkt im Formular ergänzen. Im zweiten Fall ersetzt ein Hinweis das Formular. Wer später über die Suche zur selben Ausschreibung zurückkehrt, erkennt so auf der Detailseite, dass die Bewerbung bereits vorliegt. Das Dashboard bietet zusätzlich einen projektübergreifenden Überblick.

### Maintain UI Terminology

Die Oberfläche ist deutschsprachig, für den Quellcode vereinbarten wir englische Bezeichner. Ein **Projekt** kann jeden Bearbeitungsstatus haben. Als **Ausschreibung** bezeichne ich ein offenes Projekt. In der Suche unterscheide ich **Skill suchen** zur Auswahl eines Katalogeintrags und **Filtern** zum Aktualisieren der Treffer. Der Zähler „Skills (0 von 3 ausgewählt)“ macht die Grenze vor der Eingabe sichtbar.

Bei den Buttons habe ich die nächste Aktion benannt, etwa **Projekt erstellen**, **Projekte verwalten** oder **Profil bearbeiten**. Die Begriffe im Chat hatten wir vorab nicht gemeinsam definiert. Im fertigen Ablauf führt **Postfach öffnen** zur Übersicht, ein **Chat** bezeichnet eine Unterhaltung und eine **Nachricht** einen einzelnen Beitrag darin.

### Design + Code Coherence

#### Aufteilung zwischen Template, Route und Datenbank

Für die gemeinsame Seitenstruktur haben wir Jinja und Bootstrap verwendet. In meinen Templates hängen die sichtbaren Aktionen von den Werten ab, die Flask übergibt. Die Route prüft bei der Verarbeitung einer Anfrage erneut, ob die Rolle zur Aktion berechtigt ist. So kann ich zum Beispiel die Darstellung des Bewerbungsbuttons ändern, ohne die Regeln für das Speichern einer Bewerbung anzupassen.

Die Datenbankabfragen habe ich in den jeweiligen Logikmodulen umgesetzt. Für die Projektsuche baut `filter_projects()` in `project_logic.py` die SQL-Bedingungen aus den ausgewählten Filtern auf. Die Funktionen für die Bewerbung liegen in `application_logic.py`. Wir verwenden für SQLite direkte, parametrisierte Abfragen ohne SQLAlchemy.

#### Gemeinsame Konventionen für Formulare und Bezeichner

Florian hatte für Login und Registrierung die manuelle Formularprüfung gewählt. Da diese Absprache zunächst unklar war, nahm ich WTForms in die Abhängigkeiten auf. Nach der Abstimmung stellte ich die Bewerbung auf `request.form` um und entfernte WTForms auch aus dem Chat-Routing und dem zugehörigen Template ([`24311b3`](https://github.com/zaole05-stack/Project-SkillBridge/commit/24311b3), [`01eb228`](https://github.com/zaole05-stack/Project-SkillBridge/commit/01eb228), [`50c4e57`](https://github.com/zaole05-stack/Project-SkillBridge/commit/50c4e57)). Dabei entfiel die bisherige CSRF-Token-Prüfung im Bewerbungsformular. Die Prüfung des Anschreibens validiert den Inhalt der Eingabe und ersetzt keine CSRF-Prüfung.

Ein weiteres Problem zeigte sich im Dashboard. Die Route übergab die Rolle mit `is_company`, während das Template noch `ist_firma` auswertete. Dadurch sah ein Unternehmen die Überschrift für Freelancer. Ich habe die Bezeichner in Route und Template aufeinander abgestimmt. Das Beispiel zeigt, warum bei einer Umbenennung auch die Bedingungen im Template geprüft werden müssen.

Die Gestaltungs- und Coderegeln besprachen wir zuerst mündlich und teilten sie anschließend in unserer WhatsApp-Gruppe. Später hielt ich sie im Repository fest. Bei Abweichungen sprach ich die jeweiligen Teammitglieder an oder passte einzelne Stellen selbst an.

#### Zusammenarbeit mit Git

Nach Pulls und Merges startete ich die Anwendung lokal und prüfte die betroffenen Seiten. Bei Fehlern verglich ich die Flask-Ausgabe im Terminal mit dem sichtbaren Ergebnis. Gerade beim Dashboard war dieser zweite Schritt wichtig. Die Seite ließ sich aufrufen, obwohl die falsche Überschrift erschien. Für die Prüfung der Rollenlogik musste ich deshalb die Inhalte für ein Unternehmen und einen Freelancer vergleichen.

## Additional Project Contributions

- **Skillkatalog (P9).** Ich entwarf die fachliche Gruppierung und integrierte die Beispieldaten. ChatGPT arbeitete anhand meiner Vorgaben 16 Gruppen mit 400 Skills und einen SQL-Entwurf aus ([`e309d66`](https://github.com/zaole05-stack/Project-SkillBridge/commit/e309d66), KI [08](#ai-08), [09](#ai-09), [10](#ai-10)).
- **Datenmodell und Import.** Ich skizzierte erste Anforderungen an Rollen, Projekte und Bewerbungen. Florian implementierte das initiale Schema. Ole erstellte zusätzliche CSV-Daten und die Importfunktion. Ich korrigierte einen Dateipfad, durch den neue Unternehmen und Projekte fehlten ([`9b7d3b4`](https://github.com/zaole05-stack/Project-SkillBridge/commit/9b7d3b4)).

Für die fachliche Gruppierung legte ich unter anderem Frontend, Backend, Datenanalyse und UI/UX fest.

Beim Import meldete `flask init-db` zunächst Erfolg, obwohl die Datenbank nur die vier ursprünglichen Projekte enthielt. Deshalb verglich ich die tatsächlichen Datensätze mit den erwarteten Mengen. Nach der Korrektur zeigte die Abfrage 33 Unternehmen und 304 Projekte. Damit konnte ich nachvollziehen, dass die zusätzlichen 30 Unternehmen und 300 Projekte eingelesen worden waren.

## Arbeitsprotokoll

Recherche der Commit-Nachweise · KI [14](#ai-14)

Die Auswahl folgt den Autorendaten der Git-Historie. Durch einen Laptopwechsel erscheinen meine Beiträge unter `elouanhsg` und `Lior Elouan Hüsgen`. Wir arbeiteten überwiegend in Feature-Branches. Beim Rebase von `feature/sidebar` habe ich einen Konflikt in `styles.css` bearbeitet. Unter Zeitdruck führten wir Pull Requests häufig nach einer eigenen lokalen Prüfung zusammen. Gegenseitige Reviews fanden unregelmäßig statt.

| Zeitraum 2026 | Arbeitsschritt | Commits (Auswahl) |
| --- | --- | --- |
| Oktober | README, Teamvorstellung und Ordnerstruktur bearbeitet | [`fc929d8`](https://github.com/zaole05-stack/Project-SkillBridge/commit/fc929d8) [`f9e59a8`](https://github.com/zaole05-stack/Project-SkillBridge/commit/f9e59a8) [`f33ea48`](https://github.com/zaole05-stack/Project-SkillBridge/commit/f33ea48) |
| 03.–15.11. | Grundlayout, Sidebar und Skillkatalog aufgebaut | [`dd12ff2`](https://github.com/zaole05-stack/Project-SkillBridge/commit/dd12ff2) [`8b9c3ea`](https://github.com/zaole05-stack/Project-SkillBridge/commit/8b9c3ea) [`e309d66`](https://github.com/zaole05-stack/Project-SkillBridge/commit/e309d66) |
| 21.–30.11. | Stadtvorschläge, Skillfilter und beide Ergebnisansichten umgesetzt | [`bb0f3d6`](https://github.com/zaole05-stack/Project-SkillBridge/commit/bb0f3d6) [`16d9db0`](https://github.com/zaole05-stack/Project-SkillBridge/commit/16d9db0) [`ab2fc46`](https://github.com/zaole05-stack/Project-SkillBridge/commit/ab2fc46) |
| 02.–05.12. | Schnellzugriff zur Projekterstellung ergänzt, Dashboard-Inhalte nach Rollen getrennt und Projektdetails über die Projekt-ID angebunden | [`9d329cf`](https://github.com/zaole05-stack/Project-SkillBridge/commit/9d329cf) [`c8c4b7d`](https://github.com/zaole05-stack/Project-SkillBridge/commit/c8c4b7d) [`6609436`](https://github.com/zaole05-stack/Project-SkillBridge/commit/6609436) |
| 05.–06.12. | Sidebar auf Bootstrap umgestellt, Logo verlinkt, Designregeln festgehalten und Links in den Einstellungen korrigiert | [`6350d97`](https://github.com/zaole05-stack/Project-SkillBridge/commit/6350d97) [`810bc3f`](https://github.com/zaole05-stack/Project-SkillBridge/commit/810bc3f) [`b3a1346`](https://github.com/zaole05-stack/Project-SkillBridge/commit/b3a1346) [`7140505`](https://github.com/zaole05-stack/Project-SkillBridge/commit/7140505) |
| 07.–08.12. | Bewerbungsformular integriert und die Verarbeitung auf `request.form` umgestellt | [`239e423`](https://github.com/zaole05-stack/Project-SkillBridge/commit/239e423) [`01eb228`](https://github.com/zaole05-stack/Project-SkillBridge/commit/01eb228) |
| 09.–11.12. | Dashboard-Kacheln überarbeitet und den Dateipfad für die zusätzlichen Beispieldaten korrigiert | [`f61c630`](https://github.com/zaole05-stack/Project-SkillBridge/commit/f61c630) [`ba7c30a`](https://github.com/zaole05-stack/Project-SkillBridge/commit/ba7c30a) [`9b7d3b4`](https://github.com/zaole05-stack/Project-SkillBridge/commit/9b7d3b4) |
| 12.–13.12. | Coderegeln dokumentiert, Bezeichner für die Bewerbung angeglichen und weitere WTForms-Aufrufe im Chat entfernt | [`9ebbf24`](https://github.com/zaole05-stack/Project-SkillBridge/commit/9ebbf24) [`d1fbf42`](https://github.com/zaole05-stack/Project-SkillBridge/commit/d1fbf42) [`50c4e57`](https://github.com/zaole05-stack/Project-SkillBridge/commit/50c4e57) |

## Design Decisions that I led

### [Welche Suchkriterien gehören in die erste Version?](../design-decisions/dd_suchkriterien.md)

Die [ersten Entwürfe](../assets/pdf/Full%20Stack_ScreensV1%20.pdf) zeigen auf den Seiten 4 und 5 jeweils eine Suchleiste. Bei Freitext wie „Entwicklung“ bleibt offen, ob die Suche den Projekttitel, die Beschreibung oder die Berufsbezeichnung berücksichtigt. Den Budgetregler entfernte ich, weil er die Treffer noch nicht beeinflusste und sich ein Festpreis ohne Aufwandsschätzung kaum mit einem Stundensatz vergleichen lässt. Ich entschied mich für eine Stadt und bis zu drei sichtbare Skills. Jeder weitere Skill schränkt die Treffer ein.

### [Wie bleiben Navigation und Abmeldung erreichbar?](../design-decisions/dd_sidebar.md)

Neben einem horizontalen Menü betrachtete ich eine schmale Symbolleiste mit Beschriftungen bei Hover. Für die [ausgeklappte Sidebar](../assets/images/ui/sidebar.png) nahm ich weniger Platz für die Dashboard-Kacheln in Kauf, damit die Menüpunkte jederzeit lesbar bleiben. Das Team entschied gemeinsam, „Abmelden“ direkt unter „Profil“ zu platzieren. So bleibt die Aktion erreichbar und liegt abseits der häufig genutzten Menüpunkte.

### [Was zeigt das Dashboard nach dem Login?](../design-decisions/dd_dashboard.md)

Aus meiner ersten Idee einer Willkommensseite mit Schnellzugriffen entwickelte ich gemeinsam mit dem Team die Inhalte für beide Rollen. Die endgültige Anordnung legte ich fest. [Freelancer](../assets/images/ui/dashboard_freelancer.png) sehen unter den letzten Bewerbungen zwei Kacheln für Projektsuche und Profil. Für [Unternehmen](../assets/images/ui/dashboard_company.png) fasste ich diese Fläche zu „Neues Projekt“ zusammen. „Projekte verwalten“ ordnete ich direkt den Ausschreibungen zu.

### [Gemeinsame Entscheidung zum Skillkatalog](../design-decisions/dd_skillkatalog.md)

Freie Eingaben hätten neue Fähigkeiten sofort zugelassen. Bei „JS“ und „JavaScript“ könnte ein direkter Textvergleich aber dieselbe Fähigkeit übersehen. Wir entschieden uns für den gemeinsamen Katalog und nahmen dafür die Pflege neuer Einträge in Kauf.

## Reflexion

Am meisten habe ich beim Entfernen eines Skills gelernt. Damit die Stadt ausgewählt bleibt, müssen das Jinja-Formular, die GET-Parameter und die SQL-Abfrage zusammenpassen. Heute kann ich bei meiner Arbeit im IT-Unternehmen besser einschätzen, welche Änderungen hinter einer kleinen Anpassung der Oberfläche stehen.

Bei der Umstellung von WTForms musste ich mehrere bereits integrierte Stellen ändern. Im nächsten Projekt würde ich technische Entscheidungen vor der ersten gemeinsamen Umsetzung festhalten und sie beim Review eines Pull Requests überprüfen.

Für meine Arbeit als Werkstudent nehme ich vor allem eine Frage mit, die ich bei Änderungswünschen früher stellen würde. „Welche Auswahl soll nach dem nächsten Klick noch vorhanden sein?“ Bei der Suche entscheidet die Antwort darüber, welche Daten das Formular erneut übermitteln muss und welche Bedingungen in der nächsten Abfrage gelten. Solche konkreten Abläufe helfen mir, eine Anforderung mit der IT-Abteilung genauer zu besprechen.

Bei der Abstimmung der Sidebar habe ich außerdem gelernt, wie hilfreich ein konkreter Entwurf für eine Teamentscheidung ist. An der Skizze konnten wir gemeinsam abwägen, wie viel Platz die Beschriftungen beanspruchen und wie sich unbekannte Symbole auf die Bedienung auswirken.

[Bewertung und KI-Richtlinie der HWR](https://hwrberlin.github.io/fswd/assessment.html) · [Vorlage für Designentscheidungen](https://hwrberlin.github.io/fswd/design-decisions.html)

## AI Directory

Die Nummern im Haupttext verweisen auf die folgenden Einträge. Die Tabelle ist nach dem Datum der Nutzung geordnet.

| Nr. | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :-- | :-- | :-- | :-- |
| 01 | <a name="ai-01"></a>[ChatGPT](https://chatgpt.com), 05.11.2026 | Globale Farben und Schriftgrößen für SkillBridge festlegen und Nunito für Überschriften sowie Inter für Fließtext einbinden. | Codebeispiele für `static/css/styles.css`, lokale Schriftdateien unter `static/fonts/` und den Stylesheet-Link in `templates/base.html`. `templates/login.html` diente als Beispiel für die Jinja-Vererbung. | Ich fragte sinngemäß „Wie setze ich die Farbpalette aus dem Bild nach der HWR-Vorlage für HTML und CSS um? Wo gehören die globalen Stile hin, und wie binde ich Nunito und Inter aus meiner ZIP ein?“ ChatGPT zog das Kurskapitel zum Branch `html+css` heran und lieferte Beispielcode für die sechs Farben der Palette „Deep Petrol“ in `:root`, ihre Verwendung mit `var()` und Schriftgrößen in `rem`. Für die Fonts zeigte es zunächst einen Google-Fonts-Link und anschließend die lokale Einbindung der entpackten TTF-Dateien mit `@font-face` in `styles.css`. Die Farbwerte definierte ich in `static/css/styles.css`. Die lokalen Schriftarten band ich über `static/css/fonts.css` ein. |
| 02 | <a name="ai-02"></a>[ChatGPT](https://chatgpt.com), 07.11.2026 | Die Funktion von Jinja2 anhand der Modulvorgaben verstehen und auf SkillBridge übertragen. | Kick-off-PDF, insbesondere Folien 6 und 8. Lernbeispiele für eine Flask-Route, `templates/main.html` und `templates/projekte.html`. | „Lies die PDF und erkläre mir, wie Jinja2 funktioniert und wie ich es in meinem Projekt nutzen werde.“ ChatGPT wertete die PDF aus und zog die HWR-Kursmaterialien sowie die Flask- und Jinja-Dokumentation heran. An einer Projektliste mit Beispieldaten zeigte es, wie `render_template()` Daten übergibt und wie eine Vorlage diese mit einer Schleife und einer Bedingung darstellt. |
| 03 | <a name="ai-03"></a>[ChatGPT](https://chatgpt.com), 07.11.2026 | Die Titelzeile des Basistemplates verstehen. | `<title>{% block title %}SkillBridge{% endblock %}</title>` im Basistemplate. | „Warum sieht die Titelzeile genau so aus?“ ChatGPT erklärte die Funktion des HTML-Elements `<title>`, des Jinja-Blocks `title` und des Standardwerts `SkillBridge`. Ein Beispiel zeigte, wie eine Unterseite den Titel im Browser-Tab überschreibt. |
| 04 | <a name="ai-04"></a>[ChatGPT](https://chatgpt.com), 07.11.2026 | Codebeispiel für ein gemeinsames Basistemplate mit Jinja2-Vererbung erstellen lassen. | Beispielcode für `templates/base.html`, `templates/index.html` und die Flask-Route `index()`. Verknüpfung mit `static/css/styles.css`. | „Ich nutze Inheritance. Zeige mir, was für meine `base.html` notwendig ist, und erstelle ein entsprechendes Codebeispiel.“ ChatGPT generierte ein vollständiges Basistemplate mit Header, Navigation, Footer und den Blöcken `title`, `content` und `extra_css`. Zusätzlich lieferte es eine erbende Startseite und die zugehörige Beispielroute. |
| 05 | <a name="ai-05"></a>[ChatGPT](https://chatgpt.com), 07.11.2026 | Den Terminalbefehl für den Zugriff auf die „Webversion“ erfragen. | Lokaler Start der Flask-Anwendung. | „Mit welchem Befehl kann ich auf die Webversion zugreifen?“ ChatGPT deutete die Frage zunächst als lokale Vorschau und nannte `python -m flask --app app run --debug` sowie die Browseradresse `http://127.0.0.1:5000`. Anschließend präzisierte ich, dass ich Git meinte. |
| 06 | <a name="ai-06"></a>[ChatGPT](https://chatgpt.com), 14.11.2026 | Unterstützung bei der Strukturierung und Formatierung meiner persönlichen Contributor-Dokumentation. | Contributor.md – Profil, Meta-Goals, Projektbeiträge und AI Directory | Ich stellte meine persönlichen Informationen, die vorgesehene Gliederung und ein Markdown-Beispiel als Orientierung bereit. ChatGPT unterstützte mich bei der Formatierung von Überschriften, Tabellen, Aufzählungen und Verlinkungen sowie bei der sprachlichen Ausarbeitung meiner Projektbeiträge. Dabei wurden auch frühere Projektgespräche berücksichtigt und eine erste Markdown-Datei mit Werkzeugunterstützung erstellt. |
| 07 | <a name="ai-07"></a>[ChatGPT](https://chatgpt.com), 14.11.2026 | Persönliche Angaben ergänzen und Lernziele sprachlich überarbeiten. | Profil, allgemeine Informationen, Meta-Goals und Portfolio-Zuordnung | Ich stellte meine persönlichen Daten, die Portfolio-Zuordnung, die Zielnote und zwei selbst formulierte Lernziele bereit. ChatGPT überarbeitete die Formulierungen und trug die Angaben in die Markdown-Datei ein. |
| 08 | <a name="ai-08"></a>[ChatGPT](https://chatgpt.com), 15.11.2026 | Geeignete Skillgruppen für Freelancerprofile und die Anforderungen von Unternehmensprojekten festlegen. | Fachliches Konzept der Skillgruppen für SkillBridge; Grundlage für die Tabelle `skill_group`. | Ich schlug unter anderem Frontend, Backend, IT-Sicherheit, Cloud, Mobile Entwicklung, Datenanalyse, KI, UI/UX und Projektmanagement vor. ChatGPT überarbeitete die Gruppierung und ergänzte beispielsweise Datenbanken, Data Engineering, Softwaretests, Systemintegration und Anforderungsanalyse. Daraus entstanden 16 Skillgruppen. |
| 09 | <a name="ai-09"></a>[ChatGPT](https://chatgpt.com), 15.11.2026 | Einen gemeinsamen Skillkatalog erstellen, aus dem Freelancer ihre Kenntnisse und Unternehmen ihre Projektanforderungen auswählen können. | Dateien `SkillBridge-Skillkatalog-400.md` und `SkillBridge-Skillkatalog-400.json`; inhaltliche Grundlage für die Tabelle `skill`. | Ich verlangte mindestens 300 konkrete Skills passend zu den zuvor festgelegten Gruppen. ChatGPT erstellte 400 Skills mit Beschreibungen, eindeutigen IDs und Schlüsseln. Auf meine anschließende Vorgabe wurden alternative Schreibweisen und zusätzliche Gruppenzuordnungen entfernt. Die überarbeitete Fassung enthält genau eine Gruppe pro Skill und jeweils 25 Skills pro Gruppe. Anzahl, eindeutige Einträge und gültige Gruppenzuordnungen wurden programmatisch geprüft. |
| 10 | <a name="ai-10"></a>[ChatGPT](https://chatgpt.com), 15.11.2026 | SQL-Code zum Eintragen der Skillgruppen und Skills erstellen und dessen Ausführbarkeit prüfen. | Datei `SkillBridge-Skills-Import.sql`; INSERT-Anweisungen für `skill_group (id, name)` und `skill (id, name, group_id)`. | Ich stellte beispielhafte INSERT-Anweisungen bereit und bat um entsprechenden Code für den vollständigen Katalog. ChatGPT erzeugte eine SQL-Datei mit 16 Skillgruppen und 400 Skills sowie den passenden Fremdschlüsselzuordnungen. Der Import wurde in einer separaten SQLite-Testdatenbank ausgeführt und auf vollständige Datensätze, jeweils 25 Skills pro Gruppe und gültige Fremdschlüssel geprüft. Die Datei setzt bereits angelegte, leere Zieltabellen voraus. Die spätere Integration der Skillgruppen und Skills in die Beispieldaten ist im [Commit e309d66](https://github.com/zaole05-stack/Project-SkillBridge/commit/e309d66) dokumentiert. |
| 11 | <a name="ai-11"></a>[ChatGPT](https://chatgpt.com), 02.12.2026 | Einen Schnellzugriff zum Erstellen eines Projekts in das SkillBridge-Dashboard einbauen und die Verlinkung mit Flask und Jinja verstehen. | HTML- und Jinja-Codebeispiel für den Schnellzugriff „Projekt erstellen“ in der vorhandenen Bootstrap-Karte. | Ich schlug vor, für den Schnellzugriff ein `div` für „Projekt erstellen“ anzulegen und darin einen Button mit einem Jinja-Ausdruck einzufügen. Anschließend zeigte ich meine vorhandene Bootstrap-Karte. ChatGPT griff meinen Vorschlag auf, setzte einen als Button gestalteten Link in den vorhandenen `card-body` ein und erklärte, wie Flask über `url_for('project_new')` den Pfad zum Projektformular liefert und Jinja ihn in das `href` einsetzt. |
| 12 | <a name="ai-12"></a>[ChatGPT](https://chatgpt.com), 07.–08.12.2026 | Unterstützung bei der Konzeption der Bewerbungsfunktion und der Validierung von Benutzereingaben. | `app.py`, `application_logic.py`, `templates/project_detail.html`, Datenbanktabelle `application` | Ich erläuterte meine Ideen zum Ablauf des Bewerbungsprozesses und fragte nach möglichen Strukturen für die technische Umsetzung. ChatGPT erklärte mir, wie sich die einzelnen Aufgaben auf das Jinja-Template, die Flask-Route und die Datenbanklogik verteilen lassen. Für die Validierung des Anschreibens, die Überprüfung des Projektstatus und die Vermeidung mehrfacher Bewerbungen erhielt ich ergänzende Codebeispiele. |
| 13 | <a name="ai-13"></a>[ChatGPT](https://chatgpt.com), 11.12.2026 | Schwächen des bestehenden Dashboard-Designs identifizieren und Möglichkeiten zur Verbesserung der Benutzeroberfläche nachvollziehen. | Codebeispiele für `templates/dashboard.html`, insbesondere Bootstrap-Klassen, Panelgrößen, Abstände und Buttons. | Ich stellte meinen bestehenden Dashboard-Code bereit und beschrieb die aus meiner Sicht vorhandenen Schwächen hinsichtlich der Flächennutzung, Panelgrößen, Abstände und uneinheitlichen Buttons. Außerdem schlug ich vor, die Schnellzugriffe durch kurze Beschreibungstexte zu ergänzen. Ich fragte, an welchen Stellen des Codes und mit welchen Bootstrap-Klassen beziehungsweise CSS-Eigenschaften ich diese Anpassungen vornehmen kann. ChatGPT erklärte die entsprechenden Gestaltungsmöglichkeiten und lieferte Codebeispiele bis hin zu einer vollständigen beispielhaften Überarbeitung des Templates. |
| 14 | <a name="ai-14"></a>[GitHub Copilot](https://github.com/features/copilot), 13.12.2026 | Gezielte Suche nach Git-Commits zur Dokumentation meiner persönlichen Projektbeiträge. | Contributor.md – Commit-Nachweise unter Vertical Feature Ownership und Portfolio Ownership. | Ich fragte GitHub Copilot gezielt nach bestehenden Commits, die bestimmten Features, Funktionen oder Änderungen zugeordnet werden können. Dazu gehörten unter anderem die Suchfunktion, der Bewerbungsprozess, das Dashboard, die Sidebar sowie Design- und Codekonventionen. Die ermittelten Commit-IDs nutzte ich zur Zuordnung und Verlinkung meiner Beiträge innerhalb der Contributor-Dokumentation. |
| 15 | <a name="ai-15"></a>[ChatGPT](https://chatgpt.com), 13.12.2026 | Überprüfung, Strukturierung und Erweiterung meiner persönlichen Contributor-Dokumentation anhand der offiziellen Bewertungskriterien des Moduls. | `docs/contributors/Lior_Elouan_Huesgen.md` – Vertical Feature Ownership, Portfolio Ownership, Design Decisions, Arbeitsprotokoll, Value Proposition, persönliche Reflexion und Git-Nachweise. | Ich stellte meine bestehende Contributor-Datei bereit und bat um einen Abgleich mit den offiziellen HWR-Bewertungskriterien. Anschließend wurden mögliche Verbesserungspunkte schrittweise anhand von Rückfragen bearbeitet. Ich erläuterte meine persönlichen Beiträge, Entscheidungsprozesse, technischen Herausforderungen und die Zusammenarbeit im Team. Zusätzlich stellte ich die Git-Historie, ursprüngliche UI-Entwürfe, aktuelle Screenshots, die Value Proposition und die Repository-Struktur bereit. ChatGPT analysierte die bereitgestellten Materialien, die Modulvorgaben, Commit-Nachweise, formulierte die Abschnitte aus und erstellte eine zusammengeführte Markdown-Datei sowie ein ZIP-Archiv mit den Screenshots.|
| 16 | <a name="ai-16"></a>[ChatGPT](https://chatgpt.com), 13.12.2026 | Ergänzung und Strukturierung der bestehenden Codekonventionen für SkillBridge. | `docs/design-decisions/code_rules` – Entwicklungsrichtlinien, Git-Workflow, Pull Requests, Code Reviews, Fehlerkontrolle und Zusammenarbeit. | Ich stellte meine bereits vorhandenen Coderegeln bereit und formulierte zusätzliche Vorgaben zur Verwendung eigener Branches, zu Ausnahmen für Dokumentationsdateien, zur Durchführung von Code Reviews sowie zur Fehlerkontrolle über das Flask-Terminal. Ich bat ChatGPT, diese Vorgaben sprachlich zu überarbeiten und in die bestehende Markdown-Struktur zu integrieren. ChatGPT ergänzte weitere Vorschläge zur Codequalität, zum Routing, zur Verwaltung von Abhängigkeiten und zur Zusammenarbeit im Team.|
| 17 | <a name="ai-17"></a>[ChatGPT](https://chatgpt.com), 14.12.2026 | Überprüfung und Vereinheitlichung der englischen Benennung im Quellcode. | Python-Dateien, Flask-Routen sowie HTML- und Jinja-Templates. | Ich habe meinen bestehenden Quellcode auf deutschsprachige Variablen, Funktionsnamen und weitere Bezeichner überprüfen lassen. ChatGPT hat entsprechende Stellen identifiziert, englische Alternativen vorgeschlagen und auf mögliche Abhängigkeiten zwischen den Dateien hingewiesen. Die vorgeschlagenen Änderungen habe ich selbst geprüft und umgesetzt. Ziel war die Einhaltung unserer projektweiten Code-Richtlinien und eine einheitliche englische Benennung. |
| 18 | <a name="ai-18"></a>[ChatGPT](https://chatgpt.com) mit [Codex](https://openai.com/codex/), 14.12.2026 | Contributor-Dateien vergleichen und meine Dokumentation überarbeiten. | Haupttext, Reflexion, Commit-Verweise, AI Directory und Markdown-Formatierung | Ich stellte die vier Contributor-Dateien bereit und bat um einen Vergleich und eine kompaktere Version. Codex las die Dateien, wählte Commit-Links aus und erstellte eine gekürzte Fassung. Auf meine Rückmeldungen hin erweiterte Codex die technischen Erklärungen, Prüfschritte und Reflexion, ordnete die KI-Einträge chronologisch und verlinkte sie. Weitere Anfragen betrafen die Formulierung einzelner Einträge, den Abgleich mit den Modulvorgaben und die Suche nach redaktionellen Hinweisen. Für die Endfassung bearbeitete Codex die hochgeladene Markdown-Datei einschließlich Tabellen, Links und Angaben zur KI-Nutzung. Codex glich die vier Entscheidungsdokumente mit dem Haupttext ab und ergänzte Portfolio C, Arbeitsprotokoll und Reflexion. Das Repository blieb unverändert. |
