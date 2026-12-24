"""TWO&HUMAN · sistema editorial (aprobado por Julio el 18/12/2026; estilo por defecto de las propuestas nuevas).

Mismo spec y misma lógica que el motor pop: tipos de página (cover, letter, team, heard, cards, steps, concept,
brands, timeline, price_table, matrix, close) y campos iguales. Cambia solo la composición: páginas A4 verticales
(o carta) con la paleta navy/naranja/marfil, títulos sans + serif itálica, trazos vectoriales de la plantilla y la
foto real de los fundadores. Módulos propios de la prueba aprobada: cover con `lines`, diagnosis, solution, founders.

Uso:  python3 scripts/build.py <spec.yaml>          (con `style: editorial` en el spec; build.py delega acá)
      python3 editorial/editorial.py <spec.yaml> [--pdf]   (la prueba de 4 páginas)
"""
import json, os, re, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import engine, mockups                     # noqa: E402
from engine import md                      # noqa: E402

DECOR = json.load(open(os.path.join(HERE, "decor.json"), encoding="utf-8"))
NAVY, ORANGE, IVORY, WHITE = "#101E2E", "#D36528", "#F3EBE0", "#FFFFFF"
COLORS = {"navy": NAVY, "orange": ORANGE, "ivory": IVORY, "white": WHITE}
MOCK = dict(dark=NAVY, main=NAVY, accent=ORANGE, soft=IVORY, hl="#F6B48A", ink=NAVY)
W, H = 595.5, 842.25                       # todas las composiciones se dibujan en A4; carta = A4 escalado (ver render)
L_ = dict(en=dict(sincerely="Sincerely,", esign="electronic signature", cofounder="Co-founder", photo="Mariam Neme and Julio Briones, co-founders",
                  roles=("Co-Founder | Software &amp; Technology", "Co-Founder | Marketing &amp; Creative Strategy"), fictional="Fictional"),
          es=dict(sincerely="Atentamente,", esign="firma electrónica", cofounder="Cofundador", photo="Mariam Neme y Julio Briones, cofundadores",
                  roles=("Co-Founder | Software &amp; Technology", "Co-Founder | Marketing &amp; Creative Strategy"), fictional="Ficticia"),
          fr=dict(sincerely="Cordialement,", esign="signature électronique", cofounder="Cofondateur", photo="Mariam Neme et Julio Briones, cofondateurs",
                  roles=("Co-Founder | Software &amp; Technology", "Co-Founder | Marketing &amp; Creative Strategy"), fictional="Fictive"))

def col(c):
    return COLORS.get(c, c)

def decor(items, cls="decor", style=""):
    """items: [nombre, color, {opacity, transform}] en coordenadas de la plantilla (página completa)."""
    paths = ""
    for it in items:
        name, color = it[0], col(it[1])
        o = it[2] if len(it) > 2 else {}
        d = DECOR[name]
        attrs = f' opacity="{o["opacity"]}"' if "opacity" in o else ""
        attrs += f' transform="{o["transform"]}"' if "transform" in o else ""
        paths += f'<path d="{d["d"]}" fill="{color}" fill-rule="{"evenodd" if d["evenodd"] else "nonzero"}"{attrs}/>'
    return f'<svg class="{cls}" style="{style}" viewBox="0 0 {W} {H}" preserveAspectRatio="none">{paths}</svg>'

def shape(name, color, x, y, w, rot=0, op=1, flip=False):
    """Un trazo de la plantilla colocado libremente: esquina (x, y) y ancho w en pt."""
    d = DECOR[name]; x0, y0, x1, y1 = d["box"]; bw, bh = x1 - x0, y1 - y0
    tr = f"rotate({rot}deg)" + (" scaleX(-1)" if flip else "")
    return (f'<svg class="shp" viewBox="{x0:.1f} {y0:.1f} {bw:.1f} {bh:.1f}" style="left:{x}pt;top:{y}pt;width:{w}pt;height:{w * bh / bw:.1f}pt;transform:{tr};opacity:{op}">'
            f'<path d="{d["d"]}" fill="{col(color)}" fill-rule="{"evenodd" if d["evenodd"] else "nonzero"}"/></svg>')

def icon_svg(name, color):
    d = DECOR[name]; x0, y0, x1, y1 = d["box"]
    return f'<svg viewBox="{x0} {y0} {x1 - x0} {y1 - y0}"><path d="{d["d"]}" fill="{col(color)}" fill-rule="{"evenodd" if d["evenodd"] else "nonzero"}"/></svg>'

def mark(color=NAVY, left=60, top=58, sub="Marketing &amp; software studio", amp=ORANGE):
    return (f'<div class="mark" style="left:{left}pt;top:{top}pt;color:{col(color)}">TWO<i style="color:{col(amp)}">&amp;</i>HUMAN'
            f'<small style="color:{col(color)}">{sub}</small></div>')

def foot(ctx, color=NAVY):
    ctx["n"] += 1
    return f'<div class="foot" style="color:{col(color)}"><span><b>TWO&amp;HUMAN</b> · {ctx["foot"]}</span><span>{ctx["n"]} / {ctx["total"]}</span></div>'

def obj(o):
    """Objeto 3D del motor: {icon: 'premium-front/bag', style: 'left:..;top:..;width:..'}"""
    return f'<img class="i3" src="{engine.P(o["icon"])}" style="{o["style"]}">'

def corner_icon(p, ctx, style="right:58pt;top:22pt;width:56pt;transform:rotate(8deg)"):
    v = p.get("icon")
    if not v:
        return ""
    name = v.get("name") if isinstance(v, dict) else v
    st = v.get("style", style) if isinstance(v, dict) else style
    return f'<img class="i3" src="{engine.P(name, ctx["icon_style"])}" style="{st}">'

def lines_html(lines):
    out = ""
    for ln in lines:
        if ln.get("pill"):
            out += f'<div style="position:relative;height:{ln.get("h", 30)}pt;margin:{ln.get("m", "-14pt 0 -12pt")};z-index:2"><span class="pill" style="display:inline-block;transform:rotate({ln.get("rot", 0)}deg)">{md(ln["pill"])}</span></div>'
            continue
        cls = "dsp it" if ln.get("it") else "dsp"
        size = ln.get("size", 92 if ln.get("it") else 66)
        out += f'<div class="{cls}" style="color:{col(ln.get("c", "navy"))};font-size:{size}pt;{ln.get("style", "")}">{md(ln["t"])}</div>'
    return out

def split_h(h):
    """'Texto ==resaltado==' -> ('Texto', 'resaltado'). El resaltado pasa a serif itálica."""
    m = re.search(r"==(.+?)==", h or "")
    if not m:
        return h or "", ""
    return (h[:m.start()] + h[m.end():]).strip(), m.group(1).strip()

def heading(p, c1=NAVY, c2=ORANGE, kc=ORANGE, size=None, key="h", hw=None):
    a, b = split_h(p.get(key, ""))
    n = len(re.sub(r"<[^>]+>", "", a + b))
    size = size or p.get("h_size") or (40 if n <= 28 else 34 if n <= 46 else 29 if n <= 64 else 25)
    kick = f'<div class="k" style="color:{col(kc)};margin-bottom:9pt">{md(p["kick"])}</div>' if p.get("kick") else ""
    it = f' <span class="it" style="color:{col(c2)}">{md(b)}</span>' if b else ""
    hw = p.get("h_w", hw)  # ancho máximo del título: deja libre la esquina con trazos
    mw = f";max-width:{hw}pt" if hw else ""
    return f'<div class="hd">{kick}<h2 class="h" style="color:{col(c1)};font-size:{size}pt{mw}">{md(a)}{it}</h2></div>'

def ct(inner, top=100, bottom=58, left=56, right=56, gap=16, extra=""):
    return f'<div class="ct" style="left:{left}pt;right:{right}pt;top:{top}pt;bottom:{bottom}pt;gap:{gap}pt;{extra}">{inner}</div>'

def chart_bars(c):
    """Barras verticales con la estructura de la plantilla (líneas finas, colores alternados). Solo datos reales o proyecciones rotuladas."""
    w, h, pad_l, pad_b, pad_t = c.get("w", 240), c.get("h", 120), 18, 16, 12
    vmax = c.get("max") or max(v for _, v in c["bars"])
    ticks = c.get("ticks", 4)
    g = ""
    for i in range(ticks + 1):
        y = h - pad_b - (h - pad_b - pad_t) * i / ticks
        g += f'<line x1="{pad_l}" x2="{w}" y1="{y:.1f}" y2="{y:.1f}" stroke="{NAVY}" stroke-width=".25" opacity=".55"/><text x="0" y="{y + 2:.1f}">{round(vmax * i / ticks)}</text>'
    n = len(c["bars"]); slot = (w - pad_l) / n; bw = slot * .58
    for i, (lab, v) in enumerate(c["bars"]):
        bh = (h - pad_b - pad_t) * v / vmax; x = pad_l + slot * i + (slot - bw) / 2
        g += (f'<rect x="{x:.1f}" y="{h - pad_b - bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="2" fill="{NAVY if i % 2 == 0 else ORANGE}"/>'
              f'<text x="{x + bw / 2:.1f}" y="{h - 4}" text-anchor="middle">{lab}</text>'
              f'<text x="{x + bw / 2:.1f}" y="{h - pad_b - bh - 4:.1f}" text-anchor="middle" style="font:800 7pt ID;fill:{NAVY}">{v}</text>')
    legend = "".join(f'<span style="--c:{col(cc)}">{t}</span>' for t, cc in c.get("legend", []))
    return (f'<div class="chart" style="width:{w}pt"><div class="k" style="color:{NAVY};margin-bottom:6pt">{md(c["title"])}</div>'
            + (f'<div class="lg">{legend}</div>' if legend else "") +
            f'<svg viewBox="0 0 {w} {h}" width="{w}pt" height="{h}pt">{g}</svg>'
            + (f'<div class="small" style="color:var(--mut);margin-top:4pt">{md(c["note"])}</div>' if c.get("note") else "") + "</div>")

def tiles_row(stats, tones=("n", "w", "", "o")):
    return ('<div class="tiles4">' + "".join(f'<div class="tile {tones[i % len(tones)]}"><b>{md(a)}</b><span>{md(b)}</span></div>' for i, (a, b) in enumerate(stats)) + "</div>")

def items_grid(items, numbered=True, cols=2):
    out = ""
    for i, it in enumerate(items):
        t, x = md(it[0]), md(it[1]) if len(it) > 1 else ""
        tag = f'<span class="tg">{md(it[2])}</span>' if len(it) > 2 and it[2] else ""
        num = f"<em>{i + 1:02d}</em>" if numbered else "<em></em>"
        out += f'<div class="item">{num}<div><b>{t}</b><p>{x}</p>{tag}</div></div>'
    return f'<div class="items" style="grid-template-columns:repeat({cols},1fr)">{out}</div>'

# ---------------- módulos de la prueba aprobada ----------------
def m_cover(p, ctx):
    ctx["n"] += 1                                   # la portada cuenta como página 1, sin pie
    L = ctx["L"]
    meta = p.get("meta") or [[L["prepared_for"], p.get("for", "")], [L["prepared_by"], "TWO&amp;HUMAN"], [L["date"], p.get("date", "")]]
    if p.get("meta"):                                # formato de la prueba aprobada
        info = "".join(f'<div><span class="k" style="color:{ORANGE}">{md(k)}</span><br><b style="font:800 10pt/1.5 ID">{md(v)}</b></div>' for k, v in meta)
        info_box = f'<div style="left:60pt;bottom:58pt;display:flex;gap:26pt;color:{NAVY}">{info}</div>'
    else:
        info = "".join(f'<div style="max-width:{p.get("meta_w", 210)}pt"><span class="k" style="color:{ORANGE}">{md(k)}</span><br><b style="font:800 9.4pt/1.45 ID">{md(v)}</b></div>' for k, v in meta if v)
        info_box = f'<div style="left:60pt;right:60pt;bottom:58pt;display:flex;gap:22pt;color:{NAVY}">{info}</div>'

    lines = p.get("lines") or auto_lines(p.get("title", ""))
    kick = (f'<div style="left:60pt;right:60pt;top:{p.get("kick_top", 150)}pt;text-align:center"><span class="pill" style="font-size:8pt;padding:5pt 13pt 4pt;border-width:2pt">{md(p["kick"])}</span></div>'
            if p.get("kick") and p.get("kick_pill", True) else "")
    sub = (f'<div class="body" style="left:{(W - p.get("sub_w", 390)) / 2}pt;width:{p.get("sub_w", 390)}pt;top:{p["sub_top"]}pt;text-align:center;font-size:10pt;color:{NAVY}">{md(p["sub"])}</div>'
           if p.get("sub") and p.get("sub_top") else "")
    objs = p.get("objects") or auto_objects(p.get("icons", []), ctx)
    return (f'<section class="ed ivory">'
            f'<div class="amp" style="right:-118pt;top:150pt;color:#eadfcf">&amp;</div>'
            + decor([["curva-tl", "navy"], ["curva-br", "orange"]]) + mark() + kick +
            f'<div style="left:40pt;right:40pt;top:{p.get("top", 210)}pt;text-align:center">{lines_html(lines)}</div>'
            + sub + "".join(obj(o) for o in objs)
            + info_box +
            f'<div class="small" style="left:60pt;bottom:34pt;color:{NAVY};opacity:.8">{md(p.get("web", "twoandhuman.com"))}</div>'
            "</section>\n")

def auto_lines(title):
    a, b = split_h(title)
    out = []
    words, cur = a.upper().split(), ""
    for w_ in words:
        if len(cur) + len(w_) + 1 > 13 and cur:
            out.append(cur); cur = w_
        else:
            cur = (cur + " " + w_).strip()
    if cur:
        out.append(cur)
    m = max((len(x) for x in out), default=1)
    size = min(62, 470 / (0.6 * m))
    res = [{"t": x, "c": "orange", "size": round(size)} for x in out]
    if b:
        mb = len(b)
        res.append({"t": b, "c": "navy", "it": True, "size": round(min(80, 480 / (0.4 * mb)))})
    return res

def auto_objects(icons, ctx):
    pos = ["left:452pt;top:150pt;width:96pt;transform:rotate(12deg)", "left:58pt;top:560pt;width:80pt;transform:rotate(-10deg)"]
    names = [n for n in icons if n][:2]
    return [{"icon": n if "/" in n else f'{ctx["icon_style"]}/{n}', "style": pos[i]} for i, n in enumerate(names)]

def m_diagnosis(p, ctx):
    band = (f'<div style="left:-40pt;top:0;width:{W + 80}pt;height:250pt;background:{ORANGE};overflow:hidden">'
            + decor([["trazo-banda-a", "ivory", {"opacity": .9}], ["trazo-banda-b", "ivory", {"opacity": .9}]], style=f"position:absolute;left:40pt;top:0;width:{W}pt;height:{H}pt") + "</div>")
    tiles = ""
    for i, t in enumerate(p["tiles"]):
        x = 60 + i * 165
        tiles += (f'<div class="tile {t.get("tone", "")}" style="left:{x}pt;top:{p.get("tiles_top", 150)}pt;width:148pt;height:128pt;box-shadow:0 18px 34px rgba(16,30,46,.22);padding:14pt 14pt">'
                  f'<b style="font-size:30pt">{md(t["v"])}</b><span style="display:block;margin-top:6pt;font-size:8pt">{md(t["l"])}</span></div>')
    objs = "".join(obj(o) for o in p.get("objects", []))
    title = (f'<div style="left:60pt;top:{p.get("title_top", 312)}pt"><div class="k" style="color:{ORANGE};margin-bottom:8pt">{md(p["kick"])}</div>'
             f'<h2 class="h" style="color:{NAVY}">{md(p["h1"])}</h2><div class="it" style="font-size:48pt;line-height:.9;color:{ORANGE}">{md(p["h2"])}</div></div>')
    left = (f'<div style="left:60pt;top:{p.get("cols_top", 440)}pt;width:225pt"><div class="k" style="color:{NAVY};margin-bottom:10pt">{md(p["seen_title"])}</div>'
            f'<ul class="dots body">' + "".join(f"<li><b>{md(a)}</b>{md(b)}</li>" for a, b in p["seen"]) + "</ul></div>")
    right = (f'<div style="left:315pt;top:{p.get("cols_top", 440)}pt;width:220pt"><div class="k" style="color:{NAVY};margin-bottom:10pt">{md(p["strategy_title"])}</div>'
             f'<div class="num body">' + "".join(f"<div><em>{i + 1:02d}</em><div><b>{md(a)}</b>{md(b)}</div></div>" for i, (a, b) in enumerate(p["strategy"])) + "</div></div>")
    bottom = (f'<div style="left:60pt;top:{p.get("chart_top", 646)}pt">{chart_bars(p["chart"])}</div>'
              f'<div style="left:330pt;top:{p.get("chart_top", 646) + 14}pt;width:205pt"><div class="it" style="font-size:22pt;line-height:1.05;color:{NAVY}">{md(p["quote"])}</div>'
              + (f'<p class="small" style="color:var(--mut);margin:8pt 0 0">{md(p["quote_note"])}</p>' if p.get("quote_note") else "") + "</div>")
    return (f'<section class="ed">{band}' + decor([["flecha-curva", "orange"]]) + tiles + objs + title + left + right + bottom + foot(ctx) + "</section>\n")

def m_solution(p, ctx):
    pillars = "".join(f'<div><em style="color:{NAVY}">{i + 1:02d}</em><div><b style="color:{WHITE}">{md(a)}</b><span style="color:{NAVY}">{md(b)}</span></div></div>' for i, (a, b) in enumerate(p["pillars"]))
    mocks = ""
    for m in p.get("mockups", []):
        blk = mockups.BLOCKS[m["kind"]](m, MOCK)
        mocks += f'<div style="{m["pos"]}">{blk}</div>'
    return (f'<section class="ed orange">'
            f'<div class="amp" style="right:-70pt;top:{p.get("amp_top", 250)}pt;color:{NAVY};opacity:.10;font-size:600pt">&amp;</div>'
            + decor([["garabato-tr", "navy"], ["flecha-rulo", "navy"]]) + mark(NAVY, amp=IVORY) +
            f'<div style="left:60pt;top:118pt"><div class="k" style="color:{NAVY};margin-bottom:8pt">{md(p["kick"])}</div>'
            f'<h2 class="h" style="color:{WHITE};font-size:50pt">{md(p["h1"])}</h2><div class="it" style="font-size:56pt;line-height:.9;color:{NAVY}">{md(p["h2"])}</div></div>'
            f'<div class="body" style="left:60pt;top:262pt;width:212pt;color:{NAVY}">{md(p["intro"])}</div>'
            f'<div class="num body" style="left:60pt;top:{p.get("pillars_top", 352)}pt;width:212pt">{pillars}</div>'
            + mocks + "".join(obj(o) for o in p.get("objects", [])) +
            f'<div class="note" style="left:60pt;top:760pt;width:230pt;color:{NAVY}">{md(p["note"])}</div>'
            + foot(ctx) + "</section>\n")

def founders_photo(pw, base, pod_top, side=10):
    from PIL import Image
    iw, ih = Image.open(os.path.join(engine.ASSETS, "editorial", "fundadores.png")).size
    ph = pw * ih / iw
    left = (W - pw) / 2
    top = base - ph
    src = engine.REL + "editorial/fundadores.png"
    inset_top = pod_top - top
    podium = f'<div class="podium" style="left:{left + side:.1f}pt;top:{pod_top}pt;width:{pw - 2 * side}pt;height:{base - pod_top + 1}pt"></div>'
    return podium, (f'<img class="founder-img" alt="" src="{src}" style="left:{left:.1f}pt;top:{top:.1f}pt;width:{pw}pt;height:{ph:.1f}pt;clip-path:inset({inset_top:.1f}pt {side}pt 0 {side}pt round 18pt 18pt 0 0)">'
            f'<img class="founder-img" alt="" src="{src}" style="left:{left:.1f}pt;top:{top:.1f}pt;width:{pw}pt;height:{ph:.1f}pt;clip-path:inset(0 0 {ph - inset_top - 1.5:.1f}pt 0)">')

def m_founders(p, ctx):
    base = p.get("base", 600)                       # línea donde apoya la foto (borde superior de la banda)
    podium, imgs = founders_photo(p.get("photo_w", 400), base, p.get("podium_top", 322), p.get("podium_inset", 10))
    bios = "".join(f'<div class="bio" style="left:{60 + i * 250}pt;top:{base + 22}pt;width:225pt"><div class="nm">{md(b["name"])}</div><div class="rl">{md(b["role"])}</div><p>{md(b["bio"])}</p></div>' for i, b in enumerate(p["people"]))
    ct_ = "".join(f'<div>{icon_svg(ic, "ivory")}<span>{md(t)}</span></div>' for ic, t in p["contact"])
    return (f'<section class="ed navy">' + mark(IVORY) +
            f'<div style="left:60pt;top:98pt"><div class="k" style="color:{ORANGE};margin-bottom:6pt">{md(p["kick"])}</div>'
            f'<h2 class="h" style="color:{IVORY};font-size:50pt">{md(p["h"])}</h2>'
            + (f'<p class="body" style="color:{IVORY};opacity:.85;width:215pt;margin:10pt 0 0">{md(p["sub"])}</p>' if p.get("sub") else "") + '</div>'
            f'<div style="left:-40pt;top:{base}pt;width:{W + 80}pt;height:{H - base + 40}pt;background:{ORANGE}"></div>'
            + podium + decor([["curva-izq", "ivory", {"opacity": .95, "transform": "translate(-24 14)"}], ["curva-der", "ivory", {"opacity": .95}]]) + imgs + bios +
            f'<div class="contact" style="left:60pt;width:{p.get("contact_w", 350)}pt;top:{p.get("contact_top", 758)}pt">{ct_}</div>'
            + foot(ctx, NAVY) + "</section>\n")

# ---------------- tipos de página del motor, en versión editorial ----------------
def m_letter(p, ctx):
    E = ctx["E"]; kb = ctx["kb"]
    paras = "".join(f"<p>{md(x)}</p>" for x in p["paragraphs"])
    sign = (f'<div class="sig"><div>{E["sincerely"]}</div><div class="sn">{kb["contact"]["name"]}</div>'
            f'<div class="small" style="color:var(--mut)">{kb["contact"]["name"]} · {E["cofounder"]}, TWO&amp;HUMAN' + (f' · {E["esign"]}' if p.get("esign") else "") + "</div>"
            + "".join(f'<div class="small" style="color:var(--mut)">{md(x)}</div>' for x in p.get("sign_lines", [])) + "</div>")  # contacto si no hay portada
    body = (heading(p) + f'<div class="letter" style="font-size:{p.get("size", "9.6pt")}"><p class="sal">{md(p.get("salutation", ""))}</p>{paras}{sign}</div>')
    return (f'<section class="ed">'
            f'<div class="amp" style="right:-150pt;top:240pt;color:{IVORY};font-size:460pt">&amp;</div>'
            + shape("curva-izq", "orange", 506, 70, 120, rot=-8) + shape("lazo-d", "navy", 492, 690, 96, rot=10, op=.9)
            + mark(NAVY, 56, 40) + ct(body, top=96, right=p.get("right", 96), gap=14) + foot(ctx) + "</section>\n")

def m_team(p, ctx):
    E = ctx["E"]; kb = ctx["kb"]; L = ctx["L"]
    tm = kb.get("team", {})
    base, pw = p.get("base", 505), p.get("photo_w", 270)
    pod = p.get("podium_top", base - 190)
    podium, imgs = founders_photo(pw, base, pod)
    people = [("Mariam Neme", E["roles"][0], p.get("mariam_role", ""), p.get("mariam_bio") or tm.get("mariam", {}).get("bio", "")),
              ("Julio Briones", E["roles"][1], p.get("julio_role", ""), p.get("julio_bio") or tm.get("julio", {}).get("bio", ""))]
    bios = "".join(f'<div class="bio"><div class="nm">{n}</div><div class="rl">{r}</div>' + (f'<div class="pr">{md(pr)}</div>' if pr else "") + f'<p>{md(b)}</p></div>' for n, r, pr, b in people)
    qa = "".join(f'<div><b>{md(q)}</b><span>{md(a)}</span></div>' for q, a in p.get("qa", []))
    a, b = split_h(p.get("h", ""))
    sub = (a + (" " + b if b else "")).strip()
    head = (f'<div style="left:56pt;top:{p.get("title_top", 92)}pt;width:{p.get("title_w", 360)}pt"><div class="k" style="color:{ORANGE};margin-bottom:8pt">{md(p.get("kick", ""))}</div>'
            f'<h2 class="h" style="color:{IVORY};font-size:44pt;white-space:nowrap">Mariam <span class="it" style="color:{ORANGE}">&amp;</span> Julio</h2>'
            f'<div class="it" style="color:{IVORY};font-size:17pt;line-height:1.1;margin-top:8pt;max-width:330pt">{md(sub)}</div>'
            f'<p class="small" style="color:{IVORY};opacity:.7;margin:6pt 0 0;max-width:330pt">{L["established"]}</p></div>')
    low = f'<div class="bios">{bios}</div>' + (f'<div class="qa2">{qa}</div>' if qa else "")
    return (f'<section class="ed navy">' + mark(IVORY, 56, 40) + head +
            f'<div style="left:-40pt;top:{base}pt;width:{W + 80}pt;height:{H - base + 40}pt;background:{ORANGE}"></div>'
            + podium + shape("curva-der", "ivory", 448, pod - 60, 120, op=.95) + shape("lazo-b", "orange", 30, pod + 20, 80, rot=-12, op=.9)
            + imgs + ct(low, top=base + 16, bottom=50, gap=12) + foot(ctx, NAVY) + "</section>\n")

def m_heard(p, ctx):
    L = ctx["L"]
    band = (f'<div style="left:-40pt;top:0;width:{W + 80}pt;height:{p.get("band_h", 200)}pt;background:{ORANGE};overflow:hidden">'
            + decor([["trazo-banda-a", "ivory", {"opacity": .9}], ["trazo-banda-b", "ivory", {"opacity": .9}]], style=f"position:absolute;left:40pt;top:-30pt;width:{W}pt;height:{H}pt") + "</div>")
    st = p.get("stats", [])
    n = max(len(st), 1); gap = 10; tw = (W - 112 - gap * (n - 1)) / n
    tones = ["n", "w", "", "w"]
    tiles = "".join(f'<div class="tile {tones[i % 4]}" style="left:{56 + i * (tw + gap):.1f}pt;top:{p.get("tiles_top", 108)}pt;width:{tw:.1f}pt;height:{p.get("tile_h", 120)}pt;box-shadow:0 18px 34px rgba(16,30,46,.22);padding:13pt 12pt">'
                    f'<b style="font-size:{26 if n > 3 else 30}pt">{md(a)}</b><span style="display:block;margin-top:6pt;font-size:7.8pt">{md(b)}</span></div>' for i, (a, b) in enumerate(st))
    cols = (f'<div class="two"><div><div class="k" style="color:{NAVY};margin-bottom:9pt">{md(p.get("left_title", L["asked"]))}</div><div class="body lg">{md(p["left"])}</div></div>'
            f'<div class="navycard"><div class="k" style="color:{ORANGE};margin-bottom:9pt">{md(p.get("right_title", L["success"]))}</div><div class="body lg">{md(p["right"])}</div></div></div>')
    quote = f'<div class="it quote">{md(p["quote"])}</div>' if p.get("quote") else ""
    src = f'<p class="small" style="color:var(--mut);margin:auto 0 0">{md(p["sources"])}</p>' if p.get("sources") else ""
    return (f'<section class="ed">{band}{tiles}' + corner_icon(p, ctx, "right:60pt;top:30pt;width:62pt;transform:rotate(10deg)")
            + shape("flecha-rulo", "orange", p.get("arrow_x", 452), p.get("arrow_y", 600), 110, rot=-8, op=.95)
            + ct(heading(p) + cols + quote + src, top=p.get("title_top", 268), gap=20) + foot(ctx) + "</section>\n")

DECOR_SETS = [  # trazos para páginas de contenido, en márgenes y esquinas (se rotan por página)
    lambda: shape("garabato-tr", "orange", 432, -36, 200, rot=4),
    lambda: shape("lazo-a", "orange", 478, -18, 120, rot=-6),
    lambda: shape("curva-grande", "navy", 430, -30, 190, rot=-4, op=.95),
    lambda: shape("lazo-c", "orange", 500, -10, 110, rot=8),
]

def bg_cls(p, default):
    return p.get("bg", default)

def m_cards(p, ctx):
    ctx["cards"] = ctx.get("cards", 0) + 1
    bg = bg_cls(p, "ivory" if ctx["cards"] % 2 == 0 else "white")
    dark = bg == "navy"
    c1, mk = (IVORY, IVORY) if dark else (NAVY, NAVY)
    dec = DECOR_SETS[ctx["cards"] % len(DECOR_SETS)]() if not p.get("icon") else ""
    inner = heading(p, c1=c1, hw=400)
    if p.get("stats"):
        inner += tiles_row(p["stats"], ("o", "n", "w", "") if not dark else ("o", "w", "", "w"))
    if p.get("intro"):
        inner += f'<div class="body">{md(p["intro"])}</div>'
    inner += items_grid(p["items"], numbered=p.get("numbered", True), cols=2 if p.get("cols", 3) != 1 else 1)
    if p.get("note"):
        lead = p.get("note_label", ctx["L"]["assume"])
        inner += f'<div class="nt"><b>{md(lead)}</b> {md(p["note"])}</div>'
    if p.get("band"):
        a, b = p["band"]
        inner += f'<div class="band"><b>{md(a)}</b><span>{md(b)}</span></div>'
    if p.get("small"):
        inner += f'<p class="small" style="color:var(--mut);margin:0">{md(p["small"])}</p>'
    return (f'<section class="ed {bg}">' + dec + corner_icon(p, ctx) + mark(mk, 56, 40) + ct(inner, gap=16) + foot(ctx, c1) + "</section>\n")

def m_steps(p, ctx):
    rows = ""
    for i, it in enumerate(p["items"]):
        ic, t, x = it[0], it[1], it[2]
        img = f'<img class="i3" src="{engine.P(ic, ctx["icon_style"])}">' if ic else "<span></span>"
        rows += f'<div class="stp">{img}<em>{i + 1:02d}</em><div><b>{md(t)}</b><p>{md(x)}</p></div></div>'
    pills = ('<div class="pills">' + "".join(f"<span>{md(c)}</span>" for c in p.get("chips", [])) + "</div>") if p.get("chips") else ""
    inner = heading(p, hw=400) + f'<div class="stps">{rows}</div>' + pills
    return (f'<section class="ed {bg_cls(p, "ivory")}">' + shape("flecha-rulo", "navy", 452, 690, 110, rot=-10)
            + shape("curva-br", "orange", 470, -40, 150, rot=180, op=.95) + mark(NAVY, 56, 40) + ct(inner, gap=20) + foot(ctx) + "</section>\n")

def m_concept(p, ctx):
    grid = p.get("grid", " ".join(["1fr"] * len(p["cols"])))
    colors = dict(MOCK, **p.get("colors", {}))
    cols = ""
    for j, c in enumerate(p["cols"]):
        blocks = ""
        for k, b in enumerate(c):
            rot = (-1.6 if (j + k) % 2 == 0 else 1.4) if p.get("tilt", True) else 0
            blocks += f'<div style="transform:rotate({rot}deg)">{mockups.BLOCKS[b["kind"]](b, colors)}</div>'
        cols += f'<div class="mcol">{blocks}</div>'
    a, b = split_h(p["h"])
    inner = (heading(p, c1=WHITE, c2=NAVY, kc=NAVY, hw=400) + (f'<div class="body" style="color:{NAVY}">{md(p["intro"])}</div>' if p.get("intro") else "")
             + f'<div class="mgrid" style="grid-template-columns:{grid}">{cols}</div>'
             + (f'<div class="note" style="color:{NAVY};margin-top:auto">{md(p["note"])}</div>' if p.get("note") else ""))
    return (f'<section class="ed orange">'
            f'<div class="amp" style="right:-90pt;top:300pt;color:{NAVY};opacity:.09;font-size:560pt">&amp;</div>'
            + shape("garabato-tr", "navy", 420, -40, 210, rot=4) + mark(NAVY, 56, 40, amp=IVORY) + ct(inner, gap=16) + foot(ctx) + "</section>\n")

def m_brands(p, ctx):
    L = ctx["L"]
    ids = p.get("brands") or engine.BRAND_SETS[p.get("set", "public")]
    items = [x if isinstance(x, (list, tuple)) else (x,) + engine.BRANDS_ALL[x] for x in ids]
    tiles = "".join(f'<div class="bt"><img alt="" src="{engine.REL}brands/{b}.jpg"><div><b>{md(n)}</b><span>{md(c)}</span></div></div>' for b, n, c in items)
    apps = "".join(f"<span>{md(x)}</span>" for x in p.get("apps", ["Logo system", "Palette and type", "Signage", "Apparel and merch", "Packaging", "Social templates"]))
    inner = (heading(p) + f'<div class="bgrid3">{tiles}</div>'
             f'<div class="navycard"><div class="k" style="color:{ORANGE};margin-bottom:8pt">{md(p.get("card_title", L["brand_card"]))}</div>'
             f'<div class="body">{md(p["side"])}</div><div class="pills inv" style="margin-top:10pt">{apps}</div></div>'
             f'<p class="small" style="color:var(--mut);margin:0">{L["brand_note"]}</p>')
    return (f'<section class="ed">' + shape("lazo-a", "orange", 486, -20, 116, rot=-4) + mark(NAVY, 56, 40) + ct(inner, gap=16) + foot(ctx) + "</section>\n")

def m_timeline(p, ctx):
    phs = ""
    for w_, t, its in p["phases"]:
        lis = "".join(f"<li>{md(x)}</li>" for x in its)
        phs += f'<div class="ph"><div class="wh">{md(w_)}</div><div class="dt"></div><div><b>{md(t)}</b><ul>{lis}</ul></div></div>'
    inner = heading(p, c1=IVORY) + f'<div class="tl">{phs}</div>'
    if p.get("box"):
        a, b = p["box"]
        inner += f'<div class="band" style="background:{ORANGE}"><b>{md(a)}</b><span>{md(b)}</span></div>'
    if p.get("note"):
        inner += f'<p class="small" style="color:{IVORY};opacity:.8;margin:0">{md(p["note"])}</p>'
    if p.get("kpis"):
        inner += '<div class="pills inv">' + "".join(f"<span>{md(k)}</span>" for k in p["kpis"]) + "</div>"
    return (f'<section class="ed navy">' + shape("curva-der", "orange", 488, 470, 140, op=.95) + corner_icon(p, ctx, "right:56pt;top:64pt;width:64pt;transform:rotate(8deg)")
            + mark(IVORY, 56, 40) + ct(inner, gap=18, right=p.get("right", 134)) + foot(ctx, IVORY) + "</section>\n")  # margen derecho libre para el trazo

def ptable(t):
    cur = t.get("currency", "")
    rows = "".join(f'<tr><td><b>{md(r[0])}</b><small>{md(r[1])}</small></td><td class="r">{engine.money(r[2], cur)}</td></tr>' for r in t["rows"])
    tot = f'<tr class="tot"><td>{md(t["total_label"])}</td><td class="r">{engine.money(t["_total"], cur)}</td></tr>' if t.get("total_label") else ""
    return f'<table class="pt"><tr><th>{md(t["head"][0])}</th><th class="r">{md(t["head"][1])}</th></tr>{rows}{tot}</table>'

def m_price_table(p, ctx):
    inner = heading(p) + "".join(ptable(t) for t in p["tables"])
    if p.get("note"):
        inner += f'<div class="nt">{md(p["note"])}</div>'
    return (f'<section class="ed">' + ("" if p.get("icon") else shape("lazo-d", "orange", 500, -26, 96, rot=-18)) + corner_icon(p, ctx)
            + mark(NAVY, 56, 40) + ct(inner, gap=14) + foot(ctx) + "</section>\n")

def m_matrix(p, ctx):
    last = p.get("last_right", True)
    head = "".join(f'<th{" class=r" if i == len(p["columns"]) - 1 and last else ""}>{md(c)}</th>' for i, c in enumerate(p["columns"]))
    rows = "".join("<tr>" + "".join(f'<td{" class=r" if i == len(r) - 1 and last else ""}>{"<b>" + md(str(x)) + "</b>" if i == 0 else md(str(x))}</td>' for i, x in enumerate(r)) + "</tr>" for r in p["rows"])
    inner = heading(p) + f'<table class="mx"><tr>{head}</tr>{rows}</table>'
    if p.get("note"):
        inner += f'<div class="nt">{md(p["note"])}</div>'
    return (f'<section class="ed">' + ("" if p.get("icon") else shape("curva-grande", "orange", 440, -34, 186, rot=-4)) + corner_icon(p, ctx)  # ícono o trazo, no los dos
            + mark(NAVY, 56, 40) + ct(inner, gap=16) + foot(ctx) + "</section>\n")

def m_close(p, ctx):
    c = ctx["kb"]["contact"]
    rows = "".join(f'<div class="cl"><span>{md(r)}</span><b>{md(s)}</b></div>' for r, s in p["rows"])
    nxt = "".join(f'<div><em>{i + 1:02d}</em><div><b>{md(t)}</b><span>{md(x)}</span></div></div>' for i, (t, x) in enumerate(p.get("next", [])))
    cont = [["ico-mail", c["email"]], ["ico-web", c["web"]], ["ico-tel", c["phone"]]]
    ctr = "".join(f'<div>{icon_svg(ic, "navy")}<span>{md(t)}</span></div>' for ic, t in cont)
    inner = (heading(p, c1=IVORY, size=p.get("h_size", 40)) +
             f'<div class="clgrid"><div class="cls">{rows}</div>' + (f'<div class="nx">{nxt}</div>' if nxt else "") + "</div>")
    band_top = p.get("band_top", 742)
    return (f'<section class="ed navy">'
            f'<div class="amp" style="right:-120pt;top:110pt;color:{IVORY};opacity:.06;font-size:520pt">&amp;</div>'
            + shape("lazo-c", "orange", 492, 30, 96, rot=6) + mark(IVORY, 56, 40) + ct(inner, bottom=H - band_top + 14, gap=22)
            + f'<div style="left:-40pt;top:{band_top}pt;width:{W + 80}pt;height:{H - band_top + 40}pt;background:{ORANGE}"></div>'
            + f'<div class="contact" style="left:56pt;right:56pt;top:{band_top + 24}pt;color:{NAVY}">{ctr}</div>'
            + foot(ctx, NAVY) + "</section>\n")

def m_asks(p, ctx):                                  # requisitos del cliente: tarjetas con etiqueta + confirmación
    q = dict(p, items=[[it[0], it[1] if len(it) > 1 else "", it[2] if len(it) > 2 else ""] for it in p["items"]])
    if p.get("confirm") and not p.get("note"):
        q["note"], q["note_label"] = p["confirm"] if isinstance(p["confirm"], str) else " · ".join(p["confirm"]), ctx["L"]["confirm"]
    return m_cards(q, ctx)

def m_qa(p, ctx):                                    # preguntas y respuestas en la grilla numerada
    return m_cards(dict(p, items=[[a, b] for a, b in p["items"]]), ctx)

def m_pricing(p, ctx):                               # hasta 3 opciones; la recomendada en azul marino
    out = ""
    for o in p["options"]:
        rec = o.get("recommended", False)
        li = "".join(f"<li>{md(x)}</li>" for x in o.get("items", []))
        out += (f'<div class="op{" rec" if rec else ""}">' + (f'<span class="bd">{ctx["L"]["recommended"]}</span>' if rec else "")
                + f'<div class="nm">{md(o["name"])}</div><div class="pr">{md(str(o["price"]))}<small> {md(o.get("unit", ""))}</small></div>'
                + (f'<div class="pm">{md(o["sub"])}</div>' if o.get("sub") else "") + f"<ul>{li}</ul></div>")
    inner = heading(p, hw=400) + f'<div class="ops" style="grid-template-columns:repeat({len(p["options"])},1fr)">{out}</div>'
    if p.get("guarantee"):
        inner += f'<div class="band"><b>✓</b><span>{md(p["guarantee"])}</span></div>'
    if p.get("note"):
        inner += f'<p class="small" style="color:var(--mut);margin:0">{md(p["note"])}</p>'
    return (f'<section class="ed ivory">' + shape("lazo-a", "orange", 478, -18, 120, rot=-6) + corner_icon(p, ctx)
            + mark(NAVY, 56, 40) + ct(inner, gap=18) + foot(ctx) + "</section>\n")

def m_raw(p, ctx):                                   # solo si ningún módulo sirve
    inner = (heading(p) if p.get("h") else "") + f'<div class="{p.get("cls", "")}">{p["html"]}</div>'
    return f'<section class="ed {p.get("bg", "")}">' + mark(NAVY, 56, 40) + ct(inner) + foot(ctx) + "</section>\n"

MODULES = {"cover": m_cover, "diagnosis": m_diagnosis, "solution": m_solution, "founders": m_founders,
           "letter": m_letter, "team": m_team, "heard": m_heard, "cards": m_cards, "steps": m_steps, "concept": m_concept,
           "brands": m_brands, "timeline": m_timeline, "price_table": m_price_table, "matrix": m_matrix, "close": m_close,
           "asks": m_asks, "qa": m_qa, "pricing": m_pricing, "raw": m_raw}
ALIASES = {k: v for k, v in engine.ALIASES.items() if k not in ("diagnosis", "solution")}   # módulos propios de la prueba

def render(spec, out_dir, kb=None):
    """Devuelve (html, info) con la misma forma que engine.render."""
    old = engine.REL, engine.LANG, engine.NUMS
    engine.REL = os.path.relpath(engine.ASSETS, out_dir).replace(os.sep, "/") + "/"
    engine.LANG, engine.NUMS = spec.get("lang", "en"), spec.get("numbers", "en")
    try:
        kb = kb or engine.load_kb()
        lang = spec.get("lang", "en")
        ctx = dict(foot=spec["foot"], n=0, total=len(spec["pages"]), kb=kb, L=engine.LABELS.get(lang, engine.LABELS["en"]),
                   E=L_.get(lang, L_["en"]), icon_style=spec.get("icon_style", "premium-front"))
        errs = engine.prepare(spec) if any(p.get("tables") for p in spec["pages"]) else []
        letter = spec.get("format") == "letter"
        body, ids = "", {}
        for i, p in enumerate(spec["pages"]):
            if p.get("id"):
                ids[p["id"]] = i + 1
            t = ALIASES.get(p["type"], p["type"])
            if t not in MODULES:
                raise SystemExit(f'Página {i + 1}: el tipo "{p["type"]}" todavía no tiene versión editorial ({", ".join(MODULES)}).')
            try:
                sec = MODULES[t](p, ctx)
            except (KeyError, TypeError, ValueError, IndexError) as e:
                raise SystemExit(f'Página {i + 1} (type: {p.get("type")}): {type(e).__name__} {e}')
            if letter:
                sec = re.sub(r'^(<section class="ed[^"]*)">', r'\1 lt"><div class="pg">', sec, count=1).replace("</section>", "</div></section>")
            body += sec
        body = re.sub(r"\{\{page:([\w-]+)\}\}", lambda m: str(ids.get(m.group(1), "??")), body).replace("{{pages}}", str(len(spec["pages"])))
        missing = [m for m in re.findall(r"\{\{page:([\w-]+)\}\}", engine.json_dumps(spec)) if m not in ids]
        errs += [f"Referencia interna a página inexistente: {m}" for m in missing]
        size = "8.5in 11in" if letter else "210mm 297mm"
        css = engine.REL + "editorial/editorial.css"
        h = (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{spec["title"]}</title>'
             f'<link rel="stylesheet" href="{css}"><style>@page{{size:{size};margin:0}}{spec.get("css", "")}</style></head><body>\n{body}</body></html>')
        return h, dict(errors=errs, pages=len(spec["pages"]), ids=ids, letter=letter)
    finally:
        engine.REL, engine.LANG, engine.NUMS = old

QA_JS = r"""
const {chromium} = require('playwright');
(async () => {
  const [html, pdf, pngdir, letter] = process.argv.slice(2);
  const lt = letter === '1';
  const b = await chromium.launch(); const pg = await b.newPage({viewport: {width: lt ? 816 : 794, height: lt ? 1056 : 1123}, deviceScaleFactor: 2});
  await pg.goto('file://' + html, {waitUntil: 'networkidle'}); await pg.evaluate(() => document.fonts.ready);
  const issues = await pg.evaluate(() => {
    const out = []; const secs = [...document.querySelectorAll('section.ed')];
    secs.forEach((s, i) => {
      const r = s.getBoundingClientRect(); const bad = [];
      s.querySelectorAll('.ct').forEach(e => { if (e.scrollHeight > e.clientHeight + 2) bad.push(`contenido desborda (${e.scrollHeight - e.clientHeight}px)`); });
      s.querySelectorAll('.body, .h, .it, .k, .bio, .tile, .small, .note, .contact, .pill, .dsp, .item, .stp, td').forEach(e => {
        const q = e.getBoundingClientRect();
        if (e.scrollHeight > e.clientHeight + 2 && getComputedStyle(e).overflow !== 'visible') bad.push(`texto cortado en ${e.className || e.tagName}`);
        if (q.width && (q.right > r.right + 1 || q.bottom > r.bottom + 1 || q.left < r.left - 1)) bad.push(`${e.className || e.tagName} sale de la página: "${e.textContent.trim().slice(0,40)}"`);
      });
      const foot = s.querySelector('.foot'); if (foot) { const f = foot.getBoundingClientRect();
        s.querySelectorAll('.body, .num, .dots, .bio, .contact, .note, .chart, .ct > *').forEach(e => { const q = e.getBoundingClientRect(); if (q.height && q.bottom > f.top - 2 && q.top < f.bottom) bad.push(`${e.className || e.tagName} toca el pie`); }); }
      if (bad.length) out.push({page: i + 1, issues: [...new Set(bad)].map(x => ({type: x}))});
    });
    return out;
  });
  await pg.pdf({path: pdf, width: lt ? '8.5in' : '210mm', height: lt ? '11in' : '297mm', printBackground: true});
  if (pngdir) { const secs = await pg.$$('section.ed'); for (let i = 0; i < secs.length; i++) await secs[i].screenshot({path: `${pngdir}/pagina-${i+1}.png`}); }
  console.log(JSON.stringify(issues)); await b.close();
})();
"""

def _chromium(hp, pdf, prev, letter, cwd):
    js = os.path.join(cwd, "_qa_editorial.js")
    open(js, "w").write(QA_JS)
    try:
        r = subprocess.run(["node", js, hp, pdf, prev or "", "1" if letter else "0"], capture_output=True, text=True, cwd=cwd)
    finally:
        os.remove(js)
    if r.returncode:
        raise SystemExit(r.stderr[-2000:])
    return json.loads(r.stdout.strip().splitlines()[-1])

def build(path, args):
    """Mismo flujo y salida que build.py: validaciones de contenido, PDF, QA, límites y hoja de contacto."""
    import build as B
    t0 = time.time()
    spec = engine.load_spec(path); kb = engine.load_kb()
    out_dir = os.path.dirname(spec["_path"])
    html, info = render(spec, out_dir, kb)
    hp = os.path.join(out_dir, spec["slug"] + ".html")
    open(hp, "w", encoding="utf-8").write(html)
    warn, err = B.content_checks(spec, kb, html)
    warn = [w for w in warn if "ítem largo" not in w or "cards" in w]
    err = info["errors"] + err
    rep = dict(slug=spec["slug"], pages=info["pages"], errors=err, warnings=warn, style="editorial")
    if "--html" not in args:
        qa = os.path.join(out_dir, "_qa"); os.makedirs(qa, exist_ok=True)
        pages = args[args.index("--pages") + 1] if "--pages" in args else None
        pdf = os.path.join(qa, "preview.pdf") if pages else os.path.join(out_dir, spec.get("pdf", spec["slug"] + ".pdf"))
        lay = _chromium(hp, pdf, None, info["letter"], HERE)
        rep["layout"] = {f'p{x["page"]}': [i["type"] for i in x["issues"]] for x in lay}
        mb = os.path.getsize(pdf) / 1e6
        npg = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
        lim = spec.get("limits", {})
        if lim.get("max_pages") and npg > lim["max_pages"]:
            err.append(f"Páginas: {npg} > límite {lim['max_pages']}")
        if mb > lim.get("max_mb", 25):
            err.append(f"Peso: {mb:.1f} MB > {lim.get('max_mb', 25)} MB")
        sheet, singles = B.thumbs(pdf, qa, [x["page"] for x in lay])
        rep.update(pdf=pdf, pdf_pages=npg, mb=round(mb, 2), contact=sheet, look_at=singles)
    rep["seconds"] = round(time.time() - t0, 1)
    os.makedirs(os.path.join(out_dir, "_qa"), exist_ok=True)
    with open(os.path.join(out_dir, "_qa", "report.json"), "w") as f:
        json.dump(rep, f, ensure_ascii=False, indent=1)
    print(f'{rep["slug"]} (editorial): {rep.get("pdf_pages", rep["pages"])} págs · {rep.get("mb", "-")} MB · {rep["seconds"]} s')
    for e in err: print("ERROR", e)
    for w in warn: print("aviso", w)
    for k, v in rep.get("layout", {}).items(): print("maquetación", k, "; ".join(v))
    if "contact" in rep: print("mirar:", rep["contact"], *rep["look_at"])
    sys.exit(1 if err else 0)

def main():
    """Prueba de 4 páginas (sin validaciones del motor): PDF + vistas/pagina-N.png."""
    import yaml
    path = sys.argv[1]
    spec = yaml.safe_load(open(path, encoding="utf-8"))
    out_dir = os.path.dirname(os.path.abspath(path))
    html, info = render(spec, out_dir)
    hp = os.path.join(out_dir, spec["slug"] + ".html")
    open(hp, "w", encoding="utf-8").write(html)
    if "--pdf" in sys.argv:
        prev = os.path.join(out_dir, "vistas")
        os.makedirs(prev, exist_ok=True)
        pdf = os.path.join(out_dir, spec["pdf"])
        issues = _chromium(hp, pdf, prev, info["letter"], out_dir)
        print(f"PDF: {pdf} · {os.path.getsize(pdf) / 1e6:.2f} MB")
        print("QA:", "sin problemas" if not issues else "\n  " + "\n  ".join(f'p{x["page"]}: ' + "; ".join(i["type"] for i in x["issues"]) for x in issues))
    else:
        print(hp)

if __name__ == "__main__":
    main()
