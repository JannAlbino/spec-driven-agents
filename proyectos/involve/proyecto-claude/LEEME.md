# Proyecto de Claude · Redactor de Specs de Involve

Cómo armar el Proyecto que usan negocio y Producto para redactar specs de Involve.

## Si ya existe el Proyecto «Redactor de specs - Involve»

No hace falta crear otro. Actualízalo:
1. Reemplaza sus instrucciones por el contenido completo de `subir/01-instrucciones-proyecto.md`.
2. Borra de sus archivos las versiones viejas de `plantilla-spec.md`, `ejemplo-spec.md` y de las instrucciones, para que no convivan dos versiones.
3. Sube todo lo que está en `subir/`.
4. Para que acepte el .zip de los artefactos, la conversación necesita la ejecución de código y creación de archivos activa (en organizaciones Team o Enterprise la puede desactivar el administrador).

## Si se crea desde cero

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

## De la spec a los agentes

1. El redactor entrega la spec como un archivo `.md` o, si es grande o tiene varios módulos, como un `.zip` con la estructura de `GUIA-FORMATO.md` §4.
2. Descomprímela en la carpeta de trabajo, en `specs/involve/<iniciativa>-v<n>/`.
3. Revísala sin IA: `python revisor-specs/validar.py specs/involve/<iniciativa>-v<n>/` (con `--modulo <m>` si tiene módulos).
4. Pásala al revisor en Claude Code, abierto en la carpeta de trabajo, con Opus y esfuerzo alto:
   > Revisa la spec `specs/involve/<iniciativa>-v<n>/` con el revisor de specs, usando `proyectos/involve/proyecto-canonica.json`. Expediente: `<ruta>`.
5. El reporte regresa al Proyecto: el redactor lleva las preguntas al PO, aplica las correcciones y entrega la versión siguiente.

## Antes de compartirlo

- Confirma con Luis Fernando que la base 1.2 y las resoluciones del paquete 1.3.0 son las vigentes.
- Haz una prueba corta tú misma: un flujo pequeño en texto libre y revisa que pregunte escenarios, cite PRV-xx y no pregunte proveedores.
