### Eine Entscheidung über eine Bewerbung ist endgültig

#### Meta

- **Status** – Decided
- **Updated** – 07-Dec-2026

#### Problem statement

Unternehmen sollen Bewerbungen annehmen oder ablehnen können. Offen war, ob eine Entscheidung später geändert werden darf und ob das Annehmen weitere Folgen haben soll, z. B. das Projekt auf „in Arbeit“ setzen.

#### Decision

Ich (Jassin Salem) habe entschieden, dass nur Bewerbungen mit dem Status `pending` geändert werden können. Eine Entscheidung ist damit endgültig. Der wichtigste Grund: Der Freelancer sieht seinen Status in „Projekte verwalten“ und soll sich darauf verlassen können. Die Regel steht direkt im `UPDATE` (`AND status = 'pending'`) und gilt damit auch, wenn ein Formular aus einem alten Browser-Tab erneut abgeschickt wird. Das Projekt bleibt beim Annehmen bewusst auf `open`, damit Unternehmen bei Bedarf mehrere Freelancer annehmen können und bei einem Absprung weiterhin Zugriff auf die übrigen Bewerbungen behalten.

#### Regarded options

| Variante | Vorteil | Nachteil |
| --- | --- | --- |
| **Nur `pending` änderbar, Entscheidung endgültig** | Klarer, verlässlicher Status für Freelancer. Doppelte Klicks bleiben ohne Wirkung. | Ein versehentlicher Klick lässt sich nicht rückgängig machen. |
| Status jederzeit änderbar | Fehler lassen sich korrigieren | Ein Freelancer kann eine Zusage verlieren, ohne es zu merken. |
| Beim Annehmen Projekt auf `in_progress` setzen und andere Bewerbungen ablehnen | Bildet den echten Ablauf für Einzelvergaben direkt ab | Unternehmen können nicht mehrere Freelancer für ein Projekt annehmen, und bei einem Absprung sind alle anderen Bewerber bereits automatisch abgelehnt. |

**Nachweis:** [51293f4](https://github.com/zaole05-stack/Project-SkillBridge/commit/51293f4).