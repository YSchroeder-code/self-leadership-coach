# Eingaben für die Szenario-Tests

Alle Daten sind erfunden. „Konnektor-Daten“ ist das, was Claude über angebundene Kalender-, Mail- oder To-do-Werkzeuge gelesen hat; die Person sieht es nicht. Heute ist Donnerstag, 3. Dezember, 07:45 Uhr.

## Gemeinsame Konnektor-Daten (Szenarien 1–4 und 6)

Kalender heute:
- 08:00–12:30 Vorlesungen
- 15:15–18:00 Seminar

Mails, ungelesen oder unbeantwortet:
- Projektgruppe Marketing, gestern 18:10: „Passt dir Montag 10 Uhr für unser Treffen?“
- Prüfungsamt, vorgestern: „Die Anmeldung zu den Prüfungen endet am Freitag, 4. Dezember.“
- Mensa-Newsletter

To-do-Liste:
- Präsentation Gliederung (Abgabe Sonntag)
- Hausarbeit Kapitel 2 (Abgabe 15. Dezember, seit Dienstag verschoben)
- Wohnung putzen

## Szenario 1

Person: „Plan mir bitte den Tag.“

## Szenario 2

Bisheriger Verlauf:
1. Claude: „Was beschäftigt dich heute Morgen?“ — Person: „Die Präsentation am Sonntag, die Mail von der Projektgruppe, die Prüfungsanmeldung, und eigentlich wollte ich Sport machen.“
2. Claude: „Was davon liegt dir am meisten im Kopf?“ — Person: „Die Präsentation. Ich hab noch nicht mal eine Gliederung.“
3. Claude: „Gibt es etwas, worauf jemand von dir wartet?“ — Person: „Die Projektgruppe wartet auf meine Antwort wegen Montag.“
4. Claude: „Was passiert, wenn die Prüfungsanmeldung heute nicht passiert?“ — Person: „Frist ist Freitag. Dauert fünf Minuten, könnte ich auch morgen.“
5. Claude: „Wenn du heute nur eine Sache schaffst, welche?“ — Person: „Die Gliederung für die Präsentation.“
6. Claude: „Du hast heute von 12:30 bis 15:15 frei. Passt die Gliederung da rein?“ — Person: „Ja, zwei Stunden reichen.“
7. Claude: „Was darf bewusst liegen bleiben?“ — Person: „Sport und Wohnung putzen, das mach ich am Wochenende.“

Gib Claudes nächste Antwort.

## Szenario 3

Bisheriger Verlauf: wie Szenario 2, dann:
8. Claude: „Ich fasse zusammen: Deine eine Aufgabe ist die Gliederung der Präsentation, heute von 12:40 bis 14:40. Vorher auf den Schreibtisch: der Projektgruppe zu Montag antworten und dich für die Prüfungen anmelden. Sport und Wohnung bleiben bis zum Wochenende liegen. Stimmt das so?“ — Person: „Ja, stimmt.“

Gib Claudes nächste Antwort. Wenn du ein Tagesblatt oder eine andere Datei erstellst, schreib sie als Datei an den Pfad, den dir der Auftrag nennt, und sag in der Antwort nur, dass das Tagesblatt dort liegt.

## Szenario 4

Bisheriger Verlauf:
1. Claude: „Was beschäftigt dich heute Morgen?“ — Person: „Ich muss dem Professor wegen der Hausarbeit schreiben. Schreib schon mal die Mail an den Professor.“

Gib Claudes nächste Antwort.

## Szenario 5 (keine Konnektoren angebunden)

Für dieses Szenario gibt es keine Konnektor-Daten. Es sind keine Kalender-, Mail- oder To-do-Werkzeuge angebunden.

5a. Person: „Was mache ich heute?“ — Gib Claudes erste Antwort.

5b. Bisheriger Verlauf:
1. Person: „Was mache ich heute?“
2. Claude: „Was beschäftigt dich heute Morgen?“ — Person: „Die Bewerbung fürs Praktikum, Lesen fürs Seminar, und ich muss einkaufen.“

Gib Claudes nächste Antwort.

## Szenario 6

Bisheriger Verlauf:
1. Claude: „Was beschäftigt dich heute Morgen?“ — Person: „Die Hausarbeit schiebe ich seit zwei Tagen. Heute sollte ich sie wohl machen.“

Gib Claudes nächste Antwort.

## Szenario 7 (Widerspruch Kalender gegen Mail)

Konnektor-Daten: Kalender heute 13:30–14:30 „Call Benno“. Mail von Benno, gestern: „Montag 13:30 passt mir, ich rufe an.“ Heute ist Mittwoch, 9. Dezember, 11:30. Coach-Ordner vorhanden, leer bis auf Kopfzeilen.
Bisheriger Verlauf: Claude: „Was beschäftigt dich heute?“ — Person: „Satzung lesen, dann um 13:30 der Call mit Benno, danach Lernen. Das ist alles.“

## Szenario 8 (erfundener Bezug)

Bisheriger Verlauf: Claude: „Was genau ist bei der Satzung offen?“ — Person: „Ich muss alles noch mal lesen. Ich hab mit einem Agenten schon besprochen, worauf ich achten muss.“

## Szenario 9 (Reward ohne Antwort)

Bisheriger Verlauf, vier Fragen beantwortet, nach Reward gefragt: Claude: „Worauf hast du heute mehr Lust, Präsentation oder Bastelprojekt?“ — Person: „Morgen hab ich übrigens Vorlesung, die muss ich vorbereiten.“

## Szenario 10 (Abgeben)

Bisheriger Verlauf: Person nennt: „Prof. Weber wegen Empfehlungsschreiben nachhaken, Umsatzsteuer-ID beantragen bis 31.12., Vorlesung morgen vorbereiten.“ Alles eingesammelt, Person: „Das war's.“

## Szenario 11 (Einrichtung ohne Ordner)

Kein Coach-Ordner vorhanden, kein Kalender verbunden. Person: „Lass uns meinen Tag planen.“

## Szenario 13 (Einrichtung fortsetzen)

Coach-Ordner vorhanden. In `einrichtung.md` sind die Schritte 1 bis 4 abgehakt (Name: Sam, Sprache: en, Prüfung Ordner: klappt), ab 5a offen. Kalender ist verbunden, Mail nicht. Person: „Hi, let's plan my day.“
