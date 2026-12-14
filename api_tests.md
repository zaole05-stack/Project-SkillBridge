# Testen unserer externen REST API

## Step by Step Anleitung

1. **Server starten (Datenbankinitialisierung optional):** Starte den lokalen Entwicklungsserver. Falls noch keine Datenbank existiert oder die Beispieldaten zurückgesetzt werden sollen, kann optional vorab `init-db` ausgeführt werden:
   ```bash
   # Optional zum Zurücksetzen der Datenbank:
   flask --app app init-db

   # Server starten:
   flask --app app run
   ```

2. **Als Unternehmen anmelden:** Öffne im Browser `http://127.0.0.1:5000/login` und melde dich mit einem Unternehmenskonto aus den Beispieldaten an:
   * **Benutzername:** `kontakt@rheinwerk-logistik.example`
   * **Passwort:** `Demo123!`

3. **API Key generieren:** Wechsle in der Seitenleiste auf **Einstellungen** (`/settings`), erzeuge einen neuen API Key und kopiere den einmalig angezeigten Schlüssel.

4. **Projekte auslesen (`GET /api/projects`):** Ersetze `<API_KEY>` durch den kopierten Schlüssel und führe den passenden Befehl für dein Betriebssystem aus.

   **Windows (PowerShell):**
   ```powershell
   curl.exe -i [http://127.0.0.1:5000/api/projects](http://127.0.0.1:5000/api/projects) -H "Authorization: Bearer <API_KEY>"
   ```

   **macOS und Linux (Terminal):**
   ```bash
   curl -i [http://127.0.0.1:5000/api/projects](http://127.0.0.1:5000/api/projects) -H "Authorization: Bearer <API_KEY>"
   ```

   * **Erwartetes Ergebnis:** Statuscode `200 OK` und eine JSON Liste aller Projekte des angemeldeten Unternehmens unter `"projects"`.

5. **Neues Projekt anlegen (`POST /api/projects`):** Ersetze `<API_KEY>` durch den kopierten Schlüssel und führe den passenden Befehl für dein Betriebssystem aus.

   **Windows (PowerShell):**
   ```powershell
   curl.exe --% -i -X POST [http://127.0.0.1:5000/api/projects](http://127.0.0.1:5000/api/projects) -H "Authorization: Bearer <API_KEY>" -H "Content-Type: application/json" -d "{\"title\": \"Backend Entwickler\", \"description\": \"Unterstuetzung bei der Flask API\"}"
   ```

   **macOS und Linux (Terminal):**
   ```bash
   curl -i -X POST [http://127.0.0.1:5000/api/projects](http://127.0.0.1:5000/api/projects) -H "Authorization: Bearer <API_KEY>" -H "Content-Type: application/json" -d '{"title": "Backend Entwickler", "description": "Unterstuetzung bei der Flask API"}'
   ```

   * **Erwartetes Ergebnis:** Statuscode `201 Created` mit dem neu angelegten Projektobjekt als JSON Antwort sowie Sichtbarkeit des Projekts im Dashboard.