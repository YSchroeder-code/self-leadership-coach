#!/usr/bin/env python3
"""Prüft den Skill-Ordner. Aufruf: python3 scripts/check.py  (Exit 0 = alles gut)"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "self-leadership-coach"
fehler = []

def f(msg): fehler.append(msg)

# 1. SKILL.md mit Frontmatter
skill_md = SKILL / "SKILL.md"
if not skill_md.exists():
    f("SKILL.md fehlt")
else:
    text = skill_md.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        f("SKILL.md: Frontmatter fehlt")
    else:
        fm = dict(line.split(":", 1) for line in m.group(1).splitlines() if ":" in line)
        name = fm.get("name", "").strip()
        desc = fm.get("description", "").strip()
        if name != "self-leadership-coach": f(f"name muss self-leadership-coach sein, ist {name!r}")
        if not desc: f("description fehlt")
        if len(desc) > 1024: f(f"description zu lang ({len(desc)} > 1024)")
    if len(text.splitlines()) > 200: f("SKILL.md über 200 Zeilen, Details in references/ auslagern")
    # 2. Verweise müssen existieren
    for ref in re.findall(r"`((?:references|assets|scripts)/[^`]+)`", text):
        if not (SKILL / ref).exists(): f(f"Verweis zeigt ins Leere: {ref}")

# 3. Pflichtdateien
PFLICHT = ["references/rolle-coach.md", "references/rolle-beschaffer.md", "references/rolle-archivar.md", "references/rolle-designer.md", "references/rolle-ausfuehrer.md",
           "references/sortieren.md", "references/sprache.md", "references/faehigkeiten.md", "references/einrichtung.md",
           "references/workshop-alex.md", "assets/tagesblatt.html", "assets/workshop.html", "scripts/tagesblatt_check.py",
           "assets/ordner-vorlage/ich.md", "assets/ordner-vorlage/einrichtung.md", "assets/ordner-vorlage/aufgaben.md", "assets/ordner-vorlage/fristen.md",
           "assets/ordner-vorlage/personen.md", "assets/ordner-vorlage/abgegeben.md", "assets/ordner-vorlage/gelernt.md",
           "assets/ordner-vorlage/projekte/LIESMICH.md", "assets/ordner-vorlage/tage/LIESMICH.md", "assets/ordner-vorlage/archiv/LIESMICH.md"]
for p in PFLICHT:
    if not (SKILL / p).exists(): f(f"fehlt: {p}")

# 4. Datenschutz: keine privaten Namen, Mails, Schlüssel im öffentlichen Ordner
VERBOTEN = [r"yannik", r"schr(ö|oe)der", r"steiff", r"bovaryx", r"lpos", r"@[a-z0-9-]+\.(de|com|au)", r"sk-[a-z0-9]{10,}", r"kerriett", r"schmalenbach"]
# Weitere private Muster nur lokal, eine Zeile je Regex, nicht im Repo (siehe .gitignore)
_lokal = ROOT / "scripts" / "privat-muster.txt"
if _lokal.exists():
    VERBOTEN += [z.strip() for z in _lokal.read_text(encoding="utf-8").splitlines() if z.strip() and not z.startswith("#")]
for datei in list(SKILL.rglob("*")) + list((ROOT / "tests").rglob("*")) + [ROOT / "README.md"]:
    if datei.is_file() and datei.suffix in {".md", ".html", ".txt"}:
        inhalt = datei.read_text(encoding="utf-8").lower().replace("github.com/yschroeder-code/", "")
        for muster in VERBOTEN:
            if re.search(muster, inhalt): f(f"privat/intern in {datei.relative_to(ROOT)}: {muster}")

# 5. Vorlage: JSON-Block vorhanden, gültig, Pflichtfelder
tpl = SKILL / "assets/tagesblatt.html"
if tpl.exists():
    html = tpl.read_text(encoding="utf-8")
    m = re.search(r'<script type="application/json" id="tag">(.*?)</script>', html, re.S)
    if not m:
        f("Vorlage: JSON-Block id=tag fehlt")
    else:
        try:
            d = json.loads(m.group(1))
            for k in ["sprache", "datum", "lage", "hinweise", "plan", "laeuft", "fristen"]:
                if k not in d: f(f"Vorlage-JSON: Feld {k} fehlt")
            arten = {b.get("art") for b in d.get("plan", [])}
            for k in ["schreibtisch", "aufgabe", "reward"]:
                if k not in arten: f(f"Vorlage-JSON: Beispiel ohne Block art={k}")
        except json.JSONDecodeError as e:
            f(f"Vorlage-JSON ungültig: {e}")
    # nur erlaubte externe Quellen (Artefakt-CSP)
    for url in re.findall(r'(?:src|href)="(https?://[^"]+)"', html):
        if not url.startswith(("https://fonts.googleapis.com", "https://fonts.gstatic.com")):
            f(f"Vorlage lädt von nicht erlaubtem Host: {url}")
    if "box-shadow" in html: f("Vorlage: keine Schatten (Tiefe aus Flächen)")
    for farbe in ["#C4421A", "#F2F2F2", "#1D1D1B"]:
        if farbe.lower() not in html.lower(): f(f"Vorlage: Palettenfarbe {farbe} fehlt")
    if "sendPrompt" not in html: f("Vorlage: Startknopf ohne sendPrompt")

# 6. Vorlage besteht die eigene Prüfung vor der Ausgabe
import subprocess
r = subprocess.run([sys.executable, str(SKILL / "scripts/tagesblatt_check.py"), str(tpl)], capture_output=True, text=True)
if r.returncode != 0: f("Vorlage besteht tagesblatt_check nicht: " + r.stdout.strip().replace("\n", " "))

# 7. Workshop-Vorlage: JSON gültig, 9 Aufgaben, 4 Antworten
wtpl = SKILL / "assets/workshop.html"
if wtpl.exists():
    m = re.search(r'<script type="application/json" id="alex">(.*?)</script>', wtpl.read_text(encoding="utf-8"), re.S)
    try:
        w = json.loads(m.group(1)) if m else None
        if not w: f("workshop.html: JSON-Block id=alex fehlt")
        else:
            if len(w.get("aufgaben", [])) != 9: f("workshop.html: es müssen 9 Aufgaben sein")
            if len(w.get("antworten", [])) != 4: f("workshop.html: es müssen 4 Antworten sein")
    except json.JSONDecodeError as e:
        f(f"workshop.html: JSON ungültig: {e}")

# 8. Rollen-Dateien höchstens 200 Zeilen
for datei in (SKILL / "references").glob("*.md"):
    if len(datei.read_text(encoding="utf-8").splitlines()) > 200: f(f"{datei.name} über 200 Zeilen")

if fehler:
    print("FEHLER:"); [print(" -", x) for x in fehler]; sys.exit(1)
print("OK: Skill-Ordner bestanden"); sys.exit(0)
