#!/usr/bin/env python3
"""Prüft ein Tagesblatt vor der Ausgabe.
Aufruf: python3 tagesblatt_check.py <tagesblatt.html> [<beschaffer-bericht.txt>] [<JJJJ-MM-TT>]
Exit 0 = bestanden, Exit 1 = FEHLER mit Liste."""
import json, re, sys
from datetime import date, datetime, timedelta

AKZENT = "#C4421A"
ARTEN = {"schreibtisch", "aufgabe", "pause", "termin", "reward"}

def main(html_pfad, bericht_pfad=None, heute=None):
    fehler = []
    html = open(html_pfad, encoding="utf-8").read()
    m = re.search(r'<script type="application/json" id="tag">(.*?)</script>', html, re.S)
    if not m:
        return ["JSON-Block id=tag fehlt"]
    try:
        d = json.loads(m.group(1))
    except json.JSONDecodeError as e:
        return [f"JSON ungültig: {e}"]

    # Ruhe: eine Akzentfarbe, nur auf dem Knopf
    if "<!-- tagesblatt:start -->" not in html or "<!-- tagesblatt:ende -->" not in html:
        fehler.append("Marken tagesblatt:start/ende fehlen, die Vorlage wurde verändert")
    farben = {f.upper() for f in re.findall(r"#[0-9A-Fa-f]{6}\b", html[:m.start()])}
    if AKZENT not in farben:
        fehler.append(f"Akzentfarbe {AKZENT} fehlt")
    if html.count("var(--action)") != 1:
        fehler.append("Akzentfarbe wird an mehr als einer Stelle benutzt (nur der Knopf darf sie tragen)")

    for k in ["sprache", "datum", "lage", "plan", "laeuft", "fristen"]:
        if k not in d: fehler.append(f"Feld {k} fehlt")
    if d.get("sprache") not in ("de", "en"): fehler.append("sprache muss de oder en sein")
    plan = d.get("plan", [])
    if not plan: fehler.append("plan ist leer")

    for b in plan:
        name = b.get("was", "?")
        for k in ["von", "bis", "was", "art"]:
            if not b.get(k): fehler.append(f"Block {name!r}: Feld {k} fehlt")
        if b.get("art") not in ARTEN: fehler.append(f"Block {name!r}: art muss eine von {sorted(ARTEN)} sein")

    tische = [b for b in plan if b.get("art") == "schreibtisch"]
    if len(tische) > 1: fehler.append("mehr als ein Schreibtisch-Block")
    for t in tische:
        punkte = t.get("punkte", [])
        if not punkte: fehler.append("Schreibtisch ohne punkte")
        if len(punkte) > 5: fehler.append(f"Schreibtisch hat {len(punkte)} Punkte (max. 5)")
        if sum(p.get("minuten", 0) for p in punkte) > 10: fehler.append("Schreibtisch dauert über 10 Minuten")
        for p in punkte:
            if not p.get("quelle"): fehler.append(f"Schreibtisch: {p.get('was','?')!r} ohne quelle")

    aufgaben = [b for b in plan if b.get("art") == "aufgabe"]
    fokus = [b for b in aufgaben if b.get("fokus")]
    if len(fokus) != 1: fehler.append(f"genau eine Aufgabe braucht \"fokus\": true (gefunden: {len(fokus)})")
    for a in aufgaben:
        name = a.get("was", "?")
        if a.get("wer") not in ("du", "ki"): fehler.append(f"Aufgabe {name!r}: wer muss du oder ki sein")
        for k in ["schritt", "fertig_wenn", "quelle"]:
            if not a.get(k): fehler.append(f"Aufgabe {name!r}: {k} fehlt")
        if a.get("wer") == "ki":
            auf = a.get("auftrag") or {}
            for k in ["ziel", "kontext", "vorbereitet", "fertig_wenn"]:
                if not auf.get(k): fehler.append(f"Aufgabe {name!r}: auftrag.{k} fehlt (der Ausführer braucht ihn)")

    if not any(b.get("art") == "reward" for b in plan):
        fehler.append("kein Block mit art reward: Belohnung fehlt im Tag")

    if bericht_pfad:
        heute = heute or date.today()
        bericht = open(bericht_pfad, encoding="utf-8").read()
        zeile = re.search(r"^FRISTEN[^:]*:(.*?)(?=^[A-ZÄÖÜ ]{4,}:|\Z)", bericht, re.S | re.M)
        blatt = json.dumps(d, ensure_ascii=False).lower()
        if zeile:
            for eintrag in re.split(r"\n|;", zeile.group(1)):
                dm = re.search(r"(\d{1,2})\.(\d{1,2})\.(\d{2,4})?", eintrag)
                if not dm: continue
                jahr = int(dm.group(3)) if dm.group(3) else heute.year
                if jahr < 100: jahr += 2000
                try: tag = date(jahr, int(dm.group(2)), int(dm.group(1)))
                except ValueError: continue
                if heute <= tag <= heute + timedelta(days=2):
                    teile = [x.strip() for x in eintrag.split("·")]
                    was = teile[1] if len(teile) > 1 else eintrag
                    wort = max(re.findall(r"[\wäöüÄÖÜß-]{4,}", was) or [was], key=len).lower()
                    if wort not in blatt:
                        fehler.append(f"Frist in ≤ 2 Tagen fehlt auf dem Blatt: {eintrag.strip()}")
    return fehler

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    heute = None
    if len(sys.argv) > 3: heute = datetime.strptime(sys.argv[3], "%Y-%m-%d").date()
    f = main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None, heute)
    if f:
        print("FEHLER:"); [print(" -", x) for x in f]; sys.exit(1)
    print("BESTANDEN"); sys.exit(0)
