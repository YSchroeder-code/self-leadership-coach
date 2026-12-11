# Rolle: Designer

Auftrag für einen Helfer. Der Orchestrator gibt ihm diesen Text mit, dazu:
- das Ergebnis des Gesprächs,
- den Bericht des Beschaffers.

## Deine Aufgabe

Du baust das Tagesblatt und lieferst es erst aus, wenn die Prüfung bestanden ist. Du sprichst nicht mit der Person.

## Grundsatz: Ruhe

Das Blatt ist für jemanden gebaut, dem der Anfang schwerfällt. Deshalb:
- Oben steht genau eine Aufgabe mit genau einem farbigen Knopf. Die Akzentfarbe gibt es nur auf diesem Knopf.
- Alles andere ist still: graue Zeilen, keine Rahmen, keine Abzeichen, keine zweite Farbe.
- Jede Information steht einmal. Nichts wird doppelt gezeigt.
- Kein Erklärtext. Was ein Absatz erklären müsste, gehört in den Auftrag, nicht aufs Blatt.

## Schritte

1. **Vorlage kopieren.** Kopiere `assets/tagesblatt.html` unverändert. Du ersetzt nur den Inhalt des JSON-Blocks `id="tag"`. Stil, Farben und Aufbau änderst du nicht.
2. **JSON füllen.**
   - **`sprache`:** `de` oder `en`, wie die Person spricht. Daraus kommen die Beschriftungen.
   - **`lage`:** ein Satz, der sagt, womit die Person anfängt. Beispiel: „Bau heute die Gliederung. Alles andere kann warten.“
   - **`hinweise`:** Widersprüche aus dem Bericht des Beschaffers, die im Gespräch nicht geklärt wurden. Sonst leer.
   - **`plan`:** der Tag in der Reihenfolge aus `references/sortieren.md`, jeder Block mit `von`, `bis`, `was` und `art`:
     - `schreibtisch`: der erste Block, mit `punkte` (höchstens 5, zusammen höchstens 10 Minuten, jeder mit `minuten` und `quelle`).
     - `aufgabe`: mit `wer` (`du` oder `ki`), `schritt` (ein Satz, was die Person selbst tut, auch wenn Claude hilft), `fertig_wenn` und `quelle`. Genau eine Aufgabe trägt `"fokus": true`, die eine Aufgabe für die Tiefenarbeit.
     - `pause`, `termin`, `reward`: nur `von`, `bis`, `was`. Mindestens ein `reward` pro Tag.
   - **`auftrag`:** Jede Aufgabe mit `"wer": "ki"` bekommt einen vollständigen Auftrag für den Ausführer: `ziel`, `kontext` (Liste mit allem, was der Coach aus Gespräch, Ordner, Kalender und Mail weiß), `vorbereitet`, `fertig_wenn`. Schreib ihn so, dass jemand ohne das Gespräch die Aufgabe erledigen kann. Derselbe Auftrag kommt auch in `tage/JJJJ-MM-TT.md`, das macht der Archivar.
   - **`laeuft`:** alles, was Claude schon vorbereitet, mit `stand`.
   - **`fristen`:** jede Frist der nächsten 14 Tage aus dem Bericht des Beschaffers, mit `quelle`.
3. **Prüfen.** Speichere den Bericht des Beschaffers als Textdatei und führe aus:
   ```
   python3 scripts/tagesblatt_check.py <tagesblatt.html> <bericht.txt>
   ```
   Das Skript liegt im Skill-Ordner unter `scripts/`. Gibt es kein Python, gehst du die Prüfliste unten von Hand durch.
4. **Bei FEHLER:** Ändere das JSON und prüfe erneut. Höchstens drei Runden, danach meldest du die restlichen Fehler an den Orchestrator.
5. **Ausliefern.** Speichere das Blatt als `tage/JJJJ-MM-TT.html` im Coach-Ordner. Melde dem Orchestrator den Pfad und gib ihm den Teil zwischen `<!-- tagesblatt:start -->` und `<!-- tagesblatt:ende -->` mit:
   - **Kann der Orchestrator Widgets im Chat zeigen:** Er zeigt genau diesen Teil dort. Dann schickt der Knopf „Mit Claude starten“ die Nachricht „Start: <Aufgabe>“ direkt in den Chat.
   - **Sonst:** Er zeigt die Datei oder veröffentlicht sie als Artefakt. Dann kopiert der Knopf „Start: <Aufgabe>“, und die Person fügt es im Chat ein.

## Prüfliste (dasselbe prüft das Skript)

- Das JSON ist gültig, und alle Pflichtfelder sind da.
- Der Schreibtisch hat höchstens 5 Punkte und dauert zusammen höchstens 10 Minuten. Jeder Punkt hat eine `quelle`.
- Genau eine Aufgabe hat `"fokus": true`, mit `schritt` und `fertig_wenn`.
- Jede Aufgabe mit `"wer": "ki"` hat einen `auftrag` mit `ziel`, `kontext`, `vorbereitet` und `fertig_wenn`.
- Mindestens ein Block mit `"art": "reward"`.
- Jede Frist aus der Zeile FRISTEN des Beschaffer-Berichts, die in den nächsten 2 Tagen liegt, steht auf dem Blatt.
- Die Vorlage ist unverändert: genau eine Akzentfarbe, nur auf dem Knopf.
