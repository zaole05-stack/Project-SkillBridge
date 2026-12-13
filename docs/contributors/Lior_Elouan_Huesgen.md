[← Documentation Home](../README.md) · [Contributors](README.md)

# Profil: Hüsgen, Lior Elouan
*Diese Datei wurde mithilfe von KI erstellt.*

> **Arbeitsfassung zur persönlichen Prüfung.** Erstellt mit ChatGPT im Codex/Work-Modus. Die Verwendung für die Abgabe ist mit der Lehrperson zu klären.

**Projekt-Repository** – [zaole05-stack/Project-SkillBridge](https://github.com/zaole05-stack/Project-SkillBridge)

**Anwendung** – SkillBridge

**Stand der Arbeitsfassung** – 13.12.2026

## Allgemeine Informationen

- **Matrikelnummer** – 77206090745
- **GitHub Username** – elouanhsg
- **Portfolio (Aufteilung)** – C
- **Target Grade** – 1.0
- **Teamgröße** – 4

[Features](#vertical-feature-ownership) · [Walkthrough](#walkthrough) · [Portfolio C](#portfolio-ownership) · [Arbeitsprotokoll](#arbeitsprotokoll) · [Designentscheidungen](#design-decisions-that-i-led) · [Reflexion](#reflexion) · [AI Directory](#ai-directory)

## Meta-Goals

- Ich arbeite in einem IT-Unternehmen, bin dort jedoch nicht in der IT-Abteilung tätig. Durch dieses Projekt möchte ich die Entwicklung von Webanwendungen besser verstehen und einen tieferen Einblick in die Arbeit der IT-Abteilung gewinnen. Dieses Wissen möchte ich nutzen, um meine Aufgaben künftig effizienter und effektiver zu bearbeiten.
- Ich möchte üben, Anwendungslogik strukturiert zu entwerfen und anschließend selbstständig in Code umzusetzen. Dadurch möchte ich mein logisches Denken stärken, meine Programmierkenntnisse verbessern und mich auf die Anforderungen des nächsten Semesters vorbereiten.

Am Beispiel der Suche habe ich den Weg von einer Anforderung über ein Jinja-Formular und eine Flask-Route bis zur SQLite-Abfrage nachvollzogen. Beim gemeinsamen Layout habe ich mich damit beschäftigt, wie Grundstile, Templates und einzelne Seiten zusammenwirken.

## Eidesstattliche Erklärung

**[Lior Elouan Hüsgen, Matrikelnr.: 77206090745]**

Ich erkläre an Eides statt:

Diese Arbeit habe ich selbständig und eigenhändig erstellt. Die den benutzten Quellen wörtlich oder inhaltlich entnommenen Stellen habe ich als solche kenntlich gemacht. Diese Erklärung gilt für jeglichen als Projektergebnis eingereichten Inhalt, einschließlich Quellcode, Texte und Illustrationen.

KI-Systeme (z.B. LLM-basierte Werkzeuge) habe ich ausschließlich als Hilfsmittel gemäß der Vorgaben im Modul eingesetzt. Insbesondere habe ich zu keiner Zeit und in keiner Weise agentische Systeme ("Agentic AI") genutzt. Jegliche Nutzung habe ich vollständig und gemäß der geltenden Regeln und Vorgaben an HWR Berlin und Fachbereich 1 dokumentiert.

Mir ist bewusst, dass folgendes als Täuschungsversuch gewertet wird und zu einer Beurteilung der Modulleistung mit "nicht ausreichend" führt:

- Die wörtliche oder nahezu wörtliche Wiedergabe von fremden Inhalten - einschließlich KI-generierte Inhalte - ohne Quellenangabe;
- Die nicht vollständige Offenlegung genutzter KI-Systeme;
- Jegliche Nutzung von Agentic AI.

Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage.

---

## Vertical Feature Ownership

### Relevance to the Value Proposition

Unsere [Design Challenge](../product-discovery/01-design-challenge.md) lautet „Wie können wir IT-Freelancern und KMU helfen, mit weniger Aufwand zueinanderzufinden?“ Mit der rollenabhängigen Suche und der Bewerbung auf ein Projekt habe ich zwei aufeinanderfolgende Schritte dieses Vermittlungsprozesses umgesetzt.

**Freelancer (Supply Side).** Unsere Persona Peter Silie verbringt viel Zeit mit der Akquise. Über die Suche kann er offene Projekte auf eine Stadt und die für ihn wichtigen Skills eingrenzen. Von der Trefferliste gelangt er zu den Projektdetails und kann dort direkt sein Anschreiben einreichen. Seine letzten Bewerbungen findet er anschließend im Dashboard wieder.

**Unternehmen (Demand Side).** Ein KMU, das für ein befristetes Vorhaben Spezialwissen benötigt, kann selbst nach geeigneten Personen suchen. Dieselben Filter beziehen sich in dieser Rolle auf Freelancerprofile. Der gemeinsame Skillkatalog schafft eine einheitliche Grundlage für die Auswahl. Über die Bewerbungsfunktion können Freelancer außerdem von sich aus Interesse an einer Ausschreibung bekunden.

Die [Value Proposition](../01-value-proposition.md) beschreibt darüber hinaus Filter nach Vergütung und Arbeitsmodell. Die von mir umgesetzte Suche unterstützt Stadt und Skills. Die angestrebte Zeitersparnis ergibt sich aus dem kürzeren Weg von der Suche zur Bewerbung. Eine Messung der Zeitersparnis liegt mir nicht vor.

**Grundlagen** – [Personas und Probleme](../product-discovery/02-users-problems.md) · [Lösungselemente](../product-discovery/03-solution-elements.md) · [Product Discovery](../product-discovery/README.md)

### 1. Rollenabhängige Suche

Ich habe die Suche für beide Rollen umgesetzt. Die Projektsuche zeigt ausschließlich offene Projekte. Die angemeldete Rolle entscheidet, ob die Ergebnisliste Projekte oder Freelancer zeigt. Ein Beispiel verdeutlicht den Unterschied zwischen Vorschlag und Filterung. Bei der Eingabe von `Berln` kann die Oberfläche `Berlin` vorschlagen. Erst wenn der Nutzer den Ort übernimmt und filtert, wird der gewählte Stadtname für die Trefferabfrage verwendet.

| Ebene | Mein Beitrag | Nachweis im Projekt |
| --- | --- | --- |
| Oberfläche | Ich habe Eingabefelder für Standort und Skills, Vorschläge, entfernbare Skill-Chips und die Trefferkarten umgesetzt. | `search.html`, `parts/filter.html` |
| Geschäftslogik | In `/search` verarbeite ich GET-Parameter. Die Aktionen `suggest` und `filter` trennen Vorschläge von der eigentlichen Suche. Ich behalte die Auswahl bei, prüfe Skill-IDs und begrenze sie auf drei verschiedene Skills. | `app.py`, Route `/search` |
| Standortvorschläge | Für die Vorschläge verwende ich RapidFuzz mit `WRatio`, einer Mindestpunktzahl von 80 und höchstens drei Vorschlägen. Ole stellte die Städte-CSV bereit. | `location.stadt`, Vorschlagsfunktion |
| Datenabfrage | Für Freelancer frage ich offene Projekte und die zugehörigen Unternehmen ab. Für Unternehmen liefert die Suche passende Freelancerprofile. | `project_logic.py`, `filter_projects()` und Abfrage für Freelancer |

Bei der Projektsuche ergänze ich die SQL-Bedingungen abhängig von der Auswahl. Der Stadtvergleich verwendet `TRIM` und `COLLATE NOCASE`. Für jeden gewählten Skill prüft eine eigene `EXISTS`-Bedingung die Zuordnung in `project_skill`. Die Bedingungen sind mit `AND` verbunden. Wer beispielsweise Python und SQL auswählt, erhält nur Projekte mit beiden Anforderungen. Die Werte werden als SQL-Parameter übergeben.

### 2. Bewerbung auf ein Projekt

Für die Projektdetailansicht habe ich das HTML-/Jinja-Template entworfen. Es zeigt Titel, Unternehmen, Beschreibung und je nach Projekt den Standort oder die Remote-Angabe. Für die allgemeine Detailansicht habe ich außerdem an der Anbindung des Templates und der Übergabe der Projekt-ID gearbeitet (B1). Den Bewerbungsprozess habe ich über alle drei Ebenen umgesetzt.

| Ebene | Mein Beitrag | Nachweis im Projekt |
| --- | --- | --- |
| Oberfläche | Auf der Detailseite können Freelancer das Bewerbungsformular öffnen und ein Anschreiben eingeben. Bei einer vorhandenen Bewerbung erscheint ein entsprechender Hinweis. | `project_detail`, Feld `cover_letter` |
| Geschäftslogik | Ich habe die Verarbeitung der Bewerbung per POST eingebunden. Die Anwendung prüft Rolle, Projektstatus und Anschreiben. Das Anschreiben ist erforderlich und darf höchstens 1.000 Zeichen enthalten. Die Prüfung erfolgt über `request.form` ohne WTForms. | Bewerbungszweig in `project_detail` |
| Datenverarbeitung | Ich prüfe, ob bereits eine Bewerbung vorliegt, und speichere neue Bewerbungen für offene Projekte. Die Kombination aus Freelancer und Projekt identifiziert eine Bewerbung eindeutig. | `has_application()`, `save_application()`, Tabelle `application` |

Die Prüfung vor der Anzeige steuert, ob das Formular sichtbar ist. Beim Speichern greift zusätzlich die Eindeutigkeitsbedingung der Datenbank. Das ist wichtig, wenn ein Formular aus einem älteren Browser-Tab erneut abgeschickt wird. Die Umsetzung des [Datenbankschemas](../02-data-model.md) lag bei anderen Teammitgliedern.

### Walkthrough

Die folgenden Schritte beschreiben die erwarteten Ergebnisse für die ursprünglichen Beispieldaten. Die Anwendung gemäß der Projekt-README starten. Es gibt vier Freelancer- und drei Unternehmenskonten mit dem gemeinsamen Testpasswort `Demo123!`. Die Suche filtert nach Städten. Ein Länderfilter ist nicht vorgesehen.

| Rolle | Testkonto | Stadt und Skill | Erwarteter Treffer |
| --- | --- | --- | --- |
| Freelancer | Anna Weber · `anna.weber@example.com` | Hamburg · React | UX-Redesign eines Online-Shops (Projekt 2) |
| Unternehmen | TechNova GmbH · `kontakt@technova.example` | Hamburg · React | Jonas Richter (Frontend-Entwickler) |

#### A. Ein Projekt finden und sich bewerben

1. Als Anna Weber anmelden und über die Sidebar die Suche öffnen. **Hamburg** als Stadt übernehmen und über **Skill suchen** den Eintrag **React** auswählen.
2. **Filtern** wählen. In der Liste der offenen Projekte sollte „UX-Redesign eines Online-Shops“ von Nordlicht Digital GmbH erscheinen. Den Skill entfernen und kontrollieren, ob Hamburg erhalten bleibt.
3. React erneut auswählen, filtern und die Projektdetails öffnen. Anna hat in den ursprünglichen Beispieldaten noch keine Bewerbung für dieses Projekt. Deshalb ist **Bewerben** verfügbar.
4. Das Formular öffnen und das Anschreiben zunächst leer lassen. Beim Absenden sollte die Pflichtfeldprüfung greifen. Dann ein Anschreiben eingeben und absenden.
5. Die Detailseite erneut öffnen. Der Hinweis auf die vorhandene Bewerbung sollte das Formular ersetzen. Im Dashboard die letzten Bewerbungen prüfen. Bei einer Wiederholung mit demselben Konto ist dieser Zustand zu erwarten.

**Zusatztest mit der Projekt-CSV** – Nach dem CSV-Import nur nach **Köln** filtern. Das offene Projekt „Lagerverwaltungssystem: Backend mit Spring Boot“ (ID 6) sollte erscheinen. Das ebenfalls in Köln angelegte Projekt „Sendungsverfolgung: Mobile App mit Flutter“ (ID 5) hat den Status `in_progress` und sollte fehlen. Die CSV enthält keine Skill-Zuordnungen. Für den kombinierten Filtertest oben sind die Einträge in `project_skill` maßgeblich.

#### B. Als Unternehmen einen Freelancer finden

1. Abmelden und das Konto der TechNova GmbH verwenden.
2. Wieder Hamburg und React auswählen und filtern. Die Trefferliste zeigt diesmal Profile. Jonas Richter ist in Hamburg und hat React (Skill-ID 5) in `freelancer_skill` hinterlegt.
3. Sein Profil öffnen und die Berufsbezeichnung prüfen. Anschließend in der Suche React entfernen und bei unveränderter Stadt HTML auswählen. Von den vier ursprünglichen Profilen erfüllt keines diese Kombination. Die Rückmeldung für eine leere Trefferliste prüfen.

#### C. Gemeinsame Navigation prüfen

1. Über das Logo zum Dashboard wechseln. Als Unternehmen den Schnellzugriff zur Projekterstellung prüfen.
2. In den Einstellungen das Theme wechseln und eine weitere Seite öffnen. Datenschutz und Impressum über die jeweiligen Links aufrufen.
3. Vorhandene Beispielchats können für die Navigation genutzt werden. Die Chatfunktion gehört zum Beitrag anderer Teammitglieder.

### Nachweise für die vertikalen Features

Die folgenden Commits dokumentieren meine Beiträge zur rollenabhängigen Suche und zum Bewerbungsprozess. Die Nachweise sind nach Benutzeroberfläche, Geschäftslogik und Datenverarbeitung unterteilt. Einzelne Commits sind mehreren Bereichen zugeordnet, da sie Änderungen auf verschiedenen Ebenen enthalten.

| Kürzel | Mein Beitrag | GitHub-Commits |
| --- | --- | --- |
| S1 | Sucheingaben, Vorschläge, Chips und beide Ergebnisansichten | [`8c1f69b`](https://github.com/zaole05-stack/Project-SkillBridge/commit/8c1f69b), [`bb0f3d6`](https://github.com/zaole05-stack/Project-SkillBridge/commit/bb0f3d6), [`7b343b9`](https://github.com/zaole05-stack/Project-SkillBridge/commit/7b343b9), [`4b8611c`](https://github.com/zaole05-stack/Project-SkillBridge/commit/4b8611c), [`16d9db0`](https://github.com/zaole05-stack/Project-SkillBridge/commit/16d9db0), [`00e2b2b`](https://github.com/zaole05-stack/Project-SkillBridge/commit/00e2b2b), [`ab2fc46`](https://github.com/zaole05-stack/Project-SkillBridge/commit/ab2fc46) |
| S2 | Verarbeitung in Flask und rollenabhängige Abfragen | [`12b858c`](https://github.com/zaole05-stack/Project-SkillBridge/commit/12b858c), [`18e8ec0`](https://github.com/zaole05-stack/Project-SkillBridge/commit/18e8ec0), [`ede2afe`](https://github.com/zaole05-stack/Project-SkillBridge/commit/ede2afe), [`b9d6fff`](https://github.com/zaole05-stack/Project-SkillBridge/commit/b9d6fff), [`ab2fc46`](https://github.com/zaole05-stack/Project-SkillBridge/commit/ab2fc46), [`b270909`](https://github.com/zaole05-stack/Project-SkillBridge/commit/b270909), [`f414888`](https://github.com/zaole05-stack/Project-SkillBridge/commit/f414888), [`43332a8`](https://github.com/zaole05-stack/Project-SkillBridge/commit/43332a8), [`33b1fc3`](https://github.com/zaole05-stack/Project-SkillBridge/commit/33b1fc3), [`c061060`](https://github.com/zaole05-stack/Project-SkillBridge/commit/c061060) |
| B1 | HTML der Projektdetails und Einbindung des Formulars | [`6609436`](https://github.com/zaole05-stack/Project-SkillBridge/commit/6609436), [`d467c99`](https://github.com/zaole05-stack/Project-SkillBridge/commit/d467c99), [`c68b1f9`](https://github.com/zaole05-stack/Project-SkillBridge/commit/c68b1f9), [`239e423`](https://github.com/zaole05-stack/Project-SkillBridge/commit/239e423) |
| B2 | Validierung, Prüfung und Speicherung der Bewerbung | [`239e423`](https://github.com/zaole05-stack/Project-SkillBridge/commit/239e423), [`01eb228`](https://github.com/zaole05-stack/Project-SkillBridge/commit/01eb228), [`d1fbf42`](https://github.com/zaole05-stack/Project-SkillBridge/commit/d1fbf42) |

## Portfolio Ownership

Ich übernehme in unserem vierköpfigen Team **Portfolio C**. Ich habe das Frontend-Design in Absprache mit meinen Teamkollegen festgelegt. Für die Orientierung ist besonders wichtig, dass die Navigation beim Wechsel zwischen Dashboard, Suche, Detailansicht und Einstellungen erhalten bleibt.

### Vom Feature-Katalog zu gemeinsamen Screens

Wir haben die benötigten Funktionen im Team an einer Tafel gesammelt. Aus diesem Katalog habe ich in Goodnotes die einzelnen Screens gezeichnet. Nach gemeinsamer Rücksprache haben wir sie als Vorlage für die Umsetzung festgelegt. Die ursprünglichen Zeichnungen liegen als [UI-Screens (PDF)](../assets/pdf/Full%20Stack_ScreensV1%20.pdf) im Repository. Die Abläufe für Login und Registrierung habe ich mit Florian Goletz abgestimmt, einzelne Fragen zu den Projektseiten mit Jassin Salem.

Für Freelancer führt der zentrale Weg vom Dashboard über die Suche und die Projektdetails zur Bewerbung. Wer danach zum Dashboard zurückkehrt, kann die Bewerbung dort wiederfinden. Unternehmen können über die gleiche Navigation Freelancer suchen oder über den Schnellzugriff ein Projekt anlegen.

**Entwurfsnachweis** – [`1bd24bc`](https://github.com/zaole05-stack/Project-SkillBridge/commit/1bd24bc) · [Weitere UI-Screens aus der Product Discovery](../product-discovery/material/UI_Screens_Ueberarbeitet.pdf)

### Einheitliche Bedienung und Feedback

Ich habe die Sidebar als festen Bestandteil der internen Seiten vorgegeben und Farben, Schriften sowie Formen mit dem Team abgestimmt. Bei der Suche zeigt der Zähler „Skills (0 von 3 ausgewählt)“ die Auswahlgrenze schon vor der ersten Eingabe. „Skill suchen“ dient zur Auswahl eines Katalogeintrags, „Filtern“ löst die eigentliche Suche aus. Beim Bewerben ist das Anschreiben ein Pflichtfeld. Liegt bereits eine Bewerbung vor, erscheint ein entsprechender Hinweis. Florian Goletz hat die beiden individuellen Fehlerseiten entwickelt.

### Maintain UI Terminology

Wir haben uns für eine deutschsprachige Oberfläche entschieden, weil wir uns an Unternehmen und IT-Freelancer auf dem deutschen Markt richten. Im Quellcode verwenden wir Englisch als gemeinsame Sprache. Damit wollen wir Bezeichner vereinheitlichen und uns auf die berufliche Praxis vorbereiten.

| Begriff | Bedeutung und Verwendung |
| --- | --- |
| Freelancer und Unternehmen | Die beiden Rollen benennen die Zielgruppen der Plattform. |
| Projekt | IT-Vorhaben unabhängig vom Bearbeitungsstatus. |
| Ausschreibung | Für Bewerbungen geöffnetes Projekt mit dem Status `open`. Projekte mit `in_progress` oder `closed` erscheinen nicht in der Projektsuche. |
| Bewerbung | Ein Freelancer bekundet mit einem Anschreiben Interesse an einem konkreten Projekt. |
| Skills | Fähigkeiten im Freelancerprofil oder fachliche Anforderungen eines Projekts. |
| Dashboard | Rollenabhängiger Einstieg nach dem Login. |
| Chat, Nachricht und Postfach | Ein Chat ist eine Konversation, eine Nachricht ein einzelner Beitrag. „Postfach öffnen“ führt zur Übersicht der Konversationen. |

Bei Buttons habe ich die Aktion benannt, etwa „Projekt erstellen“, „Projekte verwalten“ und „Profil bearbeiten“. Ich habe einen Teil der Beschriftungen meiner Teammitglieder geprüft und musste dort nichts ändern. Die Begriffe Chat, Nachricht und Postfach haben wir vorab nicht gemeinsam definiert. Die Tabelle beschreibt ihren Gebrauch in der Anwendung.

### Eigene Beiträge und Arbeitsteilung

| Bereich | Mein Anteil | Abgrenzung und Stand |
| --- | --- | --- |
| Gemeinsames Layout | Ich habe am Aufbau mit `base.html` und `layoutApp.html` gearbeitet und die Gestaltung von Typografie, Karten, Buttons und Abständen festgelegt. | Die Gestaltungsregeln für Karten und Sidebar sehen `rounded-4` vor und sind in den [Designregeln](../design-decisions/design_rules.md) dokumentiert. |
| Sidebar | Ich habe die Sidebar umgesetzt und das Logo mit dem Dashboard verlinkt. | Navigation und Logo-Link funktionieren. Das Aufklappen bei Hover wurde nicht umgesetzt. |
| Dashboard | Ich habe die rollenabhängigen Dashboard-Inhalte und Schnellzugriffe umgesetzt. Freelancer sehen unter anderem ihre letzten Bewerbungen, Unternehmen ihre Ausschreibungen. | Scrollen ist inzwischen möglich. Meine Angaben beziehen sich auf Inhalte und Schnellzugriffe. Der Chat gehört zum Beitrag anderer Teammitglieder. |
| Einstellungen | Ich habe Einstellungen, Theme-Wechsel und die Verlinkung zu Datenschutz und Impressum umgesetzt. | Diese Funktionen sind erreichbar. Der API-Bereich ist ausgenommen. |
| Skillkatalog | Ich habe das Konzept und die fachliche Gruppierung des Katalogs entworfen. | ChatGPT erzeugte auf Basis meiner Vorgaben eine Ausarbeitung mit 16 Gruppen und 400 Skills sowie einen SQL-Entwurf. Siehe AI Directory 08–10. |
| Datenbank | Ich habe in der Design-Thinking-Phase erste Anforderungen an Konten, Rollenprofile, Projekte und Bewerbungen skizziert. | Die Implementierung des Schemas und die Erstellung der neuen Unternehmens- und Projekt-CSV waren keine eigenen Beiträge. Der CSV-Import funktioniert inzwischen. |

### Gemeinsame Design- und Codekonventionen

Ich habe die Vorgaben zunächst mündlich besprochen, dann in unserer WhatsApp-Gruppe geteilt und schließlich im Repository festgehalten. Bei Abweichungen habe ich die betreffenden Teammitglieder angesprochen und einzelne Stellen selbst angepasst.

[Designregeln](../design-decisions/design_rules.md) · [Coderegeln](../design-decisions/code_rules) · [Übersicht der Designentscheidungen](../design-decisions/README.md)

| Bereich | Meine Vorgabe für das Team | Beispiel aus SkillBridge |
| --- | --- | --- |
| Farben und Schriften | Ich habe die Farbpalette sowie Nunito für Überschriften und Inter für Fließtext festgelegt. | Die Farbwerte stehen zentral in `styles.css`. Die Schriftarten werden lokal über `fonts.css` eingebunden. |
| Seitenaufbau | Für die HTML-Seiten habe ich die Verwendung von Jinja-Templates vorgegeben. | Das Dashboard und die Projektdetailansicht erben von `layoutApp.html`. Damit verwenden beide Seiten dieselbe Navigation. |
| Code-Sprache | Ich habe Englisch als einheitliche Sprache für den Quellcode festgelegt. | Im Bewerbungsprozess heißen die Variablen beispielsweise `already_applied`, `is_freelancer` und `cover_letter_text`. Die sichtbaren Hinweise können auf Deutsch bleiben. |
| Formulare | Die von Florian Goletz bei Login und Registrierung getroffene Entscheidung gegen WTForms habe ich in die gemeinsamen Regeln aufgenommen. | Beim Bewerbungsformular lese ich das Anschreiben über `request.form` aus und prüfe in Python, ob es ausgefüllt ist und die maximale Länge einhält. |

**Datenbankzugriff** – Im Projekt verwenden wir kein SQLAlchemy. Bei der Suche arbeite ich direkt mit parametrisierten SQL-Abfragen für SQLite. Mein Beitrag betrifft hier die Abfragelogik. Die technische Umsetzung des Datenbankschemas lag bei anderen Teammitgliedern.

### Design + Code Coherence

#### Zusammenarbeit mit Git

Wir arbeiteten überwiegend in eigenen Feature-Branches und führten die Änderungen über Pull Requests in `main` zusammen. Vereinzelt arbeiteten Teammitglieder versehentlich direkt auf `main`. Unter Zeitdruck haben wir Pull Requests nach einer lokalen Funktionsprüfung häufig selbst zusammengeführt. Gegenseitige Code Reviews fanden unregelmäßig statt.

Nach Pulls und Merges prüfte ich regelmäßig, ob die Anwendung weiterhin lief. Beim Rebase von `feature/sidebar` habe ich einen Konflikt in `styles.css` bearbeitet. Die folgenden Beispiele zeigen, welche Probleme bei der Integration mehrerer Beiträge auftraten.

#### Formularverarbeitung

Florian Goletz entschied beim Login und bei der Registrierung, auf WTForms zu verzichten. Diese Entscheidung war anfangs nicht allen Beteiligten klar. Am 7. Dezember nahm ich WTForms selbst in die Abhängigkeiten auf. Nach der Abstimmung stellte ich die Bewerbung auf `request.form` um. Später entfernte ich weitere WTForms-Verwendungen in `app.py` und im Chat-Routing sowie den Aufruf von `hidden_tag()` im zugehörigen Template. Die Entwicklung des Chats lag bei anderen Teammitgliedern.

Bei der Umstellung entfiel auch die bisherige CSRF-Token-Prüfung im Bewerbungsformular. Die Prüfung des Anschreibens betrifft den Inhalt der Eingabe. Ob ein separater CSRF-Schutz greift, geht aus den vorliegenden Nachweisen nicht hervor.

#### Bezeichner zwischen Flask und Jinja

Deutsche und englische Bezeichner wurden teilweise gemischt. Das führte zu Fehlern beim Aufruf von Seiten und zu fehlenden Inhalten. Bei der Bewerbung stimmte ich die Namen in der Flask-Route und im Jinja-Template aufeinander ab. Auch Verlinkungen in den Einstellungen musste ich korrigieren. Einzelne deutschsprachige Bezeichner sind weiterhin im Projekt vorhanden.

#### Import der Beispieldaten

Nach der Datenbankinitialisierung fehlten die neuen Unternehmen und Projekte trotz einer Erfolgsmeldung. Anhand der Flask-Ausgabe im Terminal fand ich einen Schreibfehler im CSV-Dateipfad und korrigierte ihn. Danach wurden die zusätzlichen Beispieldaten eingelesen. Die CSV-Dateien hatte ein anderes Teammitglied erstellt.

**Nachweise** – P6 für die Einstellungen, P10 und P11 für die Konventionen und Formulare sowie P12 für die Integrationsfehler. Das Arbeitsprotokoll ordnet die Änderungen zeitlich ein.

### Git-Nachweise zu Portfolio C

| Kürzel | Bereich | GitHub-Commits |
| --- | --- | --- |
| P1 | Farben und Schriftarten | [`b3b99cd`](https://github.com/zaole05-stack/Project-SkillBridge/commit/b3b99cd), [`d5d6f1a`](https://github.com/zaole05-stack/Project-SkillBridge/commit/d5d6f1a), [`28a5ae9`](https://github.com/zaole05-stack/Project-SkillBridge/commit/28a5ae9), [`bd0a807`](https://github.com/zaole05-stack/Project-SkillBridge/commit/bd0a807), [`074eb47`](https://github.com/zaole05-stack/Project-SkillBridge/commit/074eb47) |
| P2 | CSS-Grundstruktur | [`dd12ff2`](https://github.com/zaole05-stack/Project-SkillBridge/commit/dd12ff2), [`f4b2b7d`](https://github.com/zaole05-stack/Project-SkillBridge/commit/f4b2b7d) |
| P3 | Basistemplates und Template-Vererbung | [`f4b2b7d`](https://github.com/zaole05-stack/Project-SkillBridge/commit/f4b2b7d), [`8c1eace`](https://github.com/zaole05-stack/Project-SkillBridge/commit/8c1eace), [`f5491eb`](https://github.com/zaole05-stack/Project-SkillBridge/commit/f5491eb) |
| P4 | Sidebar | [`0705277`](https://github.com/zaole05-stack/Project-SkillBridge/commit/0705277), [`8b9c3ea`](https://github.com/zaole05-stack/Project-SkillBridge/commit/8b9c3ea), [`a5854b7`](https://github.com/zaole05-stack/Project-SkillBridge/commit/a5854b7), [`b973215`](https://github.com/zaole05-stack/Project-SkillBridge/commit/b973215), [`6350d97`](https://github.com/zaole05-stack/Project-SkillBridge/commit/6350d97), [`3edc835`](https://github.com/zaole05-stack/Project-SkillBridge/commit/3edc835), [`810bc3f`](https://github.com/zaole05-stack/Project-SkillBridge/commit/810bc3f) |
| P5 | Dashboard | [`9d569c0`](https://github.com/zaole05-stack/Project-SkillBridge/commit/9d569c0), [`e5793f0`](https://github.com/zaole05-stack/Project-SkillBridge/commit/e5793f0), [`9d329cf`](https://github.com/zaole05-stack/Project-SkillBridge/commit/9d329cf), [`c8c4b7d`](https://github.com/zaole05-stack/Project-SkillBridge/commit/c8c4b7d), [`64d2409`](https://github.com/zaole05-stack/Project-SkillBridge/commit/64d2409), [`d827b1c`](https://github.com/zaole05-stack/Project-SkillBridge/commit/d827b1c), [`891aa45`](https://github.com/zaole05-stack/Project-SkillBridge/commit/891aa45), [`810bc3f`](https://github.com/zaole05-stack/Project-SkillBridge/commit/810bc3f), [`f61c630`](https://github.com/zaole05-stack/Project-SkillBridge/commit/f61c630), [`929f61b`](https://github.com/zaole05-stack/Project-SkillBridge/commit/929f61b), [`ba7c30a`](https://github.com/zaole05-stack/Project-SkillBridge/commit/ba7c30a) |
| P6 | Einstellungen | [`f536e1a`](https://github.com/zaole05-stack/Project-SkillBridge/commit/f536e1a), [`d2c27ee`](https://github.com/zaole05-stack/Project-SkillBridge/commit/d2c27ee), [`b10c31f`](https://github.com/zaole05-stack/Project-SkillBridge/commit/b10c31f), [`6c2fe2d`](https://github.com/zaole05-stack/Project-SkillBridge/commit/6c2fe2d), [`7140505`](https://github.com/zaole05-stack/Project-SkillBridge/commit/7140505) |
| P7 | Theme-Wechsel | [`f10210e`](https://github.com/zaole05-stack/Project-SkillBridge/commit/f10210e), [`d2c27ee`](https://github.com/zaole05-stack/Project-SkillBridge/commit/d2c27ee) |
| P8 | Datenschutz und Impressum | [`b10c31f`](https://github.com/zaole05-stack/Project-SkillBridge/commit/b10c31f) |
| P9 | Skillkatalog | [`e309d66`](https://github.com/zaole05-stack/Project-SkillBridge/commit/e309d66) |
| P10 | Design- und Coderegeln | [`b3a1346`](https://github.com/zaole05-stack/Project-SkillBridge/commit/b3a1346), [`9ebbf24`](https://github.com/zaole05-stack/Project-SkillBridge/commit/9ebbf24), [`932614d`](https://github.com/zaole05-stack/Project-SkillBridge/commit/932614d) |
| P11 | Entfernung von WTForms | [`01eb228`](https://github.com/zaole05-stack/Project-SkillBridge/commit/01eb228), [`0b2f336`](https://github.com/zaole05-stack/Project-SkillBridge/commit/0b2f336), [`d1fbf42`](https://github.com/zaole05-stack/Project-SkillBridge/commit/d1fbf42), [`50c4e57`](https://github.com/zaole05-stack/Project-SkillBridge/commit/50c4e57) |
| P12 | Integration und Fehlerbehebungen | [`b270909`](https://github.com/zaole05-stack/Project-SkillBridge/commit/b270909), [`113d4c3`](https://github.com/zaole05-stack/Project-SkillBridge/commit/113d4c3), [`9b7d3b4`](https://github.com/zaole05-stack/Project-SkillBridge/commit/9b7d3b4), [`d1fbf42`](https://github.com/zaole05-stack/Project-SkillBridge/commit/d1fbf42) |

### Arbeitsprotokoll

Die Auswahl folgt den Autorendaten der Git-Historie. Durch einen Laptopwechsel erscheinen meine Beiträge unter `elouanhsg` und `Lior Elouan Hüsgen`. Die Zeiträume geben die Daten der jeweils verlinkten Commits an.

#### Oktober 2026

| Datum | Tätigkeit und Ergebnis | Commits |
| --- | --- | --- |
| 17.10. | README und erste Landingpage bearbeitet | [`fc929d8`](https://github.com/zaole05-stack/Project-SkillBridge/commit/fc929d8), [`882725f`](https://github.com/zaole05-stack/Project-SkillBridge/commit/882725f), [`cdda7ee`](https://github.com/zaole05-stack/Project-SkillBridge/commit/cdda7ee) |
| 23.10. | Teamvorstellung und README im Rahmen des Assignments ergänzt | [`f9e59a8`](https://github.com/zaole05-stack/Project-SkillBridge/commit/f9e59a8), [`6dd14c1`](https://github.com/zaole05-stack/Project-SkillBridge/commit/6dd14c1) |
| 23.10. | Ordner strukturiert und Dateinamen für Windows angepasst | [`f33ea48`](https://github.com/zaole05-stack/Project-SkillBridge/commit/f33ea48), [`a873852`](https://github.com/zaole05-stack/Project-SkillBridge/commit/a873852) |
| 27.10. | Portfolio-Dokumentation ergänzt | [`a201e47`](https://github.com/zaole05-stack/Project-SkillBridge/commit/a201e47) |

#### November 2026

| Datum | Tätigkeit und Ergebnis | Commits |
| --- | --- | --- |
| 03.11. | CSS-Grundstruktur angelegt | [`dd12ff2`](https://github.com/zaole05-stack/Project-SkillBridge/commit/dd12ff2) |
| 05.11. | Nunito und Inter eingebunden und die Farbpalette zentral definiert | [`28a5ae9`](https://github.com/zaole05-stack/Project-SkillBridge/commit/28a5ae9), [`bd0a807`](https://github.com/zaole05-stack/Project-SkillBridge/commit/bd0a807), [`d5d6f1a`](https://github.com/zaole05-stack/Project-SkillBridge/commit/d5d6f1a), [`b3b99cd`](https://github.com/zaole05-stack/Project-SkillBridge/commit/b3b99cd) |
| 07.11. | Basistemplate, Dashboard und Einstellungen angelegt | [`f4b2b7d`](https://github.com/zaole05-stack/Project-SkillBridge/commit/f4b2b7d), [`9d569c0`](https://github.com/zaole05-stack/Project-SkillBridge/commit/9d569c0), [`f536e1a`](https://github.com/zaole05-stack/Project-SkillBridge/commit/f536e1a) |
| 09.11. | UI-Screens in die Dokumentation eingeordnet | [`1bd24bc`](https://github.com/zaole05-stack/Project-SkillBridge/commit/1bd24bc) |
| 09.–10.11. | Sidebar-Stylesheet angelegt und CSS im Anwendungslayout eingebunden | [`0705277`](https://github.com/zaole05-stack/Project-SkillBridge/commit/0705277), [`8c1eace`](https://github.com/zaole05-stack/Project-SkillBridge/commit/8c1eace) |
| 12.–13.11. | Navigation gestaltet und Dashboard mit dem gemeinsamen Layout verbunden | [`8b9c3ea`](https://github.com/zaole05-stack/Project-SkillBridge/commit/8b9c3ea), [`a5854b7`](https://github.com/zaole05-stack/Project-SkillBridge/commit/a5854b7), [`e5793f0`](https://github.com/zaole05-stack/Project-SkillBridge/commit/e5793f0) |
| 15.11. | Skillgruppen und Skills in die SQL-Beispieldaten eingebunden | [`e309d66`](https://github.com/zaole05-stack/Project-SkillBridge/commit/e309d66) |
| 21.11. | Filter-Template erstellt und in die Suche eingebunden | [`8c1f69b`](https://github.com/zaole05-stack/Project-SkillBridge/commit/8c1f69b) |
| 22.–24.11. | Fehlertolerante Standortsuche entwickelt, mit Flask verbunden und kommentiert | [`43332a8`](https://github.com/zaole05-stack/Project-SkillBridge/commit/43332a8), [`12b858c`](https://github.com/zaole05-stack/Project-SkillBridge/commit/12b858c), [`bb0f3d6`](https://github.com/zaole05-stack/Project-SkillBridge/commit/bb0f3d6), [`33b1fc3`](https://github.com/zaole05-stack/Project-SkillBridge/commit/33b1fc3), [`c061060`](https://github.com/zaole05-stack/Project-SkillBridge/commit/c061060) |
| 28.11. | Auswahl der Stadtvorschläge überarbeitet | [`7b343b9`](https://github.com/zaole05-stack/Project-SkillBridge/commit/7b343b9), [`4b8611c`](https://github.com/zaole05-stack/Project-SkillBridge/commit/4b8611c) |
| 29.11. | Skill-Auswahl, Filterroute und Template-Vererbung angepasst | [`16d9db0`](https://github.com/zaole05-stack/Project-SkillBridge/commit/16d9db0), [`18e8ec0`](https://github.com/zaole05-stack/Project-SkillBridge/commit/18e8ec0), [`f5491eb`](https://github.com/zaole05-stack/Project-SkillBridge/commit/f5491eb) |
| 29.11. | Projektabfrage und Trefferliste umgesetzt und Darstellungsfehler behoben | [`ede2afe`](https://github.com/zaole05-stack/Project-SkillBridge/commit/ede2afe), [`00e2b2b`](https://github.com/zaole05-stack/Project-SkillBridge/commit/00e2b2b), [`113d4c3`](https://github.com/zaole05-stack/Project-SkillBridge/commit/113d4c3) |
| 29.11. | Theme-Wechsel in Basistemplate und Einstellungen integriert | [`f10210e`](https://github.com/zaole05-stack/Project-SkillBridge/commit/f10210e), [`d2c27ee`](https://github.com/zaole05-stack/Project-SkillBridge/commit/d2c27ee) |
| 30.11. | Freelancersuche für Unternehmen ergänzt | [`b9d6fff`](https://github.com/zaole05-stack/Project-SkillBridge/commit/b9d6fff), [`ab2fc46`](https://github.com/zaole05-stack/Project-SkillBridge/commit/ab2fc46) |

#### Dezember 2026

| Datum | Tätigkeit und Ergebnis | Commits |
| --- | --- | --- |
| 02.12. | Methodenaufruf in der Freelancersuche korrigiert und Schnellzugriff zur Projekterstellung ergänzt | [`b270909`](https://github.com/zaole05-stack/Project-SkillBridge/commit/b270909), [`9d329cf`](https://github.com/zaole05-stack/Project-SkillBridge/commit/9d329cf) |
| 05.12. | Dashboard an die Nutzerrolle angepasst und Routing korrigiert | [`c8c4b7d`](https://github.com/zaole05-stack/Project-SkillBridge/commit/c8c4b7d), [`64d2409`](https://github.com/zaole05-stack/Project-SkillBridge/commit/64d2409), [`d827b1c`](https://github.com/zaole05-stack/Project-SkillBridge/commit/d827b1c), [`891aa45`](https://github.com/zaole05-stack/Project-SkillBridge/commit/891aa45) |
| 05.12. | Abfrage in der Projektlogik korrigiert und Detailansicht mit Projekt-ID angebunden | [`f414888`](https://github.com/zaole05-stack/Project-SkillBridge/commit/f414888), [`6609436`](https://github.com/zaole05-stack/Project-SkillBridge/commit/6609436), [`d467c99`](https://github.com/zaole05-stack/Project-SkillBridge/commit/d467c99), [`c68b1f9`](https://github.com/zaole05-stack/Project-SkillBridge/commit/c68b1f9) |
| 05.12. | Schriftpfade korrigiert und Sidebar nach Abstimmung mit Florian auf Bootstrap umgestellt | [`074eb47`](https://github.com/zaole05-stack/Project-SkillBridge/commit/074eb47), [`b973215`](https://github.com/zaole05-stack/Project-SkillBridge/commit/b973215), [`6350d97`](https://github.com/zaole05-stack/Project-SkillBridge/commit/6350d97) |
| 05.12. | Icons integriert und Logo mit dem Dashboard verlinkt | [`3edc835`](https://github.com/zaole05-stack/Project-SkillBridge/commit/3edc835), [`810bc3f`](https://github.com/zaole05-stack/Project-SkillBridge/commit/810bc3f) |
| 06.12. | Designregeln dokumentiert | [`b3a1346`](https://github.com/zaole05-stack/Project-SkillBridge/commit/b3a1346) |
| 06.12. | Datenschutz und Impressum eingebunden und Links in den Einstellungen korrigiert | [`b10c31f`](https://github.com/zaole05-stack/Project-SkillBridge/commit/b10c31f), [`6c2fe2d`](https://github.com/zaole05-stack/Project-SkillBridge/commit/6c2fe2d), [`7140505`](https://github.com/zaole05-stack/Project-SkillBridge/commit/7140505) |
| 07.12. | Bewerbung über die Projektdetails ermöglicht und WTForms in die Abhängigkeiten aufgenommen | [`239e423`](https://github.com/zaole05-stack/Project-SkillBridge/commit/239e423), [`24311b3`](https://github.com/zaole05-stack/Project-SkillBridge/commit/24311b3) |
| 08.12. | Abhängigkeiten überarbeitet und Bewerbung auf Formularverarbeitung ohne WTForms umgestellt | [`6c5bfdb`](https://github.com/zaole05-stack/Project-SkillBridge/commit/6c5bfdb), [`01eb228`](https://github.com/zaole05-stack/Project-SkillBridge/commit/01eb228) |
| 09.–10.12. | Inhalte und Farben im Dashboard ergänzt und weitere WTForms-Verwendungen entfernt | [`f61c630`](https://github.com/zaole05-stack/Project-SkillBridge/commit/f61c630), [`929f61b`](https://github.com/zaole05-stack/Project-SkillBridge/commit/929f61b) |
| 11.12. | CSV-Dateipfad korrigiert und das Dashboard visuell überarbeitet | [`9b7d3b4`](https://github.com/zaole05-stack/Project-SkillBridge/commit/9b7d3b4), [`ba7c30a`](https://github.com/zaole05-stack/Project-SkillBridge/commit/ba7c30a) |
| 12.12. | Contributor-Seite und Coderegeln bearbeitet | [`5767aae`](https://github.com/zaole05-stack/Project-SkillBridge/commit/5767aae), [`932614d`](https://github.com/zaole05-stack/Project-SkillBridge/commit/932614d), [`9ebbf24`](https://github.com/zaole05-stack/Project-SkillBridge/commit/9ebbf24) |
| 12.12. | Variablennamen für Bewerbungen abgestimmt und WTForms aus app.py entfernt | [`d1fbf42`](https://github.com/zaole05-stack/Project-SkillBridge/commit/d1fbf42), [`0b2f336`](https://github.com/zaole05-stack/Project-SkillBridge/commit/0b2f336) |
| 13.12. | Chat-Routing und zugehöriges Template von WTForms-Verwendungen bereinigt | [`50c4e57`](https://github.com/zaole05-stack/Project-SkillBridge/commit/50c4e57) |

## Design Decisions that I led

### 01 – Welche Suchkriterien gehören in die erste Version?

#### Meta

- **Status** – Decided
- **Updated** – 13-Dec-2026
- **Decision taken by** – Lior Elouan Hüsgen

#### Problem statement

Freelancer suchen Projekte, Unternehmen suchen Personen. Bei einem gemeinsamen Freitextfeld blieb unklar, ob etwa „Entwicklung“ eine Berufsbezeichnung, einen Projekttitel oder einen Begriff in der Beschreibung treffen sollte. Außerdem lassen sich der Stundensatz eines Freelancers und ein festes Projektbudget ohne Kenntnis des Aufwands kaum vergleichen.

#### Decision

Ich habe mich für eine Stadt und höchstens drei Skills entschieden. Die aktiven Kriterien bleiben als Auswahl überschaubar. Da jedes Projekt alle gewählten Skills erfüllen muss, kann schon ein weiteres Kriterium die Trefferliste stark verkleinern. Die Grenze von drei ist eine Gestaltungsentscheidung. Einen Geschwindigkeitsvorteil habe ich nicht gemessen.

Nach dem Vergleich verschiedener Suchverfahren habe ich RapidFuzz für die Stadtvorschläge gewählt. Ich wollte lernen, wie sich Tippfehler abfangen lassen, ohne die eigentliche Filterung ungenau zu machen. Deshalb kann die Eingabe „Berln“ zu „Berlin“ führen. Erst die übernommene Stadt geht in die Abfrage ein. Den Budgetregler habe ich entfernt, weil seine Bedienung noch keine Treffer veränderte und die Beträge unterschiedliche Bezugsgrößen hatten.

#### Regarded options

| Variante | Vorteil | Nachteil |
| --- | --- | --- |
| Freitext | Flexible Eingabe für beide Rollen | Suchfelder und Gewichtung wären schwer vorhersehbar. |
| Stadt, Skills und Budget | Finanzielle Eingrenzung wäre möglich. | Ein Gesamtbudget lässt sich ohne Aufwandsschätzung nicht in einen Stundensatz umrechnen. |
| Stadt und bis zu drei Skills | Die Auswahl ist sichtbar und lässt sich einzeln ändern. | Weitere Anforderungen müssen Nutzer in den Details prüfen. |

#### Entwurf und Umsetzung

Auf den Seiten 4 und 5 der [ursprünglichen UI-Screens](../assets/pdf/Full%20Stack_ScreensV1%20.pdf) steht jeweils eine einzelne Suchleiste über einer Liste mit Platzhaltern. In der Umsetzung sehen beide Rollen denselben Filter. Die Projektkarten enthalten Titel, Auftraggeber und Beschreibung, gegebenenfalls auch den Ort. Bei Personen zeigen die Karten Name, Berufsbezeichnung und Stadt. Damit lässt sich schon in der Trefferliste einschätzen, welche Details sich zu öffnen lohnen.

| Projektsuche als Freelancer | Freelancersuche als Unternehmen |
| --- | --- |
| ![Projektkarten unter dem Stadt- und Skillfilter](../assets/images/ui/search_freelancer.png) | ![Freelancerprofile unter demselben Filter](../assets/images/ui/search_company.png) |

**Git-Nachweise** – S1 und S2. Der Budgetregler ist in diesen Skizzen nicht abgebildet.

### 02 – Wie bleiben Navigation und Abmeldung erreichbar?

#### Meta

- **Status** – Decided
- **Updated** – 13-Dec-2026
- **Decision taken by** – Lior Elouan Hüsgen für den Entwurf und die Hover-Entscheidung. Über die Abmeldung stimmten Lior Elouan Hüsgen, Björn Ole Zanzig, Florian Maximilian Goletz und Jassin Salem gemeinsam ab.

#### Problem statement

Die Navigation soll zwischen Suche, Dashboard und Einstellungen wiedererkennbar bleiben. Gleichzeitig benötigt das Dashboard Platz für mehrere Kacheln. Bei der Abmeldung mussten wir entscheiden, ob sie zum Profil oder direkt ins Menü gehört.

#### Decision

In der ersten Besprechung konnten wir uns zwischen horizontaler und vertikaler Navigation noch nicht entscheiden. Für meine UI-Screens wählte ich eine Sidebar. Als Vorbild diente mir eine Webanwendung aus meinem Arbeitsumfeld. Der Entwurf überzeugte die anderen Teammitglieder, und wir übernahmen ihn.

Wer die Symbole kennt, kann sich schnell daran orientieren. Wer bei einem Symbol unsicher ist, kann die Beschriftung direkt lesen. Nach Rücksprache mit Florian Goletz entschied ich mich deshalb für dauerhaft sichtbare Texte. Auch die verbleibende Zeit sprach gegen die zusätzliche Hover-Funktion.

Nach unserer Abstimmung platzierte ich „Abmelden“ direkt unter „Profil“ am unteren Ende der Sidebar. Der Abstand zu den häufig verwendeten Menüpunkten soll versehentliche Abmeldungen vermeiden. Das Logo führt zum Dashboard, dem Einstiegspunkt nach dem Login.

#### Regarded options

| Variante | Vorteil | Nachteil |
| --- | --- | --- |
| Horizontale Navigation | Die gesamte Breite bleibt für Inhalte verfügbar. | Sie entsprach weniger dem von mir angestrebten Erscheinungsbild der Webanwendung. |
| Icons mit Text bei Hover | Die Navigation benötigt im Ruhezustand weniger Platz. | Die Namen sind erst nach einer Interaktion sichtbar. |
| Ausgeklappte Sidebar | Die Menüpunkte sind jederzeit lesbar. | Für die Kacheln bleibt weniger Breite. |
| Abmeldung im Profil | Ein Eintrag weniger in der Sidebar | Vor dem Abmelden muss das Profil geöffnet werden. |
| Abmeldung in der Sidebar | Direkter Zugriff von den internen Seiten | Ein zusätzlicher Menüpunkt ist dauerhaft sichtbar. |

#### Entwurf und Umsetzung

Auf Seite 3 der [UI-Screens](../assets/pdf/Full%20Stack_ScreensV1%20.pdf) ist die schmale Symbolleiste mit einem Profilsymbol am unteren Rand zu sehen. In der Umsetzung sind die Menüpunkte beschriftet und die Abmeldung hat einen eigenen Button. Die Hover-Variante wurde besprochen und nie implementiert.

[Aktuelle Sidebar mit Profil und Abmeldung ansehen](../assets/images/ui/sidebar.png) · **Git-Nachweis** P4

### 03 – Was soll das Dashboard nach dem Login zeigen?

#### Meta

- **Status** – Decided
- **Updated** – 13-Dec-2026
- **Decision taken by** – Lior Elouan Hüsgen für die finale Gestaltung. Die inhaltliche Grundlage erarbeitete ich mit Björn Ole Zanzig, Florian Maximilian Goletz und Jassin Salem.

#### Problem statement

Mein erster Entwurf war eine Willkommensseite mit Schnellzugriffen. Unternehmen wollen beispielsweise ein Projekt anlegen. Freelancer möchten passende Projekte finden und ihre letzten Bewerbungen wiedersehen.

#### Decision

Ich habe die Kacheln bereits beim Zeichnen der UI-Screens festgelegt. Die Idee stammt aus meinem beruflichen Umfeld. Die Aufgaben beider Rollen besprachen wir gemeinsam. Ich konkretisierte die Inhalte und legte die endgültige Anordnung fest.

**Übersichten und Aktionen.** Links oben ist Platz für mehrere Bewerbungen oder Ausschreibungen. Der rechte Bereich erstreckt sich über beide Zeilen, weil auch eine Nachrichtenliste mit der Zeit wachsen kann. So sind die beiden Übersichten räumlich von den Schnellzugriffen getrennt.

**Rollenabhängige Schnellzugriffe.** Freelancer suchen regelmäßig neue Projekte und können ihr Profil aktualisieren. Dafür habe ich zwei kleinere Kacheln vorgesehen. Unternehmen können bereits Bewerbungen auf laufende Ausschreibungen erhalten. Eine aktive Suche nach Freelancern ist deshalb nicht immer ihr nächster Schritt. Ich nutzte die gesamte untere Breite der linken Spalte für „Neues Projekt“ und ordnete „Projekte verwalten“ den bestehenden Ausschreibungen zu.

**Gestaltung.** Ich verglich mit einem Farbpalettengenerator mehrere Kombinationen und wählte die Grundtöne für SkillBridge aus. Hellblaue Hintergründe heben die Kacheln vom weißen Seitenhintergrund ab. Ich überarbeitete Abstände und Rundungen und ergänzte kurze Erklärungen, damit Nutzer die Aktion vor dem Klick einschätzen können und der freie Platz innerhalb der Kacheln sinnvoll genutzt wird.

#### Regarded options

| Variante | Vorteil | Nachteil |
| --- | --- | --- |
| Willkommensseite mit Schnellzugriffen | Häufige Aktionen sind sofort erreichbar. | Für einen Überblick über bestehende Vorgänge ist ein Seitenwechsel nötig. |
| Kacheln mit rollenabhängigen Inhalten und Schnellzugriffen | Nutzer sehen ihre letzten Vorgänge und können direkt weiterarbeiten. | Unterschiedlich lange Listen erfordern eine passende Flächenaufteilung. |

#### Entwurf und Umsetzung

Seite 3 der [Goodnotes-Entwürfe](../assets/pdf/Full%20Stack_ScreensV1%20.pdf) zeigt bereits eine Projektübersicht, zwei unbeschriftete Kacheln darunter und eine rechte Spalte für Mitteilungen. Die Freelanceransicht übernimmt diese Aufteilung. Für die Unternehmensansicht habe ich die beiden unteren Kacheln zusammengefasst.

| Freelancer | Unternehmen |
| --- | --- |
| ![Letzte Bewerbungen, Projekte finden und Mein Profil](../assets/images/ui/dashboard_freelancer.png) | ![Meine Ausschreibungen, Projekte verwalten und Neues Projekt](../assets/images/ui/dashboard_company.png) |

Beide Ansichten enthalten rechts „Letzte Nachrichten“ und den Zugriff auf das Postfach. Der Vergleich zeigt den Entwurf und die Umsetzung vom 13.12.2026. Weitere Zwischenstände liegen mir nicht als Screenshots vor.

**Git-Nachweis** – P5.

### Gemeinsame Entscheidung zum Skillkatalog

Ich habe in der Entwurfsphase Fachbereiche wie Frontend, Backend, Datenanalyse und UI/UX vorgeschlagen. Im Team fiel die Entscheidung für gemeinsame Katalogwerte. Freie Eingaben hätten neue Fähigkeiten sofort zugelassen, aber auch unterschiedliche Schreibweisen wie „JS“ und „JavaScript“. Ein gemeinsamer Katalog ermöglicht die Zuordnung über dieselbe ID und muss bei neuen Skills gepflegt werden. Meine Rolle lag im Entwurf des Katalogs. Die Ausarbeitung mit KI ist in den Einträgen 08–10 dokumentiert.

## Reflexion

Ich habe meine beiden Lernziele erreicht. Am meisten habe ich bei der Suche gelernt. Für mich war es die größte technische Herausforderung, die Vorschläge, die gespeicherte Auswahl und die eigentliche Filterung aufeinander abzustimmen. Wenn ich einen Skill entferne, muss beispielsweise die Stadt erhalten bleiben. An diesem Fall habe ich verstanden, wie das Jinja-Formular, die GET-Parameter in Flask und die Bedingungen der SQL-Abfrage zusammenwirken.

Für meine Arbeit im IT-Unternehmen kann ich heute besser einschätzen, welche Änderungen hinter einer scheinbar kleinen Anpassung der Oberfläche stehen. Im Team habe ich außerdem erlebt, wie aufwendig es ist, gemeinsam genutzte Dateien und Regeln abzustimmen. Git und GitHub haben mir geholfen, Änderungen nachzuvollziehen. Beim Lösen von Konflikten und bei der Abstimmung der Screens habe ich besonders gemerkt, wie wertvoll ein verlässliches Team ist.

Bei einem weiteren Projekt würde ich technische Entscheidungen früher schriftlich festhalten. Die unterschiedlichen Ansätze bei der Formularverarbeitung haben mir gezeigt, wie schnell aus einer fehlenden Absprache zusätzliche Arbeit an mehreren Stellen entstehen kann.

---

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
| 07 | ChatGPT, 07.11.2026 | Den Terminalbefehl für den Zugriff auf die „Webversion“ erfragen. | Lokaler Start der Flask-Anwendung. | „Mit welchem Befehl kann ich auf die Webversion zugreifen?“ ChatGPT deutete die Frage zunächst als lokale Vorschau und nannte `python -m flask --app app run --debug` sowie die Browseradresse `http://127.0.0.1:5000`. Anschließend präzisierte ich, dass ich Git meinte. |
| 08 | ChatGPT, 15.11.2026 | Geeignete Skillgruppen für Freelancerprofile und die Anforderungen von Unternehmensprojekten festlegen. | Fachliches Konzept der Skillgruppen für SkillBridge; Grundlage für die Tabelle `skill_group`. | Ich schlug unter anderem Frontend, Backend, IT-Sicherheit, Cloud, Mobile Entwicklung, Datenanalyse, KI, UI/UX und Projektmanagement vor. ChatGPT überarbeitete die Gruppierung und ergänzte beispielsweise Datenbanken, Data Engineering, Softwaretests, Systemintegration und Anforderungsanalyse. Daraus entstanden 16 Skillgruppen. |
| 09 | ChatGPT, 15.11.2026 | Einen gemeinsamen Skillkatalog erstellen, aus dem Freelancer ihre Kenntnisse und Unternehmen ihre Projektanforderungen auswählen können. | Dateien `SkillBridge-Skillkatalog-400.md` und `SkillBridge-Skillkatalog-400.json`; inhaltliche Grundlage für die Tabelle `skill`. | Ich verlangte mindestens 300 konkrete Skills passend zu den zuvor festgelegten Gruppen. ChatGPT erstellte 400 Skills mit Beschreibungen, eindeutigen IDs und Schlüsseln. Auf meine anschließende Vorgabe wurden alternative Schreibweisen und zusätzliche Gruppenzuordnungen entfernt. Die überarbeitete Fassung enthält genau eine Gruppe pro Skill und jeweils 25 Skills pro Gruppe. Anzahl, eindeutige Einträge und gültige Gruppenzuordnungen wurden programmatisch geprüft. |
| 10 | ChatGPT, 15.11.2026 | SQL-Code zum Eintragen der Skillgruppen und Skills erstellen und dessen Ausführbarkeit prüfen. | Datei `SkillBridge-Skills-Import.sql`; INSERT-Anweisungen für `skill_group (id, name)` und `skill (id, name, group_id)`. | Ich stellte beispielhafte INSERT-Anweisungen bereit und bat um entsprechenden Code für den vollständigen Katalog. ChatGPT erzeugte eine SQL-Datei mit 16 Skillgruppen und 400 Skills sowie den passenden Fremdschlüsselzuordnungen. Der Import wurde in einer separaten SQLite-Testdatenbank ausgeführt und auf vollständige Datensätze, jeweils 25 Skills pro Gruppe und gültige Fremdschlüssel geprüft. Die Datei setzt bereits angelegte, leere Zieltabellen voraus. Eine Übernahme in das Projekt-Repository oder die eigentliche Projektdatenbank ist im Chat nicht dokumentiert. |
| 11 | ChatGPT, 02.12.2026 | Einen Schnellzugriff zum Erstellen eines Projekts in das SkillBridge-Dashboard einbauen und die Verlinkung mit Flask und Jinja verstehen. | HTML- und Jinja-Codebeispiel für den Schnellzugriff „Projekt erstellen“ in der vorhandenen Bootstrap-Karte. | Ich schlug vor, für den Schnellzugriff ein `div` für „Projekt erstellen“ anzulegen und darin einen Button mit einem Jinja-Ausdruck einzufügen. Anschließend zeigte ich meine vorhandene Bootstrap-Karte. ChatGPT griff meinen Vorschlag auf, setzte einen als Button gestalteten Link in den vorhandenen `card-body` ein und erklärte, wie Flask über `url_for('project_new')` den Pfad zum Projektformular liefert und Jinja ihn in das `href` einsetzt. |
| 12 | ChatGPT, 11.12.2026 | Schwächen des bestehenden Dashboard-Designs identifizieren und Möglichkeiten zur Verbesserung der Benutzeroberfläche nachvollziehen. | Codebeispiele für `templates/dashboard.html`, insbesondere Bootstrap-Klassen, Panelgrößen, Abstände und Buttons. | Ich stellte meinen bestehenden Dashboard-Code bereit und beschrieb die aus meiner Sicht vorhandenen Schwächen hinsichtlich der Flächennutzung, Panelgrößen, Abstände und uneinheitlichen Buttons. Außerdem schlug ich vor, die Schnellzugriffe durch kurze Beschreibungstexte zu ergänzen. Ich fragte, an welchen Stellen des Codes und mit welchen Bootstrap-Klassen beziehungsweise CSS-Eigenschaften ich diese Anpassungen vornehmen kann. ChatGPT erklärte die entsprechenden Gestaltungsmöglichkeiten und lieferte Codebeispiele bis hin zu einer vollständigen beispielhaften Überarbeitung des Templates. |
| 13 | GitHub Copilot, 13.12.2026 | Gezielte Suche nach Git-Commits zur Dokumentation meiner persönlichen Projektbeiträge. | Contributor.md – Commit-Nachweise unter Vertical Feature Ownership und Portfolio Ownership. | Ich fragte GitHub Copilot gezielt nach bestehenden Commits, die bestimmten Features, Funktionen oder Änderungen zugeordnet werden können. Dazu gehörten unter anderem die Suchfunktion, der Bewerbungsprozess, das Dashboard, die Sidebar sowie Design- und Codekonventionen. Die ermittelten Commit-IDs nutzte ich zur Zuordnung und Verlinkung meiner Beiträge innerhalb der Contributor-Dokumentation. |
| 14 | ChatGPT, 13.12.2026 | Überprüfung, Strukturierung und Erweiterung meiner persönlichen Contributor-Dokumentation anhand der offiziellen Bewertungskriterien des Moduls. | `docs/contributors/Lior_Elouan_Huesgen.md` – Vertical Feature Ownership, Portfolio Ownership, Design Decisions, Arbeitsprotokoll, Value Proposition, persönliche Reflexion und Git-Nachweise. | Ich stellte meine bestehende Contributor-Datei bereit und bat um einen Abgleich mit den offiziellen HWR-Bewertungskriterien. Anschließend wurden mögliche Verbesserungspunkte schrittweise anhand von Rückfragen bearbeitet. Ich erläuterte meine persönlichen Beiträge, Entscheidungsprozesse, technischen Herausforderungen und die Zusammenarbeit im Team. Zusätzlich stellte ich die Git-Historie, ursprüngliche UI-Entwürfe, aktuelle Screenshots, die Value Proposition und die Repository-Struktur bereit. ChatGPT analysierte die bereitgestellten Materialien, die Modulvorgaben, Commit-Nachweise, formulierte die Abschnitte aus und erstellte eine zusammengeführte Markdown-Datei sowie ein ZIP-Archiv mit den Screenshots.|
| 15 | ChatGPT, 13.12.2026 | Ergänzung und Strukturierung der bestehenden Codekonventionen für SkillBridge. | `docs/design-decisions/code_rules` – Entwicklungsrichtlinien, Git-Workflow, Pull Requests, Code Reviews, Fehlerkontrolle und Zusammenarbeit. | Ich stellte meine bereits vorhandenen Coderegeln bereit und formulierte zusätzliche Vorgaben zur Verwendung eigener Branches, zu Ausnahmen für Dokumentationsdateien, zur Durchführung von Code Reviews sowie zur Fehlerkontrolle über das Flask-Terminal. Ich bat ChatGPT, diese Vorgaben sprachlich zu überarbeiten und in die bestehende Markdown-Struktur zu integrieren. ChatGPT ergänzte weitere Vorschläge zur Codequalität, zum Routing, zur Verwaltung von Abhängigkeiten und zur Zusammenarbeit im Team.|
