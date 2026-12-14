"""TWO&HUMAN proposal engine: spec (dict/YAML) -> HTML in the approved "pop" style.

Componentes portados sin cambios de las propuestas aprobadas (lote5/v2/gen_us.py) + componentes nuevos
(carta, tablas de precios, matriz, cierre con checklist, mockups con parámetros). Ver ../reference/components.md.
"""
import os, re, copy

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.abspath(os.path.join(SKILL, "../../.."))
ASSETS = os.path.join(ROOT, "propuestas", "assets")
REL = "../../assets/"          # prefijo relativo a assets; render() lo ajusta a la carpeta de salida
OLD = {"magnifier":"zoom","target":"target","megaphone":"megaphone","calendar":"calender","growth":"chart","check":"tick","boxes":"cube","piggy":"money-bag",
       "calculator":"calculator","prohibited":"thumb-down","p-bank":"chat-bubble","p-browser":"computer","p-computer":"computer","g-shield":"sheild",
       "b-chart":"chart","b-clipboard":"file-text","g-box":"cube","g-calendar":"calender","b-coins":"dollar","b-moneybag":"money-bag","b-pin":"map-pin",
       "p-megaphone":"megaphone","p-trophy":"trophy","p-paint":"paint-kit","p-certificate":"medal","shield":"sheild","calendar-3d":"calender"}
STYLE = "color-dynamic"
CUR = {}
V = ""

# ---------------- primitivas aprobadas ----------------
def P(n, style=None):
    n = OLD.get(n, n)
    if "/" not in n:
        n = (style or CUR.get("icon_style") or STYLE) + "/" + n
    return REL + "3dicons/" + n + ".png"

def ic(n, style, cls="i3"):
    return f'<img class="{cls}" src="{P(n)}" style="{style}">'

def spark(name, color, w, style):
    from PIL import Image as _Im
    sh = os.path.join(ASSETS, "shapes") + "/"
    os.makedirs(sh + "c", exist_ok=True)
    out = f"c/{name}-{color.strip('#')}.png"
    if not os.path.exists(sh + out):
        a = _Im.open(sh + name + ".png").getchannel("A")
        im = _Im.new("RGBA", a.size, color); im.putalpha(a); im.save(sh + out)
    return f'<img class="spk" src="{REL}shapes/{out}" style="width:{w};{style}">'

def clean(h):
    head, sep, body = h.partition("</head>")
    body = re.sub(r" +([.,;)])", r"\1", body); body = re.sub(r" {2,}", " ", body); body = body.replace(" ·<", "<").replace(" · <", "<")
    return head + sep + body

def page(body, foot, cls="pg"):
    foot = foot.replace(" · Draft pending validation", "")
    tx = CUR.get("tex_grad" if "grad" in cls else "tex_light")
    txh = f'<img class="tx {"g" if "grad" in cls else "l"}" src="{REL}tex/{tx}.jpg">' if tx else ""
    return (f'<section class="{cls}">{txh}{body}'
            f'<div class="foot"><span><b>TWO&amp;HUMAN</b> · {foot}</span><span class="pgn"></span></div></section>\n')

def stats(items):
    return '<div class="row c4">' + "".join(f'<div class="card"><div class="big s">{v}</div><div class="lbl">{t}</div></div>' for v, t in items) + "</div>"

def asks(items, cols=4):
    return f'<div class="row c{cols}">' + "".join(
        f'<div class="card{" solid" if solid else ""}"><div class="num"{" style=background:#fff;color:var(--p1)" if solid else ""}>{i+1}</div><h3>{h}</h3><p>{p}</p>' + (f'<span class="chip">{c}</span>' if c else "") + "</div>"
        for i, (h, p, c, solid) in enumerate(items)) + "</div>"

def steps(items):
    return '<div class="steps">' + "".join(f'<div class="card"><img class="ic" src="{P(n)}"><h3>{h}</h3><p>{p}</p></div>' for n, h, p in items) + "</div>"

def chips(items, center=True):
    return f'<p style="margin-top:18px{";text-align:center" if center else ""}">' + " ".join(f'<span class="chip">{c}</span>' for c in items) + "</p>"

def minis(items, cols=3):
    return f'<div class="row c{cols}">' + "".join(f'<div class="mini"><h3>{h}</h3><p>{p}</p>' + (f'<span class="chip">{c}</span>' if c else "") + "</div>" for h, p, c in items) + "</div>"

def phases(items):
    return f'<div class="row c{len(items)}">' + "".join(f'<div class="mes"><div class="m">{m}</div><h3>{h}</h3><ul>' + "".join(f"<li>{x}</li>" for x in li) + "</ul></div>" for m, h, li in items) + "</div>"

def opts(items):
    out = '<div class="row c3" style="align-items:start">'
    for nm, pr, unit, pm, li, rec in items:
        out += (f'<div class="opt{" rec" if rec else ""}">' + ('<div class="badge">Recommended</div>' if rec else "") +
                f'<div class="nm">{nm}</div><div class="pr">{pr}<small> {unit}</small></div><div class="pm">{pm}</div><ul>' + "".join(f"<li>{x}</li>" for x in li) + "</ul></div>")
    return out + "</div>"

def qas(items):
    return '<div class="row c2" style="gap:12px">' + "".join(f'<div class="qa"><div class="q">{q}</div><p>{a}</p></div>' for q, a in items) + "</div>"

TABLE = (".ft2{width:100%;border-collapse:separate;border-spacing:0;background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 10px 30px rgba(20,20,60,.08)}"
         ".ft2 th{background:var(--p1);color:#fff;text-align:left;padding:9px 14px;font:700 9pt IT}"
         ".ft2 td{padding:8px 14px;border-bottom:1px solid #eee;font-size:10pt;vertical-align:top}"
         ".ft2 td.r,.ft2 th.r{text-align:right;white-space:nowrap}.ft2 td small{color:var(--mut);display:block;font-size:8.6pt}"
         ".ft2 tr.tot td{font-weight:800;background:var(--t1);border:none}")
A4 = "@page{size:297mm 210mm;margin:0}.pg{width:297mm;height:210mm}"

# ---------------- datos compartidos ----------------
BRANDS_ALL = {"traza":("TRAZA","Urban accessories"),"ayven":("AYVEN","Performance apparel"),"atelier-lorenzo":("Atelier Lorenzo","Leather atelier"),
              "paleta-loca":("Paleta Loca","Ice cream"),"el-taco-club":("El Taco Club","Restaurant"),"serena-ritual":("Serena Ritual","Spa and wellness"),
              "maison-celeste":("Maison Céleste","Fragrance house"),"orilla":("Orilla","Beach club"),"olas-vivas":("Olas Vivas","Surf school")}
BRAND_SETS = {"public": ["traza","ayven","atelier-lorenzo","paleta-loca","el-taco-club","serena-ritual"],
              "commercial": ["maison-celeste","ayven","traza","orilla","paleta-loca","serena-ritual"]}
LABELS = {"en": dict(prepared_for="Prepared for", prepared_by="Prepared by", date="Date", asked="What you asked for", success="What success looks like",
                     confirm="We will confirm together in discovery:", assume="Assumptions that protect your budget:", recommended="Recommended",
                     brand_kick="Brand presence", brand_card="Presence, not just a logo",
                     brand_note="Concept brands created by TWO&amp;HUMAN to show our art direction and standard of execution. Fictional brands, not client projects.",
                     established="Established 2026 · Tucumán, Argentina · remote, in English and Spanish · founder-led: the people in this proposal do the work."),
          "es": dict(prepared_for="Preparado para", prepared_by="Preparado por", date="Fecha", asked="Lo que pidieron", success="Cómo se ve el éxito",
                     confirm="Lo confirmamos juntos al inicio:", assume="Supuestos que cuidan su presupuesto:", recommended="Recomendado",
                     brand_kick="Presencia de marca", brand_card="Presencia, no solo un logo",
                     brand_note="Marcas conceptuales creadas por TWO&amp;HUMAN para mostrar nuestra dirección de arte y nivel de ejecución. Marcas ficticias, no clientes.",
                     established="Fundada en 2026 · Tucumán, Argentina · trabajo remoto en español e inglés · los fundadores hacen el trabajo."),
          "fr": dict(prepared_for="Préparé pour", prepared_by="Préparé par", date="Date", asked="Ce que vous demandez", success="Ce que nous visons",
                     confirm="À valider ensemble lors du cadrage :", assume="Hypothèses qui protègent votre budget :", recommended="Recommandé",
                     brand_kick="Présence de marque", brand_card="Une présence, pas seulement un logo",
                     brand_note="Marques conceptuelles créées par TWO&amp;HUMAN pour montrer notre direction artistique et notre niveau d’exécution. Marques fictives, pas des clients.",
                     established="Fondée en 2026 · Tucumán, Argentine · travail à distance · les associés réalisent eux-mêmes la mission.",
                     cofounder="Cofondateur")}
COVER_POS = {"trio": ["width:3in;right:0.6in;top:1.0in", "width:1.5in;right:2.9in;top:5.0in", "width:1.4in;right:0.8in;top:5.2in"],
             "duo": ["width:2.8in;right:0.9in;top:0.9in", "width:1.5in;right:0.9in;top:5.3in"],
             "hero": ["width:3.6in;right:0.7in;top:1.4in"]}
ICON_POS = {"heard": ("width:1.8in;right:0.7in;top:0.5in", "i3"), "asks": ("width:1.6in;right:0.75in;top:0.45in", "i3 r2"),
            "cards": ("width:1.5in;right:0.75in;top:0.45in", "i3 r1"), "timeline": ("width:1.5in;right:0.75in;top:0.45in", "i3 r1"),
            "pricing": ("width:1.6in;right:0.7in;top:0.4in", "i3 r2"), "close": ("width:1.5in;right:0.8in;top:0.5in", "i3 r2"),
            "small": ("width:1.4in;right:0.75in;top:0.45in", "i3 r1"), "table": ("width:1.3in;right:0.7in;top:0.35in", "i3 r2")}

def md(s):
    """==texto== -> resaltador; **texto** -> negrita. Sin escape: se admite HTML simple."""
    if not isinstance(s, str):
        return s
    s = re.sub(r"==(.+?)==", r'<span class="mk">\1</span>', s)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)

LANG = "en"   # idioma del spec en curso (lo fija render); en francés: 6 000 € y decimales con coma
NUMS = "en"   # separadores (spec `numbers`): "es" = 1.140,5 para Chile o Argentina; por defecto 1,140.5

def money(x, cur=""):
    if isinstance(x, (int, float)):
        s = f"{x:,.0f}" if float(x).is_integer() else f"{x:,.2f}"
        if LANG == "fr":
            s = s.replace(",", "\u202f").replace(".", ",")
            return s + ("\u00a0" + cur.strip() if cur.strip() else "")
        if NUMS == "es":
            s = s.replace(",", "\x00").replace(".", ",").replace("\x00", ".")
        return cur + s
    return str(x)

def _icon(p, kind, default):
    """Icono 3D de esquina: p['icon'] puede ser nombre, False o {name, style, cls}."""
    v = p.get("icon", default)
    if not v:
        return ""
    if isinstance(v, dict):
        st, cl = ICON_POS[v.get("pos", kind)]
        return ic(v["name"], v.get("style", st), v.get("cls", cl))
    st, cl = ICON_POS[kind]
    return ic(v, st, cl)

def _kick(p, ctx):
    if p.get("kick") is not None:
        return f'<div class="kick">{md(p["kick"])}</div>'
    if p.get("section") and ctx.get("auto_number"):
        ctx["n"] += 1
        return f'<div class="kick">{ctx["n"]:02d} · {md(p["section"])}</div>'
    return f'<div class="kick">{md(p.get("section", ""))}</div>' if p.get("section") else ""

# ---------------- componentes (tipos de página) ----------------
def c_cover(p, ctx):
    L = ctx["L"]; pos = COVER_POS[p.get("layout", "trio")]
    icons = "".join(ic(*(x if isinstance(x, (list, tuple)) else (x, pos[i]))) for i, x in enumerate(p.get("icons", [])) if x)   # null = posición libre
    sp = spark("sh00", "#ffffff", "0.7in", "left:5.6in;top:0.75in;opacity:.85") + (spark("sh29", ctx["s1"], "0.45in", "left:0.45in;top:6.9in;opacity:.9") if p.get("spark2", True) else "")
    by = p.get("by", "TWO&amp;HUMAN<br>Julio Briones · Mariam Neme")
    return page(icons + sp + f'<div class="kick">{md(p["kick"])}</div><h1 style="max-width:{p.get("title_w", "6.2in")}">{md(p["title"])}</h1><p class="sub" style="max-width:{p.get("sub_w", "4.9in")}">{md(p["sub"])}</p>'
                f'<div class="meta"><div><b>{L["prepared_for"]}</b>{md(p["for"])}</div><div><b>{L["prepared_by"]}</b>{by}</div><div><b>{L["date"]}</b>{p["date"]}</div></div>', ctx["foot"], "pg grad")

def c_letter(p, ctx):
    body = "".join(f'<p style="margin:0 0 9px">{md(x)}</p>' for x in p["paragraphs"])
    kb = ctx["kb"]["contact"]
    sign = p.get("sign", f'Sincerely,<br><span style="font:italic 700 16pt Georgia,serif;color:var(--p1)">{kb["name"]}</span><br>{kb["name"]} · {kb["title"]}, TWO&amp;HUMAN' + (" · electronic signature" if p.get("esign") else ""))
    sal = f'<p style="margin:0 0 9px">{md(p["salutation"])}</p>' if p.get("salutation") else ""
    return page(_kick(p, ctx) + f'<h2>{md(p["h"])}</h2><div class="card" style="padding:20px 26px;font-size:{p.get("size", "9.6pt")};line-height:1.5;max-width:8.8in">{sal}{body}<p style="margin:0">{sign}</p></div>', ctx["foot"])

def c_heard(p, ctx):
    L = ctx["L"]; out = _icon(p, "heard", "chat-bubble") + _kick(p, ctx) + f'<h2>{md(p["h"])}</h2>'
    if p.get("stats"):
        out += stats([(md(a), md(b)) for a, b in p["stats"]])
    lt, rt = p.get("left_title", L["asked"]), p.get("right_title", L["success"])
    if p.get("left") or p.get("right"):
        out += (f'<div class="row c2" style="margin-top:{p.get("gap", "16px")}"><div class="card tint"><h3>{lt}</h3><p>{md(p.get("left", ""))}</p></div>'
                f'<div class="card solid"><h3>{rt}</h3><p>{md(p.get("right", ""))}</p></div></div>')
    if p.get("sources"):
        out += f'<p class="small" style="margin-top:12px">{md(p["sources"])}</p>'
    return page(out, ctx["foot"])

def c_asks(p, ctx):
    out = _icon(p, "asks", "file-text") + _kick(p, ctx) + f'<h2>{md(p["h"])}</h2>' + asks([(md(a), md(b), md(c), s) for a, b, c, s in p["items"]], p.get("cols", 4))
    if p.get("confirm"):
        out += f'<div class="card" style="margin-top:16px;padding:14px 20px"><p style="font-size:10pt"><b style="color:var(--ink)">{p.get("confirm_label", ctx["L"]["confirm"])}</b> {md(p["confirm"])}</p></div>'
    return page(out, ctx["foot"])

def c_steps(p, ctx):
    return page(spark("sh02", ctx["s2"], "0.55in", "right:0.8in;top:0.75in") + _kick(p, ctx) + f'<h2>{md(p["h"])}</h2>' +
                steps([(n, md(a), md(b)) for n, a, b in p["items"]]) + (chips([md(c) for c in p["chips"]]) if p.get("chips") else ""), ctx["foot"])

def c_concept(p, ctx):
    from mockups import concept as mk_concept
    inner = p["html"] if p.get("html") else mk_concept(p, ctx)
    return page(_kick(p, ctx) + f'<h2>{md(p["h"])}</h2><div class="zm">' + inner + '</div>' + f'<p class="concept">{md(p["note"])}</p>', ctx["foot"])

def c_brands(p, ctx):
    L = ctx["L"]; tapes = p.get("tapes", ctx.get("tapes", []))
    ids = p.get("brands") or BRAND_SETS[p.get("set", "public")]
    items = [x if isinstance(x, (list, tuple)) else (x,) + BRANDS_ALL[x] for x in ids]
    tiles = "".join(f'<div class="bb">' + (f'<img class="tape" src="{REL}shapes/washi{tapes[i % len(tapes)]}.png">' if tapes and i in (0, 2, 4) else "") + f'<img class="ph" src="{REL}brands/{b}.jpg"><span>{n}<small>{c}</small></span></div>' for i, (b, n, c) in enumerate(items))
    apps = "".join(f'<span class="chip">{x}</span> ' for x in p.get("apps", ["Logo system", "Palette and type", "Signage", "Apparel and merch", "Packaging", "Social templates"]))
    kick = _kick(p, ctx) if (p.get("kick") is not None or p.get("section")) else f'<div class="kick">{L["brand_kick"]}</div>'
    return page(f'{kick}<h2>{md(p["h"])}</h2>'
                f'<div class="bw"><div class="bgrid">{tiles}</div>'
                f'<div class="card"><h3>{p.get("card_title", L["brand_card"])}</h3><p>{md(p["side"])}</p><div style="margin-top:6px">{apps}</div></div></div>'
                f'<p class="small" style="margin-top:12px">{L["brand_note"]}</p>', ctx["foot"])

def c_cards(p, ctx):
    """Grilla de tarjetas: alcance, metodología, KPIs, riesgos, términos, referencias, perfil..."""
    out = _icon(p, "cards", "cube") + _kick(p, ctx) + f'<h2>{md(p["h"])}</h2>'
    if p.get("stats"):
        out += stats([(md(a), md(b)) for a, b in p["stats"]])
    if p.get("intro"):
        out += f'<div class="card tint" style="padding:14px 20px;margin-bottom:14px"><p style="font-size:10pt">{md(p["intro"])}</p></div>'
    items = [(md(t[0]), md(t[1]), md(t[2]) if len(t) > 2 else "") for t in p["items"]]
    grid = minis(items, p.get("cols", 3))
    out += f'<div style="margin-top:14px">{grid}</div>' if p.get("stats") else grid
    if p.get("note"):
        lead = p.get("note_label", ctx["L"]["assume"])
        out += f'<div class="card tint" style="margin-top:14px;padding:12px 18px"><p style="font-size:9.8pt"><b style="color:var(--ink)">{lead}</b> {md(p["note"])}</p></div>'
    if p.get("band"):
        a, b = p["band"]
        out += f'<div style="margin-top:14px;background:var(--g1);color:#fff;border-radius:14px;padding:12px 18px;display:flex;gap:18px;align-items:center;font-size:8.6pt"><b style="font:800 10.5pt ID;white-space:nowrap">{md(a)}</b><span>{md(b)}</span></div>'
    if p.get("small"):
        out += f'<p class="small" style="margin-top:10px">{md(p["small"])}</p>'
    return page(out, ctx["foot"])

def c_timeline(p, ctx):
    out = _icon(p, "timeline", "calender") + _kick(p, ctx) + f'<h2>{md(p["h"])}</h2>' + phases([(md(a), md(b), [md(x) for x in li]) for a, b, li in p["phases"]])
    if p.get("note"):
        out += f'<p class="small" style="margin-top:12px">{md(p["note"])}</p>'
    if p.get("box"):
        lead, txt = p["box"]
        out += f'<div class="card tint" style="margin-top:14px;padding:12px 18px"><p style="font-size:9.6pt"><b style="color:var(--ink)">{md(lead)}</b> {md(txt)}</p></div>'
    if p.get("kpis"):
        out += chips([md(k) for k in p["kpis"]], False)
    return page(out, ctx["foot"])

def _who(name, img, role, bio):
    return (f'<div class="card who"><div class="face" style="background-image:url({REL}img5/{img})"></div><div><h3 style="margin:0">{name}</h3>'
            f'<p style="font-size:9pt;color:var(--p1);font-weight:700;margin:2px 0 4px">{role}</p><p style="font-size:9pt">{bio}</p></div></div>')

def c_team(p, ctx):
    t = ctx["kb"]["team"]; j, m = t["julio"], t["mariam"]
    jrole = ctx["L"].get("cofounder", "Co-founder") + " · " + md(p.get("julio_role", j["role"])); mrole = md(p.get("mariam_role", "Co-founder · Software engineer"))
    jb, mb = md(p.get("julio_bio", j["bio"])), md(p.get("mariam_bio", m["bio"]))
    qa = [(md(q), md(a)) for q, a in p.get("qa", [])]
    if p.get("layout", "with_qa") == "two_up":
        out = (_kick(p, ctx) + f'<h2>{md(p["h"])}</h2><div class="row c2" style="gap:14px">' + _who("Julio Briones", j["img"], jrole, jb) + _who("Mariam Neme", m["img"], mrole, mb) + "</div>"
               + (f'<div style="margin-top:14px">{qas(qa)}</div>' if qa else ""))
        return page(out, ctx["foot"])
    return page(_kick(p, ctx) + f'<h2>{md(p["h"])}</h2>'
                f'<div style="display:grid;grid-template-columns:3.6in 1fr;gap:20px;align-items:start">'
                f'<div style="display:grid;gap:12px">' + _who("Julio Briones", j["img"], jrole, jb) + _who("Mariam Neme", m["img"], mrole, mb) +
                f'<p class="small">{ctx["L"]["established"]}</p></div>' + qas(qa) + "</div>", ctx["foot"])

def _opt_items(items):
    return [(md(o["name"]), o["price"], o.get("unit", ""), md(o.get("sub", "")), [md(x) for x in o.get("items", [])], o.get("recommended", False)) if isinstance(o, dict) else o for o in items]

def c_pricing(p, ctx):
    out = _icon(p, "pricing", "money-bag") + _kick(p, ctx) + f'<h2>{md(p["h"])}</h2>' + opts(_opt_items(p["options"]))
    if p.get("guarantee"):
        out += f'<div class="gar" style="margin-top:16px"><img src="{P("tick")}"><div>{md(p["guarantee"])}</div></div>'
    if p.get("note"):
        out += f'<p class="small" style="margin-top:9px">{md(p["note"])}</p>'
    return page(out, ctx["foot"])

def _table(t, ctx):
    cur = t.get("currency", "")
    rows = "".join(f'<tr><td><b>{md(r[0])}</b><small>{md(r[1])}</small></td><td class="r">{money(r[2], cur)}</td></tr>' for r in t["rows"])
    tot = ""
    if t.get("total_label"):
        tot = f'<tr class="tot"><td>{md(t["total_label"])}</td><td class="r">{money(t["_total"], cur)}</td></tr>'
    return f'<table class="ft2"><tr><th>{md(t["head"][0])}</th><th class="r">{t["head"][1]}</th></tr>{rows}{tot}</table>'

def c_price_table(p, ctx):
    ctx["uses_table"] = True
    tabs = [_table(t, ctx) for t in p["tables"]]
    grid = (f'<div style="display:grid;grid-template-columns:{" ".join(["1fr"] * len(tabs))};gap:16px;align-items:start">' + "".join(tabs) + "</div>") if len(tabs) > 1 else tabs[0]
    out = _icon(p, "table", "money-bag") + _kick(p, ctx) + f'<h2>{md(p["h"])}</h2>' + grid
    if p.get("options"):
        out += f'<div style="margin-top:14px">{opts(_opt_items(p["options"]))}</div>'
    if p.get("note"):
        out += f'<p class="small" style="margin-top:9px">{md(p["note"])}</p>'
    return page(out, ctx["foot"])

def c_matrix(p, ctx):
    """Matriz de cumplimiento o tabla genérica de N columnas."""
    ctx["uses_table"] = True
    head = "".join(f'<th{" class=r" if i == len(p["columns"]) - 1 and p.get("last_right", True) else ""}>{md(c)}</th>' for i, c in enumerate(p["columns"]))
    rows = "".join("<tr>" + "".join(f'<td{" class=r" if i == len(r) - 1 and p.get("last_right", True) else ""}>{md(str(x))}</td>' for i, x in enumerate(r)) + "</tr>" for r in p["rows"])
    out = _icon(p, "table", "tick") + _kick(p, ctx) + f'<h2>{md(p["h"])}</h2><table class="ft2" style="font-size:9pt">{"<tr>" + head + "</tr>"}{rows}</table>'
    if p.get("note"):
        out += f'<p class="small" style="margin-top:9px">{md(p["note"])}</p>'
    return page(out, ctx["foot"])

def c_qa(p, ctx):
    return page(_icon(p, "small", "chat-bubble") + _kick(p, ctx) + f'<h2>{md(p["h"])}</h2>' + qas([(md(q), md(a)) for q, a in p["items"]]), ctx["foot"])

def c_close(p, ctx):
    rows = "".join(f'<div class="cl"><span>{md(r)}</span><b>{md(s)}</b></div>' for r, s in p["rows"])
    c = ctx["kb"]["contact"]
    contact = p.get("contact", f'{c["name"]} · {c["email"]} · {c["phone"]} · {c["web"]}')
    head = _icon(p, "close", "medal") + spark("sh30", "#ffffff", "0.55in", "right:2.6in;top:0.7in;opacity:.8") + _kick(p, ctx) + f'<h2 style="color:#fff">{md(p["h"])}</h2>'
    if p.get("next"):
        nxt = "".join(f'<div class="card" style="background:rgba(255,255,255,.14);box-shadow:none;color:#fff;padding:12px 16px;margin-bottom:10px"><div style="font:800 10pt ID">{i+1} · {md(t)}</div><p style="color:rgba(255,255,255,.86);font-size:9.4pt">{md(x)}</p></div>' for i, (t, x) in enumerate(p["next"]))
        body = f'<div style="display:grid;grid-template-columns:1.25fr 1fr;gap:26px;align-items:start;max-width:9.2in"><div>{rows}</div><div>{nxt}</div></div><p style="margin-top:16px;font-size:9.6pt;opacity:.92">{contact}</p>'
    else:
        body = f'<div style="max-width:7.6in">{rows}</div><p style="margin-top:14px;font-size:9.6pt;opacity:.92">{contact}</p>'
    return page(head + body, ctx["foot"], "pg grad")

def c_raw(p, ctx):
    return page(_kick(p, ctx) + (f'<h2>{md(p["h"])}</h2>' if p.get("h") else "") + p["html"], ctx["foot"], p.get("cls", "pg"))

COMPONENTS = {"cover": c_cover, "letter": c_letter, "heard": c_heard, "asks": c_asks, "steps": c_steps, "concept": c_concept, "brands": c_brands,
              "cards": c_cards, "timeline": c_timeline, "team": c_team, "pricing": c_pricing, "price_table": c_price_table, "matrix": c_matrix,
              "qa": c_qa, "close": c_close, "raw": c_raw}
ALIASES = {"diagnosis": "heard", "summary": "heard", "stats": "heard", "requirements": "asks", "method": "steps", "process": "steps", "scope": "cards",
           "solution": "cards", "kpis": "cards", "risks": "cards", "terms": "cards", "profile": "cards", "references": "cards", "multiyear": "timeline",
           "roadmap": "timeline", "schedule": "timeline", "mockup": "concept", "portfolio": "brands", "budget": "price_table", "options": "pricing",
           "compliance": "matrix", "closing": "close"}

# ---------------- spec ----------------
def load_spec(path):
    import yaml
    with open(path, encoding="utf-8") as f:
        try:
            s = yaml.safe_load(f)
        except yaml.YAMLError as e:   # error corto: línea y columna, sin traceback
            m = getattr(e, "problem_mark", None)
            raise SystemExit(f"YAML inválido en {os.path.basename(path)}" + (f" línea {m.line + 1}, col {m.column + 1}" if m else "") + f": {getattr(e, 'problem', e)}. Tip: textos con ':' '?' '#' van entre comillas o en bloque.")
    if s.get("base"):
        base = load_spec(os.path.join(os.path.dirname(path), s.pop("base")))
        for k in ("pages", "checks", "requirements", "limits"):
            base.pop(k, None)
        base.update(s); s = base
    s["_path"] = os.path.abspath(path)
    return s

def load_kb():
    import yaml
    with open(os.path.join(SKILL, "kb", "twoandhuman.yaml"), encoding="utf-8") as f:
        return yaml.safe_load(f)

def theme_vars(theme):
    from themes import PRESETS
    t = dict(PRESETS.get(theme.get("preset", ""), {}))
    t.update({k: v for k, v in theme.items() if k != "preset"})
    return t

def prepare(spec):
    """Calcula totales de tablas y referencias internas. Devuelve lista de errores."""
    errs = []
    for p in spec["pages"]:
        for t in p.get("tables", []):
            total = sum(r[2] for r in t["rows"] if isinstance(r[2], (int, float)))
            if t.get("total") not in (None, "auto") and abs(float(t["total"]) - total) > 0.5:
                errs.append(f'Tabla "{t["head"][0]}": total declarado {t["total"]} ≠ suma {total}')
            t["_total"] = total
    return errs

def render(spec, out_dir=None, kb=None):
    """Devuelve (html, info). Escribe <out_dir>/<slug>.html si out_dir."""
    global REL, LANG, NUMS
    out_dir = out_dir or os.path.dirname(spec.get("_path", os.getcwd()))
    old_rel, old_lang, old_nums = REL, LANG, NUMS
    LANG = spec.get("lang", "en")
    NUMS = spec.get("numbers", "en")
    REL = os.path.relpath(ASSETS, out_dir).replace(os.sep, "/") + "/"
    try:
        kb = kb or load_kb()
        th = theme_vars(spec.get("theme", {}))
        CUR.clear(); CUR.update(th); CUR.update({k: spec[k] for k in ("tex_light", "tex_grad", "icon_style") if k in spec})
        s1, s2 = th.get("spark", ("#ffffff", "#ffffff"))
        ctx = dict(foot=spec["foot"], vars=th.get("vars", ""), s1=s1, s2=s2, kb=kb, L=LABELS[spec.get("lang", "en")], tapes=th.get("tapes", []), auto_number=spec.get("auto_number", False), n=0)
        errs = prepare(spec)
        ids, body = {}, ""
        for i, p in enumerate(spec["pages"]):
            if p.get("id"):
                ids[p["id"]] = i + 1
            try:
                body += COMPONENTS[ALIASES.get(p["type"], p["type"])](p, ctx)
            except (KeyError, TypeError, ValueError, IndexError) as e:   # error corto y localizado
                raise SystemExit(f'Página {i + 1} (type: {p.get("type")}): {type(e).__name__} {e}. Ver reference/components.md')
        body = re.sub(r"\{\{page:([\w-]+)\}\}", lambda m: str(ids.get(m.group(1), "??")), body).replace("{{pages}}", str(len(spec["pages"])))
        css = th.get("css", "") + (A4 if spec.get("format") == "a4" else "") + spec.get("css", "") + (TABLE + spec.get("table_css", "") if ctx.get("uses_table") else "")
        h = (f'<!doctype html><html lang="{spec.get("lang", "en")}"><head><meta charset="utf-8"><title>{spec["title"]}</title>'
             f'<link rel="stylesheet" href="{REL}pop.css"><link rel="stylesheet" href="{REL}pop-us.css">'
             f'<style>body{{{th["vars"]}}}{css}</style></head><body>\n' + body +
             "<script>var p=document.querySelectorAll('.pg');p.forEach(function(e,i){var n=e.querySelector('.pgn');if(n)n.textContent=(i+1)+' / '+p.length;});</script></body></html>")
        h = clean(h)
        missing = [m for m in re.findall(r"\{\{page:([\w-]+)\}\}", json_dumps(spec)) if m not in ids]
        errs += [f"Referencia interna a página inexistente: {m}" for m in missing]
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, spec["slug"] + ".html"), "w", encoding="utf-8") as f:
                f.write(h)
        return h, dict(errors=errs, pages=len(spec["pages"]), ids=ids)
    finally:
        REL, LANG, NUMS = old_rel, old_lang, old_nums

def json_dumps(o):
    import json
    return json.dumps(o, ensure_ascii=False, default=str)
