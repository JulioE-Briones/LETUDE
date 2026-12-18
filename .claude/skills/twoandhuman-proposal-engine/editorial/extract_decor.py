"""Extrae una sola vez los trazos vectoriales de la plantilla PDF (curvas, flechas, lazos, íconos)
y los guarda en decor.json en coordenadas de página A4 (595.5 x 842.25 pt). No se usa en cada propuesta.
Uso: python3 -I extract_decor.py plantilla.pdf decor.json"""
import json, sys
import pymupdf as fitz

PICK = {  # (página, índice de dibujo): nombre del recurso
    (1, 2): "curva-br", (1, 3): "curva-tl", (2, 2): "garabato-tr", (2, 3): "flecha-rulo",
    (3, 3): "flecha-curva", (3, 7): "trazo-banda-a", (3, 8): "trazo-banda-b", (4, 36): "lazo-a",
    (5, 2): "curva-grande", (5, 3): "lazo-b", (6, 9): "lazo-c", (7, 9): "lazo-d",
    (8, 2): "curva-izq", (8, 4): "curva-der", (8, 5): "ico-mail", (8, 6): "ico-web", (8, 7): "ico-tel",
}

def f(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")

def path_d(items):
    d, cur = [], None
    for it in items:
        k = it[0]
        if k == "l":
            a, b = it[1], it[2]
            if cur is None or abs(cur.x - a.x) > .01 or abs(cur.y - a.y) > .01:
                d.append(f"M{f(a.x)} {f(a.y)}")
            d.append(f"L{f(b.x)} {f(b.y)}"); cur = b
        elif k == "c":
            a, c1, c2, b = it[1:5]
            if cur is None or abs(cur.x - a.x) > .01 or abs(cur.y - a.y) > .01:
                d.append(f"M{f(a.x)} {f(a.y)}")
            d.append(f"C{f(c1.x)} {f(c1.y)} {f(c2.x)} {f(c2.y)} {f(b.x)} {f(b.y)}"); cur = b
        elif k == "re":
            r = it[1]; d.append(f"M{f(r.x0)} {f(r.y0)}H{f(r.x1)}V{f(r.y1)}H{f(r.x0)}Z"); cur = None
        elif k == "qu":
            q = it[1]; d.append(f"M{f(q.ul.x)} {f(q.ul.y)}L{f(q.ur.x)} {f(q.ur.y)}L{f(q.lr.x)} {f(q.lr.y)}L{f(q.ll.x)} {f(q.ll.y)}Z"); cur = None
    return "".join(d)

def main(src, out):
    doc, res = fitz.open(src), {}
    for (pn, j), name in PICK.items():
        dr = doc[pn - 1].get_drawings()[j]
        r = dr["rect"]
        res[name] = dict(d=path_d(dr["items"]), box=[round(r.x0, 1), round(r.y0, 1), round(r.x1, 1), round(r.y1, 1)],
                         evenodd=bool(dr.get("even_odd")), origen=f"plantilla p{pn}")
    json.dump(res, open(out, "w"), ensure_ascii=False, indent=0)
    print(len(res), "recursos →", out)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
