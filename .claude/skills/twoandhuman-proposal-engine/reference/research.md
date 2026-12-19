# Investigación y triage (una sola pasada → `opportunity.yaml`)

## Orden de lectura (cada fuente una vez)
1. **Gmail** de julio@twoandhuman.com: buscar por cliente, dominio, número de licitación y contactos (`search_threads` con `THREAD_VIEW_SUMMARY`; después `get_thread` solo de los hilos relevantes). Registrar lo que dijo el cliente, lo que nosotros prometimos, adendas, respuestas y rebotes.
2. **Pliego, adendas y respuestas a consultas**: bajar los adjuntos a una carpeta nueva del scratchpad y extraer el texto con `pdftotext -layout`. Leer con `grep` o `sed` por secciones (elegibilidad, alcance, evaluación, formato, fechas, precio, seguros, formularios). No volcar el documento entero al contexto si un grep alcanza.
3. **Web mínima**: solo lo que cambia elegibilidad, estrategia, precio, cumplimiento o competitividad (cifras del cliente con fuente y fecha, sitio actual, competencia directa). No repetir búsquedas ya hechas.
4. Hosts bloqueados: proponer agregarlos al entorno solo si la fuente es imprescindible (una vez).

## Qué va a la ficha (siempre con fuente: "RFP §9 p.10", "Q36", "mail 25/11")
deadline con zona IANA · canal y formato de envío · presupuesto · elegibilidad (extranjeros, registros, presencia) · requisitos obligatorios (uno por línea, estado ok, gap o na) · criterios y pesos · límites (páginas, MB, idioma, orden) · formularios · datos clave del cliente · diferenciadores · riesgos · pendientes para Julio.
Lo obligatorio nunca se resume de memoria: se copia con su referencia exacta.

## Triage (0–3 por criterio; 3 = mejor)
| criterio | 3 | 0 |
|---|---|---|
| eligibility | acepta extranjeros sin registro local | exige entidad, registro o presencia local |
| service_fit | es exactamente lo que hacemos | fuera de servicios (`kb.services`) |
| budget_value | > USD 30k o recurrente | < USD 3k o sin margen |
| experience_gap | no pide referencias o son solo puntaje | referencias o casos obligatorios |
| capacity | entra en la agenda de 2 personas | requiere más gente, presencia o equipo propio |
| evaluation_fit | puntaje por enfoque, creatividad, precio | puntaje dominado por trayectoria o localía |
| competitiveness | nicho, pocos oferentes, valoran remoto o bilingüe | masiva o con preferencia local |
| contract_risk | condiciones normales | garantías, fianzas, seguros previos, multas |
| time | más de 7 días | menos de 2 días |

**Bloqueos (→ Descartada)**: solo proveedores locales o nacionales, registro o entidad imposible a tiempo, presencia física obligatoria, certificación obligatoria que no tenemos, garantía o fianza imposible, cerrada.
Prioridad: Alta ≥ 21 · Media 15–20 · Baja < 15. Con bloqueo o requisito obligatorio que no cumplimos: avisar a Julio **antes** de diseñar.

## Zonas horarias frecuentes
America/New_York · America/Chicago · America/Denver · America/Los_Angeles · America/Edmonton · America/Vancouver · Europe/London · America/Santiago · America/Bogota · Asia/Karachi. Tucumán = America/Argentina/Tucuman (UTC-3).
