"""Paletas aprobadas (tomadas de las propuestas enviadas). Un spec usa theme: {preset: nombre} y puede pisar cualquier clave.
vars = variables CSS del estilo pop; spark = (color del destello de portada, color del destello de 'solución').
"""
def _v(bg, ink, mut, p1, p2, t1, hl, hl2, b1, b2, g1, g2, g3):
    return f"--bg:{bg};--ink:{ink};--mut:{mut};--p1:{p1};--p2:{p2};--t1:{t1};--hl:{hl};--hl2:{hl2};--b1:{b1};--b2:{b2};--g1:{g1};--g2:{g2};--g3:{g3};"

PRESETS = {
    # IACET: azul institucional + dorado (asociaciones, acreditación, educación)
    "navy-gold":   dict(vars=_v("#f4f6fb","#121a33","#56607a","#1d3f8f","#e0a21b","#e3e9fa","#ffe08a","#ffc23d","#d3ddf5","#ffeccc","#0e1f4d","#1d3f8f","#e0a21b"),
                        spark=("#e0a21b", "#1d3f8f"), tex_light="paper", tex_grad="liquid-bw", tapes=[2, 5, 1]),
    # ConnexUs: verde azulado + coral (ONG, comunidad, impacto)
    "teal-coral":  dict(vars=_v("#f3f8f8","#10232f","#566673","#147a7a","#ef6c4d","#dff2ef","#ffd6c8","#ffc23d","#cde9e4","#ffe0d6","#0f2f4a","#147a7a","#ef6c4d"),
                        spark=("#ef6c4d", "#147a7a"), tex_light="paper", tex_grad="halftone-teal", tapes=[3, 6, 1]),
    # HAC: verde + naranja (vivienda, rural, desarrollo)
    "green-orange": dict(vars=_v("#f4f7f2","#14261c","#566458","#1d5c3f","#e07a2f","#e2efe4","#ffd9a8","#ffc23d","#cfe3d4","#ffe2c9","#123826","#1d5c3f","#e07a2f"),
                        spark=("#ffc23d", "#1d5c3f"), tex_light="paper", tex_grad="halftone-orange", tapes=[3, 5, 1]),
    # CDCPDA: bordó + dorado + verde (comunidad, patrimonio)
    "maroon-gold": dict(vars=_v("#faf5ef","#2a1712","#6b5a50","#8a2f1d","#2f6b4f","#f5e4d6","#ffd98a","#ffc23d","#f0d6c4","#d6eadf","#4a1a10","#8a2f1d","#e0a526"),
                        spark=("#e0a526", "#2f6b4f"), tex_light="paper", tex_grad="halftone-orange", tapes=[4, 6, 2]),
    # USP DPPC: azul marino + naranja seguridad (industria, certificación)
    "navy-orange": dict(vars=_v("#f5f7fa","#13233a","#56657a","#1f3a5f","#f26b21","#e4ebf4","#ffd2b8","#ffc23d","#d4deea","#ffe0cc","#13233a","#1f3a5f","#f26b21"),
                        spark=("#f26b21", "#2e8b57"), tex_light="concrete", tex_grad="halftone-orange", tapes=[2, 4, 6]),
    # UK Sport: azul eléctrico + rojo (deporte, gobierno)
    "blue-red":    dict(vars=_v("#f3f5fb","#0d1430","#535c78","#2440d8","#e11d48","#e3e8ff","#ffd1dc","#ffc23d","#d3dbff","#ffd6e0","#0b1640","#2440d8","#e11d48"),
                        spark=("#ff4d6d", "#2440d8"), tex_light="concrete", tex_grad="liquid-bw", tapes=[1, 3, 5]),
    # Pecos EDC: atardecer del oeste + azul (desarrollo económico, turismo)
    "sunset":      dict(vars=_v("#fbf6ef","#2a1a10","#6d5a4c","#c2410c","#1e4f7a","#fde4cf","#ffd27a","#ffc23d","#f8d3b5","#d4e3f1","#3b1d0e","#c2410c","#f59e0b"),
                        spark=("#f59e0b", "#1e4f7a"), tex_light="paper", tex_grad="halftone-orange", tapes=[5, 1, 3]),
    # RTD: azul transporte + amarillo (movilidad, servicios públicos)
    "transit":     dict(vars=_v("#f2f7fd","#0d1b33","#526079","#0b4ab0","#ff8a3d","#e1ecff","#ffe08a","#ffc72c","#cfe0ff","#ffe0c8","#0b3d91","#1aa7ec","#ffc72c"),
                        spark=("#ffc72c", "#1aa7ec"), tex_light="paper", tex_grad="halftone-teal", tapes=[1, 5, 3]),
}
