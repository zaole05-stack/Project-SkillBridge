# Profil: Goletz, Florian Maximilian

**Projekt-Repository:** [zaole05-stack/StudyBees](https://github.com/zaole05-stack/StudyBees.git)

## Allgemeine Informationen
- **Matrikelnummer:** 77204407930
- **GitHub Username:** flooo13
- **Portfolio (Aufteilung):** D
- **Target Grade:** 1.0

## Meta-Goals
- Ich möchte den gesamten Entwicklungsprozess kennenlernen, von der Idee über Planung bis hin zur Umsetzung und damit weitere Erfahrungen im Rahmen eines Softwareprojekts sammeln.
- Ich möchte lernen, wie eine Webanwendung aufgebaut ist, wie Frontend, Backend und Datenbank zusammenarbeiten sowie die dazugehörigen Technologien kennenlernen, um am Ende auch eine Idee zu bekommen, ob das ein Bereich ist, der für mich nach dem Studium interessant sein könnte.

---

## Eidesstattliche Erklärung

**[Florian Maximilian Goletz, Matrikelnr.: 77204407930]**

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

[First, briefly describe the vertical feature(s) that you owned.

Next, provide a **step-by-step walkthrough** of owned vertical feature(s) that examiner can follow in app. Ensure this matches actually implemented functionality.

**In addition**, supply ample proof of ownership, primarily through exemplary git commit traces. For every vertical feature you owned, maintain a table like this.]

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| [Design Challenge research] | [Research traces](../product-discovery/01-design-challenge.md#raw-materia) | See left |
| [Refactor to use Flask Blueprints] | [d816e4](https://github.com/hwrberlin/fswd/commit/d816e4), [75a6c1](https://github.com/hwrberlin/fswd/commit/75a6c1) | [Flask Documentation](https://flask.palletsprojects.com/en/stable/blueprints/#the-concept-of-blueprints) |
|  |  |  |
|  |  |  |
|  |  |  |

---

## Portfolio Ownership

[Indicate your [Portfolio Ownership](https://hwrberlin.github.io/fswd/assessment.html#vertical-feature-and-portfolio-ownership). Usually, it will be sufficicent to just write something like: "I owned Portfolio **B** in our **4-person** team."

**In addition**, supply ample proof of ownership, primarily through work diary entries, git commit traces, and other useful artifacts. Maintain a table like this.]

| Portfolio Task | Proof |
| :-- | :-- |
| **Discovery Process** | |
| Plan discovery activities | [Discovery Plan](../product-discovery/material/02-up/.todo) |
| Maintain discovery evidence | *01.11.:* I reminded everybody to upload their discovery evidence |
| | *05.11.:* I checked all uploads for completeness |
**API** | |
| Integrate API behavior | [74a6b7](https://github.com/hwrberlin/fswd/commit/74a6b7) |
| | |
| | |

---

## Design Decisions that I led

- [00: Title](../design-decisions/dd-00.md)
- [01: How to access the database - SQL or SQLAlchemy](../design-decisions/dd-01.md)

---

## AI Directory
| #   | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :--     | :--            | :--                             | :--                         |
| 01  |ChatGPT  |erstellen von sample-data                |insert_sample.sql                                 |Erstelle mir ein Set an Sample-Data für die insert_sample.sql-Datei anhand folgender Datenstruktur [...] ChatGPT generierte Beispieldaten unter Berücksichtigung der vorgegebenen Datenbankstruktur, Fremdschlüsselbeziehungen und Constraints. Die Beispieldaten dienten dem Testen der verschiedenen Anwendungsfunktionen.                             |
| 02  |ChatGPT  |die Funktionsweise von Flask-Sessions und Secret Key verstehen sowie Hilfestellung für Implementierung|app.py (Secret-Key-Konfiguration und Session-Verwaltung), .env (Secret Key), .gitignore (Ausschluss der .env)|Prompt 1: „Bei einer Flask-Anwendung mit Login möchte ich mich bei einem Seitenwechsel nicht immer wieder neu einloggen müssen, löst man das über eine Session und wenn ja, dann wie?“ – ChatGPT erklärte die Funktionsweise von Sessions, das Speichern der Benutzer-ID und Rolle sowie die Überprüfung bei geschützten Routen. Prompt 2: „Erkläre mir das mit dem Secret Key genauer“ – ChatGPT erläuterte, wie der Secret Key Session-Cookies kryptografisch signiert und vor Manipulation schützt. Prompt 3: „Hilf mir mit der Implementierung des Secret_keys“ – ChatGPT erstellte eine Anleitung zur Generierung eines Secret Keys mit dem Python-Modul secrets, zur Speicherung in einer .env-Datei, zum Ausschluss aus Git mittels .gitignore und zur Einbindung in Flask über python-dotenv.|
| 03 |ChatGPT   |Unterstützung bei der Einbindung der bereits in der Datenbank hinterlegten deutschen Städte in die verpflichtende Profileinrichtung im Rahmen des Registrierungsprozesses.|app.py, templates/set_profile.html, (profile_logic.py) |Ein anderes Teammitglied hat für eine Standortsuche in der Anwendung eine Liste an deutschen Städten in der Datenbank hinterlegt. Wäre doch sinnvoll, bei der Registrierung auf die Liste zugreifen zu können. Wie bekomme ich die Liste in das HTML-/Jinja-Template? --> Verwendung einer HTML-datalist in Kombination mit einer Jinja-For-Schleife, um dem Nutzer während der Eingabe passende Städte vorzuschlagen & Hinweis auf die Notwendigkeit einer zusätzlichen serverseitigen Validierung, da eine datalist weiterhin Freitexteingaben ermöglicht.|
| 04 |ChatGPT   |Unterstützung bei der Implementierung einer übersichtlichen Skills-Mehrfachauswahl ohne JavaScript einschließlich serverseitiger Validierung.|app.py, templates/set_profile.html, (profile_logic.py) |Aufgrund der unübersichtlichen Darstellung von über 300 Skills wurden mithilfe von ChatGPT verschiedene Möglichkeiten zur Mehrfachauswahl ohne JavaScript untersucht. Die gewählte Lösung verwendet native HTML-Elemente (details und summary) zur einklappbaren Darstellung der Skill-Gruppen sowie Checkboxen zur Mehrfachauswahl. ChatGPT unterstützte bei der SQL-Abfrage, der Gruppierung der Daten für das Jinja-Template, der serverseitigen Validierung der Skill-IDs und bei der Entfernung von Duplikaten.|
| 05 |ChatGPT   |Unterstützung bei der Implementierung, Validierung und Speicherung hochgeladener Profilbilder und Unternehmenslogos.|app.py, templates/set_profile.html, requirements.txt, .gitignore, (profile_logic.py)|ChatGPT wurde zur Unterstützung bei der Konzeption und Implementierung eines Bilduploads für Profilbilder und Unternehmenslogos verwendet. Auf Empfehlung der KI wurde die Python-Bibliothek Pillow zur Validierung der tatsächlichen Bildinhalte, zur Prüfung der Bildauflösung und zur Konvertierung in das WebP-Format eingesetzt. Darüber hinaus unterstützte die KI bei der Begrenzung der Dateigröße, der Generierung eindeutiger Dateinamen mittels UUID, der lokalen Dateispeicherung sowie der Fehlerbehandlung.|
| 06 |ChatGPT   |Unterstützung bei der serverseitigen Validierung der Unternehmenswebsite.|app.py, (profile_logic.py)|ChatGPT unterstützte bei der Implementierung einer serverseitigen URL-Validierung für Unternehmenswebsites. Hierfür wurde die Funktion urlparse() aus der Python-Standardbibliothek urllib.parse verwendet. Die Validierung prüft, ob ein zulässiges Protokoll (HTTP oder HTTPS) sowie ein Hostname vorhanden sind. Dadurch werden ungültige oder unerlaubte Eingaben abgefangen, die durch eine Umgehung der clientseitigen HTML-Validierung übermittelt werden könnten.|
| 07 |ChatGPT |HTTP-Fehlerbehandlung mit Flask abort() |app.py - profile() | Untersuchung verschiedener Möglichkeiten zur Fehlerbehandlung beim Aufruf nicht existierender Benutzerprofile. Vergleich von abort() mit der manuellen Rückgabe eines HTTP-Statuscodes. Die Verwendung von abort(404) ermöglicht es, die Verarbeitung einer Anfrage gezielt abzubrechen und die standardisierte Fehlerbehandlung von Flask zu nutzen. Dadurch kann die Fehlerbehandlung kompakt in die bestehende Route integriert werden. |
| 08 |ChatGPT |Entwicklung einer sicheren Logik zum Austausch und Entfernen bestehender Profilbilder unter Berücksichtigung von Datenbanktransaktionen und Dateioperationen. |app.py, profile_logic.py, templates/profile_form.html |Wie können bestehende Profilbilder bei der Profilbearbeitung ersetzt oder vollständig entfernt werden? ChatGPT schlug vor, den bisherigen Bildpfad separat zu speichern und das alte Profilbild erst nach erfolgreicher Datenbankaktualisierung zu löschen. Hierfür wurde ein try-except-else-Konstrukt verwendet. Bei einem Datenbankfehler wird ein gegebenenfalls neu hochgeladenes Bild gelöscht, während das bisherige Bild erhalten bleibt. Bei erfolgreicher Aktualisierung wird die nicht mehr benötigte Bilddatei entfernt. Zusätzlich wurde eine Hilfsfunktion entwickelt, die den relativen Bildpfad aus der Datenbank überprüft und mithilfe von os.path.basename() und os.path.join() den absoluten Dateipfad zusammensetzt. Anschließend wird die bestehende Löschfunktion aufgerufen. Für das vollständige Entfernen eines Profilbildes wurde eine Checkbox in das gemeinsame Profilformular integriert. Die Löschung erfolgt erst beim erfolgreichen Speichern der Profiländerungen. Das gleichzeitige Entfernen und Ersetzen eines Bildes wird durch eine serverseitige Validierung verhindert.|
| 09 |ChatGPT    |Unterstützung bei der übersichtlichen und responsiven Gestaltung einer umfangreichen Skill-Mehrfachauswahl mittels CSS und Bootstrap. |templates/profile_form.html, static/css/profile.css |Die Auswahl aus über 300 beruflichen Fähigkeiten soll sowohl bei der erstmaligen Profileinrichtung als auch bei der späteren Profilbearbeitung übersichtlich gestaltet werden. Wie setze ich das mit CSS und Bootstrap am besten um? ChatGPT schlug zunächst eine zweispaltige Darstellung mithilfe des Bootstrap-Grid-Systems (col-md-6) vor. Nach einem Vergleich mit der bestehenden Projekterstellung wurde diese Variante bewusst zugunsten einer flexiblen Anordnung mittels Flexbox (d-flex flex-wrap gap-3) verworfen. Dadurch beanspruchen die einzelnen Skills nur die benötigte Breite und werden bei Platzmangel automatisch in die nächste Zeile umgebrochen. Zusätzlich wurden eigene CSS-Regeln zur Gestaltung der aufklappbaren Skill-Gruppen entwickelt. Der Attributselektor [open] ermöglicht dabei eine unterschiedliche Darstellung geöffneter und geschlossener Gruppen ohne JavaScript. Durch die Verwendung des gemeinsamen Templates profile_form.html mussten die Änderungen nur einmal implementiert werden. |
| 10 |ChatGPT    |Unterstützung bei der Entwicklung eines responsiven und rollenübergreifenden Layouts für die Profilansicht |templates/profile.html, static/css/profile.css |Wie lassen sich die Profilinformationen übersichtlich in Karten anordnen und responsiv darstellen? ChatGPT schlug ein kartenbasiertes Layout vor, welches die Profilinformationen in Profilkopf, Beschreibung, berufliche Informationen beziehungsweise Unternehmenswebsite und Fähigkeiten unterteilt. Für die responsive Gestaltung wurden Bootstrap-Flexbox-Klassen wie flex-column und flex-md-row sowie das Grid-System mit col-lg-4 eingesetzt. Dadurch passt sich die Anordnung der Profilinformationen automatisch an die verfügbare Bildschirmbreite an. Zur Reduzierung redundanten HTML-Codes wurden die Profilköpfe und Profilbeschreibungen beider Benutzerrollen zusammengeführt. Die Einbindung der zusätzlichen profile.css erfolgte mithilfe der Jinja-Funktion super(), wodurch die Stylesheets des übergeordneten Templates erhalten bleiben.|