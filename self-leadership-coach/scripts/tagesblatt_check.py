#!/usr/bin/env python3
"""Prüft ein Tagesblatt vor der Ausgabe.
Aufruf: python3 tagesblatt_check.py <tagesblatt.html> [<beschaffer-bericht.txt>]
Exit 0 = bestanden, Exit 1 = FEHLER mit Liste."""
import json, re, sys
from datetime import date, datetime, timedelta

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
    for k in ["datum", "lage", "kalender", "schreibtisch", "aufgabe", "backlog", "loslassen", "karten", "laeuft", "fristen"]:
        if k not in d: fehler.append(f"Feld {k} fehlt")
    a = d.get("aufgabe", {})
    for k in ["was", "fenster", "warum", "erster_schritt", "fertig_wenn"]:
        if not a.get(k): fehler.append(f"aufgabe.{k} fehlt oder leer")
    desk = d.get("schreibtisch", [])
    if len(desk) > 5: fehler.append(f"Schreibtisch hat {len(desk)} Punkte (max. 5)")
    if sum(p.get("minuten", 0) for p in desk) > 10: fehler.append("Schreibtisch dauert über 10 Minuten")
    karten = d.get("karten", [])
    if not karten: fehler.append("keine Karten: die grafische Ansicht fehlt")
    for c in karten:
        for k in ["was", "dringend", "wichtig", "aufwand", "reward"]:
            if k not in c: fehler.append(f"Karte {c.get('was','?')!r}: Feld {k} fehlt")
    heute_punkte = desk + d.get("backlog", {}).get("heute", [])
    reward_namen = {c.get("was", "").lower() for c in karten if c.get("reward")}
    if not reward_namen:
        fehler.append("keine Karte mit reward: true – Belohnung fehlt im Tag")
    elif not any(any(r and (r in p.get("was", "").lower() or p.get("was", "").lower() in r) for r in reward_namen) for p in heute_punkte):
        fehler.append("Belohnung ist nicht für heute eingeplant (Schreibtisch oder backlog.heute)")
    for liste, name in [(desk, "schreibtisch")] + [(v, f"backlog.{k}") for k, v in d.get("backlog", {}).items()]:
        for p in liste:
            if not p.get("quelle"): fehler.append(f"{name}: {p.get('was','?')!r} ohne quelle")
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
