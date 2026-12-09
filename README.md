# Spec-driven agents · redactor y revisor de specs

Agentes para que una spec llegue a desarrollo **sin huecos ni flujos rotos**. El redactor la arma con negocio; el revisor la revisa antes de entregarla, en el flujo de Producto y no dentro de la fábrica. Nació con DCA-170 sobre Involve, pero **sirve para cualquier producto**: lo propio de cada producto vive en `proyectos/<producto>/`.

## Cómo está organizado

| Carpeta | Qué es | ¿Cambia por producto? |
| --- | --- | --- |
| `revisor-specs/` | El juez (`SKILL.md`), el rol de cada agente (`especialistas/`), el contrato del hallazgo (`contrato/`), los mapas de formato generales (`formatos/`) y los scripts | No |
| `redactor-specs/` | El redactor (`SKILL.md`), que sigue las instrucciones oficiales de `spec-canonica/` | No |
| `spec-canonica/` | Plantilla, ejemplo, schema 1.1, instrucciones del redactor y la **guía de formato** (`GUIA-FORMATO.md`) | No |
| `lineamientos/` | Una pieza por área (front, back, QA, IA) con su lista de comprobación. Sección 4 genérica; sección 5.x por producto | Solo la 5.x |
| `.claude/agents/` | Definición de cada agente con su **modelo y esfuerzo** | No |
| `proyectos/<producto>/` | `proyecto.json` (fuente de verdad, IDs, qué agente lee qué), `mapa-formato.md` y `proveedores.md` | **Sí** |
| `expediente/` | Plantilla de lo que Producto entrega con la spec | No |
| `ensayo/` | Cómo medir el revisor contra hallazgos conocidos: comparador, métricas y partición | No |

Los datos de cada producto (specs, prototipos, base de conocimiento, respuestas esperadas de un ensayo, reportes) **no se versionan aquí**: ver `.gitignore`.

## Agentes y modelos

| Agente | Qué hace | Modelo · esfuerzo | Por qué |
| --- | --- | --- | --- |
| Juez (`revisor-specs/SKILL.md`, sesión principal) | Prepara la corrida, reparte, controla cobertura, cruza y consolida | **Opus · alto** | Una sola sesión larga con el criterio más fino; ahí se ganan los cruces |
| `spec-escenarios` | «¿Qué pasa si…?» por máquina de estados, flujo y regla con cifra | **Opus · alto** | Hay que imaginar lo que la spec no dice |
| `spec-front`, `spec-back`, `spec-qa`, `spec-ia` | Aplican su lista de comprobación a sus unidades | **Sonnet · alto** | La lista dice qué buscar: precisión más que creatividad |
| `spec-verificador-resoluciones` | Revisa en lotes que cada decisión del dueño quedó bien escrita | **Sonnet · medio** | Mucho volumen y tarea cerrada |
| `spec-lector` | Lee completos los bloques gigantes y deja fichas | **Haiku · bajo** | Solo extrae; es el mayor ahorro de tiempo |
| `spec-comparador` | Compara una corrida contra hallazgos esperados (ensayos) | **Sonnet · medio** | Se corre en otra sesión |
| Redactor (`redactor-specs/SKILL.md`) | Entrevista a negocio | **Sonnet · medio** | Conversación: pesa la velocidad de respuesta |
| Scripts (`revisor-specs/scripts/`, `validar.py`) | Índice de IDs, manifiesto, cobertura, contrato, tablas del reporte | Sin modelo | Mecánico: segundos y sin errores |

Si un especialista en Sonnet se queda corto en una corrida (por ejemplo, back en seguridad), se sube **solo ese** a Opus cambiando `model:` en su archivo de `.claude/agents/`.

## Cómo corre el revisor

```
Fase 1  Preparar (scripts)      índice de IDs + manifiesto de lectura (+ validar.py si la spec es canónica)
Fase 2  Clasificar              Línea 0 o Plataforma
Fase 3  Extraer (Haiku)         el lector deja fichas de los archivos gigantes
Fase 4  Revisar en paralelo     front · back · QA · IA · escenarios · verificador de resoluciones (por lotes)
Fase 5  Controlar (scripts)     cobertura completa y hallazgos que cumplen el contrato
Fase 6  Cruzar (juez)           front↔back, criterios↔flujos, roles, estados, IA↔back, fuente de verdad, glosario, terceros, cifras
Fase 7  Consolidar (juez)       sin duplicados, con destino y prioridad → reporte
```

Cada hallazgo tiene un **destino**:
- **`po`**: decisión de negocio. Va como pregunta al dueño con un ejemplo concreto y opciones con su consecuencia, igual que el informe de revisión del PO.
- **`correccion`**: ya lo decidió el dueño, una regla o el catálogo. No se vuelve a preguntar: se corrige la spec.
- **`tecnico`**: proveedor, sandbox, llaves, ambientes o arquitectura. Nunca va al dueño.

La spec se **firma** solo con 0 Bloqueantes y 0 Importantes con destino `po` o `correccion`, cobertura completa y cada pendiente técnico con dueño. Después, el PO da su visto bueno. Si la spec cambia, la firma se invalida.

## Cómo se usa

**Revisar** (Claude Code, abierto en esta carpeta, sesión con Opus y esfuerzo alto):
> Revisa la spec de `<ruta>` del producto `<producto>` con el revisor de specs. Expediente: `<ruta>`.

**Redactar** (Proyecto de Claude del producto, armado con `proyectos/<producto>/proyecto-claude/`; acepta un .zip de artefactos):
> Redacta la spec de `<iniciativa>` con estos insumos.

La spec sale en un archivo o, si es grande o tiene módulos, en una carpeta con la estructura de `spec-canonica/GUIA-FORMATO.md` §4. Se guarda en `specs/<producto>/<iniciativa>-v<n>/` y de ahí pasa al revisor.

**Dar de alta un producto nuevo:** `proyectos/_plantilla/LEEME.md`.

**Escribir una spec a mano:** `spec-canonica/plantilla-spec.md` y `spec-canonica/GUIA-FORMATO.md`.

## Piezas de lineamientos

| Pieza | Ticket | Dueño |
| --- | --- | --- |
| `lineamientos/01-front.md` | DCA-171 | Jannette Albino |
| `lineamientos/02-back.md` | DCA-173 | José Manuel Vargas (con Iván Castro) |
| `lineamientos/03-qa.md` y registro de dependencias | DCA-174 | Lucio Pérez (con Luis Enrique Romero) |
| `lineamientos/04-ia.md` y `04-ia/` | DCA-175 | Rolando Sánchez (con Iván Castro) |
| Fuente de verdad de Involve | DCA-172 | Jannette Albino con Luis Fernando Téllez |

Todas usan `lineamientos/00-plantilla-comun.md`. Los especialistas **no traen criterios propios**: aplican la sección 6 de su pieza. Lo que no está ahí, no se revisa; lo que un agente encuentra fuera de su lista sale como `NUEVO` y se propone al dueño de la pieza.

## Ensayos

Un ensayo mide el revisor contra hallazgos que ya encontró una persona (en Involve, la revisión del PO sobre la 1.2.0). Reglas:
- Las respuestas esperadas van en `ensayo/_clave/` y las corridas anteriores en `ensayo/corridas/`. **El revisor no las puede leer** (`.claude/settings.json`).
- La comparación la hace `spec-comparador` en otra sesión (`ensayo/comparar.md`), y una persona valida una muestra.
- Los esperados se parten en dos mitades fijas: con **afinar** se ajustan listas y agentes; **medir** dice si el ajuste generaliza (`ensayo/scripts/metricas.py`).

Historial: `ensayo/plan-de-pruebas.md`.
