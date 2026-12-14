# Data Model

## Overview

SkillBridge ist eine Plattform, die Freelancer und Unternehmen zusammenbringt. Das Datenmodell basiert auf einer relationalen SQLite-Datenbank und bildet die zentralen Funktionen der Anwendung ab: Benutzerverwaltung, rollenabhängige Profile, Projektausschreibungen, Skills, Bewerbungen und den Nachrichtenaustausch. Zusätzlich werden Standortdaten für die Auswahl und Suche nach Städten sowie API-Schlüssel für den externen Zugriff durch Unternehmen verwaltet.

Die beiden Benutzergruppen besitzen eine gemeinsame Grundlage in der Tabelle `user`, werden jedoch durch separate, rollenspezifische Profiltabellen ergänzt. Unternehmen stellen Projekte bereit, auf die sich Freelancer bewerben können. Die Zuordnung von Skills unterstützt die Suche nach passenden Projekten und Freelancern.

## Entity-Relationship Diagram

Das folgende ER-Diagramm bildet die Tabellen, Attribute und Fremdschlüsselbeziehungen der implementierten Datenbank ab. Die Tabellen- und Attributnamen entsprechen den Bezeichnungen im SQL-Schema. Die Datentypen orientieren sich an den dort deklarierten SQLite-Datentypen.

```mermaid
erDiagram
    direction TB

    user ||--o| freelancer : has
    user ||--o| company : has
    user o|--o{ message : sends

    company ||--o{ project : creates
    company o|--o{ conversation : "participates in"
    company ||--o| api_key : owns

    freelancer ||--o{ freelancer_skill : has
    freelancer ||--o{ application : submits
    freelancer o|--o{ conversation : "participates in"

    project ||--o{ project_skill : requires
    project ||--o{ application : receives
    project o|--o{ conversation : "related to"

    skill ||--o{ freelancer_skill : "assigned to"
    skill ||--o{ project_skill : "assigned to"
    skill_group ||--o{ skill : contains

    conversation ||--o{ message : contains

    user {
        INTEGER id PK
        TEXT email UK
        TEXT password_hash
        TEXT role
        TEXT created_at
    }

    freelancer {
        INTEGER id PK,FK
        TEXT display_name
        TEXT profile_image
        TEXT job_title
        TEXT description
        TEXT city
        TEXT availability
        INTEGER weekly_capacity
        INTEGER hourly_rate_cents
    }

    company {
        INTEGER id PK,FK
        TEXT company_name
        TEXT industry
        TEXT description
        TEXT website
        TEXT city
        TEXT logo
    }

    project {
        INTEGER id PK
        INTEGER company_id FK
        TEXT title
        TEXT description
        TEXT start_date
        TEXT end_date
        TEXT status
        BOOLEAN full_remote
        TEXT city
        TEXT compensation_type
        INTEGER budget_min_cents
        INTEGER budget_max_cents
        TEXT created_at
    }

    application {
        INTEGER id PK
        INTEGER freelancer_id FK
        INTEGER project_id FK
        TEXT cover_letter
        TEXT cv_file
        TEXT status
        TEXT created_at
    }

    skill {
        INTEGER id PK
        TEXT name UK
        INTEGER group_id FK
    }

    skill_group {
        INTEGER id PK
        TEXT name UK
    }

    freelancer_skill {
        INTEGER freelancer_id PK,FK
        INTEGER skill_id PK,FK
        TEXT experience_level
    }

    project_skill {
        INTEGER project_id PK,FK
        INTEGER skill_id PK,FK
        BOOLEAN is_required
    }

    conversation {
        INTEGER id PK
        INTEGER company_id FK
        INTEGER freelancer_id FK
        INTEGER project_id FK
        TEXT company_last_read_at
        TEXT freelancer_last_read_at
        TEXT created_at
    }

    message {
        INTEGER id PK
        INTEGER conversation_id FK
        INTEGER sender_id FK
        TEXT body
        TEXT created_at
    }

    location {
        INTEGER id PK
        TEXT municipality_code
        TEXT city
        TEXT postal_code
        TEXT federal_state
        TEXT district
    }

    api_key {
        INTEGER id PK
        INTEGER company_id FK,UK
        TEXT key_hash UK
        TEXT created_at
    }
```

## Entities and Relationships

### Benutzerverwaltung und Profile

Die Tabelle `user` enthält die gemeinsamen Account- und Authentifizierungsdaten beider Benutzergruppen. Passwörter werden ausschließlich als Hash gespeichert. Über das Attribut `role` wird zwischen Freelancern und Unternehmen unterschieden.

Die Tabellen `freelancer` und `company` enthalten die jeweiligen profilspezifischen Informationen. Ihre Primärschlüssel sind gleichzeitig Fremdschlüssel auf `user.id`. Dadurch kann jeder Benutzer höchstens ein Freelancer-Profil und höchstens ein Unternehmensprofil besitzen. Die Anwendung stellt anhand der Benutzerrolle sicher, dass nur das zur Rolle passende Profil eingerichtet und verwendet wird. Da Registrierung und Profileinrichtung getrennte Schritte sind, kann ein Account zunächst ohne Profil existieren.

### Projekte und Bewerbungen

Unternehmen veröffentlichen Projektausschreibungen über die Tabelle `project`. Neben der Projektbeschreibung werden unter anderem der Projektzeitraum, der Status, der Arbeitsort und die Vergütungsart abgebildet. Geldbeträge wie Stundenlohn und Projektbudget werden als ganzzahlige Centbeträge gespeichert, um Rundungsprobleme bei der Speicherung zu vermeiden.

Die Tabelle `application` bildet die Verbindung zwischen Freelancern und ausgeschriebenen Projekten. Sie ermöglicht es, Bewerbungen zu speichern und ihren Bearbeitungsstatus nachzuvollziehen. Die Kombination aus `freelancer_id` und `project_id` ist eindeutig, sodass sich ein Freelancer nur einmal auf dasselbe Projekt bewerben kann.

### Skills und Zuordnung

Skills werden zentral in `skill` verwaltet und über `skill_group` thematisch gruppiert. Freelancer und Projekte greifen auf denselben Skill-Katalog zurück. Dadurch können angebotene Fähigkeiten und gesuchte Anforderungen einheitlich erfasst und für die Suche verwendet werden.

Die Zwischentabellen `freelancer_skill` und `project_skill` lösen die jeweiligen n:m-Beziehungen auf. Zusammengesetzte Primärschlüssel verhindern doppelte Skill-Zuordnungen. Das Datenmodell sieht darüber hinaus ein Erfahrungsniveau für Freelancer-Skills und eine Kennzeichnung verpflichtender Projekt-Skills vor.

### Konversationen und Nachrichten

Die Tabelle `conversation` bildet den Austausch zwischen einem Unternehmen und einem Freelancer ab. Eine Konversation kann zusätzlich einem Projekt zugeordnet werden. Die Zeitpunkte des jeweils letzten Lesezugriffs werden getrennt für beide Teilnehmer gespeichert.

Die eigentlichen Nachrichten werden in `message` gespeichert und jeweils einer Konversation sowie, sofern der Account noch existiert, einem Absender zugeordnet. Durch `ON DELETE SET NULL` bleiben die Konversationen und Nachrichten bei der Löschung eines Teilnehmers, Absenders oder Projekts grundsätzlich erhalten. Wird eine Konversation gelöscht, werden ihre Nachrichten durch `ON DELETE CASCADE` ebenfalls entfernt.

### Standortdaten

Die Tabelle `location` enthält deutsche Standortdaten und dient als Grundlage für die Städteauswahl, Validierung und Suche innerhalb der Plattform. Die Ortsangaben der Profile und Projekte werden als Text in `city` gespeichert. Da keine direkten Fremdschlüssel auf `location` bestehen, wird diese Tabelle im ER-Diagramm ohne Beziehung zu den übrigen Entitäten dargestellt.

### API-Zugriff

Die Tabelle `api_key` ermöglicht die Zuordnung eines API-Schlüssels zu einem Unternehmen. Durch eine Eindeutigkeitsbedingung auf `company_id` kann pro Unternehmen höchstens ein API-Schlüssel hinterlegt werden. Gespeichert wird der Hash des Schlüssels, nicht der Schlüssel im Klartext.

### Datenintegrität

Die Datenbank verwendet Primär- und Fremdschlüssel, Eindeutigkeitsbedingungen (`UNIQUE`), Pflichtfelder (`NOT NULL`) sowie `CHECK`-Constraints, um die Datenintegrität sicherzustellen. Unter anderem werden zulässige Benutzerrollen und Statuswerte, nichtnegative Geldbeträge sowie die Reihenfolge von Start- und Enddatum und von Mindest- und Höchstbudget geprüft. Die Fremdschlüsselprüfung wird bei regulären Datenbankverbindungen in `db.py` aktiviert. Indizes auf `message.conversation_id` und `location.city` unterstützen häufig verwendete Abfragen.

## Related Design Decisions

- [Datenbankzugriff – SQL oder SQLAlchemy](design-decisions/dd_datenbankzugriff.md)
- [Datenmodellierung der Benutzerrollen](design-decisions/dd_datenmodellierung_der_benutzerrollen.md)

