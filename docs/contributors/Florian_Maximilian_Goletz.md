# Profil: Goletz, Florian Maximilian

**Projekt-Repository:** [zaole05-stack/Project-SkillBridge](https://github.com/zaole05-stack/Project-SkillBridge)

## Allgemeine Informationen
- **Matrikelnummer:** 77204407930
- **GitHub Username:** flooo13
- **Portfolio (Aufteilung):** D
- **Target Grade:** 1.0

## Meta-Goals
- Ich möchte den gesamten Entwicklungsprozess kennenlernen, von der Idee über Planung bis hin zur Umsetzung und damit weitere Erfahrungen im Rahmen eines Softwareprojekts sammeln.
- Ich möchte lernen, wie eine Webanwendung aufgebaut ist, wie Frontend, Backend und Datenbank zusammenarbeiten sowie die dazugehörigen Technologien kennenlernen, um am Ende auch eine Idee zu bekommen, ob das ein Bereich ist, der für mich nach dem Studium interessant sein könnte.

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


## Vertical Feature Ownership

### 1. Benutzerauthentifizierung und Zugriffsschutz

Ich war für die Konzeption und Implementierung des Logins sowie der Absicherung geschützter Anwendungsbereiche verantwortlich. Ziel war es, registrierten Freelancern und Unternehmen die Anmeldung mit ihren Zugangsdaten und die anschließende Nutzung der Plattform zu ermöglichen.

Die Implementierung umfasst das Login-Formular im Frontend, die serverseitige Authentifizierungslogik und die Abfrage der Benutzerdaten aus der Datenbank.

Zur Verwaltung angemeldeter Benutzer werden Flask-Sessions verwendet, in denen die Benutzer-ID und die Benutzerrolle hinterlegt werden. Ein Secret Key schützt die Session-Daten vor Manipulation.

Für die Absicherung geschützter Routen wurden die beiden Decorators `@login_required` und `@profile_required` implementiert. Diese überprüfen, ob ein Benutzer angemeldet ist, sein Benutzerkonto weiterhin existiert und die verpflichtende Profileinrichtung abgeschlossen wurde. Abhängig vom Ergebnis erfolgt eine Weiterleitung zur Login-Seite beziehungsweise zur Profileinrichtung.

Darüber hinaus wurde eine Logout-Funktion implementiert, welche die Session des angemeldeten Benutzers leert und diesen zur Login-Seite zurückleitet.

Das Feature bildet damit die Grundlage für die rollenabhängige Benutzerführung und den kontrollierten Zugriff auf die Funktionen der Plattform.

#### Schritt-für-Schritt-Anleitung

1. **Login-Seite öffnen:** Die Anwendung starten und die Login-Seite aufrufen.
2. **Fehlerhafte Anmeldung testen:** Die E-Mail-Adresse eines bestehenden Benutzers und ein falsches Passwort eingeben. Die Anmeldung wird abgelehnt und eine entsprechende Fehlermeldung angezeigt.
3. **Erfolgreiche Anmeldung durchführen:** Gültige Zugangsdaten eines bestehenden Freelancers oder Unternehmens mit vollständig eingerichtetem Profil eingeben. Nach erfolgreicher Authentifizierung erfolgt die Weiterleitung zum Dashboard.
4. **Session-Management überprüfen:** Zwischen verschiedenen Anwendungsbereichen, beispielsweise Dashboard, Projekten und Profil, wechseln. Eine erneute Anmeldung ist nicht erforderlich.
5. **Abmelden:** Über den Button „Abmelden“ in der Sidebar die Session beenden. Der Benutzer wird zur Login-Seite weitergeleitet.
6. **Zugriffsschutz überprüfen:** Im abgemeldeten Zustand eine geschützte Route, beispielsweise `/dashboard` oder `/profile`, direkt über die Adresszeile des Browsers aufrufen. Der Zugriff wird verweigert und der Benutzer zur Login-Seite weitergeleitet.
7. **Verpflichtende Profileinrichtung überprüfen:** Ein neues Benutzerkonto registrieren, die anschließende Profileinrichtung abbrechen und sich erneut anmelden. Der Benutzer wird zur Profileinrichtung statt zum Dashboard weitergeleitet.
8. **Zugriff bei unvollständigem Profil überprüfen:** Mit diesem Benutzerkonto versuchen, das Dashboard direkt über `/dashboard` aufzurufen. Der Benutzer wird erneut zur Profileinrichtung weitergeleitet. Erst nach deren erfolgreichem Abschluss ist der Zugriff auf die geschützten Anwendungsbereiche möglich.

#### Nachweis

| Activities | Git Commits |
|---|---|
| Implementierung des Login-Formulars im Frontend | [afed741](https://github.com/zaole05-stack/Project-SkillBridge/commit/afed741) |
| Implementierung der Authentifizierungslogik, der SQLite-Datenbankabfrage und der Passwort-Hash-Verifizierung | [afed741](https://github.com/zaole05-stack/Project-SkillBridge/commit/afed741) |
| Implementierung des Session-Managements und Einbindung des Secret Keys über eine Umgebungsvariable | [afed741](https://github.com/zaole05-stack/Project-SkillBridge/commit/afed741) |
| Implementierung der Logout-Funktion | [afed741](https://github.com/zaole05-stack/Project-SkillBridge/commit/afed741) |
| Implementierung und Erweiterung des Zugriffsschutzes mittels `@login_required` und `@profile_required` | [afed741](https://github.com/zaole05-stack/Project-SkillBridge/commit/afed741), [8b22d7c](https://github.com/zaole05-stack/Project-SkillBridge/commit/8b22d7c) |
| Implementierung der Weiterleitung in Abhängigkeit vom Profileinrichtungsstatus | [8b22d7c](https://github.com/zaole05-stack/Project-SkillBridge/commit/8b22d7c) |
| Erweiterung der Flask-Session um die Benutzerrolle und Anpassung des Zugriffsschutzes | [f40e5ed](https://github.com/zaole05-stack/Project-SkillBridge/commit/f40e5ed), [3579a1b](https://github.com/zaole05-stack/Project-SkillBridge/commit/3579a1b) |
| Auslagerung der Profillogik einschließlich der Überprüfung des Profileinrichtungsstatus | [d333111](https://github.com/zaole05-stack/Project-SkillBridge/commit/d333111) |
| Gestaltung der Login-Seite und der Fehlermeldungen | [431b177](https://github.com/zaole05-stack/Project-SkillBridge/commit/431b177), [dd4102a](https://github.com/zaole05-stack/Project-SkillBridge/commit/dd4102a) | |
| Dokumentation des Session-Managements und des Secret Keys im AI Directory | [ed2c397](https://github.com/zaole05-stack/Project-SkillBridge/commit/ed2c397) |

#### Verwendete Quellen und Hilfsmittel

- [HWR – FSWD-Vorlesungsmaterialien](https://hwrberlin.github.io/fswd/fswd-intro.html)
- Bootstrap
- ChatGPT (siehe [AI Directory](#ai-directory), Eintrag 02)


### 2. Registrierung und initiale Profileinrichtung

Ich war für die Konzeption und Implementierung der Registrierung einschließlich der verpflichtenden Profileinrichtung verantwortlich. Ziel war es, Freelancern und Unternehmen die eigenständige Erstellung eines Benutzerkontos sowie die rollenabhängige Einrichtung ihres Profils zu ermöglichen.

Die Implementierung umfasst die Registrierungs- und Profileinrichtungsformulare im Frontend, die serverseitige Validierung der Benutzereingaben, das Hashen der Passwörter sowie die Speicherung der Benutzer- und Profildaten in der Datenbank.

Die Registrierung erfolgt in zwei Schritten. Zunächst wird ein Benutzerkonto mit E-Mail-Adresse, Passwort und Benutzerrolle erstellt. Anschließend wird der Benutzer automatisch angemeldet und zur verpflichtenden Profileinrichtung weitergeleitet. Wird diese abgebrochen, bleibt das Benutzerkonto bestehen und die Profileinrichtung kann bei einer späteren Anmeldung fortgesetzt werden.

Für die Profileinrichtung wurde ein rollenabhängiges Formular mit unterschiedlichen Pflichtfeldern und optionalen Angaben implementiert. Dazu wurden die bereits in der Datenbank hinterlegten deutschen Städte, eine vordefinierte Branchenauswahl für Unternehmen sowie eine nach Kategorien gruppierte Skill-Auswahl für Freelancer eingebunden.

Darüber hinaus wurde die Möglichkeit geschaffen, Profilbilder beziehungsweise Unternehmenslogos hochzuladen. Die Bilddateien werden serverseitig validiert, in das WebP-Format konvertiert und lokal gespeichert. Der zugehörige Dateipfad wird in der Datenbank hinterlegt.

Durch die Registrierung und Profileinrichtung wird die Grundlage für die rollenabhängige Nutzung der Plattform und die Präsentation von Freelancern und Unternehmen geschaffen.

#### Schritt-für-Schritt-Anleitung

1. **Registrierungsseite öffnen:** Die Anwendung starten und auf der Login-Seite „Jetzt registrieren“ auswählen.
2. **Benutzerdaten eingeben:** Eine bisher nicht registrierte E-Mail-Adresse, ein Passwort mit mindestens acht Zeichen, die Passwortbestätigung sowie die gewünschte Benutzerrolle angeben.
3. **Fehlerhafte Registrierung testen:** Beispielsweise ein zu kurzes Passwort oder unterschiedliche Passwörter eingeben. Die Registrierung wird abgelehnt und eine entsprechende Fehlermeldung angezeigt.
4. **Registrierung abschließen:** Gültige Benutzerdaten eingeben und auf „Registrieren“ klicken. Das Benutzerkonto wird erstellt und der Benutzer automatisch zur Profileinrichtung weitergeleitet.
5. **Profilinformationen als Freelancer eingeben:** Vor- und Nachname, Berufsbezeichnung und Stadt angeben. Optional können eine Beschreibung, die Verfügbarkeit, die Wochenkapazität, der Stundensatz und Skills hinterlegt werden.
6. **Skill-Auswahl testen:** Eine oder mehrere Skill-Gruppen öffnen und die gewünschten Skills auswählen.
7. **Profilbild hochladen:** Optional ein Profilbild im JPEG-, PNG- oder WebP-Format auswählen.
8. **Validierung der Profileinrichtung testen:** Beispielsweise eine Stadt eingeben, die nicht in der hinterlegten Liste enthalten ist. Beim Speichern wird eine entsprechende Fehlermeldung angezeigt.
9. **Profileinrichtung abschließen:** Gültige Profildaten eingeben und speichern. Der Benutzer wird zum Dashboard weitergeleitet und kann die Anwendung nutzen.
10. **Unternehmensregistrierung testen:** Sich abmelden und den Registrierungsprozess mit einer anderen E-Mail-Adresse und der Benutzerrolle „Unternehmen“ wiederholen. Bei der Profileinrichtung werden stattdessen der Unternehmensname, die Branche und die Stadt als Pflichtfelder angezeigt. Optional können eine Beschreibung, die Unternehmenswebsite und ein Unternehmenslogo hinterlegt werden.
11. **Doppelte Registrierung testen:** Versuchen, ein weiteres Benutzerkonto mit einer bereits registrierten E-Mail-Adresse zu erstellen. Die Registrierung wird abgelehnt.

#### Nachweis

| Activities | Git Commits |
|---|---|
| Anpassung der Datenbankstruktur und Definition rollenabhängiger Pflichtfelder | [f92b2a7](https://github.com/zaole05-stack/Project-SkillBridge/commit/f92b2a7) |
| Implementierung des Registrierungsformulars und der Navigation zwischen Login und Registrierung | [1649e27](https://github.com/zaole05-stack/Project-SkillBridge/commit/1649e27) |
| Implementierung der Registrierungslogik einschließlich Validierung, Passwort-Hashing und Speicherung der Benutzerdaten | [62813d7](https://github.com/zaole05-stack/Project-SkillBridge/commit/62813d7) |
| Implementierung der automatischen Anmeldung nach erfolgreicher Registrierung | [2687531](https://github.com/zaole05-stack/Project-SkillBridge/commit/2687531), [f40e5ed](https://github.com/zaole05-stack/Project-SkillBridge/commit/f40e5ed) |
| Implementierung der rollenabhängigen Profileinrichtung im Frontend und Backend | [2687531](https://github.com/zaole05-stack/Project-SkillBridge/commit/2687531), [f381e95](https://github.com/zaole05-stack/Project-SkillBridge/commit/f381e95), [cee969d](https://github.com/zaole05-stack/Project-SkillBridge/commit/cee969d) |
| Implementierung der verpflichtenden Profileinrichtung und des zweistufigen Registrierungsprozesses | [2687531](https://github.com/zaole05-stack/Project-SkillBridge/commit/2687531), [8b22d7c](https://github.com/zaole05-stack/Project-SkillBridge/commit/8b22d7c) |
| Integration der datenbankgestützten Städteauswahl einschließlich serverseitiger Validierung | [2687531](https://github.com/zaole05-stack/Project-SkillBridge/commit/2687531), [f381e95](https://github.com/zaole05-stack/Project-SkillBridge/commit/f381e95) |
| Integration einer vordefinierten Branchenauswahl und Vereinheitlichung der Branchenbezeichnungen | [cee969d](https://github.com/zaole05-stack/Project-SkillBridge/commit/cee969d), [2f53f3c](https://github.com/zaole05-stack/Project-SkillBridge/commit/2f53f3c) |
| Implementierung der kategorisierten Skill-Mehrfachauswahl einschließlich serverseitiger Validierung ohne JavaScript | [cee969d](https://github.com/zaole05-stack/Project-SkillBridge/commit/cee969d) |
| Implementierung des Bilduploads einschließlich Validierung, Konvertierung und Speicherung | [cee969d](https://github.com/zaole05-stack/Project-SkillBridge/commit/cee969d) |
| Implementierung der serverseitigen Validierung von Unternehmenswebsites | [cee969d](https://github.com/zaole05-stack/Project-SkillBridge/commit/cee969d) |
| Auslagerung der Validierungs- und Speicherlogik in `profile_logic.py` | [2f8e225](https://github.com/zaole05-stack/Project-SkillBridge/commit/2f8e225), [d333111](https://github.com/zaole05-stack/Project-SkillBridge/commit/d333111) |
| Auslagerung des gemeinsamen Profilformulars in ein wiederverwendbares Template | [cfe0d96](https://github.com/zaole05-stack/Project-SkillBridge/commit/cfe0d96) |
| Integration von Erfolgsmeldungen für Registrierung und Profileinrichtung | [36babdc](https://github.com/zaole05-stack/Project-SkillBridge/commit/36babdc) |
| Gestaltung der Registrierungsseite und der Profileinrichtung | [431b177](https://github.com/zaole05-stack/Project-SkillBridge/commit/431b177), [35fb7ad](https://github.com/zaole05-stack/Project-SkillBridge/commit/35fb7ad), [dd4102a](https://github.com/zaole05-stack/Project-SkillBridge/commit/dd4102a) | |

#### Verwendete Quellen und Hilfsmittel

- [HWR – FSWD-Vorlesungsmaterialien](https://hwrberlin.github.io/fswd/fswd-intro.html)
- Bootstrap
- ChatGPT (siehe [AI Directory](#ai-directory), Einträge 03, 04, 05, 06 und 09)

### 3. Profil- und Benutzerkontoverwaltung

Ich war für die Konzeption und Implementierung der Profilansicht, der Profilbearbeitung sowie der Löschung von Benutzerkonten verantwortlich. Ziel war es, Freelancern und Unternehmen die Präsentation ihrer eigenen Profilinformationen, die Einsicht in fremde Profile und die eigenständige Verwaltung ihres Benutzerkontos zu ermöglichen.

Für die Profilansicht wurde ein gemeinsames Template implementiert, welches abhängig von der Benutzerrolle unterschiedliche Profilinformationen darstellt. Neben dem eigenen Profil können auch fremde Profile aufgerufen werden. Hierfür wurden unter anderem die Freelancer-Suchergebnisse und die Unternehmensprofile innerhalb der Projektdetailansicht miteinander verlinkt.

Die Profilbearbeitung ermöglicht es beiden Benutzerrollen, ihre bereits hinterlegten Profilinformationen zu aktualisieren. Hierfür werden die bei der initialen Profileinrichtung implementierte Validierungslogik und das gemeinsame Profilformular wiederverwendet. Die Bearbeitung ist ausschließlich für das eigene Profil möglich.

Darüber hinaus können bestehende Profilbilder und Unternehmenslogos ausgetauscht oder entfernt werden. Dabei werden nicht mehr benötigte Bilddateien erst nach erfolgreicher Aktualisierung der Datenbank gelöscht.

Zusätzlich wurde eine Funktion zur eigenständigen Löschung des Benutzerkontos implementiert. Die Löschung muss durch die erneute Eingabe des Passworts bestätigt werden. Zugehörige Profildaten, Bewerbungen und gegebenenfalls Projekte werden über die Fremdschlüsselbeziehungen der Datenbank gelöscht. Bestehende Chatverläufe bleiben für die jeweiligen Gesprächspartner erhalten. Nach erfolgreicher Löschung wird die Session beendet und der Benutzer zur Login-Seite weitergeleitet.

Zur Verbesserung der Benutzerfreundlichkeit wurden zusätzlich individuelle Fehlerseiten für nicht existierende Ressourcen (HTTP 404) und zu große HTTP-Anfragen (HTTP 413) implementiert. Beide Fehlerseiten verwenden ein gemeinsames HTML-Template und ermöglichen dem Benutzer die Rückkehr zur Startseite.

Das Feature ermöglicht Freelancern die Präsentation ihrer beruflichen Fähigkeiten und Unternehmen die Darstellung ihres Unternehmens. Gleichzeitig behalten beide Benutzerrollen die Kontrolle über ihre Profilinformationen und ihr Benutzerkonto.

#### Schritt-für-Schritt-Anleitung

1. **Eigenes Profil aufrufen:** Sich mit einem bestehenden Benutzerkonto anmelden und in der Sidebar den Menüpunkt „Profil“ auswählen. Die hinterlegten Profilinformationen werden abhängig von der Benutzerrolle angezeigt.
2. **Profil bearbeiten:** Auf „Profil bearbeiten“ klicken. Das Bearbeitungsformular wird mit den bereits gespeicherten Profilinformationen ausgefüllt.
3. **Profilinformationen aktualisieren:** Beispielsweise die Beschreibung, den Standort oder als Freelancer den Stundensatz und die hinterlegten Skills ändern.
4. **Änderungen speichern:** Die Änderungen speichern. Der Benutzer wird zur Profilansicht weitergeleitet, in der die aktualisierten Informationen angezeigt werden.
5. **Profilbild austauschen:** Erneut die Profilbearbeitung aufrufen und ein neues Profilbild beziehungsweise Unternehmenslogo hochladen. Nach dem Speichern wird das bisherige Bild ersetzt.
6. **Profilbild entfernen:** Die Profilbearbeitung erneut öffnen, die Option zum Entfernen des bestehenden Bildes auswählen und die Änderungen speichern.
7. **Fremdes Freelancer-Profil aufrufen:** Als Unternehmen die Freelancer-Suche öffnen und eines der Suchergebnisse anklicken. Das entsprechende Profil wird angezeigt. Der Button zur Profilbearbeitung ist nicht vorhanden.
8. **Fremdes Unternehmensprofil aufrufen:** Als Freelancer ein Projekt öffnen und in der Projektdetailansicht auf den Unternehmensnamen klicken. Das zugehörige Unternehmensprofil wird angezeigt.
9. **Nicht existierendes Profil aufrufen:** Über die Adresszeile des Browsers ein Profil mit einer nicht existierenden Benutzer-ID aufrufen, beispielsweise `/profile/999999`. Die Anwendung zeigt eine benutzerdefinierte 404-Fehlerseite an, über die der Benutzer zur Startseite zurückkehren kann.
10. **Account-Löschung aufrufen:** Mit einem eigens dafür angelegten Testkonto die eigene Profilbearbeitung öffnen und den Bereich „Account löschen“ aufklappen.
11. **Fehlerhafte Bestätigung testen:** Ein falsches Passwort eingeben und die Löschung bestätigen. Der Vorgang wird abgelehnt und eine entsprechende Fehlermeldung angezeigt.
12. **Benutzerkonto löschen:** Den Bereich erneut öffnen, das korrekte Passwort eingeben und auf „Account endgültig löschen“ klicken. Das Benutzerkonto wird gelöscht und der Benutzer zur Login-Seite weitergeleitet.
13. **Account-Löschung überprüfen:** Versuchen, sich erneut mit den bisherigen Zugangsdaten anzumelden. Die Anmeldung wird abgelehnt.

#### Nachweis

| Activities                                                                                                                                                   | Git Commits                                                                                                                                                                                                                                    |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Implementierung der rollenabhängigen Profilansicht für Freelancer und Unternehmen                                                                            | [4806978](https://github.com/zaole05-stack/Project-SkillBridge/commit/4806978)                                                                                                                                                                 |
| Implementierung des Aufrufs eigener und fremder Profile einschließlich Datenbankabfragen                                                                     | [4806978](https://github.com/zaole05-stack/Project-SkillBridge/commit/4806978)                                                                                                                                                                 |
| Implementierung der HTTP-Fehlerbehandlung beim Aufruf nicht existierender Profile                                                                            | [4806978](https://github.com/zaole05-stack/Project-SkillBridge/commit/4806978)                                                                                                                                                                 |
| Verlinkung der Freelancer-Suchergebnisse mit den jeweiligen Profilen                                                                                         | [59a4ac5](https://github.com/zaole05-stack/Project-SkillBridge/commit/59a4ac5)                                                                                                                                                                 |
| Verlinkung der Projekte mit den jeweiligen Unternehmensprofilen                                                                                              | [7d6bdd0](https://github.com/zaole05-stack/Project-SkillBridge/commit/7d6bdd0)                                                                                                                                                                 |
| Auslagerung der Validierungs- und Speicherlogik in `profile_logic.py`                                                                                        | [2f8e225](https://github.com/zaole05-stack/Project-SkillBridge/commit/2f8e225), [d333111](https://github.com/zaole05-stack/Project-SkillBridge/commit/d333111)                                                                                 |
| Auslagerung eines gemeinsamen Formulars für Profileinrichtung und Profilbearbeitung                                                                          | [cfe0d96](https://github.com/zaole05-stack/Project-SkillBridge/commit/cfe0d96)                                                                                                                                                                 |
| Implementierung der rollenabhängigen Profilbearbeitung einschließlich serverseitiger Validierung und Aktualisierung der Datenbank                            | [477087a](https://github.com/zaole05-stack/Project-SkillBridge/commit/477087a)                                                                                                                                                                 |
| Implementierung der Aktualisierung bestehender Skill-Zuordnungen unter Verwendung von Datenbanktransaktionen                                                 | [477087a](https://github.com/zaole05-stack/Project-SkillBridge/commit/477087a)                                                                                                                                                                 |
| Implementierung des Austauschs und der Entfernung bestehender Profilbilder einschließlich Fehlerbehandlung                                                   | [477087a](https://github.com/zaole05-stack/Project-SkillBridge/commit/477087a)                                                                                                                                                                 |
| Beschränkung der Profilbearbeitung auf das eigene Profil und Integration des Bearbeitungsbuttons                                                             | [477087a](https://github.com/zaole05-stack/Project-SkillBridge/commit/477087a), [70ab67e](https://github.com/zaole05-stack/Project-SkillBridge/commit/70ab67e)                                                                                 |
| Integration von Erfolgsmeldungen für die Profilverwaltung                                                                                                    | [36babdc](https://github.com/zaole05-stack/Project-SkillBridge/commit/36babdc)                                                                                                                                                                 |
| Gestaltung einer responsiven Profilansicht und des Profilbearbeitungsformulars                                                                               | [35fb7ad](https://github.com/zaole05-stack/Project-SkillBridge/commit/35fb7ad), [88bdad2](https://github.com/zaole05-stack/Project-SkillBridge/commit/88bdad2), [2a70538](https://github.com/zaole05-stack/Project-SkillBridge/commit/2a70538), [dd4102a](https://github.com/zaole05-stack/Project-SkillBridge/commit/dd4102a) |
| Implementierung der Account-Löschung im Frontend und Backend einschließlich Passwortbestätigung, Datenbankoperation, Bildlöschung und Beendigung der Session | [fc2607f](https://github.com/zaole05-stack/Project-SkillBridge/commit/fc2607f)                                                                                                                                                                 |
| Implementierung benutzerdefinierter Fehlerseiten für HTTP 404 und 413 unter Verwendung eines gemeinsamen Templates | [f0a9d44](https://github.com/zaole05-stack/Project-SkillBridge/commit/f0a9d44) |

#### Verwendete Quellen und Hilfsmittel

- [HWR – FSWD-Vorlesungsmaterialien](https://hwrberlin.github.io/fswd/fswd-intro.html)
- Bootstrap
- ChatGPT (siehe [AI Directory](#ai-directory), Einträge 07, 08, 09 und 10)

## Additional Project Contributions

### Datenmodellierung und Datenbankimplementierung

Neben meinen Vertical Features war ich für die initiale Konzeption und Implementierung der relationalen Datenbank verantwortlich.

Hierfür wurde zunächst ein Entity-Relationship-Modell entwickelt, welches die benötigten Entitäten, Attribute und Beziehungen abbildet. Anschließend wurde das Datenmodell in einer SQLite-Datenbank implementiert. Dabei wurden Primär- und Fremdschlüssel sowie verschiedene Constraints zur Sicherstellung der Datenintegrität definiert.

Zur Unterstützung der Entwicklung und zum Testen der Anwendungsfunktionen wurden umfangreiche Beispieldaten erstellt und in die Datenbankinitialisierung integriert. Dadurch stand allen Teammitgliedern eine gemeinsame Datengrundlage zur Verfügung.

Im weiteren Projektverlauf wurde das Datenmodell entsprechend den Anforderungen der implementierten Funktionen angepasst. Abschließend wurden nicht benötigte Tabellen entfernt und die Datenmodelldokumentation mit dem tatsächlichen Implementierungsstand abgeglichen.

#### Nachweis

| Activities | Git Commits |
|---|---|
| Initiale Konzeption der Datenbanktabellen und ihrer Beziehungen | [825f8b4](https://github.com/zaole05-stack/Project-SkillBridge/commit/825f8b4) |
| Erstellung des Entity-Relationship-Modells | [e2fa91a](https://github.com/zaole05-stack/Project-SkillBridge/commit/e2fa91a) |
| Implementierung der relationalen SQLite-Datenbank | [728c9ce](https://github.com/zaole05-stack/Project-SkillBridge/commit/728c9ce), [984042c](https://github.com/zaole05-stack/Project-SkillBridge/commit/984042c) |
| Erstellung umfangreicher Beispieldaten | [984042c](https://github.com/zaole05-stack/Project-SkillBridge/commit/984042c) |
| Integration der Beispieldaten in die Datenbankinitialisierung | [7078b1b](https://github.com/zaole05-stack/Project-SkillBridge/commit/7078b1b) |
| Anpassung der Datenbankstruktur an die Anforderungen der Registrierung und Profileinrichtung | [f92b2a7](https://github.com/zaole05-stack/Project-SkillBridge/commit/f92b2a7) |
| Bereinigung nicht benötigter Tabellen und Aktualisierung der Datenmodelldokumentation | [bf66690](https://github.com/zaole05-stack/Project-SkillBridge/commit/bf66690) |

#### Zugehörige Projektdateien

- [Datenmodelldokumentation einschließlich ER-Diagramm](../02-data-model.md)
- [SQL-Datenbankschema](../../sql/create_tables.sql)
- [SQL-Beispieldatensatz](../../sql/insert_sample.sql)

#### Verwendete Quellen und Hilfsmittel

- [HWR – FSWD-Vorlesungsmaterialien](https://hwrberlin.github.io/fswd/fswd-intro.html)
- ChatGPT (siehe [AI Directory](#ai-directory), Eintrag 01)


## Portfolio Ownership

Ich übernehme in unserem vierköpfigen Team **Portfolio D**. Dieses umfasst die Koordination gemeinsamer Geschäftsregeln, die Sicherstellung einer konsistenten Projektdokumentation sowie die Vorbereitung des Repositorys für die Abgabe.

| Portfolio Task | Proof |
|---|---|
| **Product Rules** | |
| Identify shared product rules | Definition gemeinsamer Geschäftsregeln für Benutzerrollen, Authentifizierung, Zugriffsschutz, Profileinrichtung, Projekterstellung und Bewerbungen. Absicherung dieser Regeln durch serverseitige Validierung und Datenbank-Constraints. Siehe `app.py` und `create_tables.sql`. |
| Integrate domain behavior | Trennung der Geschäftslogik von der Routenlogik durch thematisch getrennte Module: `profile_logic.py`, `project_logic.py`, `application_logic.py` und `chat_logic.py`. Einheitlicher Datenbankzugriff über `db.py`. |
| Align HTML and API behavior | Die Konzeption und Implementierung der externen REST-API erfolgte im Rahmen der teaminternen Aufgabenverteilung eigenständig durch Ole. Die Integration in die bestehende Anwendung erfolgt unter Verwendung derselben Datenbank, gemeinsamer Datenbank-Constraints sowie der Wiederverwendung bestehender Geschäftslogik, beispielsweise der Funktion `get_company_projects()`. Siehe `project_logic.py`und `external_api.py`. |
| **Documentation Quality** | |
| Maintain documentation structure | Strukturierung der Projektdokumentation in die Bereiche Product Discovery, Value Proposition, Data Model, Design Decisions und Contributors entsprechend den Vorgaben der Lehrveranstaltung. |
| Coordinate documentation quality | Abgleich der Projektdokumentation mit dem aktuellen Implementierungsstand. Berücksichtigung einer einheitlichen Struktur, verständlicher Beschreibungen, konsistenter Begrifflichkeiten sowie nachvollziehbarer Verlinkungen innerhalb der Dokumentation. |
| Review design decisions | Dokumentation gemeinsamer technischer, funktionaler und gestalterischer Entscheidungen sowie Berücksichtigung ihrer Nachvollziehbarkeit und Übereinstimmung mit der tatsächlichen Implementierung. Siehe [Design Decisions](../design-decisions/). |
| Verify contribution documentation | Überprüfung der [Contributor-Dokumentationen](../contributors/) aller vier Teammitglieder hinsichtlich ihrer Struktur, Portfolio-Zuordnung, Feature-Beschreibungen, Design Decisions und AI Directories.  |
| **Repository Delivery** | |
| Coordinate release identification | Gemeinsame Integration der Entwicklungsstände über Feature-Branches und Pull Requests in den main-Branch. Siehe [Pull Requests](https://github.com/zaole05-stack/Project-SkillBridge/pulls?q=is%3Apr+is%3Amerged). |
| Verify readme instructions | Überprüfung der README-Dateien hinsichtlich Vollständigkeit, Aktualität und korrekter Verlinkungen. Sicherstellung einer verständlichen Anleitung zur Einrichtung und Ausführung der Anwendung in der zentralen [README](../../README.md). |


## Design Decisions that I led


- [Datenbankzugriff – SQL oder SQLAlchemy](../design-decisions/dd_datenbankzugriff.md)
- [Datenmodellierung der Benutzerrollen](../design-decisions/dd_datenmodellierung_der_benutzerrollen.md)
- [Session-Verwaltung und Secret Key](../design-decisions/dd_sessionVerwaltung_und_secretKey.md)
- [Auslagerung der Geschäftslogik](../design-decisions/dd_auslagerung_der_geschäftslogik.md)
- [Verpflichtende Profileinrichtung](../design-decisions/dd_verpflichtende_profileinrichtung.md)
- [Manuelle Formularvalidierung oder WTForms](../design-decisions/dd_manuelle_formularvalidierung_oder_WTForms.md)

## Reflexion

Meine zu Beginn des Projekts definierten Lernziele konnte ich erreichen und dabei viele praktische Erfahrungen im Full-Stack-Webdevelopment sammeln.

Im Laufe des Projekts wurde mir bewusst, dass die Entwicklung einer Webanwendung weit über das eigentliche Programmieren hinausgeht. Gerade die gegenseitige Abstimmung im Team und die Organisation des gesamten Projekts haben sich teilweise als größere Herausforderung erwiesen als die technische Umsetzung selbst.

Für zukünftige Projekte nehme ich mit, dass der Einsatz bestehender Bibliotheken, beispielsweise WTForms, die Entwicklung eher vereinfachen als komplizierter machen kann. Auch die Einarbeitung in Git und GitHub war anfangs herausfordernd. Rückblickend war die Nutzung von GitHub für die gemeinsame Entwicklung jedoch ein absoluter Gamechanger, auf den ich bei zukünftigen Projekten nicht mehr verzichten möchte.

Obwohl Git durch die nachvollziehbare Commit-Historie bereits einen großen Teil der Dokumentationsarbeit erleichtert, hat mich der Umfang der Dokumentation eines solchen Softwareprojekts überrascht. Insbesondere das schriftliche Festhalten und Begründen der vielen kleinen und großen Entscheidungen sowie der dahinterstehenden Überlegungen nimmt viel Zeit in Anspruch.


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
| 11 | ChatGPT | Unterstützung bei der Erstellung einer vollständigen Installations- und Ausführungsanleitung für den Prüfer. | README.md | Wie muss die Installationsanleitung aufgebaut sein, damit der Prüfer die Anwendung eigenständig einrichten und ausführen kann? ChatGPT unterstützte bei der Erstellung einer schrittweisen Anleitung, insbesondere zur Einrichtung der virtuellen Python-Umgebung, Installation der Abhängigkeiten, Generierung und Konfiguration des Secret Keys in einer .env-Datei sowie zur Initialisierung der Datenbank und zum Starten der Flask-Anwendung. |
| 12 | ChatGPT | Unterstützung bei der Bereitstellung einer initialisierten SQLite-Datenbank für die Abgabe. | instance/skillbridge.sqlite, README.md | Wie kann eine initialisierte SQLite-Datenbank trotz des Ausschlusses des instance-Verzeichnisses in der .gitignore gezielt in das Repository aufgenommen werden? ChatGPT unterstützte bei der Erstellung einer neuen Datenbank mit den vorhandenen fiktiven Beispieldaten, der Überprüfung ihrer Integrität und Fremdschlüsselbeziehungen sowie der gezielten Versionierung mittels git add -f. |
| 13 | ChatGPT | Unterstützung bei der abschließenden Abgabevorbereitung des Repositorys. | Git-Repository | Im Rahmen der abschließenden Überprüfung des Repositorys hinsichtlich seiner Vollständigkeit und Abgabebereitschaft empfahl ChatGPT die Verwendung eines Git-Tags zur eindeutigen Kennzeichnung des Abgabestands. Dadurch bleibt die eingereichte Version auch bei einer anschließenden Weiterentwicklung des Projekts nachvollziehbar und reproduzierbar.|

