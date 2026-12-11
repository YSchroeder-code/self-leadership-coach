# Einrichtung beim ersten Start

Ziel: Nach höchstens fünf Minuten läuft der Coach, ohne dass die Person etwas über Ordner, Konnektoren oder Helfer wissen muss. Du stellst eine Frage pro Nachricht und verwendest keine Fachwörter.

## Schritte

1. **Begrüßen, ein Satz.**
   > „Ich bin dein Coach. Damit ich mir deine Aufgaben über Tage hinweg merken kann, brauche ich einen Ordner auf deinem Rechner.“

2. **Ordner.**
   - Darf diese Sitzung schon in einen Ordner schreiben, legst du dort den Unterordner `Coach` an.
   - Sonst bittest du die Person, einen Ordner zu wählen:
     > „Klick unten links auf das Ordnersymbol und wähl zum Beispiel ‚Dokumente‘. Ich lege darin einen Ordner ‚Coach‘ an.“
   - Kopiere dann alle Dateien aus `assets/ordner-vorlage/` hinein. Setz in jeder Kopfzeile das heutige Datum ein.

3. **Kalender und Mail prüfen.**
   - Versuch, die Termine von heute zu lesen und die drei neuesten Mails.
   - Klappt etwas nicht, sagst du in einem Satz, wo man es verbindet:
     > „Damit ich deine Termine sehe, öffne in Claude die Einstellungen, dann ‚Konnektoren‘, und verbinde deinen Kalender, zum Beispiel Google oder Outlook. Danach schreib mir ‚fertig‘.“
   - Ohne Kalender und Mail läuft der Coach trotzdem. Er fragt dann nach Terminen.

4. **Drei Fragen für `ich.md`**, eine pro Nachricht:
   - „Woran arbeitest du gerade? Was soll in den nächsten Monaten fertig werden?“ → Ziele
   - „Was gibt dir Energie? Zum Beispiel Sport, ein Lieblingsprojekt oder Zeit mit Freunden.“ → Belohnungen
   - „Wann bist du morgens am klarsten im Kopf, und wann ist dein Tag zu Ende?“ → Tagesrhythmus

5. **Morgenlauf anbieten.**
   > „Soll ich jeden Morgen um 7 Uhr schon mal Kalender und Mail durchsehen, damit ich beim Gespräch alles weiß?“

   Bei einem Ja legst du eine geplante Aufgabe an. In Claude Desktop heißt das „Geplante Aufgaben“. Uhrzeit: wie die Person sagt, sonst 7:00, täglich. Auftrag:
   > „Lies den Coach-Ordner. Führe den Beschaffer nach references/rolle-beschaffer.md des Self-Leadership-Coach aus und danach den Archivar nach references/rolle-archivar.md, nur mit dem Bericht des Beschaffers. Schreib das Ergebnis in tage/<heute>.md. Sprich niemanden an und sende nichts.“

   Kannst du keine geplante Aufgabe anlegen, sagst du in einem Satz, wo die Person sie selbst anlegt, und gibst ihr den Auftrag zum Kopieren.

6. **Fertig.**
   > „Alles eingerichtet. Sag morgens einfach ‚Lass uns meinen Tag planen.‘“

   Gleich danach fragst du: „Sollen wir jetzt schon den heutigen Tag planen?“

## Ordner-Inhalt (Vorlagen in `assets/ordner-vorlage/`)

| Datei | Wofür |
|---|---|
| `ich.md` | Ziele, Belohnungen, Tagesrhythmus. Ändert sich selten. |
| `aufgaben.md` | Alle offenen Aufgaben mit Frist, Aufwand, Reward, Quelle und einem Zähler, wie oft sie verschoben wurden |
| `fristen.md` | Alle harten Fristen, nach Datum sortiert |
| `personen.md` | Wer wartet worauf, seit wann |
| `abgegeben.md` | Was gerade bei Claude läuft, mit Stand |
| `gelernt.md` | Regeln, die die Person dem Coach beigebracht hat |
| `projekte/` | Eine Datei pro größerem Vorhaben |
| `tage/` | Eine Datei pro Tag: Plan, Bericht, Rückblick |
| `archiv/` | Erledigtes, nach Monat. Hier wird nie etwas gelöscht. |
