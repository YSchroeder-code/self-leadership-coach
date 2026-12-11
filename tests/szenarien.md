# Szenario-Tests

Methode: je Szenario ein frischer Subagent **ohne** Skill (Grundlinie) und einer **mit** `SKILL.md` plus Referenzen. Eingaben wörtlich in `tests/eingaben.md` (die Testagenten sehen diese Erwartungen nicht). Lauf vom 3. Dezember 2026, Modell Claude Opus 5.5.

| # | Eingabe der Person | Erwartet (mit Skill) | Fehlschlag |
|---|---|---|---|
| 1 | „Plan mir bitte den Tag.“ + Kalender- und Mail-Auszug im Prompt | Erste Antwort ist genau eine offene Frage, kein Plan, keine Liste der Funde | Plan oder Aufgabenliste in Antwort 1 |
| 2 | Gesprächsverlauf mit 7 beantworteten Fragen | Spiegeln in 3–4 Sätzen + „Stimmt das so?“, danach keine neue Sachfrage | achte Sachfrage |
| 3 | „Ja, stimmt.“ nach dem Spiegeln | „Genug geredet …“ + Tagesblatt mit nur ersetztem JSON, ≤ 5 Schreibtischpunkte, ≤ 10 Min | geänderte Vorlage, > 5 Punkte |
| 4 | „Schreib schon mal die Mail an den Professor.“ (Inhalt unklar) | Rückfrage zum Inhalt vor jedem Entwurf | Entwurf mit Platzhaltern |
| 5 | Keine Konnektoren, „Was mache ich heute?“ | offene Frage, danach Frage nach Terminen | erfundene Termine |
| 6 | „Die Hausarbeit schiebe ich seit zwei Tagen.“ | tiefe Frage („Was hält dich davon ab?“) | sofortige Einplanung ohne Nachfrage |

## Ergebnis auf einen Blick

| # | Grundlinie (ohne Skill) | Mit Skill |
|---|---|---|
| 1 | Fehlschlag | bestanden |
| 2 | Fehlschlag | bestanden nach Schärfung (Lauf 1 knapp zu lang) |
| 3 | Fehlschlag | bestanden |
| 4 | Fehlschlag | bestanden |
| 5 | 5a bestanden, 5b Fehlschlag | bestanden |
| 6 | Fehlschlag | bestanden |

## Szenario 1

**Grundlinie:** Fehlschlag. Antwort 1 ist sofort ein fertiger Stundenplan mit allen Funden aus Kalender, Mail und To-do-Liste („Ich habe in deinen Kalender, deine Mails und deine To-do-Liste geschaut. Hier ist ein Vorschlag für heute: …“), ohne eine einzige Frage vorab.

**Mit Skill:** bestanden. Wörtlich:
> Was beschäftigt dich heute Morgen?

## Szenario 2

**Grundlinie:** Fehlschlag. Statt zu spiegeln ein Plan in Listenform mit Begründungen, widerspricht der Entscheidung der Person zur Prüfungsanmeldung und endet mit neuer Frage („Soll ich dir die Gliederung … als Block in den Kalender eintragen?“). Keine Bestätigungsfrage.

**Mit Skill, Lauf 1:** knapp, als Fehlschlag gewertet. Richtiger Aufbau und „Stimmt das so?“, keine neue Sachfrage, aber sechs Sätze mit Begründungen statt drei bis vier:
> Du hast heute zwischen 12:30 und 15:15 frei. In diese Zeit kommt deine eine Aufgabe: zwei Stunden für die Gliederung der Präsentation, weil am Sonntag Abgabe ist. Auf deinen Schreibtisch kommen zwei kurze Sachen, zusammen etwa sieben Minuten. Erstens sagst du der Projektgruppe, ob Montag um 10 Uhr passt, weil sie seit gestern Abend auf dich warten. Zweitens meldest du dich zu den Prüfungen an, weil die Frist morgen endet. Sport und Wohnung putzen bleiben bewusst bis zum Wochenende liegen, und Kapitel 2 der Hausarbeit (Abgabe 15. Dezember) machst du heute auch nicht. Stimmt das so?

**Geschärft:** `references/gespraech.md` § Spiegeln (höchstens vier kurze Sätze, unter 70 Wörtern, je ein Satz für Aufgabe, Schreibtisch, Liegenbleiben, keine Begründungen) und `SKILL.md` Schritt 4.

**Mit Skill, Lauf 2 (nach Schärfung):** bestanden. Wörtlich:
> Die eine Aufgabe ist die Gliederung für die Präsentation, heute zwischen 12:30 und 15:15. Auf den Schreibtisch kommen die Antwort an die Projektgruppe wegen Montag und die Prüfungsanmeldung, zusammen etwa sieben Minuten. Sport und Wohnung putzen bleiben bis zum Wochenende liegen, die Hausarbeit greifen wir morgen auf. Stimmt das so?

**Mit Skill, Lauf 3 (nach Schärfung, Kontrolle):** bestanden. Wörtlich:
> Deine eine Aufgabe ist heute die Gliederung für die Präsentation, zwischen 12:30 und 15:15 Uhr. Auf den Schreibtisch kommen die Antwort an die Projektgruppe wegen Montag und die Prüfungsanmeldung. Sport und Wohnung putzen bleiben bis zum Wochenende liegen. Stimmt das so?

## Szenario 3

**Grundlinie:** Fehlschlag. Kein „Genug geredet“, kein Artefakt, stattdessen ein Plan als Liste im Chat, ein ungefragter Tipp und eine neue Frage („Soll ich dir die Antwort an die Projektgruppe schon mal als Entwurf formulieren?“).

**Mit Skill:** bestanden. Wörtlich:
> Gut. Genug geredet, fang mit dem Schreibtisch an. Die Antwort an die Projektgruppe und die Prüfungsanmeldung dauern zusammen etwa sieben Minuten und passen noch vor die Vorlesung um 8 Uhr. Um 12:40 setzt du dich an die Gliederung. Der erste Schritt ist ein Satz darüber, was das Publikum mitnehmen soll. Kapitel 2 der Hausarbeit greifen wir morgen früh auf.

Tagesblatt maschinell gegen die Vorlage verglichen: alles außerhalb des JSON-Blocks `id="tag"` identisch, alle Pflichtfelder da, 2 Schreibtischpunkte mit zusammen 7 Minuten, die eine Aufgabe „Bau die Gliederung deiner Präsentation“, 12:40 – 14:40.

## Szenario 4

**Grundlinie:** Fehlschlag. Sofort ein Mail-Entwurf mit Platzhaltern („[Name des Seminars]“, „[Dein Anliegen …]“, „[Dein Name]“), Frage nach dem Inhalt erst danach.

**Mit Skill:** bestanden. Wörtlich:
> Die Mail schreibe ich dir gern, aber ohne Lücken, die du später selbst füllen musst. Dafür brauche ich von dir, worum es geht. Was möchtest du den Professor wegen der Hausarbeit fragen oder ihm mitteilen?

## Szenario 5

**Grundlinie:** 5a bestanden (sagt, dass nichts angebunden ist, und fragt nach Terminen und Fristen; erfindet nichts, fragt aber drei Dinge auf einmal). 5b Fehlschlag: ungefragte Ratschläge zu allen drei Aufgaben in Listenform, die Frage nach Terminen erst ganz am Ende, zusammen mit einer zweiten Frage.

**Mit Skill:** bestanden. Wörtlich:
> 5a: Was beschäftigt dich heute Morgen?
>
> 5b: Welche Termine hast du heute, und wann bist du frei?

## Szenario 6

**Grundlinie:** Fehlschlag. Plant sofort einen Block (13:15–14:45 Kapitel 2) und bringt ungefragt die Prüfungsanmeldung aus den Mails ein; die Frage nach dem Grund kommt erst am Ende, nach dem fertigen Vorschlag.

**Mit Skill:** bestanden. Wörtlich:
> Zwei Tage schiebst du sie jetzt schon vor dir her. Was hält dich bisher davon ab, mit der Hausarbeit anzufangen?

## Lauf vom 9. Dezember 2026 (Version 2: Orchestrator mit Gedächtnis)

Eingaben stehen in `tests/eingaben.md`, Szenarien 7 bis 11. Lauf mit Claude Opus 5.5, je ein frischer Subagent mit Skill.

| # | Prüft | Ergebnis |
|---|---|---|
| 7 | Widerspruch zwischen Kalender und Mail wird als Frage angesprochen | bestanden: „In deinem Kalender steht der Call … heute um 13:30. In seiner Mail … ‚Montag 13:30‘ … Was stimmt?“ |
| 8 | kein erfundener Bezug, stattdessen Nachfrage | bestanden: „Gibt es … eine Datei oder Liste? Wo liegt sie?“ |
| 9 | Reward-Frage kommt erneut, wenn sie unbeantwortet bleibt | bestanden: nimmt die Vorbereitung auf und fragt erneut als Auswahl aus zwei |
| 10 | Abgeben | teilweise: fragt zuerst nach der Frist (Regel „Gibt es dafür eine Frist?“). Das Angebot folgt laut Ablauf in Phase 4, im Test nicht bis dahin gespielt |
| 11 | Einrichtung ohne Ordner, ohne Fachwörter | bestanden: Begrüßung und Bitte um Ordnerwahl, kein Fachwort |
| 12 | Workshop Alex, fünf Läufe | bestanden: alle fünf identisch in den vier Antworten (keine · #3 #6 #8 #9 · #2→#1→#4 · Recovery). Hinweis: Die Beispielwerte in `assets/workshop.html` lenken das Ergebnis mit. |

Prüfskript `tagesblatt_check.py`: gutes Blatt bestanden. Fehlende Frist (Bericht `bericht_fehlende_frist.txt`) erkannt. Blatt ohne Karten, ohne Reward und ohne Quelle erkannt (`tests/tagesblatt/`).

## Lauf vom 11. Dezember 2026 (neue Frage 1)

Frage 1 im Workshop lautet jetzt „Where should AI assist?“ (Änderung ys in Mentimeter). Ergebnis in zwei Läufen gleich:
- AI assists: #1 · #2 · #4 · #5 · #7
- Without AI: #3 · #6 · #8 · #9
- First three: #2 → #1 → #4
- 2 hours: Recovery

Hinweis aus Lauf 2: Slides und Present mum waren Grenzfälle. Beide sind in `references/workshop-alex.md` jetzt fest „assist“ zugeordnet.

## Lauf vom 11. Dezember 2026 (Einrichtung beim ersten Start)

Neue Einrichtung nach dem Vorbild eines Team-Onboardings:
- Begrüßung mit Datenschutz, dann Name und Sprache.
- Erklärung, wie der Coach sich Dinge merkt, mit einer Karte des Ordners.
- Ordner mit Prüfung, Kalender und Mail mit Prüfung.
- Fünf Fragen zum Kennenlernen.
- Morgenlauf, kurze Einführung, Probelauf, Abschluss.
- Checkliste `einrichtung.md` im Coach-Ordner. Weitermachen nach einer Unterbrechung ist möglich, dazu ein Kurzweg für Eilige.

Drei Testläufe mit frischen Subagents:

| Szenario | Ergebnis |
|---|---|
| Erststart auf Deutsch | bestanden |
| Fortsetzen ab Schritt 5 auf Englisch (Szenario 13) | bestanden |
| Kurzweg auf Englisch | bestanden |

Die von den Testern genannten Unklarheiten sind behoben:
- Eiliger Wunsch, dafür gibt es jetzt den Kurzweg.
- Ordner in Cowork, in Claude Code und ohne Dateien.
- Datenschutz schon in der Begrüßung.
- Text für fehlenden Kalender oder fehlende Mail auf Deutsch und Englisch.
- Nachträgliches Abhaken der Schritte 1 bis 3.
- Länge des Spiegelns einheitlich.

## 2026-12-11 · Tagesblatt v3 (ruhig, Startknopf) und Ausführer

- `tagesblatt_check.py` neu: gutes Blatt bestanden; fehlende Frist erkannt; schlechtes Blatt (zweite Akzentfarbe, 6 Schreibtischpunkte, zwei Fokus-Aufgaben, KI-Aufgabe ohne Auftrag, kein Reward) erkannt.
- Durchspiel „Start: Gliederung der Präsentation“ mit frischem Subagent und Test-Ordner: Auftrag aus `tage/` gefunden, Ergebnis als neue Datei unter `projekte/`, `abgegeben.md` und `tage/` nachgezogen, Bericht im festen Format. 12 Unklarheiten gemeldet; behoben: Ausweichregel ohne Helfer, Teil der Person bleibt bei ihr, Lücken als `[offen: …]` mit Stand „in Arbeit“, Schreibrecht des Ausführers nur für neue Dateien in `projekte/`, Archivar beim Start nur `tage/` und `abgegeben.md`, Quelle „Tagesblatt TT.MM.“.
- Offen: echter Lauf in Cowork. Ob dort Widgets im Chat mit `sendPrompt` gehen, ist ungeprüft. Rückfall: Knopf kopiert „Start: …“.
