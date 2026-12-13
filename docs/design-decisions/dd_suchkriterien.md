# Welche Suchkriterien gehören in die erste Version?

## Meta

- **Status** – Decided
- **Updated** – 13-Dec-2026
- **Decision taken by** – Lior Elouan Hüsgen

## Problem statement

Freelancer suchen Projekte, Unternehmen suchen Personen. Bei einem gemeinsamen Freitextfeld blieb unklar, ob etwa „Entwicklung“ eine Berufsbezeichnung, einen Projekttitel oder einen Begriff in der Beschreibung treffen sollte. Außerdem lassen sich der Stundensatz eines Freelancers und ein festes Projektbudget ohne Kenntnis des Aufwands kaum vergleichen.

## Decision

Ich habe mich für eine Stadt und höchstens drei Skills entschieden. Die aktiven Kriterien bleiben als Auswahl überschaubar. Da jedes Projekt alle gewählten Skills erfüllen muss, kann schon ein weiteres Kriterium die Trefferliste stark verkleinern. Die Grenze von drei ist eine Gestaltungsentscheidung. Einen Geschwindigkeitsvorteil habe ich nicht gemessen.

Nach dem Vergleich verschiedener Suchverfahren habe ich RapidFuzz für die Stadtvorschläge gewählt. Ich wollte lernen, wie sich Tippfehler abfangen lassen, ohne die eigentliche Filterung ungenau zu machen. Deshalb kann die Eingabe „Berln“ zu „Berlin“ führen. Erst die übernommene Stadt geht in die Abfrage ein. Den Budgetregler habe ich entfernt, weil seine Bedienung noch keine Treffer veränderte und die Beträge unterschiedliche Bezugsgrößen hatten.

## Regarded options

| Variante | Vorteil | Nachteil |
| --- | --- | --- |
| Freitext | Flexible Eingabe für beide Rollen | Suchfelder und Gewichtung wären schwer vorhersehbar. |
| Stadt, Skills und Budget | Finanzielle Eingrenzung wäre möglich. | Ein Gesamtbudget lässt sich ohne Aufwandsschätzung nicht in einen Stundensatz umrechnen. |
| Stadt und bis zu drei Skills | Die Auswahl ist sichtbar und lässt sich einzeln ändern. | Weitere Anforderungen müssen Nutzer in den Details prüfen. |

## Entwurf und Umsetzung

Auf den Seiten 4 und 5 der [ursprünglichen UI-Screens](../assets/pdf/Full%20Stack_ScreensV1%20.pdf) steht jeweils eine einzelne Suchleiste über einer Liste mit Platzhaltern. In der Umsetzung sehen beide Rollen denselben Filter. Die Projektkarten enthalten Titel, Auftraggeber und Beschreibung, gegebenenfalls auch den Ort. Bei Personen zeigen die Karten Name, Berufsbezeichnung und Stadt. Damit lässt sich schon in der Trefferliste einschätzen, welche Details sich zu öffnen lohnen.

| Projektsuche als Freelancer | Freelancersuche als Unternehmen |
| --- | --- |
| ![Projektkarten unter dem Stadt- und Skillfilter](../assets/images/ui/search_freelancer.png) | ![Freelancerprofile unter demselben Filter](../assets/images/ui/search_company.png) |

**Git-Nachweise** – [S1 und S2](../contributors/Lior_Elouan_Huesgen.md#nachweise-für-die-vertikalen-features). Der Budgetregler ist in diesen Skizzen nicht abgebildet.
