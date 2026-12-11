---
name: twoandhuman-proposal-engine
description: Motor de propuestas comerciales y licitaciones de TWO&HUMAN en el estilo pop aprobado. Investiga la convocatoria una vez (ficha persistente), decide si conviene competir, arma la propuesta desde un spec YAML con componentes aprobados y exporta el PDF con control de calidad automático. Úsala cuando Julio pida "generá/armá la propuesta", "investigá esta licitación/RFP", "¿nos conviene presentarnos?", "las siguientes propuestas", o cualquier PDF de propuesta.
---
# TWO&HUMAN · motor de propuestas

Cada propuesta es una **instancia** de un sistema existente: no se escribe código, CSS ni HTML nuevo. Se escribe un spec YAML y se ejecuta el motor.
`E=.claude/skills/twoandhuman-proposal-engine/scripts` · salida en `propuestas/<slug>/` · base de conocimiento: `kb/twoandhuman.yaml` (no releer propuestas viejas).

## Flujo
1. **Registrar**: `python3 $E/opp.py new <slug>`; trabajar siempre en `propuestas/<slug>/`.
2. **Investigar una sola vez** → `opportunity.yaml` (cómo: `reference/research.md`). Gmail completo del lead + pliego + adendas + respuestas a consultas + web mínima. Cada dato con fuente y página. Después se trabaja **desde la ficha**; a la fuente solo se vuelve para verificar o resolver una contradicción.
3. **Triage**: puntajes en la ficha + `python3 $E/opp.py triage <slug>`. Descartada o con bloqueo obligatorio → **avisar a Julio antes de diseñar** y no armar el PDF.
4. **Spec**: copiar la plantilla del modo (`templates/`) o el ejemplo más parecido (`propuestas/_ejemplos/*/proposal.yaml`) a `propuestas/<slug>/proposal.yaml`. Componentes y límites: `reference/components.md` (abrir solo la sección que se necesite).
5. **Validar contenido** (rápido, sin Chromium): `python3 $E/build.py propuestas/<slug>/proposal.yaml --html`.
6. **PDF + QA**: `python3 $E/build.py propuestas/<slug>/proposal.yaml`. Mirar `_qa/contact.png` y solo las páginas que la salida marca. Corregir el spec; para verificar arreglos, `--pages 4,7` (vista previa sin pisar el PDF). Máximo dos rondas de ajuste estético (`reference/qa.md`).
7. **Entregar**: commit + push, enviar el PDF y un mensaje corto a Julio: qué se revisó y qué no, riesgos, pendientes y precios a confirmar. Actualizar `status` y una línea en `log` de la ficha.

## Modos (el pliego manda sobre la extensión)
- **Express**: propuesta directa o convocatoria simple. Plantilla `proposal-express.yaml` (6–7 págs.), componentes y mockups existentes, sin recursos nuevos.
- **Standard** (predeterminado): `proposal-standard.yaml` (11 págs., orden ConnexUs), investigación completa, presupuesto detallado y mockup con bloques cuando sume.
- **Strategic**: alto valor o muy competitiva (sugerido por el triage con presupuesto ≥ USD 50k y prioridad Alta). Orden exacto del pliego (ejemplo `propuestas/_ejemplos/iacet/`), matriz de cumplimiento, carta, riesgos, visión a varios años y conceptos adicionales.
- Técnica y económica por separado: `templates/cost-file.yaml` (hereda del spec técnico con `base:`).

## Reglas de ahorro (permanentes)
- No regenerar ni releer código aprobado; el motor no se toca por cliente. Si falta un componente, se agrega **al motor** una vez, con su límite en `build.py`.
- Un documento largo se lee **una vez**; lo útil va a la ficha con página o sección. No repetir búsquedas web válidas.
- Respuestas al usuario cortas: sin pegar contenido de la propuesta en el chat ni narrar cada paso.
- Sin agentes paralelos si un proceso secuencial alcanza. Mirar imágenes solo de la hoja de contacto y de las páginas marcadas.

## Reglas duras
- No inventar clientes, casos, referencias, certificaciones, seguros ni cifras. Diferenciar proyectos reales (hoy: ninguno), experiencia individual de los fundadores y trabajo conceptual (`kb`).
- PDF listo para el cliente: el build bloquea frases prohibidas (`kb.forbidden_in_pdf`), TODO, sumas que no cierran y referencias rotas.
- Precios, firma, seguros, referencias y condiciones de empresa (women/minority-owned) requieren OK de Julio: se marcan en `pending_for_julio` y en el mensaje, nunca en el PDF.
- Página de marcas: `set: public` para organismos públicos, colegios y clínicas.
- Nunca enviar mails ni subir propuestas sin el OK de Julio.

## Archivos
`scripts/engine.py` (componentes) · `mockups.py` (bloques) · `themes.py` (paletas) · `build.py` (validación, PDF, QA) · `qa.js` (Chromium) · `opp.py` (fichas y triage) · `legacy.py` (lotes viejos → spec) · `templates/` · `reference/` · `kb/`.
