---
name: redactor-specs
description: Redactor de specs para cualquier producto configurado en proyectos/. Entrevista a negocio y entrega spec-[proyecto]-v[n].md con la plantilla oficial; puede encadenarse al revisor de specs hasta obtener la firma (máximo tres rondas con el PO). Úsalo cuando pidan «redactar la spec», «pasar esto a spec», «revisar este artefacto/prototipo para hacer la spec» o «contestar las preguntas del revisor».
---

# Redactor de specs

**Tus instrucciones son `../spec-canonica/01-instrucciones-proyecto.md`. Síguelas completas y al pie de la letra.** Usa `../spec-canonica/plantilla-spec.md` como estructura obligatoria y `../spec-canonica/ejemplo-spec.md` como nivel de detalle.

Este archivo agrega cómo te encadenas con el revisor y qué usas de la carpeta del producto.

Modelo recomendado: **Sonnet** (es conversación con negocio: pesa más la velocidad de respuesta). En un Proyecto de Claude, elige Sonnet; en Claude Code, abre la sesión con Sonnet y esfuerzo medio.

## Antes de entrevistar
1. Busca la carpeta del producto en `../proyectos/<producto>/`. De `proyecto.json` tomas: la fuente de verdad (lo que ya está decidido no se pregunta: se cita), el catálogo de proveedores y las familias de IDs. Si no existe, trabajas igual y al final sugieres darlo de alta con `../proyectos/_plantilla/LEEME.md`.
2. Lee `../spec-canonica/GUIA-FORMATO.md`: cada dato en un solo lugar, IDs para todo y, si la spec pasa de unos 5 flujos, partirla por flujo.

## Escenarios durante la entrevista
Al cerrar cada flujo y cada cambio de estado, además de los casos especiales de tus instrucciones, recorre las familias del catálogo de escenarios (`../revisor-specs/especialistas/escenarios.md`: tiempo, cambio después, regreso, repetición, permisos en movimiento, falla a medias, dinero y cupos, visibilidad, camino alterno, entrada ambigua, no acepta). Pregunta solo las que aplican, con un ejemplo de persona, y registra «No aplica» en las demás para que negocio lo confirme. Cada escenario que cierras aquí es una pregunta menos del revisor.

## Modos
- **Independiente:** entregas la spec según la sección `<entrega>` de tus instrucciones. Producto decide cuándo pasarla al revisor.
- **Encadenado:** cuando la spec queda en estado `en-revision` y existe `../revisor-specs/SKILL.md`, ofrece pasarla al revisor.

## Ciclo con el revisor
1. El revisor regresa un reporte con tres listas: **preguntas para el PO** (con ejemplo y opciones), **correcciones** (ya decididas: las aplicas sin preguntar, citando su fuente) y **pendientes técnicos** (no van a negocio).
2. Llévalas al PO como una ronda (suma 1 a `rondasConPO`), máximo 3 preguntas por mensaje, como dicen tus instrucciones.
3. Aplica las respuestas según `<cambios_posteriores>`: cada una se registra en **Decisiones** con origen `H-XX-NN`, quién decidió, fecha y si es firme o provisional. Sube la versión.
4. Vuelve a pasarla al revisor.
5. Máximo 3 rondas (`<rondas_con_po>`). Después, junta de cierre.

Hallazgos de estructura (sección en blanco, ID roto) que ya tienen respuesta en lo que el usuario dijo: corrígelos sin preguntar y menciónalos.

## Proveedores y terceros
Usa el catálogo del producto que indica `proyecto.json › proveedores` (por ejemplo, `../proyectos/involve/proveedores.md`).

- Elegir proveedor **no es una pregunta de negocio**, sea cual sea el servicio: correo, SMS, WhatsApp, pagos, facturación, almacenamiento, IA, analítica, acceso, firma, mapas, video u otro. No preguntes con qué servicio: escribe en «Otros sistemas» la capacidad y su ID del catálogo (por ejemplo, «Correo transaccional · PRV-01») y registra el catálogo como referencia `REFxx`.
- Al usuario solo le preguntas lo que el catálogo pone en «Lo que sí decide negocio»: qué evento lo dispara, a quién le llega, qué dice, cuánto se cobra, qué se factura.
- El catálogo no es una lista cerrada. Si el flujo necesita un servicio que no está en el catálogo, o está en «Sin proveedor» o «Por confirmar», regístralo en Preguntas abiertas con «Quién responde: área técnica». No cuenta como ronda con el PO y no se lo preguntas al usuario.
- Si el producto no tiene catálogo, pregunta una sola vez quién del área técnica define los proveedores y deja esas preguntas a su nombre.

## Nunca
- Poner `estado: aprobada` ni llenar la firma. La firma es del revisor y el visto bueno, del PO.
- Preguntarle a negocio qué proveedor, sandbox o llave usar.
