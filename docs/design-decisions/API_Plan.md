# [design decision API]

| Property | Value |
|--:|:--|
| **Status** | 🟢 Decided  |
| **Updated** | 13 DEC 2026 |
| **Lead** | [Björn Ole Zanzig](https://github.com/zaole05-stack/Project-SkillBridge/blob/18ed9057ba5088e15ed564e8cd78933ce1be4659/docs/contributors/Bjoern_Ole_Zanzig.md) |

## Problem Statement

Angebundene Unternehmen benötigen eine Schnittstelle, um bestehende Projektausschreibungen aus eigenen Systemen automatisiert in SkillBridge einzustellen und ihre aktiven Projekte für interne Auswertungen abzurufen, ohne die Weboberfläche manuell bedienen zu müssen. Es braucht also eine Möglichkeit, die Daten direkt mit anderer Software zu verknüpfen.

Daraus ergaben sich drei konkrete Architekturfragen:

* **Trennung von Weboberfläche und Schnittstelle:** Der erste Entwurf sah ein zentrales Routing Paket vor, das sowohl interne HTML Seiten als auch externe API Routen bündelt.
* **Anmeldung ohne Browser Sitzung:** Die Weboberfläche schützt Seiten über Sitzungsspeicherung . Externe Programme nutzen keinen Browser und benötigen eine Anmeldung per Schlüssel, bei der Zugangsdaten weder in der URL stehen noch im Klartext in der Datenbank gespeichert werden (um Kurs behandelt ohne hash-Speicherung aber um es realistische rzu machen  wollte ich es  ohne Klartextspeicherung umsetzen).
* **Ausgewogenes Verhältnis zwischen Standards und Aufwand:** Es gibt sehr umfangreiche Unternehmensrichtlinien und Standards (z.B. Zalando Guidelines) und geleichzeitig muss alles im Rahmen  eines Uni-Projekts bleiben.
## Decision

Nach Abstimmung im Team und Rücksprache mit Prof. Dr. Eck habe ich entschieden, das zentrale Routing Konzept zu verwerfen und stattdessen eine eigenständige externe REST API als separaten Flask Blueprint umzusetzen.

Die Entscheidung stützt sich auf folgende konkrete Festlegungen aus dem Entwicklungsprozess:

* **Kapselung als reiner externer API Blueprint:** Alle HTML Routen bleiben direkt in unserer `app.py`. Dadurch ist jedes Teammitglied selbst für sein Routing zuständig, ohne dass eine zentrale Verwaltung nötig ist. Das ist besonders den anderen Mitgliedern einfacher in der Umsetzung gefallen.
* **Reduktion auf zwei Kernendpunkte (`GET` und `POST`):** Ursprünglich mögliche weitere Operationen (`PATCH` zum Schließen und `DELETE` zum Löschen von Projekten) wurden bewusst gestrichen.
* **Authentifizierung per API Schlüssel mit SHA256 Hashing:** Unternehmen erzeugen in setting  einen zufälligen, Schlüssel, der nur einmalig im Browser angezeigt wird. In der SQLite Tabelle api_key wird ausschließlich der Hash gespeichert. Jeder neu erzeugte Schlüssel überschreibt einen vorhandenen Eintrag desselben Unternehmens, sodass pro Firma maximal ein aktiver Schlüssel ohne zusätzliche Schlüsselhistorie existiert. 

## Regarded Options

| Option | Vorteile (Pro) | Nachteile (Con) | Belege und Commits |
| :--- | :--- | :--- | :--- |
| **Option 1: Zentrales Routing Paket für interne HTML Seiten und externe API** (verworfen) | Einheitliche Ordnerstruktur für alle Routen der gesamten Webanwendung. Somit soll es übersichtlich bleiben und merge Konflikte vermeiden | Starke Abhängigkeit von meiner Struktur von allen Mitgliedern, eine Lösung ist nur gut wenn sie von ausreichend Personen gewünscht oder geduldet ist. | Frühe Blueprint Struktur: [cb83c0b](https://github.com/zaole05-stack/Project-SkillBridge/commit/cb83c0b8c81007b5db93ad854bb1343af7bf2818), [ab3a7a3](https://github.com/zaole05-stack/Project-SkillBridge/commit/ab3a7a3228e5d1d9b10d70e9d0717612b59a2215), [7ddb354](https://github.com/zaole05-stack/Project-SkillBridge/commit/7ddb354aead00320adedfb1021499fc31e6d2c1a) |
| **Option 2: Erweiterter Funktionsumfang mit `PATCH`, `DELETE` und Skill Zuordnung** (verworfen) | Vollständige Verwaltung von Projekten über die externe Schnittstelle. | Deutlich höherer Prüfaufwand ohne direkten Mehrwert für den Hauptanwendungsfall. | [771eb75](https://github.com/zaole05-stack/Project-SkillBridge/commit/771eb754f7417f0118132c2ab5989676fa930dbd) und [a4d0bf5](https://github.com/zaole05-stack/Project-SkillBridge/commit/a4d0bf57b0a1620bac6be2dcaf9f89b4cc48c4f5) |
| **Option 3: Eigenständiger externer REST API Blueprint (`GET` und `POST`) mit Hash Schlüsselprüfung** (gewählt) | Klare Trennung zwischen Weboberfläche und externer Schnittstelle, wenige Abhängigkeiten im Team, keine Klartextspeicherung der Schlüssel und direkte Nutzung von project_logic.py. | Eingabeprüfungen müssen direkt im Python Code gepflegt werden, und ein verlorener API Schlüssel muss neu erzeugt werden. | Umbau app.py: [9a7f4f4](https://github.com/zaole05-stack/Project-SkillBridge/commit/9a7f4f4bfd4cff283e69e5cf02a16cd16d385630), [12b1e67](https://github.com/zaole05-stack/Project-SkillBridge/commit/12b1e67018adf09b2949ceaf178d7aba0a511249); Tabelle `api_key`: [40ad23a](https://github.com/zaole05-stack/Project-SkillBridge/commit/40ad23ab77a3500d9482ff3e9e916cb31c0241de); Umsetzung externe_api.py: [771eb75](https://github.com/zaole05-stack/Project-SkillBridge/commit/771eb754f7417f0118132c2ab5989676fa930dbd), [bd900af](https://github.com/zaole05-stack/Project-SkillBridge/commit/bd900afac95299e12347ccdf5991e5387eb405b5), [a4d0bf5](https://github.com/zaole05-stack/Project-SkillBridge/commit/a4d0bf57b0a1620bac6be2dcaf9f89b4cc48c4f5); Integration settings und app.py: [cd677f2](https://github.com/zaole05-stack/Project-SkillBridge/commit/cd677f2adbec5d24981470792c80f5df4967fbcf), [7b54ce3](https://github.com/zaole05-stack/Project-SkillBridge/commit/7b54ce3606b7906b370de97126785e73643eec77); [API Tests](https://github.com/zaole05-stack/Project-SkillBridge/blob/main/api_tests)|