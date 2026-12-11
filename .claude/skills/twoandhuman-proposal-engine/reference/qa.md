# Control de calidad

## Qué chequea `build.py` solo
- **Contenido** (antes de Chromium): largo de textos y cantidad de ítems por componente, frases prohibidas (`kb.forbidden_in_pdf` + `checks.forbidden`), `checks.must_include`, requisitos sin página (`requirements.covered_by`), totales de tablas, referencias `{{page:id}}` inexistentes.
- **Maquetación** (`qa.js`, cajas reales de cada texto): desborde de página, texto sobre el pie, ícono 3D sobre texto, imágenes faltantes, cajas recortadas, páginas vacías, numeración, referencias rotas.
- **Exportación**: cantidad de páginas y peso contra `limits` (por defecto 25 MB).
- Salida: una línea por problema + `mirar:` con la hoja de contacto y las páginas marcadas (en `_qa/`).

## Arreglos típicos (en el spec, nunca en el motor por cliente)
- `overflow` / `footer_overlap`: recortar texto, bajar de 6 a 4 ítems, `cols: 3`, sacar `stats` o `note`, partir en dos páginas.
- `icon_over_text`: `icon: false`, otro ícono más chico (`{name, style: "width:1.2in;right:0.7in;top:0.4in"}`) o en portada `icons: [a, null, c]`.
- Tablas largas: `table_css: ".ft2 td{padding:6px 12px;font-size:9.2pt}.ft2 td small{font-size:7.8pt}"`.
- Título en tres líneas: acortarlo (≤ 45 caracteres por línea visual).

## Revisión visual
1. Mirar `_qa/contact.png` una vez, y además las páginas marcadas, las de composición nueva y las de precios.
2. Arreglar en el spec y verificar con `--pages n,m` (vista previa sin pisar el PDF).
3. Reconstruir el PDF final una vez. Máximo dos rondas: si cumple el estándar aprobado, se entrega.

## Pruebas del motor (cuando se toque `engine.py`)
- Paridad: regenerar `lote5/v2/gen_us.py` … `lote12/gen12.py` y `git status`: no debe cambiar ningún `.html`.
- `build.py propuestas/_ejemplos/connexus/proposal.yaml --html` y comparar contra `propuestas/lote12/sfcg-connexus-relaunch.html` (igual salvo el prefijo de `assets`).
