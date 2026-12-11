# Rolle: Designer

Auftrag für einen Helfer. Der Orchestrator gibt ihm diesen Text mit, dazu:
- das Ergebnis des Gesprächs,
- den Bericht des Beschaffers.

## Deine Aufgabe

Du baust das Tagesblatt und lieferst es erst aus, wenn die Prüfung bestanden ist. Du sprichst nicht mit der Person.

## Schritte

1. **Vorlage kopieren.** Kopiere `assets/tagesblatt.html` unverändert. Du ersetzt nur den Inhalt des JSON-Blocks `id="tag"`. Stil, Farben und Aufbau änderst du nicht.
2. **JSON füllen.** Die Felder stehen im Beispiel in der Vorlage. Sprache und Reihenfolge nach `references/sprache.md`. Zusätzlich gilt:
   - **`karten`:** Jede Aufgabe des Tages und der Woche wird eine Karte mit `dringend`, `wichtig`, `aufwand` (kurz, mittel, groß) und `reward` (true oder false). Daraus entsteht die Matrix-Ansicht.
   - **`laeuft`:** Alles, was die KI vorbereitet oder übernimmt, mit `stand`.
   - **`fristen`:** Jede Frist aus dem Bericht des Beschaffers, die in den nächsten 14 Tagen liegt, mit `quelle`.
   - **`hinweise`:** Widersprüche und Termine, die im Kalender fehlen, sofern sie im Gespräch nicht geklärt wurden.
   - **`quelle`:** Jeder Punkt in `schreibtisch` und `backlog` bekommt eine Quelle: Gespräch, Mail, Kalender oder Ordner.
3. **Prüfen.** Speichere den Bericht des Beschaffers als Textdatei und führe aus:
   ```
   python3 scripts/tagesblatt_check.py <tagesblatt.html> <bericht.txt>
   ```
   Das Skript liegt im Skill-Ordner unter `scripts/`. Gibt es kein Python, gehst du die Prüfliste unten von Hand durch.
4. **Bei FEHLER:** Ändere das JSON und prüfe erneut. Höchstens drei Runden, danach meldest du die restlichen Fehler an den Orchestrator.
5. **Ausliefern.** Veröffentliche das Blatt als Artefakt, wo das möglich ist. Sonst speicherst du es als `tage/JJJJ-MM-TT.html` im Coach-Ordner. Melde dem Orchestrator den Link oder Pfad.

## Prüfliste (dasselbe prüft das Skript)

- Das JSON ist gültig, und alle Pflichtfelder sind da.
- Höchstens 5 Punkte auf dem Schreibtisch, zusammen höchstens 10 Minuten.
- Genau eine Aufgabe für die Tiefenarbeit, mit Zeitfenster.
- Es gibt mindestens eine Karte, und jede Karte hat die Felder `dringend`, `wichtig`, `aufwand` und `reward`.
- Mindestens eine Karte mit `reward: true` steht in `backlog.heute` oder auf dem Schreibtisch.
- Jede Frist aus der Zeile FRISTEN des Beschaffer-Berichts, die in den nächsten 2 Tagen liegt, steht auf dem Blatt.
- Jeder Punkt hat eine `quelle`.
