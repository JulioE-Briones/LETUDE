"""Bloques de mockup con parámetros (derivados de los conceptos aprobados: UK Sport, HAC, CDCPDA, Pecos, ConnexUs, IACET, USP).
Uso en el spec:  {type: concept, h, note, grid: "1.35fr 1fr", cols: [[bloque, ...], [bloque, ...]]}
Colores por defecto desde el tema: dark=--g1, main=--p1, accent=--p2, soft=--t1, hl=--hl.
"""
import re
from engine import md

def _c(ctx):
    v = dict(re.findall(r"--([\w-]+):\s*([^;]+);", ctx["vars"]))
    return dict(dark=v.get("g1", "#0e1f4d"), main=v.get("p1", "#1d3f8f"), accent=v.get("p2", "#e0a21b"), soft=v.get("t1", "#e3e9fa"), hl=v.get("hl", "#ffe08a"), ink=v.get("ink", "#121a33"))

CARD = 'border:1px solid #e6e8ee;border-radius:9px;padding:8px;font-size:7pt'

def _cards3(cards, c):
    return f'<div style="display:grid;grid-template-columns:repeat({len(cards)},1fr);gap:8px;padding:10px 12px 12px">' + "".join(
        f'<div style="{CARD}"><b style="display:block;font:800 8.2pt ID;color:{c["main"]}">{md(x[0])}</b>{md(x[1])}' + (f'<br><span style="color:{c["accent"]};font-weight:700">{md(x[2])}</span>' if len(x) > 2 and x[2] else "") + "</div>" for x in cards) + "</div>"

def browser(b, c):
    nav = ""
    if b.get("nav"):
        links = "".join(f"<span>{x}</span>" for x in b["nav"])
        cta = f'<span class="pill" style="background:{c["accent"]}">{b["cta"]}</span>' if b.get("cta") else ""
        nav = f'<div class="nav"><b style="color:{c["dark"]}">{b.get("brand", "")}</b><div>{links}{cta}</div></div>'
    g1, g2 = b.get("gradient", [c["dark"], c["main"]])
    hero = (f'<div style="background:linear-gradient(120deg,{g1},{g2});color:#fff;padding:16px 16px 16px;position:relative;overflow:hidden">'
            f'<div style="font:700 7pt IT;letter-spacing:.16em;color:{c["hl"]}">{md(b.get("eyebrow", ""))}</div>'
            f'<div style="font:800 {b.get("size", "17pt")}/1.03 ID;margin-top:6px">{md(b["headline"])}</div>'
            + (f'<p style="font-size:7.3pt;color:rgba(255,255,255,.82);margin:6px 0 0">{md(b["sub"])}</p>' if b.get("sub") else "") + "</div>")
    strip = ""
    if b.get("timeline"):
        dots = "".join(f'<div style="text-align:center;font:800 7pt ID;color:{c["dark"]}"><div style="width:11px;height:11px;border-radius:50%;background:{c["main"] if i < 2 else c["accent"]};margin:0 auto 4px;border:2px solid #fff;box-shadow:0 0 0 1px {c["accent"]}"></div>{d}</div>' for i, d in enumerate(b["timeline"]))
        strip = f'<div style="position:relative;margin:6px 16px 12px"><div style="position:absolute;left:4%;right:4%;top:7px;border-top:2px solid {c["accent"]}"></div><div style="display:grid;grid-template-columns:repeat({len(b["timeline"])},1fr);position:relative">{dots}</div></div>'
    return (f'<div class="browser"><div class="bar"><i></i><i></i><i></i><span>{b.get("url", "")}</span></div>{nav}{hero}'
            + (_cards3(b["cards"], c) if b.get("cards") else "") + strip + "</div>")

def editor(b, c):
    blocks = "".join(f'<div style="border:1px solid #dfe3ea;border-radius:8px;padding:6px 8px"><b style="color:{c["main"]}">{md(t)}</b> · {md(d)}</div>' for t, d in b["blocks"])
    add = f'<div style="border:1px dashed #c9cfdb;border-radius:8px;padding:6px 8px;color:#6b7480">{b.get("add", "+ Add component")}</div>'
    badges = "".join(f'<span style="background:#dcf5e7;color:#1d6b42;border-radius:6px;padding:3px 7px;font-weight:700">{x}</span>' for x in b.get("badges", []))
    acts = b.get("actions", ["Preview", "Publish"])
    return (f'<div class="browser"><div class="bar"><i></i><i></i><i></i><span>{b.get("url", "CMS")}</span></div><div style="padding:12px 14px;font-size:7.4pt">'
            f'<div style="display:grid;gap:6px">{blocks}{add}</div>' + (f'<div style="display:flex;gap:6px;margin-top:10px">{badges}</div>' if badges else "") +
            f'<div style="display:flex;gap:6px;justify-content:flex-end;margin-top:10px"><span style="border:1px solid #c9cfdb;border-radius:6px;padding:4px 10px;font-weight:700">{acts[0]}</span><span style="background:{c["dark"]};color:#fff;border-radius:6px;padding:4px 10px;font-weight:700">{acts[1]}</span></div></div></div>')

def phone(b, c):
    g1, g2 = b.get("gradient", [c["dark"], c["accent"]])
    tag = f'<div style="position:absolute;right:10px;top:10px;background:#fff;color:{c["main"]};border-radius:8px;font:800 6.6pt IT;padding:2px 6px">{b["tag"]}</div>' if b.get("tag") else ""
    caps = "".join(f'<div style="font-size:7pt;color:#555;margin-top:6px">{md(x)}</div>' for x in b.get("captions", []))
    cta = f'<div style="margin-top:8px;background:{c["main"]};color:#fff;border-radius:8px;text-align:center;font:800 7.4pt ID;padding:6px">{b["cta"]}</div>' if b.get("cta") else ""
    return (f'<div class="phone"><div class="scr" style="padding:10px"><div style="font:800 7.6pt ID;margin-bottom:6px">{b.get("handle", "")}</div>'
            f'<div style="height:1.55in;border-radius:10px;background:linear-gradient(155deg,{g1},{g2});position:relative"><div style="position:absolute;left:10px;bottom:10px;color:#fff;font:800 13pt/1.05 ID">{md(b["headline"])}</div>{tag}</div>{caps}{cta}</div></div>')

def report(b, c):
    tiles = "".join(f'<div style="background:{c["soft"] if i % 3 == 0 else "#f1f3f7"};border-radius:8px;padding:6px"><b style="font:800 11pt ID;display:block">{v}</b>{md(l)}</div>' for i, (v, l) in enumerate(b["tiles"]))
    return (f'<div class="card" style="padding:14px 14px"><div style="font:800 7.4pt IT;letter-spacing:.14em;color:{c["main"]}">{md(b.get("eyebrow", ""))}</div>'
            f'<div style="font:800 12pt/1.1 ID;margin-top:8px">{md(b["title"])}</div><div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:10px;font-size:7pt">{tiles}</div>'
            + (f'<div style="font-size:6.6pt;color:#6d6d7a;margin-top:8px">{md(b["note"])}</div>' if b.get("note") else "") + "</div>")

def listing(b, c):
    chips = "".join(f'<span class="chip">{x}</span>' for x in b.get("chips", []))
    rows = "".join(f'<div style="border-top:1px solid #eceef2;padding:7px 0"><b style="font:800 8pt ID;color:{c["ink"]}">{md(t)}</b><br><span style="color:{c["main"]};font-weight:700">{md(l)}</span></div>' for t, l in b["rows"])
    return (f'<div class="browser"><div class="bar"><i></i><i></i><i></i><span>{b.get("url", "")}</span></div><div style="padding:12px 14px;font-size:7.2pt">'
            f'<div style="border:1px solid #dfe3ea;border-radius:8px;padding:6px 8px;color:#6b7480">{b.get("search", "Search…")}</div>'
            f'<div style="display:flex;gap:5px;flex-wrap:wrap;margin:8px 0">{chips}</div>{rows}</div></div>')

def form(b, c):
    fields = "".join(f'<div style="border:1px solid #e1dbe6;border-radius:7px;padding:5px 8px;color:#8b8494;margin-bottom:5px">{x}</div>' for x in b["fields"])
    up = f'<div style="border:1px dashed #cfc6d6;border-radius:7px;padding:5px 8px;color:#8b8494;margin-bottom:6px">{b["upload"]}</div>' if b.get("upload") else ""
    cons = f'<div style="color:#6b6475;margin-bottom:8px">☐ {md(b["consent"])}</div>' if b.get("consent") else ""
    return (f'<div class="card" style="padding:12px 14px;font-size:7.2pt"><div style="font:800 7.4pt IT;letter-spacing:.14em;color:{c["accent"]}">{md(b.get("eyebrow", ""))}</div>'
            f'<div style="font:800 12pt/1.1 ID;margin:6px 0 8px">{md(b["title"])}</div>{fields}{up}{cons}'
            f'<div style="display:flex;justify-content:space-between;align-items:center"><span style="color:#6b6475">{md(b.get("note", ""))}</span><span style="background:{c["main"]};color:#fff;border-radius:7px;padding:4px 10px;font-weight:700">{b.get("submit", "Submit")}</span></div></div>')

def promo(b, c):
    img = ""
    if b.get("image_text"):
        g1, g2 = b.get("gradient", [c["main"], c["dark"]])
        img = f'<div style="height:1.05in;border-radius:10px;background:linear-gradient(150deg,{g1},{g2});margin:8px 0;position:relative"><div style="position:absolute;left:10px;bottom:10px;color:#fff;font:800 11pt/1.05 ID">{md(b["image_text"])}</div></div>'
    chips = ('<div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:6px">' + "".join(f'<span class="chip">{x}</span>' for x in b["chips"]) + "</div>") if b.get("chips") else ""
    prog = ""
    if b.get("progress") is not None:
        prog = f'<div style="height:6px;border-radius:4px;background:{c["soft"]};margin:6px 0"><div style="width:{b["progress"]}%;height:6px;border-radius:4px;background:{c["accent"]}"></div></div>'
    cta = f'<div style="display:flex;justify-content:space-between;align-items:center;margin-top:8px"><span>{md(b.get("cta_text", ""))}</span><span style="background:{c["main"]};color:#fff;border-radius:7px;padding:3px 9px;font-weight:700">{b["cta"]}</span></div>' if b.get("cta") else ""
    title = f'<div style="font:800 {b.get("size", "11pt")}/1.1 ID;margin:6px 0">{md(b["title"])}</div>' if b.get("title") else ""
    return (f'<div class="card" style="padding:12px 14px;font-size:7.2pt"><div style="font:800 7.4pt IT;letter-spacing:.14em;color:{c["accent"] if b.get("alt") else c["main"]}">{md(b.get("eyebrow", ""))}</div>'
            f'{title}{img}{prog}' + (f'<div style="color:#3b4652">{md(b["text"])}</div>' if b.get("text") else "") + chips + cta + "</div>")

def badge(b, c):
    return (f'<div class="card" style="display:flex;gap:12px;align-items:center;padding:12px"><div style="flex:none;width:0.95in;height:0.95in;border-radius:50%;background:{c["main"]};color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;border:4px solid {c["accent"]};font:800 12pt ID">{b["label"]}<span style="font:700 5.4pt IT;letter-spacing:.12em;color:{c["hl"]};margin-top:2px">{b.get("sub", "")}</span></div>'
            f'<div style="font-size:7.4pt"><b style="font:800 9pt ID;display:block">{md(b["title"])}</b>{md(b.get("text", ""))}</div></div>')

BLOCKS = {"browser": browser, "editor": editor, "phone": phone, "report": report, "list": listing, "form": form, "promo": promo, "badge": badge}

def concept(p, ctx):
    c = _c(dict(vars=ctx.get("vars", "") or __import__("engine").CUR.get("vars", "")))
    c.update(p.get("colors", {}))
    cols = "".join('<div style="display:grid;gap:12px">' + "".join(BLOCKS[b["kind"]](b, c) for b in col) + "</div>" if len(col) > 1 else BLOCKS[col[0]["kind"]](col[0], c) for col in p["cols"])
    return f'<div style="display:grid;grid-template-columns:{p.get("grid", "1.35fr 1fr")};gap:{p.get("gap", "20px")};align-items:start">{cols}</div>'
