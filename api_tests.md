# Testen unserer externen REST API

## Step by Step Anleitung

1. **Datenbank initialisieren und Server starten:** Da kein zentraler Server läuft, wird die lokale Datenbank zunächst mit den Testdaten befüllt.
   ```
   flask --app app init-db
   flask --app app run
   ```

2. **Als Unternehmen anmelden:** Im Browser `http://127.0.0.1:5000/login` öffnen und mit einem Unternehmenskonto aus den Beispieldaten anmelden:
   * **Benutzername:** `kontakt@rheinwerk-logistik.example`
   * **Passwort:** `Demo123!`

3. **API Key generieren:** In der Seitenleiste auf Einstellungen (`/settings`) wechseln, einen neuen API Key erzeugen und den einmalig angezeigten Schlüssel kopieren.

4. **Projekte auslesen (`GET /api/projects`):** Den kopierten Schlüssel für `<API_KEY>` einsetzen und im Terminal ausführen:
   ```
   curl.exe -i [http://127.0.0.1:5000/api/projects](http://127.0.0.1:5000/api/projects) -H "Authorization: Bearer <API_KEY>"
   ```
   * **Erwartetes Ergebnis:** Statuscode `200 OK` und eine JSON Liste aller Projekte des angemeldeten Unternehmens unter `"projects"`.

5. **Neues Projekt anlegen (`POST /api/projects`):** Den kopierten Schlüssel für `<API_KEY>` einsetzen und im Terminal ausführen:
   ```
   curl.exe --% -i -X POST [http://127.0.0.1:5000/api/projects](http://127.0.0.1:5000/api/projects) -H "Authorization: Bearer <API_KEY>" -H "Content-Type: application/json" -d "{\"title\": \"Backend Entwickler\", \"description\": \"Unterstuetzung bei der Flask API\"}"
   ```
  