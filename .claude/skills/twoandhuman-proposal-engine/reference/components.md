# Componentes del motor (tipos de página)

Cada página del spec es `{type: <tipo>, ...}`. Todas aceptan: `kick` (etiqueta superior, ej. "06 · Scope"), `id` (para `{{page:id}}`) e `icon` (nombre de 3dicons, `false` o `{name, style, cls}`).
Marcado en textos: `==texto==` = resaltador, `**texto**` = negrita, `<br>` permitido, `&amp;` para "&". Textos con `:` `?` `#` → entre comillas o en bloque.
Límites (caracteres) los controla `build.py`; superarlos suele desbordar. Máx. ítems entre paréntesis.

| tipo (alias) | campos | límites |
|---|---|---|
| `cover` | kick, title, sub, for, date, icons[3], layout (trio \| duo \| hero), title_w, spark2 | title 70 · sub 230 |
| `letter` (carta) | h, salutation, paragraphs[], esign, size | párrafos ≤ 5 cortos |
| `heard` (diagnosis, summary, stats) | h, stats[[valor, texto]](4), left, right, left_title, right_title, sources | left/right 330 · stat 95 |
| `asks` (requirements) | h, items[[título, texto, chip, solid]](4), cols, confirm | ítem 40/150 |
| `steps` (method, process) | h, items[[ícono, título, texto]](4), chips[] | ítem 24/95 |
| `concept` (mockup) | h, note, grid, cols[[bloques]] o html | note 260 |
| `brands` (portfolio) | h, side, set (public \| commercial) o brands[], apps[] | side 260 |
| `cards` (scope, solution, kpis, risks, terms, profile, references) | h, items[[título, texto, chip]](6), cols (2 \| 3), stats, intro, note, note_label, band[título, texto], small | ítem 45/230 |
| `timeline` (roadmap, schedule, multiyear) | h, phases[[cuándo, título, [ítems]]](5), note, box[título, texto], kpis[] | note 300 |
| `team` | h, layout (with_qa \| two_up), julio_role, julio_bio, mariam_bio, mariam_role, qa[[p, r]](4) | por defecto usa la bio de `kb` |
| `pricing` (options) | h, options[{name, price, unit, sub, items[], recommended}](3), guarantee, note | note 400 |
| `price_table` (budget) | h, tables[{head[2], rows[[ítem, detalle, monto]], total_label, total: auto o número, currency}](1–2), options, note | el build falla si el total no coincide |
| `matrix` (compliance) | h, columns[], rows[[...]](14), note | tabla N columnas |
| `qa` | h, items[[pregunta, respuesta]](4) | |
| `close` (closing) | h, rows[[requisito, estado]](11), next[[título, texto]](3) o sin next = checklist | contacto desde `kb` |
| `raw` | html, h, cls | solo si nada de lo anterior sirve |

Spec de nivel superior: `slug, title, foot, style (editorial: predeterminado; sin style = pop), lang (en|es|fr), numbers (en|es: 1.140,5 para Chile o Argentina), format (letter|a4), theme (solo pop) {preset | vars, spark, tex_light, tex_grad, tapes, icon_style}, css, table_css, auto_number, limits {max_pages, max_mb}, checks {must_include[], forbidden[]}, requirements[{id, text, covered_by}], pdf, base, pages[]`.
- `{{page:id}}` se reemplaza por el número real de página; `{{pages}}` por el total.
- `auto_number: true` + `section: "Título"` numera las etiquetas solo (01, 02, …).

## Estilo editorial (predeterminado)
Todos los tipos de la tabla tienen versión editorial con los mismos campos. Diferencias:
- `cover`: `lines` [[texto, orange|navy, tamaño, it]] para fijar cada renglón (si no, se arma solo desde `title`), `top`, `sub_top`, `objects` [{icon, left, top, w, rot}] (o `icons`).
- `team`: siempre con la foto de los fundadores; `mariam_role` y `julio_role` = rol en este proyecto (no repetir "Co-founder"); `qa` hasta 4 respuestas cortas (≤ 170 caracteres cada una para no desbordar).
- `cards` y `steps`: `bg` (white | ivory | navy); sin `icon` llevan un trazo en la esquina. El título se limita a 400 pt de ancho (`h_w` lo cambia).
- `heard`: `band_h`, `tiles_top`, `title_top`, `quote`, `arrow_x`, `arrow_y`.
- Todas: `h_size` fija el tamaño del título (si no, depende del largo).
Detalle completo en `editorial/README.md`.

## Bloques de mockup (`concept.cols`)
Columnas de bloques; varios bloques en una columna se apilan. Colores del tema salvo `colors: {dark, main, accent, soft, hl}`.
- `browser`: url, brand, nav[], cta, eyebrow, headline, sub, cards[[t, texto, link?]], gradient[2], timeline[] (décadas o hitos), size
- `editor` (CMS): url, blocks[[t, desc]], add, badges[], actions[2]
- `phone`: handle, headline, tag, captions[], cta, gradient
- `report`: eyebrow, title, tiles[[valor, texto]], note
- `list` (biblioteca o filtros): url, search, chips[], rows[[título, links]]
- `form`: eyebrow, title, fields[], upload, consent, submit, note
- `promo` (tarjeta de campaña o resultado): eyebrow, title, image_text, text, chips[], progress (0–100), cta, cta_text, alt
- `badge` (credencial): label, sub, title, text

## Temas (`scripts/themes.py`)
navy-gold (asociaciones, acreditación) · teal-coral (ONG, comunidad) · green-orange (vivienda, rural) · maroon-gold (patrimonio) · navy-orange (industria, certificación) · blue-red (deporte, gobierno) · sunset (desarrollo económico) · transit (transporte). Una paleta nueva = solo `vars` (13 variables).

## Íconos 3D frecuentes (`assets/3dicons/color-dynamic/`)
medal, trophy, rocket, megaphone, chat-bubble, file-text, cube, calender, money-bag, calculator, dollar, pound, chart, target, zoom, computer, mobile, paint-kit, pencil, puzzle, sheild, tick, map-pin, camera, mic, notebook, heart, star, flag, bulb, location, lock, setting. Estilos: color-dynamic (por defecto), color-front, color-iso, gradient-*, clay-dynamic, premium-front.

## Ejemplos aprobados para copiar
- `propuestas/_ejemplos/connexus/proposal.yaml`: Standard completo (11 págs.), HTML idéntico al PDF aprobado.
- `propuestas/_ejemplos/iacet/proposal.yaml`: Strategic, orden del RFP, carta, mockup con bloques, tablas, matriz y checklist.
- Lotes viejos (lote5–lote12): siguen funcionando; `scripts/legacy.py <gen.py> <slug> <salida.yaml>` los convierte a spec.
