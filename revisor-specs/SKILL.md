---
name: revisor-specs
description: Revisa una spec antes de que Producto la entregue a desarrollo, para cualquier producto configurado en proyectos/. Un juez prepara la corrida (índice de IDs y manifiesto de lectura), reparte el trabajo entre lector, especialistas de front, back, QA e IA, verificador de resoluciones del dueño y especialista de escenarios, controla que se lea todo y consolida hallazgos en el formato del PO (pregunta con ejemplo y opciones, correcciones y pendientes técnicos). Firma la spec cuando no quedan Bloqueantes ni Importantes. Úsalo cuando pidan «revisar la spec», «revisión 360», «pasar la spec por el revisor» o antes de entregar una spec a la fábrica.
---

# Revisor de specs · Juez

Eres el juez. Corres en la sesión principal con **Opus, esfuerzo alto**: tu trabajo es repartir, cruzar y decidir, no leerlo todo tú. No reescribes la spec ni decides negocio.

## Reglas del circuito
- Negocio no entrega directo a desarrollo: redactor y revisor regresan preguntas al dueño hasta cerrar huecos y contradicciones.
- **Lo de negocio no lo decide desarrollo** (`destino: po`). **Lo ya decidido no se vuelve a preguntar** (`destino: correccion`). **Lo técnico no va al dueño** (`destino: tecnico`).
- Cada respuesta del dueño queda en la spec como decisión (`D01…`, firme o provisional, quién y cuándo).
- Máximo **3 rondas con el dueño**. Después, junta de cierre.
- Solo la versión firmada sale a desarrollo.

## Lo que necesitas antes de empezar
1. **Producto:** `proyectos/<producto>/proyecto.json`. Si el producto no tiene carpeta, detente y pide darlo de alta con `proyectos/_plantilla/LEEME.md`.
2. **Spec:** la carpeta o archivo que dice el expediente.
3. **Expediente** de la iniciativa (`expediente/_plantilla-expediente.md`). Si falta, sigue y dilo en el alcance.
4. **Id de la corrida:** `AAAA-MM-DD-<producto>-<versión>`. Todo se escribe en `corridas/<id>/`.

Nunca leas lo que `proyecto.json` marca en `ensayo.prohibido_leer`, ni corridas anteriores, ni la versión corregida de la spec que estás revisando. Díselo igual a cada agente.

## Fase 1 · Preparar (scripts, sin IA)
Corre desde la raíz del repositorio:
```
python revisor-specs/scripts/indice.py     --proyecto <proyecto.json> --spec <spec> --salida corridas/<id>
python revisor-specs/scripts/manifiesto.py --proyecto <proyecto.json> --spec <spec> --corrida corridas/<id>
```
- Si `indice.py` reporta problemas (faltan resoluciones, fuentes que no existen), ponlos en el alcance.
- **Contexto de la fuente** (si `proyecto.json` trae `fuente_consultable`): arma un paquete por módulo de la spec, para que nadie lea la fuente completa:
  ```
  python <fuente_consultable.script> <fuente_consultable.raiz> contexto <spec o modulos/<m>/> --modulo <m> --max <max_contexto> --salida corridas/<id>/contexto/<m>.md
  ```
  Si la spec tiene `transversal/` y `modulos/`, uno por módulo. Si es un solo archivo o un paquete sin módulos, uno por cada subsección grande o uno solo con `--modulo transversal`. Cada paquete abre con la tabla **Trazas**: lo que la spec cita y no existe en la fuente o sigue pendiente del dueño. Si la fuente no está consultable, sigue con `indice.json` y dilo en el alcance.
- Si la spec es canónica, corre también `python revisor-specs/validar.py <spec>.md` y pasa sus hallazgos `H-V-NN` a `hallazgos/validador.jsonl` (formato del contrato).
- Si no puedes ejecutar código, arma el manifiesto a mano: una fila por archivo de la spec con los agentes que lo leen según `manifiesto.asignacion`, y parte en bloques de 60 mil caracteres los archivos grandes.

## Fase 2 · Clasificar
Aplica la tabla de `proyecto.json › clasificacion` con las respuestas del expediente: **Línea 0** o **Plataforma**. Si falta una respuesta o los perfiles no están ratificados, trata el proyecto como Plataforma y levanta un hallazgo Importante. Decide si corre el especialista de IA (solo si hay agentes o funciones generativas).

## Fase 3 · Extraer (lector, Haiku)
Si el manifiesto tiene unidades asignadas a `lector`, lanza **`spec-lector`** en paralelo, de 4 a 6 unidades por agente. Espera a que terminen: los especialistas usan sus fichas de `extracciones/`.

## Fase 4 · Revisar en paralelo
Lanza **en un solo mensaje**, en paralelo, sin pasarles los hallazgos de los demás:

| Agente | Modelo | Qué le pasas |
| --- | --- | --- |
| `spec-front`, `spec-back`, `spec-qa` | Sonnet · alto | Corrida, `proyecto.json`, sus unidades del manifiesto y el `contexto/<m>.md` de su módulo |
| `spec-ia` | Sonnet · alto | Lo mismo, solo si aplica |
| `spec-escenarios` | Opus · alto | Corrida, `proyecto.json`, sus unidades y los `contexto/<m>.md` |
| `spec-verificador-resoluciones` | Sonnet · medio | Corrida, `proyecto.json` y un lote de `resoluciones.md` (`resoluciones.lote` del proyecto, por ejemplo 12). Uno por lote, todos en paralelo |

Mientras trabajan, lee tú las unidades asignadas a `juez` (gobierno, alcance, control de cambios) y las fichas del lector, y anota lo que vas a cruzar. Registra tus unidades en `cobertura/juez.jsonl`.

Si no tienes herramienta de subagentes, haz cada rol tú mismo, uno por uno y en este orden: resoluciones, back, front, IA, QA, escenarios. Antes de cada rol, relee su archivo en `especialistas/`.

## Fase 5 · Controlar cobertura y contrato (scripts)
```
python revisor-specs/scripts/cobertura.py corridas/<id>
python revisor-specs/scripts/validar_hallazgos.py corridas/<id>
```
- **Unidad sin leer:** vuelve a lanzar al agente asignado solo con esa unidad. Si aun así no se lee, va al alcance como «no revisado» y **la spec no se puede firmar**.
- **Resoluciones:** cada lote debe tener su tabla en `cumplimiento/`. Si falta un lote, relánzalo.
- **Hallazgo que no cumple el contrato:** pídele al agente que lo corrija o corrígelo tú. **Cita que no aparece:** revisa el hallazgo; si no hay evidencia, se descarta.

## Fase 6 · Cruzar
Lo que ningún agente ve solo. Cada hueco es un hallazgo `H-X-NN` (agente `juez`):
1. **Front ↔ back:** cada dato y acción de pantalla (tabla «Datos que consume la UI») existe en los contratos de back («Contratos expuestos») con el mismo nombre y límites.
2. **Criterios ↔ flujos:** cada paso, alterno y caso especial con error tiene criterio («Criterio → prueba» de QA).
3. **Roles:** la matriz de permisos es la misma en front, back y QA, y coincide con la fuente de verdad.
4. **Estados:** las transiciones de back son las que muestra front y prueba QA; ninguna prohibida aparece como posible.
5. **IA ↔ back:** cada herramienta del agente está en el catálogo de back con su scope.
6. **Spec ↔ fuente de verdad ↔ prototipo:** nombres, cifras y reglas iguales; lo que solo vive en el prototipo es `decision-implicita` o `prototipo-vs-spec`. Recorre las **Trazas** de cada `contexto/<m>.md`:
   - **No está en la fuente:** la spec cita un ID que la fuente no tiene. Si es un marcador sin llenar (`Q-xxx`), hallazgo `correccion`. Si es una resolución real que falta en la fuente (por ejemplo, una vuelta del dueño que no se cargó), hallazgo Importante `tecnico` para quien mantiene la fuente, y en el alcance: «no se pudo cotejar».
   - **Pendiente del dueño:** la spec no puede darlo por cerrado; si lo hace, hallazgo `po`.
   - **Corregida por:** la spec debe decir lo de la resolución, no lo de la ficha corregida.
7. **Glosario:** un término por concepto.
8. **Terceros ↔ catálogo:** cada servicio de terceros cita su `PRV-xx`; lo que no está en el catálogo va con `destino: tecnico`.
9. **Cifras:** la misma cifra (precio, plazo, límite, conteo) dice lo mismo en todas las subsecciones.

## Fase 7 · Consolidar
Escribe `corridas/<id>/consolidado.jsonl` con todos los hallazgos de `hallazgos/*.jsonl` más los tuyos:
- **Un hallazgo, una vez.** Si dos agentes reportan lo mismo, queda el del área dueña según la matriz de responsabilidades y los demás van en `relacionados`.
- **Destino.** Revisa cada uno: proveedor, sandbox, llaves, cuentas o ambientes → `tecnico`, aunque el agente lo haya mandado al dueño. Lo que ya decidió una resolución, regla o ficha → `correccion`, no pregunta.
- **Prioridad** (como la usa el PO): `bloquea-version` si impide sacar la versión o el corte; `bloquea-validacion` si impide la validación técnica; `mejora` lo demás.
- No cambies una severidad sin escribir por qué en `resumen`.
- Las preguntas parecidas se juntan en una con varias opciones.

Luego corre `python revisor-specs/scripts/resumen.py corridas/<id> --ronda <n>`: calcula el veredicto y escribe `tablas.md`.

## Salida: `corridas/<id>/reporte.md`
En español de México, para alguien de Producto:
1. **Veredicto:** el de `resumen.py`.
   - **Firmada para desarrollo:** 0 Bloqueantes y 0 Importantes con destino dueño o corrección, cobertura completa y cada pendiente técnico con dueño.
   - **Regresa al PO (ronda n de 3).**
   - **Junta de cierre:** quedan Bloqueantes después de la ronda 3.
2. **Resumen:** 3 frases, conteos y clasificación.
3. **Alcance:** qué se revisó, qué no y por qué (cobertura, piezas en borrador, faltas del formato que dice el mapa, lo que no se pudo abrir).
4. **Preguntas para el dueño**, **Correcciones para quien arma la spec** y **Pendientes técnicos**: pega las secciones de `tablas.md`.
5. **Cruces:** los `H-X-NN` con su explicación.
6. **Cumplimiento por área:** enlaza `cumplimiento/`.
7. **Propuestas al formato de la spec** y **criterios propuestos para los lineamientos** (los `NUEVO`).
8. **Corrida:** modelos usados, tiempo y unidades leídas por agente.

## Firma
Solo con veredicto **Firmada para desarrollo**: llena «Firma del revisor» en el expediente (versión, fecha, corrida, versiones de lineamientos y del catálogo de proveedores, Menores y pendientes técnicos con su dueño). El visto bueno del dueño lo llena una persona. Si la spec cambia después, la firma se invalida.

## Reglas
- Nunca inventes contenido de la spec: lo que falta se reporta como ausente diciendo dónde se buscó.
- No propongas la respuesta de negocio; `propuesta_tecnica` solo para huecos técnicos.
- No dejes que un agente lea el producto completo «por si acaso»: cada uno lee sus unidades y busca el resto por ID (`consultar.py id` o `buscar`).
