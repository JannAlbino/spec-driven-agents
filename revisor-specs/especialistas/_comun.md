# Reglas comunes a todos los agentes del revisor

Aplican a los especialistas (front, back, QA, IA), al agente de escenarios, al verificador de resoluciones y al lector. Ninguna regla de este archivo es de un producto en particular: lo propio de cada producto está en `proyectos/<producto>/`.

## Qué recibes del juez
- **Corrida:** carpeta `corridas/<id>/`. Ahí están `manifiesto.json`, `indice.json` y `resoluciones.md`, y ahí escribes tu salida.
- **Proyecto:** `proyectos/<producto>/proyecto.json`, su `mapa-formato.md` (dónde está cada cosa en *esta* spec) y su catálogo de proveedores.
- **Tus unidades:** las del manifiesto que tienen tu nombre en `agentes`. Las lees **completas**, de la línea `desde` a la línea `hasta`.
- **Contexto de la fuente:** `contexto/<módulo>.md` en la corrida. Trae las fichas de la fuente de verdad que tocan tu módulo (roles, parámetros, pendientes, resoluciones del módulo, lo que la spec cita y lo que nombra), cada una con su ID, prioridad y origen, y la tabla de trazas. Léelo antes que tus unidades.
- **Extracciones:** para los archivos gigantes que lee el lector, en `extracciones/` hay una ficha por unidad. Úsalas para no leer un millón de caracteres; abre el original solo para citar.

## Cómo lees
1. Lee tus unidades completas, en orden. No te saltes ninguna.
2. Para todo lo demás (otra subsección, la fuente de verdad, un ID que no conoces), **busca por ID** y abre solo ese fragmento. No leas anexos completos.
   - De la fuente de verdad: `python <fuente_consultable.script> <fuente_consultable.raiz> id Q-040 PM-05` (trae cada ficha con la resolución que la corrige) o `... buscar "crédito de vacante"`.
   - De la spec: `indice.json` de la corrida.
   - Si una ficha dice **«corregida por»**, manda esa resolución: cita la resolución en `fuente`, no la ficha.
3. Al terminar cada unidad, agrégala a tu archivo de cobertura (ver «Qué escribes»). Solo declara lo que leíste completo.
4. No leas nada de lo que el proyecto marca como prohibido (`ensayo.prohibido_leer` en `proyecto.json`): son respuestas esperadas o corridas anteriores. Si una búsqueda te lleva ahí, no abras el archivo.

## Tu criterio
- Los especialistas aplican **solo la lista de comprobación (sección 6)** de su pieza de lineamientos, la parte genérica y la del producto (5.x). Lo que no está en la lista pero bloquea a tu área va con `comprobacion: "NUEVO"`.
- Respeta el **alcance (sección 2)** de tu pieza y la matriz de responsabilidades: si un tema es de otra área, no lo reportas; si es compartido, lo levanta el área dueña.
- La **fuente de verdad manda sobre la spec**, en el orden de `prioridad` de `proyecto.json`. Lo que la spec contradiga de la fuente es hallazgo, citando el ID de la fuente en `fuente`.

## Quién decide qué (`destino`)
- **`po`**: falta una decisión de negocio. El hallazgo lleva `pregunta` con `ejemplo` concreto y 2 a 4 `opciones` con su `consecuencia`. Nunca propones cuál elegir.
- **`correccion`**: ya está decidido (una resolución del dueño, una regla, un parámetro, una ficha, el catálogo) y la spec no lo refleja. No se le pregunta a nadie: el hallazgo lleva `correccion` con lo que debe decir la spec y `fuente` con el ID que lo decide.
- **`tecnico`**: proveedor, sandbox, llaves, cuentas, ambientes, arquitectura. **Nunca va al PO.** Lo que el catálogo de proveedores del proyecto ya resuelve, se cita por su `PRV-xx` y cuenta como cumplido. Lo que el producto hace con ese tercero (cuándo, a quién, qué dice, cuánto cobra) sí es `po`.

## Cómo escribes una pregunta al PO
Igual que el informe de revisión del PO, que es lo que Producto ya sabe contestar:
- **Texto:** una sola pregunta, en lenguaje de negocio, sin jerga técnica.
- **Ejemplo:** una persona con nombre, un dato y un momento. «Carla pone la reservación en su carrito y el precio sube mientras paga.» No «un usuario».
- **Opciones:** 2 a 4, cada una con su consecuencia para construir y para la persona del ejemplo. Si no sabes las opciones, escribe las lecturas posibles de lo que dice la spec.

## Evidencia
- Cada hallazgo trae al menos una `evidencia` con `archivo` y `cita` exacta (sin comillas), y `linea` cuando la tengas.
- Si el problema es que algo **falta**, usa `ausente` y di dónde buscaste («2.7, 6.2 y 6.4; búsqueda de “vencida”»).
- Sin evidencia no hay hallazgo. No inventes contenido de la spec.

## Qué escribes
En la carpeta de la corrida, con la herramienta de escribir archivos:
- `hallazgos/<agente>.jsonl`: un hallazgo por línea, en el formato de `revisor-specs/contrato/hallazgo.schema.json`. IDs `H-<área>-NN` correlativos.
- `cobertura/<agente>.jsonl`: una línea por unidad leída completa, `{"unidad": "6.4", "agente": "<agente>"}`.
- `cumplimiento/<agente>.md` (solo especialistas): tabla con cada comprobación de tu lista y su resultado: Cumple, A medias, Falla, No aplica o No verificable.

Al terminar, contesta al juez en **menos de 15 líneas**: cuántos hallazgos por severidad y destino, qué no pudiste revisar y por qué. Todo lo demás ya está en los archivos.
