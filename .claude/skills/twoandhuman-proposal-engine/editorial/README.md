# Sistema editorial (estilo predeterminado desde el 18/12/2026)

Julio aprobó la dirección de arte con la prueba de 4 páginas (`propuestas/_editorial-prueba/`, referencia maestra: no se pisa).
Desde entonces **toda propuesta nueva sale en este estilo**. El estilo pop queda solo para rehacer o actualizar propuestas viejas.

## Uso
- En el spec: `style: editorial`. El resto del esquema es el mismo del motor (mismos tipos de página, `format: letter | a4`, tablas, `{{page:id}}`, `limits`, `checks`).
- Se genera con el mismo comando: `python3 scripts/build.py propuestas/<slug>/proposal.yaml` (frases prohibidas, sumas, límites, PDF, `_qa/contact.png`, `report.json`).
- Plantilla maestra: `templates/proposal-editorial.yaml`. Ejemplos aprobados: `propuestas/{socs-summit-artwork,montanabia-grip,nihospice-brand-review}/editorial/proposal.yaml`.
- Para rehacer en editorial una propuesta pop ya hecha: copiar su spec a `propuestas/<slug>/editorial/proposal.yaml`, agregar `style: editorial`, quitar `theme` y `table_css`. Sale con el mismo nombre de PDF dentro de `editorial/` y el original no se toca.

## Composición
- Páginas A4 compuestas en puntos (595.5 × 842.25). En carta (`format: letter`) la misma composición se centra con `zoom` (no usar `transform`: Chromium pierde lo que pasa de 792 pt al imprimir).
- Paleta: azul marino #101E2E, naranja #D36528, marfil #F3EBE0 y blanco. Tipografías: Inter Display (títulos), Inter (texto), Instrument Serif itálica (lo marcado con `==…==` en los títulos).
- Trazos vectoriales de `decor.json` (17, sacados de la plantilla de Canva con `extract_decor.py`), íconos 3D en estilo `premium-front`, foto recortada de los fundadores (`propuestas/assets/editorial/fundadores.png`: Mariam a la izquierda, Julio a la derecha; no se retocan rasgos ni se agregan personas).
- CSS: `propuestas/assets/editorial/editorial.css`.

## Módulos (`editorial.py`)
`cover`, `letter`, `team`, `heard`, `asks`, `steps`, `concept`, `brands`, `cards`, `qa`, `timeline`, `pricing`, `price_table`, `matrix`, `close`, `raw`, más los alias del motor (`scope`, `references`, `terms`, `schedule`, `budget`, `compliance`, …).
`diagnosis`, `solution` y `founders` son los módulos de la prueba aprobada (composición fija de la plantilla).

Campos propios del estilo editorial (opcionales):
- `cover`: `lines` [[texto, orange|navy, tamaño, it]], `top`, `sub_top`, `kick_top`, `objects` [{icon, left, top, w, rot}].
- `team`: `mariam_role`, `julio_role` (rol en este proyecto), `base`, `photo_w`, `title_top`.
- `heard`: `band_h`, `tiles_top`, `tile_h`, `title_top`, `quote`, `arrow_x`, `arrow_y`.
- Todas: `h_size` (tamaño del título), `h_w` (ancho máximo del título), `bg` (white | ivory | navy en `cards` y `steps`).

## Control de calidad
El build marca en la salida: contenido que desborda su caja, texto cortado, elementos fuera de la página y bloques pegados al pie. Máximo dos rondas de ajuste estético mirando `_qa/contact.png`.
No se usan fotos de stock de personas: no son el equipo ni clientes. Los gráficos solo con datos reales con fuente o rotulados como proyección.
