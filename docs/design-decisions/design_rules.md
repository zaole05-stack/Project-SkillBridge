# SkillBridge – Design Rules

**Stand 6. Dezember 2026 · UX/UI für das Full-Stack-Projekt StudyBees**

Diese Datei hält die bisherigen Gestaltungsentscheidungen für SkillBridge fest. Wenn der gewünschte Zustand vom zuletzt gezeigten Stand abweicht, steht der Umsetzungsstand bei der jeweiligen Regel.

## 1. Gemeinsames Seitenlayout

- Die internen Seiten erben `layoutApp.html`. Dieses Layout erweitert `base.html` und setzt die Sidebar links neben den Hauptinhalt. Die Sidebar liegt außerhalb des Content-Blocks und wird über `partials/sidebar.html` eingebunden.
- Bootstrap bildet die Grundlage für Raster, Abstände, Karten, Buttons und Eingabefelder. Gemeinsame Farben und Typografiewerte stehen als CSS-Variablen in `static/css/styles.css`. `static/css/fonts.css` bindet die lokalen Schriften ein. `static/css/sidebar.css` enthält die spezifischen Regeln für die Navigation.
- Ein umlaufender Innenabstand hält Sidebar und Inhalt von den Bildschirmrändern fern. Im gezeigten App-Wrapper übernimmt das `p-2 p-md-3`, also `0.5rem` auf kleinen Bildschirmen und `1rem` ab `md`.
- Der App-Rahmen ist auf die sichtbare Bildschirmhöhe ausgelegt. Die Seite als Ganzes bleibt im besprochenen Layout stehen. Wie lange Inhalte innerhalb dieses Rahmens gescrollt werden, ist noch offen.

## 2. Farben und Typografie

### Farbpalette

| CSS-Variable | Wert | Rolle |
| --- | --- | --- |
| `--color-background` | `#F7FAFB` | Seitenhintergrund |
| `--color-text` | `#212121` | Standard-Textfarbe |
| `--color-primary` | `#065464` | Primärfarbe in dunklem Petrol |
| `--color-secondary` | `#34ACBC` | Sekundärfarbe in hellem Petrol |
| `--color-neutral` | `#7A7D84` | Neutraler Grauton |
| `--color-white` | `#FFFFFF` | Weiß |

Die Werte stammen aus dem gezeigten `styles.css`. Die Logo-Entwürfe sind eine eigene Gestaltungsvorlage. Die konkreten Farbtokens für den Dunkelmodus sind im dokumentierten Stand offen.

### Schriften

- **Nunito** für Überschriften, **Inter** für Fließtext und die Grundschrift der Oberfläche. Formularelemente übernehmen die Schrift des umgebenden Layouts. Beide Schriften werden als lokale variable TTFs geladen.
- Die Grundtextgröße beträgt `1rem`, die Zeilenhöhe `1.5`. Die globale Überschriftenregel verwendet Nunito in `700`. Die vorgesehenen Größen für `h1`, `h2` und `h3` sind `2rem`, `1.5rem` und `1.25rem`. Bootstrap-Größenklassen können die visuelle Größe im jeweiligen Template festlegen, etwa `h3` für die Seitenüberschrift „Projekte verwalten“.

| Skala | Werte |
| --- | --- |
| Schriftgrößen | `s` = `0.75rem`, `m` = `1rem`, `l` = `1.25rem`, `xl` = `1.5rem`, `xxl` = `2rem` |
| Schriftgewichte | `light` = `300`, `regular` = `400`, `medium` = `500`, `semibold` = `600`, `bold` = `700`, `extrabold` = `800` |

## 3. Karten, Rundungen und Buttons

- Sidebar und Karten erhalten außen dieselbe Eckrundung. Die dafür besprochene Bootstrap-Klasse ist `rounded-4` auf dem äußeren Element. Das gilt für die Dashboard-Kacheln, den Suchfilter, Trefferkarten und die Einstellungsbereiche. Einige der gezeigten Templates hatten diese Vereinheitlichung noch vor sich.
- Die Schaltflächen innerhalb der Sidebar verwenden im gezeigten Stand `btn btn-light rounded-3 py-2`. Jeder Menüpunkt hat eine sichtbare, anklickbare Fläche. Karteninhalte liegen in `card-body`.
- In der Projektverwaltung ist „+ Projekt anlegen“ die hervorgehobene Aktion (`btn-primary`). Die Aktion der lokalen Projektsuche ist als sekundärer Button gestaltet.

## 4. Sidebar und Logo

- Das SkillBridge-Logo sitzt oben in der Sidebar und führt als Link zum Dashboard. Der gezeigte Aufbau verwendet `static/img/SkillBridge_logo.png` mit `width="64"` und einen SkillBridge-Schriftzug. Das Logobild verwendet eine feste Breite.
- Die Hauptnavigation ist vertikal. Profil und Abmelden sitzen am unteren Ende der Sidebar.

| Reihenfolge | Menüpunkt | Icon-Datei unter `static/img/` |
| --- | --- | --- |
| 1 | Dashboard | `dashboard.png` |
| 2 | Suche | `search.png` |
| 3 | Projekte | `projects.png` |
| 4 | Chat | `chat.png` |
| 5 | Einstellungen | `settings.png` |
| Unten | Profil | `profil.png` |
| Unten | Abmelden | — |

- **Gewünschtes Verhalten auf Geräten mit Maus.** Die Sidebar ist im Ruhezustand kompakt und zeigt die Navigationsicons. Sobald der Mauszeiger über der Sidebar liegt, erscheinen die Namen der Menüpunkte. Im letzten gemeldeten Test blieb die Sidebar dauerhaft aufgeklappt. Die Breiten und das Verhalten bei Tastaturfokus oder auf Touchgeräten sind noch offen.

## 5. Dashboard

Die Goodnotes-Skizze gibt Form, Größe und Position der vier Kacheln vor. Die Umsetzung nutzt das Bootstrap-Raster und die vorhandene Kartengestaltung. Auf schmalen Bildschirmen werden die Bereiche untereinander angeordnet.

| Position bei breitem Layout | Größe | Bisher vorgesehener Inhalt |
| --- | --- | --- |
| Links oben | Große Kachel über beiden kleinen Kacheln | Projektübersicht. Die Skizze sieht dort das aktuellste Projekt vor. |
| Links unten | Kleine Kachel | Schnellzugriff. Für Unternehmen wurde „Projekt erstellen“ als Direktaktion vorgesehen. |
| Daneben unten | Kleine Kachel | Inhalt offen. |
| Rechts | Hohe Kachel über beide Reihen | Mitteilungen. Die Skizze nennt Bewerbungen und Chatnachrichten. Die Anbindung der Inhalte ist offen. |

## 6. Suche und Ergebnisse

- Die Suchseite beginnt direkt mit dem Filterbereich. Die Filter umfassen **Standort** und **Skills**. Unternehmen suchen nach Freelancern, Freelancer nach offenen Projekten.
- Das Standortfeld bietet bei einer ungenauen Eingabe passende Städte zur Auswahl an. Ein angeklickter Vorschlag übernimmt den exakten Stadtnamen in das Feld. Eine bereits exakt erkannte Stadt kann direkt als Filter genutzt werden.
- Bis zu **drei unterschiedliche Skills** sind gleichzeitig auswählbar. Ausgewählte Skills bleiben als Chips sichtbar und lassen sich einzeln über `×` entfernen. Ein Treffer muss alle ausgewählten Skills abdecken.
- Die Aktion **„Filtern“** wendet die ausgewählten Kriterien an. Der Ergebnisbereich zeigt Trefferkarten oder nach der Suche einen Hinweis bei leerer Ergebnisliste.
- Eine Projektkarte zeigt den Projekttitel, den Firmennamen, bei vorhandenem Standort die Stadt und die Beschreibung. Im zuletzt gezeigten Entwurf ist die ganze Karte der Link zur Detailansicht des jeweiligen Projekts. Das Layout der Detailansicht ist noch offen. Für Freelancer-Treffer stehen Anzeigename, Berufsbezeichnung und Stadt zur Verfügung.

## 7. Projekte verwalten und anlegen

- **„Projekte verwalten“** ist der Bereich für Unternehmen. Die Seite zeigt eine Suche mit dem Platzhalter „Nach Projekt suchen“ und trennt laufende von abgeschlossenen Projekten. Für Freelancer erscheint ein Hinweis, dass die Seite Unternehmen vorbehalten ist.
- **„+ Projekt anlegen“** steht beim Seitentitel. Die gezeigte Kopfzeile ordnet Titel und Aktion auf kleinen Geräten untereinander und ab `sm` nebeneinander an.
- Das Formular zum Anlegen eines Projekts umfasst Titel und Beschreibung als Pflichtfelder sowie Start, Ende, Stadt, Land, die Option für vollständig remote durchführbare Projekte, Vergütungsart, Budgetspanne in Euro und gesuchte Skills. Die Vergütungsarten sind „Stundensatz“ und „Festpreis“. Der Submit-Button heißt „Projekt anlegen“.
- Das Formular gibt bei ungültigen Eingaben Rückmeldung. Nach erfolgreichem Anlegen führt der Ablauf zurück zur Projektverwaltung.

## 8. Einstellungen, Anmeldung und Profil

- **Einstellungen** sind in drei Karten gegliedert. Unter **Darstellung** wählen Nutzer „Hell“ oder „Dunkel“. Die Auswahl gilt für die laufende Sitzung. Unter **Benachrichtigungen** gibt es eine Checkbox als Platzhalter. Die dritte Karte bündelt **Datenschutz** und **Impressum**.
- **Anmeldung und Registrierung** verwenden E-Mail und Passwort. Bei der Registrierung kommen Passwortbestätigung und die Wahl zwischen Freelancer und Unternehmen hinzu. Der Ablauf führt anschließend zur rollenabhängigen Profileinrichtung. Bei vollständigem Profil führt die Anmeldung zum Dashboard.
- **Profileinrichtung** fragt bei Freelancern unter anderem Anzeigename, Berufsbezeichnung und Skills ab. Für Unternehmen stehen Unternehmensname, Branche und Website zur Verfügung. Beide Rollen können Stadt, Beschreibung und Profilbild hinterlegen. Die sichtbare Gestaltung der separaten Profilseite und des Chats ist im dokumentierten Stand noch offen.

