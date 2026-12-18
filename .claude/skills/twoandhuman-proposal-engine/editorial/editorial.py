"""TWO&HUMAN · sistema editorial A4 (prueba de dirección de arte, todavía no conectado a build.py).
Cada página es un módulo con composición fija tomada de la plantilla editorial; el spec solo trae el contenido.
Reusa del motor aprobado: md(), íconos 3D (P), bloques de mockup (mockups.BLOCKS) y la foto recortada de los fundadores.
Uso: python3 editorial.py <spec.yaml> [--pdf] [--png]
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import engine, mockups                     # noqa: E402
from engine import md                      # noqa: E402

DECOR = json.load(open(os.path.join(HERE, "decor.json"), encoding="utf-8"))
NAVY, ORANGE, IVORY, WHITE = "#101E2E", "#D36528", "#F3EBE0", "#FFFFFF"
COLORS = {"navy": NAVY, "orange": ORANGE, "ivory": IVORY, "white": WHITE}
MOCK = dict(dark=NAVY, main=NAVY, accent=ORANGE, soft=IVORY, hl="#F6B48A", ink=NAVY)
W, H = 595.5, 842.25

def col(c):
    return COLORS.get(c, c)

def decor(items, cls="decor", style=""):
    """items: [nombre, color, {opacity, transform}] en coordenadas de la plantilla."""
    paths = ""
    for it in items:
        name, color = it[0], col(it[1])
        o = it[2] if len(it) > 2 else {}
        d = DECOR[name]
        attrs = f' opacity="{o["opacity"]}"' if "opacity" in o else ""
        attrs += f' transform="{o["transform"]}"' if "transform" in o else ""
        paths += f'<path d="{d["d"]}" fill="{color}" fill-rule="{"evenodd" if d["evenodd"] else "nonzero"}"{attrs}/>'
    return f'<svg class="{cls}" style="{style}" viewBox="0 0 {W} {H}" preserveAspectRatio="none">{paths}</svg>'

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

# ---------------- módulos ----------------
def m_cover(p, ctx):
    ctx["n"] += 1                                   # la portada cuenta como página 1, sin pie
    info = "".join(f'<div><span class="k" style="color:{ORANGE}">{md(k)}</span><br><b style="font:800 10pt/1.5 ID">{md(v)}</b></div>' for k, v in p.get("meta", []))
    return (f'<section class="ed ivory">'
            f'<div class="amp" style="right:-118pt;top:150pt;color:#eadfcf">&amp;</div>'
            + decor([["curva-tl", "navy"], ["curva-br", "orange"]]) + mark() +
            f'<div style="left:40pt;right:40pt;top:{p.get("top", 210)}pt;text-align:center">{lines_html(p["lines"])}</div>'
            + "".join(obj(o) for o in p.get("objects", [])) +
            f'<div style="left:60pt;bottom:58pt;display:flex;gap:26pt;color:{NAVY}">{info}</div>'
            f'<div class="small" style="left:60pt;bottom:34pt;color:{NAVY};opacity:.8">{md(p.get("web", "twoandhuman.com"))}</div>'
            "</section>\n")

def m_diagnosis(p, ctx):
    band = (f'<div style="left:0;top:0;width:{W}pt;height:250pt;background:{ORANGE};overflow:hidden">'
            + decor([["trazo-banda-a", "ivory", {"opacity": .9}], ["trazo-banda-b", "ivory", {"opacity": .9}]], style=f"position:absolute;left:0;top:0;width:{W}pt;height:{H}pt") + "</div>")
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

def m_founders(p, ctx):
    pw, ph = p.get("photo_w", 400), None
    from PIL import Image
    iw, ih = Image.open(os.path.join(engine.ASSETS, "editorial", "fundadores.png")).size
    ph = pw * ih / iw
    base = p.get("base", 600)                       # línea donde apoya la foto (borde superior de la banda)
    left = (W - pw) / 2
    pod_top, side = p.get("podium_top", 322), p.get("podium_inset", 10)
    top = base - ph
    src = engine.REL + "editorial/fundadores.png"
    inset_top = pod_top - top
    imgs = (f'<img class="founder-img" src="{src}" style="left:{left:.1f}pt;top:{top:.1f}pt;width:{pw}pt;height:{ph:.1f}pt;clip-path:inset({inset_top:.1f}pt {side}pt 0 {side}pt round 18pt 18pt 0 0)">'
            f'<img class="founder-img" src="{src}" style="left:{left:.1f}pt;top:{top:.1f}pt;width:{pw}pt;height:{ph:.1f}pt;clip-path:inset(0 0 {ph - inset_top - 1.5:.1f}pt 0)">')
    bios = "".join(f'<div class="bio" style="left:{60 + i * 250}pt;top:{base + 22}pt;width:225pt"><div class="nm">{md(b["name"])}</div><div class="rl">{md(b["role"])}</div><p>{md(b["bio"])}</p></div>' for i, b in enumerate(p["people"]))
    ct = "".join(f'<div>{icon_svg(ic, "ivory")}<span>{md(t)}</span></div>' for ic, t in p["contact"])
    return (f'<section class="ed navy">' + mark(IVORY) +
            f'<div style="left:60pt;top:98pt"><div class="k" style="color:{ORANGE};margin-bottom:6pt">{md(p["kick"])}</div>'
            f'<h2 class="h" style="color:{IVORY};font-size:50pt">{md(p["h"])}</h2>'
            + (f'<p class="body" style="color:{IVORY};opacity:.85;width:215pt;margin:10pt 0 0">{md(p["sub"])}</p>' if p.get("sub") else "") + '</div>'
            f'<div style="left:0;top:{base}pt;width:{W}pt;height:{H - base}pt;background:{ORANGE}"></div>'
            f'<div class="podium" style="left:{left + side:.1f}pt;top:{pod_top}pt;width:{pw - 2 * side}pt;height:{base - pod_top + 1}pt"></div>'
            + decor([["curva-izq", "ivory", {"opacity": .95, "transform": "translate(-24 14)"}], ["curva-der", "ivory", {"opacity": .95}]]) + imgs + bios +
            f'<div class="contact" style="left:60pt;width:{p.get("contact_w", 350)}pt;top:{p.get("contact_top", 758)}pt">{ct}</div>'
            + foot(ctx, NAVY) + "</section>\n")

MODULES = {"cover": m_cover, "diagnosis": m_diagnosis, "solution": m_solution, "founders": m_founders}

def render(spec, out_dir):
    old = engine.REL
    engine.REL = os.path.relpath(engine.ASSETS, out_dir).replace(os.sep, "/") + "/"
    try:
        ctx = dict(foot=spec["foot"], n=0, total=len(spec["pages"]))
        body = "".join(MODULES[p["type"]](p, ctx) for p in spec["pages"])
        css = engine.REL + "editorial/editorial.css"
        return (f'<!doctype html><html lang="{spec.get("lang", "es")}"><head><meta charset="utf-8"><title>{spec["title"]}</title>'
                f'<link rel="stylesheet" href="{css}"><style>{spec.get("css", "")}</style></head><body>\n{body}</body></html>')
    finally:
        engine.REL = old

QA_JS = r"""
const {chromium} = require('playwright');
(async () => {
  const [html, pdf, pngdir] = process.argv.slice(2);
  const b = await chromium.launch(); const pg = await b.newPage({viewport: {width: 794, height: 1123}, deviceScaleFactor: 2});
  await pg.goto('file://' + html, {waitUntil: 'networkidle'}); await pg.evaluate(() => document.fonts.ready);
  const issues = await pg.evaluate(() => {
    const out = []; const secs = [...document.querySelectorAll('section.ed')];
    secs.forEach((s, i) => {
      const r = s.getBoundingClientRect();
      s.querySelectorAll('.body, .h, .it, .k, .bio, .tile, .small, .note, .contact, .pill, .dsp').forEach(e => {
        const q = e.getBoundingClientRect();
        if (e.scrollHeight > e.clientHeight + 2 && getComputedStyle(e).overflow !== 'visible') out.push(`p${i+1}: texto cortado en ${e.className}`);
        if (q.right > r.right + 1 || q.bottom > r.bottom + 1 || q.left < r.left - 1) out.push(`p${i+1}: ${e.className} sale de la página: "${e.textContent.trim().slice(0,40)}"`);
      });
      const foot = s.querySelector('.foot'); if (foot) { const f = foot.getBoundingClientRect();
        s.querySelectorAll('.body, .num, .dots, .bio, .contact, .note, .chart').forEach(e => { const q = e.getBoundingClientRect(); if (q.bottom > f.top - 2 && q.top < f.bottom) out.push(`p${i+1}: ${e.className} toca el pie`); }); }
    });
    return out;
  });
  await pg.pdf({path: pdf, width: '210mm', height: '297mm', printBackground: true});
  if (pngdir) { const secs = await pg.$$('section.ed'); for (let i = 0; i < secs.length; i++) await secs[i].screenshot({path: `${pngdir}/pagina-${i+1}.png`}); }
  console.log(JSON.stringify(issues)); await b.close();
})();
"""

def main():
    import yaml
    path = sys.argv[1]
    spec = yaml.safe_load(open(path, encoding="utf-8"))
    out_dir = os.path.dirname(os.path.abspath(path))
    html = render(spec, out_dir)
    hp = os.path.join(out_dir, spec["slug"] + ".html")
    open(hp, "w", encoding="utf-8").write(html)
    if "--pdf" in sys.argv:
        prev = os.path.join(out_dir, "vistas")
        os.makedirs(prev, exist_ok=True)
        js = os.path.join(out_dir, "_qa_editorial.js")
        open(js, "w").write(QA_JS)
        pdf = os.path.join(out_dir, spec["pdf"])
        r = subprocess.run(["node", js, hp, pdf, prev], capture_output=True, text=True, cwd=out_dir)
        os.remove(js)
        if r.returncode:
            raise SystemExit(r.stderr[-2000:])
        issues = json.loads(r.stdout.strip().splitlines()[-1])
        print(f"PDF: {pdf} · {os.path.getsize(pdf) / 1e6:.2f} MB")
        print("QA:", "sin problemas" if not issues else "\n  " + "\n  ".join(issues))
    else:
        print(hp)

if __name__ == "__main__":
    main()
