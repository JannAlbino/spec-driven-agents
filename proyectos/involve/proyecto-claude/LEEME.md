# Proyecto de Claude · Redactor de Specs de Involve

Cómo armar el Proyecto que usan negocio y Producto para redactar specs de Involve.

## Pasos

1. En claude.ai, crea un Proyecto llamado **Redactor de Specs · Involve**.
2. En las instrucciones del Proyecto, pega el contenido completo de `subir/01-instrucciones-proyecto.md`.
3. Sube como archivos del Proyecto todo lo que está en `subir/` (puedes incluir de nuevo las instrucciones; no estorban).
4. Recomienda a quien lo use el modelo **Sonnet**: es conversación y pesa la velocidad de respuesta.
5. Compártelo con las personas de negocio y Producto que van a redactar.

## Qué lleva `subir/`

| Archivo | De dónde sale | Si cambia el original |
| --- | --- | --- |
| `01-instrucciones-proyecto.md`, `plantilla-spec.md`, `ejemplo-spec.md`, `GUIA-FORMATO.md` | `spec-canonica/` (generales) | Vuelve a copiarlos y reemplázalos en el Proyecto |
| `LEEME-producto.md` | Esta carpeta (propio de Involve) | Edítalo aquí |
| `proveedores-involve.md` | `proyectos/involve/proveedores.md` | Vuelve a copiarlo cuando Eliu confirme proveedores |
| `00-base-de-conocimiento-involve-1.3.0.md`, `00-R-resoluciones-involve-1.3.0.md` | Paquete TAMA Specs 1.3.0 (00 y 00-R, con la vuelta 2) | Reemplázalos cuando Luis Fernando publique una versión nueva |
| `00a-anexo-producto-involve.md` | `fuente-de-verdad/involve/` (fichas al 30 nov) | Igual |

`subir/` no se versiona en el repo porque lleva la fuente de verdad del producto.

## Antes de compartirlo

- Confirma con Luis Fernando que la base 1.2 y las resoluciones del paquete 1.3.0 son las vigentes.
- Haz una prueba corta tú misma: un flujo pequeño en texto libre y revisa que pregunte escenarios, cite PRV-xx y no pregunte proveedores.
