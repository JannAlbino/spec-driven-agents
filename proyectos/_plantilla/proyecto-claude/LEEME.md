# Proyecto de Claude · Redactor de Specs de <producto>

Un Proyecto por producto. Las instrucciones y la plantilla son las mismas para todos; cambia lo del producto.

1. Crea en `proyectos/<producto>/proyecto-claude/subir/`:
   - Copias de `spec-canonica/01-instrucciones-proyecto.md`, `plantilla-spec.md`, `ejemplo-spec.md` y `GUIA-FORMATO.md`.
   - `LEEME-producto.md` con el modelo de abajo.
   - El catálogo de proveedores del producto (`proyectos/<producto>/proveedores.md`).
   - La fuente de verdad del producto, si existe (decisiones del dueño, documento maestro, fichas).
2. Crea el Proyecto **Redactor de Specs · <producto>**, pega las instrucciones y sube `subir/`.
3. Modelo recomendado: Sonnet.

## Modelo de `LEEME-producto.md`

```markdown
# Producto de este Proyecto: <producto>

## Archivos del producto
| Archivo | Qué es | Cómo se usa |
| --- | --- | --- |
| <decisiones del dueño> | ... | Manda sobre todo lo demás; se cita, no se pregunta |
| <documento maestro> | ... | ... |
| proveedores-<producto>.md | Catálogo PRV-xx | Elegir proveedor no se pregunta a negocio |

Jerarquía cuando dos fuentes chocan: <orden>.

## Reglas propias de <producto>
- <roles permitidos, nombres, idioma, alcance por spec>

## Paquete de specs de <producto> (solo si negocio entrega la spec de todo el producto en un zip)
- Cómo se reconoce: <nombre del zip y carpetas>
- Dónde está cada cosa: <backlog, historias, mapa de pantallas>
- IDs: <historias y pantallas, para --semillas y --pantallas>
- Opciones de extraer-modulo.py: <--familias, --archivos-pantalla, --fuera>
```

Si el producto todavía no tiene fuente de verdad ni catálogo, el Proyecto funciona igual: el redactor pregunta y deja lo técnico para el área técnica.
