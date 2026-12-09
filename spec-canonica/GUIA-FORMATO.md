# Cómo redactar una spec para que se lea bien (personas y agentes)

Guía para quien escribe la spec a mano y para el redactor. La estructura obligatoria sigue siendo `plantilla-spec.md`; esta guía dice **cómo** llenarla y cómo organizarla cuando crece.

## Lo que enseñaron las corridas sobre Involve
El paquete de Involve 1.2.0 mide 4 millones de caracteres en 72 subsecciones organizadas **por disciplina** (pantallas, historias, estados, reglas, pruebas). Con ese formato:
- Un mismo flujo queda repartido en 6 a 8 subsecciones, y la misma cifra se escribe en varias. De ahí salen la mayoría de las contradicciones («vence a los 3 meses» en una, «a los 6» en otra).
- Dos subsecciones pasan del millón de caracteres: ni una persona ni un agente las lee completas.
- El 83 % de los criterios de aceptación repetía la forma de otro.

## 1. Organízala por flujo, no por disciplina
Cada flujo trae **todo lo suyo junto**: quién participa, pasos, pantallas, estados que toca, reglas que aplica, casos especiales, cierre y criterios. Quien construye ese flujo abre un archivo, no ocho.

Lo que comparten varios flujos va **una sola vez**, en su catálogo, y los flujos lo citan por ID:

| Catálogo | Qué va ahí |
| --- | --- |
| Glosario | Un término por concepto y los sinónimos que no se usan |
| Actores y permisos (`A0X`) | La matriz única de quién ve y hace qué |
| Información que se maneja (`E0X`) | Campos, límites, estados, cambios de estado y cambios prohibidos |
| Reglas (`R0X`) | Cada regla con su cifra y qué pasa si no se cumple |
| Integraciones | Cada tercero por su `PRV-xx` del catálogo de proveedores y lo que decide negocio |
| Decisiones, preguntas abiertas y supuestos | Con origen, responsable y fecha |

## 2. Cada dato vive en un solo lugar
- Una cifra (precio, plazo, límite) se escribe **una vez**, en su regla o parámetro. Los demás lugares dicen «ver R04», no repiten el número.
- Un texto que ve el usuario se escribe una vez, en el caso especial del flujo.
- Si te descubres copiando y pegando, es que falta un ID.

## 3. IDs para todo, en el encabezado o la primera columna
- `A01` actores, `E01` información, `R01` reglas, `F01` flujos, `F01-CA1` criterios, `V01` pantallas, `PRV-01` proveedores, `P01` preguntas, `D01` decisiones, `S01` supuestos, `REF01` referencias.
- El ID va al inicio del encabezado (`### F02 – Aprobar solicitud`) o en la primera columna de la tabla. Así el índice lo encuentra solo y cualquiera llega a él con una búsqueda.
- Un ID no se reutiliza ni se renumera entre versiones.

## 4. Tamaño y estructura de carpetas
Hay tres tamaños. En los tres, el **número del archivo es el número de la sección de la plantilla**, y cada archivo empieza con el mismo título de sección (`## 4. Información que se maneja`). Así se sabe qué hay en cada archivo sin abrirlo, y el revisor la lee igual que una spec de un solo archivo.

**a) Spec chica** (hasta unos 60 mil caracteres o unos 5 flujos): un solo archivo, `spec-<proyecto>-v<n>.md`, con la plantilla.

**b) Spec de un módulo que no cabe en un archivo**: la misma plantilla partida en archivos.
```
spec-<proyecto>/
  _indice.md                  encabezado YAML de la spec + tabla: archivo, qué tiene, versión y qué cambió
  01-producto.md              ## 1. Producto
  02-glosario.md              ## 2. Glosario
  03-actores.md               ## 3. Actores
  04-informacion.md           ## 4. Información que se maneja (E0X)
  05-reglas.md                ## 5. Reglas de negocio (R0X)
  06-flujos/F01-<nombre>.md   ## 6. Flujos › ### F01 – <nombre>  (un archivo por flujo)
  07-calidad.md               ## 7. Calidad
  08-referencias.md           ## 8. Referencias (REF0X, incluido el catálogo de proveedores)
  90-supuestos.md             ## Supuestos
  91-preguntas-abiertas.md    ## Preguntas abiertas
  92-decisiones.md            ## Decisiones
  99-checklist.md             ## Checklist
```

**c) Producto con varios módulos** (por ejemplo, la fuente de verdad de un prototipo completo): lo que comparten todos va una sola vez en `transversal/`, y cada módulo tiene su carpeta con lo suyo.
```
spec-<producto>/
  _indice.md                  YAML + tabla de módulos: estado, versión, fecha y qué cambió
  transversal/
    01-producto.md            producto, alcance general y dinero
    02-glosario.md            un glosario para todo el producto
    03-actores.md             A0X y la matriz única de permisos
    05-reglas.md              reglas comunes (RC0X)
    07-calidad.md
  modulos/<modulo>/
    01-producto.md            alcance del módulo: qué incluye y qué no
    04-informacion.md         E0X del módulo
    05-reglas.md              R0X del módulo
    06-flujos/F01-<nombre>.md
    08-referencias.md
    90-supuestos.md · 91-preguntas-abiertas.md · 92-decisiones.md · 99-checklist.md
```

Reglas de IDs con módulos:
- Los actores (`A0X`) y el glosario solo existen en `transversal/`; los módulos los citan y no los redefinen.
- Las reglas comunes usan `RC0X` para no chocar con las `R0X` de cada módulo.
- Dentro de un módulo, los IDs son locales (`E01`, `R01`, `F01`, `P01`, `D01`). Para citar algo de otro módulo, antepón el módulo: `vacantes·E01`.
- Ningún archivo pasa de unos 60 mil caracteres. Si un flujo no cabe, son dos flujos.

Validación sin IA: `validar.py spec-<proyecto>/` para el caso b y `validar.py spec-<producto>/ --modulo <modulo>` para el caso c (une `transversal/` con el módulo).

## 5. Tablas para lo que se compara, prosa solo para explicar
- Datos, permisos, estados, reglas, casos especiales y criterios van en tablas cortas.
- Una celda no lleva párrafos: si necesita más de dos líneas, es otra fila o una nota abajo.
- La prosa es para el propósito del producto y el contexto de una decisión.

## 6. Criterios y escenarios con personas
- Cada criterio es **propio** de su flujo: «Dado / Cuando / Entonces» con una persona y un dato concretos. Nunca una plantilla repetida.
- Para cada flujo y cada cambio de estado, responde las preguntas del catálogo de escenarios (tiempo que vence, dato que cambia después, alguien que regresa, doble envío, permisos que cambian, falla a medias, dinero y cupos, quién ve qué, camino sin la app, entrada ambigua, alguien que no acepta). Lo que no aplica dice «No aplica». Ver `revisor-specs/especialistas/escenarios.md`.

## 7. Separa lo decidido de lo pendiente
- Lo decidido va en **Decisiones** (`D01`), con origen, quién, fecha y si es firme o provisional (y qué se construye mientras tanto).
- Lo pendiente va en **Preguntas abiertas** (`P01`) con responsable y fecha. Nunca un «por confirmar» suelto dentro de una tabla.
- Lo supuesto va en **Supuestos** (`S01`) y alguien de negocio lo acepta.

## 8. Separa negocio de técnico
- La spec dice **qué hace el producto**: cuándo se manda un aviso, qué dice, a quién, cuánto se cobra.
- No dice con qué proveedor, sandbox, llaves ni ambientes: eso sale del catálogo de proveedores (`PRV-xx`) y del área técnica.

## 9. Cada versión dice qué cambió
- Arriba de cada archivo (o en `_indice.md`), una tabla «Qué cambió en esta versión» con los IDs tocados y por qué (respuesta del dueño, hallazgo del revisor).
- Así la siguiente revisión puede concentrarse en lo que cambió y en lo que depende de ello.

## 10. Markdown para personas, JSON para máquinas
- La spec se escribe y se lee en markdown (`plantilla-spec.md`).
- Si hace falta para la fábrica, de ella se genera `spec.json` y se valida contra `spec.schema.json`; nadie lo edita a mano.
- `revisor-specs/validar.py` revisa la estructura antes de gastar un solo token de IA.

## Próximos pasos del formato (para la sesión FE + BE)
Las piezas de lineamientos ya piden secciones que el schema 1.1 todavía no tiene: **pantallas por flujo** (`V01`, con estados, móvil y acciones), **agentes de IA** y **dependencias que la fábrica no construye**. Conviene llevarlas al schema 1.2 junto con la organización por flujo de la sección 4.
