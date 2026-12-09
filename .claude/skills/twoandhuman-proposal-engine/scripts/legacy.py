"""Convierte un dict de los generadores viejos (lote5..lote12, formato gen_us) al spec del motor.
CLI: python3 legacy.py <ruta/gen.py> <slug> <salida.yaml>   (importa el módulo y busca el dict por slug)
"""
import os, sys, importlib.util

def to_spec(d):
    I = {"heard": "magnifier", "asks": "target", "scope": "boxes", "time": "calendar", "inv": "piggy", "close": "check"}
    I.update(d.get("icons", {}))
    theme = dict(vars=d["vars"], spark=list(d["spark"]), tapes=d.get("tapes", []))
    for k in ("tex_light", "tex_grad", "icon_style"):
        if d.get(k):
            theme[k] = d[k]
    pages = [
        dict(type="cover", kick=d["kick"], title=d["title"], sub=d["sub"], **{"for": d["for"]}, date=d["date"], icons=[list(x) for x in d["cover_icons"]]),
        dict(type="heard", icon=I["heard"], kick="01 · What we heard", h=d["heard_h"], stats=[list(x) for x in d["stats"]], left=d["asked"], right=d["success"], sources=d["sources"]),
        dict(type="asks", icon=I["asks"], kick="02 · What the RFP really asks", h=d["asks_h"], items=[list(x) for x in d["asks"]], cols=d.get("asks_cols", 4), confirm=d["confirm"]),
        dict(type="steps", kick="03 · Our solution", h=d["sol_h"], items=[list(x) for x in d["steps"]], chips=d["sol_chips"]),
        dict(type="concept", kick="04 · Preliminary concept", h=d["concept_h"], html=d["concept"], note=d["concept_note"]),
    ]
    if d.get("brands"):
        pages.append(dict(type="brands", kick="05 · Brand presence", h=d["brand_h"], side=d["brand_side"], brands=[list(x) for x in d["brands"]]))
    pages += [
        dict(type="cards", icon=I["scope"], kick="06 · Scope and deliverables", h=d["scope_h"], items=[list(x) for x in d["scope"]], cols=d.get("scope_cols", 3), note=d["assume"]),
        dict(type="timeline", icon=I["time"], kick="07 · Timeline and success measures", h=d["time_h"], phases=[list(x) for x in d["phases"]], note=d["time_note"], kpis=d["kpis"]),
        dict(type="team", kick="08 · Team and the questions you should ask", h=d["team_h"], julio_role=d["julio_role"], julio_bio=d["julio_bio"], mariam_bio=d["mariam_bio"], qa=[list(x) for x in d["qa"]]),
    ]
    if not d.get("no_inv"):
        pages.append(dict(type="pricing", icon=I["inv"], kick="09 · Investment (USD)", h=d["inv_h"],
                          options=[dict(name=o[0], price=o[1], unit=o[2], sub=o[3], items=o[4], recommended=o[5]) for o in d["opts"]],
                          guarantee=d["guarantee"], note=d["inv_note"]))
    pages.append(dict(type="close", icon=I["close"], kick=("09" if d.get("no_inv") else "10") + " · Compliance and next steps", h=d["close_h"],
                      rows=[list(x) for x in d["compliance"]], next=[list(x) for x in d["next"]]))
    return dict(slug=d["slug"], title=d["htitle"], foot=d["foot"], lang="en", format="letter", css=d.get("css", ""), theme=theme, pages=pages)

def build(d):
    """Reemplazo directo de gen_us.build(d): mismo HTML, generado por el motor."""
    import engine
    HERE = d.get("out") or os.path.dirname(os.path.abspath(sys.modules["__main__"].__file__ if hasattr(sys.modules["__main__"], "__file__") else "."))
    engine.render(to_spec(d), HERE)

if __name__ == "__main__":
    import yaml
    path, slug, out = sys.argv[1:4]
    sys.path.insert(0, os.path.dirname(os.path.abspath(path)))
    spec_ = importlib.util.spec_from_file_location("legacy_mod", path); mod = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(mod)
    found = [c for name in dir(mod) for c in (getattr(mod, name) if isinstance(getattr(mod, name), list) else [getattr(mod, name)]) if isinstance(c, dict) and c.get("slug") == slug]
    with open(out, "w", encoding="utf-8") as f:
        yaml.safe_dump(to_spec(found[0]), f, allow_unicode=True, sort_keys=False, width=200)
    print("ok", out)
