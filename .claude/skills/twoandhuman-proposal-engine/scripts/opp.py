#!/usr/bin/env python3
"""Estado persistente de oportunidades (propuestas/<slug>/opportunity.yaml).

  python3 opp.py new <slug>        crea la carpeta y el archivo desde la plantilla
  python3 opp.py triage <slug>     cierre en hora de Tucumán, días restantes, puntaje, prioridad y modo sugerido (lo guarda)
  python3 opp.py list              todas las oportunidades ordenadas por cierre
"""
import os, sys, shutil, datetime as dt
from zoneinfo import ZoneInfo
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
PROPS = os.path.join(ROOT, "propuestas")
TUC = ZoneInfo("America/Argentina/Tucuman")
CRIT = ["eligibility", "service_fit", "budget_value", "experience_gap", "capacity", "evaluation_fit", "competitiveness", "contract_risk", "time"]

def path_of(slug):
    return slug if slug.endswith(".yaml") else os.path.join(PROPS, slug, "opportunity.yaml")

def deadline_local(s):
    """'2026-12-21 09:00 America/New_York' -> datetime en Tucumán."""
    if not s:
        return None
    parts = str(s).split()
    tz = ZoneInfo(parts[2]) if len(parts) > 2 else TUC
    d = dt.datetime.strptime(" ".join(parts[:2]) if len(parts) > 1 else parts[0] + " 23:59", "%Y-%m-%d %H:%M").replace(tzinfo=tz)
    return d.astimezone(TUC)

def triage(o):
    t = o.setdefault("triage", {}); sc = t.get("scores", {}) or {}
    missing = [c for c in CRIT if sc.get(c) is None]
    total = sum(int(sc.get(c) or 0) for c in CRIT)
    loc = deadline_local(o.get("deadline"))
    days = round((loc - dt.datetime.now(TUC)).total_seconds() / 86400, 1) if loc else None
    blockers = [b for b in (t.get("blockers") or []) if b]
    if days is not None and days < 0:
        blockers.append("cerrada")
    if blockers:
        pr = "Descartada"
    elif missing:
        pr = "Sin evaluar"
    else:
        pr = "Alta" if total >= 21 else "Media" if total >= 15 else "Baja"
    usd = (o.get("budget") or {}).get("usd")
    mode = ("strategic" if pr == "Alta" and (usd or 0) >= 50000 else "express" if (usd or 0) and usd < 10000 else "standard")
    t["result"] = dict(score=f"{total}/27", priority=pr, mode_suggested=mode, blockers=blockers, missing=missing,
                       deadline_tucuman=loc.strftime("%a %d/%m %H:%M") if loc else None, days_left=days)
    return t["result"]

def main():
    cmd, *rest = sys.argv[1:] or ["list"]
    if cmd == "new":
        p = path_of(rest[0]); os.makedirs(os.path.dirname(p), exist_ok=True)
        if os.path.exists(p):
            sys.exit(f"Ya existe: {p}")
        shutil.copy(os.path.join(HERE, "..", "templates", "opportunity.yaml"), p)
        print("creado", p)
    elif cmd == "triage":
        p = path_of(rest[0]); o = yaml.safe_load(open(p, encoding="utf-8"))
        r = triage(o)
        with open(p, "w", encoding="utf-8") as f:
            yaml.safe_dump(o, f, allow_unicode=True, sort_keys=False, width=180)
        print(" · ".join(f"{k}: {v}" for k, v in r.items() if v not in (None, [], "")))
    elif cmd == "list":
        rows = []
        for d in sorted(os.listdir(PROPS)):
            p = os.path.join(PROPS, d, "opportunity.yaml")
            if os.path.exists(p):
                o = yaml.safe_load(open(p, encoding="utf-8")); r = triage(o)
                rows.append((r["days_left"] if r["days_left"] is not None else 999, d, o.get("status", ""), r["priority"], r["deadline_tucuman"] or "-", o.get("mode", "")))
        for days, d, st, pr, dl, mode in sorted(rows):
            print(f"{dl:>13}  {str(days):>6} d  {pr:<11} {st:<10} {mode:<9} {d}")
        if not rows:
            print("Sin oportunidades registradas.")
    else:
        print(__doc__)

if __name__ == "__main__":
    main()
