# Sistema editorial A4 (prueba, pendiente de aprobación de Julio)

Nueva dirección visual basada en la plantilla editorial de Canva (verde y naranja), recoloreada a la marca:
azul marino #101E2E, naranja #D36528, marfil #F3EBE0 y blanco. **Todavía no está conectado a `build.py`**: las propuestas siguen saliendo con el motor aprobado hasta que Julio apruebe la dirección de arte.

- `decor.json`: 17 trazos vectoriales sacados del PDF original (curvas, garabatos, flechas, lazos e íconos de contacto), en coordenadas de página A4 (595.5 × 842.25 pt). Se generan una sola vez con `extract_decor.py`.
- `editorial.py`: módulos de página con composición fija; el spec trae solo el contenido. Reusa del motor `md()`, los íconos 3D (`P`), los mockups (`mockups.BLOCKS`) y la foto recortada de los fundadores.
- `propuestas/assets/editorial/editorial.css`: tipografías (Inter Display, Inter, Instrument Serif itálica), paleta y estilos de los mockups.
- `propuestas/assets/editorial/fundadores.png`: foto de Mariam (izquierda) y Julio (derecha), fondo quitado en local, sin retocar rasgos.
- Plantilla maestra y ejemplo: `propuestas/_editorial-prueba/prueba.yaml`.

Uso: `python3 editorial.py <spec.yaml> --pdf` (PDF + vistas PNG en `vistas/` + control de textos cortados, fuera de página o pegados al pie).

Módulos hechos: `cover` (plantilla p1), `diagnosis` (p3 + p4), `solution` (p2), `founders` (p7 + p8).
Después de la aprobación, faltan: introducción, objetivos, análisis, alcance, cronograma (p6), inversión y cierre; validación con `build.py` (frases prohibidas, sumas) y `numbers`/idiomas como en el motor.
No se reusan las fotos de stock de personas de la plantilla: no son el equipo ni clientes.
