#!/usr/bin/env python3
"""Construye una propuesta desde su spec y la valida.

  python3 build.py <proposal.yaml>                 HTML + PDF final + QA + hoja de contacto
  python3 build.py <proposal.yaml> --pages 3,7     solo vista previa de esas páginas (no pisa el PDF final)
  python3 build.py <proposal.yaml> --html          solo HTML + validaciones de contenido (sin Chromium)

Salida compacta: errores, avisos y las imágenes que conviene mirar (en <carpeta>/_qa/).
"""
import os, re, sys, json, glob, subprocess, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine

# Límites de texto por campo (caracteres). Si se superan, el componente probablemente desborda.
LIMITS = {"cover": {"title": 70, "sub": 230, "kick": 95}, "heard": {"h": 75, "left": 330, "right": 330, "sources": 330},
          "asks": {"h": 70, "confirm": 220}, "steps": {"h": 75}, "cards": {"h": 75, "intro": 360, "note": 330, "small": 300},
          "timeline": {"h": 75, "note": 300}, "pricing": {"h": 75, "note": 400, "guarantee": 260}, "close": {"h": 75},
          "letter": {"h": 70}, "price_table": {"h": 75, "note": 300}, "matrix": {"h": 75}, "concept": {"h": 80, "note": 260}, "brands": {"h": 70, "side": 260}, "team": {"h": 75}}
ITEM_LIMITS = {"asks": (40, 150), "steps": (24, 95), "cards": (45, 230), "qa": (70, 230), "stats": (10, 95)}
MAX_ITEMS = {"asks": 4, "steps": 4, "cards": 6, "timeline": 5, "qa": 4, "stats": 4, "close": 11, "matrix": 14}

def plain(s):
    return re.sub(r"<[^>]+>|==|\*\*", "", str(s))

def content_checks(spec, kb, html):
    warn, err = [], []
    for i, p in enumerate(spec["pages"], 1):
        t = engine.ALIASES.get(p["type"], p["type"])
        for k, lim in LIMITS.get(t, {}).items():
            if k in p and isinstance(p[k], str) and len(plain(p[k])) > lim:
                warn.append(f"p{i} {t}.{k}: {len(plain(p[k]))} > {lim} caracteres")
        items = p.get("items") or p.get("phases") or p.get("rows") or []
        if t in MAX_ITEMS and len(items) > MAX_ITEMS[t]:
            warn.append(f"p{i} {t}: {len(items)} ítems (máx. {MAX_ITEMS[t]})")
        if t in ITEM_LIMITS and items and isinstance(items[0], (list, tuple)):
            lh, lp = ITEM_LIMITS[t]
            for it in items:
                if len(plain(it[0])) > lh or (len(it) > 1 and len(plain(it[1])) > lp):
                    warn.append(f'p{i} {t}: ítem largo "{plain(it[0])[:30]}" ({len(plain(it[0]))}/{len(plain(it[1])) if len(it) > 1 else 0})')
        if p.get("stats") and len(p["stats"]) > 4:
            warn.append(f"p{i}: más de 4 estadísticas")
    text = plain(html)
    for w in kb.get("forbidden_in_pdf", []) + spec.get("checks", {}).get("forbidden", []):
        # marcadores en mayúsculas (TODO, TBD, VERIFICAR) se buscan tal cual: en español "todo" y "verificar" son palabras normales
        flags = 0 if (w.isupper() and len(w) > 1) else re.I
        if re.search(r"(?<![\w-])" + re.escape(w) + r"(?![\w-])", text, flags):
            err.append(f'Texto prohibido en el PDF: "{w}"')
    for w in spec.get("checks", {}).get("must_include", []):
        if w not in text:
            err.append(f'Falta en el PDF: "{w}"')
    pages_ids = {p.get("id") for p in spec["pages"]}
    for r in spec.get("requirements", []):
        cov = r.get("covered_by")
        if not cov or any(c not in pages_ids for c in (cov if isinstance(cov, list) else [cov])):
            err.append(f'Requisito sin cubrir: {r.get("id", "")} {r.get("text", "")[:60]}')
    return warn, err

def thumbs(pdf, qa, flagged=()):
    for f in glob.glob(os.path.join(qa, "t-*.png")) + glob.glob(os.path.join(qa, "p*.png")):
        os.remove(f)
    subprocess.run(["pdftoppm", "-r", "50", "-png", pdf, os.path.join(qa, "t")], check=True)
    from PIL import Image
    fs = sorted(glob.glob(os.path.join(qa, "t-*.png"))); ims = [Image.open(f) for f in fs]
    w, h = ims[0].size; cols = 4; rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (w * cols, h * rows), "white")
    for k, im in enumerate(ims):
        sheet.paste(im, ((k % cols) * w, (k // cols) * h))
    sheet.save(os.path.join(qa, "contact.png"))
    for f in fs:
        os.remove(f)
    out = []
    for n in flagged:
        subprocess.run(["pdftoppm", "-r", "80", "-png", "-f", str(n), "-l", str(n), "-singlefile", pdf, os.path.join(qa, f"p{n:02d}")], check=True)
        out.append(os.path.join(qa, f"p{n:02d}.png"))
    return os.path.join(qa, "contact.png"), out

def main():
    t0 = time.time()
    args = sys.argv[1:]
    path = args[0]; html_only = "--html" in args
    pages = args[args.index("--pages") + 1] if "--pages" in args else None
    spec = engine.load_spec(path); kb = engine.load_kb()
    if spec.get("style") == "editorial":          # sistema editorial (aprobado 18/12/2026): mismo spec, otra composición
        sys.path.insert(0, os.path.join(os.path.dirname(HERE), "editorial"))
        import editorial
        return editorial.build(path, args)
    out_dir = os.path.dirname(spec["_path"])
    html, info = engine.render(spec, out_dir, kb)
    warn, err = content_checks(spec, kb, html)
    err = info["errors"] + err
    hp = os.path.join(out_dir, spec["slug"] + ".html")
    rep = dict(slug=spec["slug"], pages=info["pages"], errors=err, warnings=warn)
    if not html_only:
        qa = os.path.join(out_dir, "_qa"); os.makedirs(qa, exist_ok=True)
        pdf = os.path.join(qa, "preview.pdf") if pages else os.path.join(out_dir, spec.get("pdf", spec["slug"] + ".pdf"))
        rj = os.path.join(qa, "layout.json")
        subprocess.run(["node", os.path.join(HERE, "qa.js"), hp, pdf, rj, pages or ""], check=True, cwd=HERE)
        lay = json.load(open(rj))
        bad = [x for x in lay if x["issues"]]
        if pages:
            sel = set()
            for part in pages.split(","):
                a, _, b = part.partition("-"); sel.update(range(int(a), int(b or a) + 1))
            bad = [x for x in bad if x["page"] in sel]
        rep["layout"] = {f'p{x["page"]}': [i["type"] + (" " + i.get("el", i.get("src", i.get("icon", ""))) if i.get("el") or i.get("src") or i.get("icon") else "") for i in x["issues"]] for x in bad}
        mb = os.path.getsize(pdf) / 1e6
        npg = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
        lim = spec.get("limits", {})
        if not pages:
            if lim.get("max_pages") and npg > lim["max_pages"]:
                err.append(f"Páginas: {npg} > límite {lim['max_pages']}")
            if mb > lim.get("max_mb", 25):
                err.append(f"Peso: {mb:.1f} MB > {lim.get('max_mb', 25)} MB")
        flagged = list(range(1, npg + 1)) if pages else [x["page"] for x in bad]   # vista previa: todas sus páginas; final: solo las marcadas
        sheet, singles = thumbs(pdf, qa, flagged)
        rep.update(pdf=pdf, pdf_pages=npg, mb=round(mb, 2), contact=sheet, look_at=singles)
    rep["seconds"] = round(time.time() - t0, 1)
    os.makedirs(os.path.join(out_dir, "_qa"), exist_ok=True)
    with open(os.path.join(out_dir, "_qa", "report.json"), "w") as f:
        json.dump(rep, f, ensure_ascii=False, indent=1)
    # salida compacta
    print(f'{rep["slug"]}: {rep.get("pdf_pages", rep["pages"])} págs · {rep.get("mb", "-")} MB · {rep["seconds"]} s')
    for e in err: print("ERROR", e)
    for w in warn: print("aviso", w)
    for k, v in rep.get("layout", {}).items(): print("maquetación", k, "; ".join(v))
    if "contact" in rep: print("mirar:", rep["contact"], *rep["look_at"])
    sys.exit(1 if err else 0)

if __name__ == "__main__":
    main()
