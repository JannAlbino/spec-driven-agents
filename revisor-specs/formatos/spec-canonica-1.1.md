# Mapa de formato · Spec canónica (schema 1.1)

Formato general para proyectos nuevos: el que produce el redactor (`spec-canonica/plantilla-spec.md`). Un proyecto que use este formato pone en su `proyecto.json` `"formato_spec": "canonica-1.1"` y `"mapa_formato": "revisor-specs/formatos/spec-canonica-1.1.md"`.

En este formato:
- La estructura se valida sin IA con `revisor-specs/validar.py` (markdown) o contra `spec-canonica/spec.schema.json` (JSON).
- Una spec suele caber en una sola unidad de lectura. Si crece, se parte en archivos según `spec-canonica/GUIA-FORMATO.md` §4: el número del archivo es el número de la sección (`04-informacion.md` = «4. Información que se maneja»), un archivo por flujo en `06-flujos/`, y en productos con módulos, `transversal/` (actores, glosario, reglas comunes `RC0X`) y `modulos/<modulo>/`. Dentro de un módulo los IDs son locales; de otro módulo se citan como `vacantes·E01`.
- `validar.py` acepta la carpeta (`--modulo <m>` si hay módulos) y `manifiesto.py` la recorre completa: cada archivo es una unidad (`modulos/vacantes/04-informacion`).
- Los especialistas ubican cada cosa con la tabla de abajo y citan el ID (`F02`, `E01`, `R03`, `F02-CA1`) más el título.

## Clave del schema ↔ título en la spec markdown

| Clave del schema | En la spec markdown |
| --- | --- |
| `meta.rondasConPO`, versión, estado | Encabezado YAML |
| `producto`, `dinero` | 1. Producto (fila «Dinero») |
| `glosario` | 2. Glosario |
| `actores[].puede` / `noPuede` / `alcance` | 3. Actores: «Qué puede hacer» / «Qué NO puede ver ni hacer» / «Qué ve según empresa, área o equipo» |
| `entidades[].campos[]`, `limites`, `datosSensibles` por campo | 4. E0X, tabla de campos: «Límites», «Sensible» |
| `entidades[].estados` | 4. E0X, «Estados» |
| `transiciones`, `efectos`, actor `*tiempo*` | 4. E0X, «Cambios de estado» (columna «Efectos») |
| `prohibidas` | 4. E0X, «Cambios prohibidos» |
| `unicidad`, `volumenEsperado`, `retencion`, `auditoria`, `datosSensibles`, `relaciones` | 4. E0X, viñetas: «Datos que no se repiten», «Volumen esperado», «Cuánto se guarda», «Quién cambió qué y cuándo», «Datos sensibles», «Relación con otros objetos» |
| `reglas[].siNoSeCumple` | 5. Reglas, «Qué pasa si no se cumple» |
| `flujos[].integraciones` / `programado` | 6. F0X: «Otros sistemas» / «Automático por fecha o tiempo» |
| `pasos`, `alternos` | 6. F0X: «Camino principal», «Caminos alternos» |
| `casosEspeciales.sinRegistros` | «Sin registros» |
| `casosEspeciales.invalido` | «Información incompleta o inválida» |
| `casosEspeciales.yaAtendido` | «Ya lo atendió otra persona» |
| `casosEspeciales.sinPermiso` | «Sin permiso» |
| `casosEspeciales.limites` | «Fuera de límites» |
| `casosEspeciales.repeticion` | «Doble envío o reintento» |
| `casosEspeciales.accesoAjeno` | «Lo de otra persona o empresa» |
| `casosEspeciales.sistemaExterno` | «Un sistema externo no responde» |
| `casosEspeciales.todoONada` | «Falla a medias en varios pasos» |
| `casosEspeciales.sinUsuario` | «Pasa algo automático sin usuario» |
| `casosEspeciales.*.categoria` / `mensaje` | Columnas «Tipo de error» / «Mensaje al usuario» |
| `cierre`, `cierre.notificaciones` | 6. F0X, «Cierre» |
| `criteriosAceptacion` | 6. F0X, «Criterios de aceptación» |
| `calidad` | 7. Calidad |
| `referencias` | 8. Referencias |
| `supuestos`, `preguntasAbiertas`, `decisiones` | Supuestos, Preguntas abiertas, Decisiones |
