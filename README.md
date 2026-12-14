
# SkillBridge

## Konzept

SkillBridge ist eine Web-Anwendung, die kleine und mittelständische Unternehmen mit IT-Freelancern zusammenbringt.

Unternehmen können Projekte ausschreiben und geeignete Freelancer finden. Freelancer können ihre beruflichen Fähigkeiten in einem persönlichen Profil präsentieren, nach passenden Projekten suchen und sich auf diese bewerben. Beide Benutzergruppen können über die Plattform miteinander kommunizieren.

## Funktionen

- Registrierung und Anmeldung für Freelancer und Unternehmen
- Rollenabhängiges Dashboard
- Profileinrichtung und Profilverwaltung
- Projekterstellung und Projektverwaltung
- Projekt- und Freelancer-Suche mit Filtermöglichkeiten
- Bewerbungsmanagement
- Chat-Funktion
- Externe REST-API zum Abrufen und Erstellen eigener Projekte
- Light und Dark Mode

## Verwendete Technologien

- Python
- Flask
- SQLite
- HTML und CSS
- Jinja
- Bootstrap

## Installation und Ausführung

### 1. Repository klonen

```bash
git clone https://github.com/zaole05-stack/Project-SkillBridge.git
cd Project-SkillBridge
```

### 2. Virtuelle Python-Umgebung erstellen

```bash
python3 -m venv venv
```

Virtuelle Umgebung unter macOS oder Linux aktivieren:

```bash
source venv/bin/activate
```

Unter Windows (PowerShell):

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Abhängigkeiten installieren

```bash
python -m pip install -r requirements.txt
```

### 4. Secret Key konfigurieren

Einen individuellen Secret Key generieren:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Im Hauptverzeichnis des Projekts eine Datei namens `.env` erstellen und den generierten Schlüssel hinterlegen:

```env
SECRET_KEY=HIER_DEN_GENERIERTEN_SCHLUESSEL_EINFUEGEN
```

Die `.env`-Datei wird nicht in das Git-Repository aufgenommen.

### 5. Datenbank (optionale Initialisierung)

Das Repository enthält bereits eine initialisierte SQLite-Datenbank
(`instance/skillbridge.sqlite`) mit fiktiven Beispieldaten.
Eine erneute Initialisierung ist daher für die erstmalige Ausführung
der Anwendung nicht erforderlich.

Bei Bedarf kann die Datenbank mit folgendem Befehl auf ihren
ursprünglichen Zustand zurückgesetzt werden:

```bash
flask --app app init-db
```

**Achtung:** Eine erneute Initialisierung setzt die Datenbank zurück.
Bereits gespeicherte Änderungen gehen dabei verloren.

### 6. Anwendung starten

```bash
flask --app app run
```

Die Anwendung ist anschließend unter http://127.0.0.1:5000 erreichbar.

Über die Registrierungsseite kann ein neues Freelancer- oder Unternehmenskonto angelegt werden.

## Projektdokumentation

- [Dokumentationsübersicht](docs/README.md)
- [Product Discovery](docs/product-discovery/README.md)
- [Value Proposition](docs/01-value-proposition.md)
- [Data Model](docs/02-data-model.md)
- [Design Decisions](docs/design-decisions/README.md)
- [Contributors](docs/contributors/README.md)

## Projektkontext

SkillBridge wurde im Rahmen der Lehrveranstaltung Full-Stack Web Development an der Hochschule für Wirtschaft und Recht Berlin entwickelt.
