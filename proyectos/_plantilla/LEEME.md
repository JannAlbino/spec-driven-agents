# Cómo dar de alta un proyecto nuevo

Los agentes no cambian de un producto a otro. Lo que cambia vive aquí, en `proyectos/<producto>/`.

1. Copia esta carpeta a `proyectos/<producto>/`.
2. **`proyecto.json`**: llena las rutas y quita lo que no aplique.
   - `formato_spec`: `canonica-1.1` si la spec sale del redactor (recomendado); otro nombre si el producto ya tiene su propio formato.
   - `mapa_formato`: para la spec canónica, deja `revisor-specs/formatos/spec-canonica-1.1.md`. Si es otro formato, copia `mapa-formato.md` de esta carpeta y llénalo.
   - `fuente_de_verdad`: los documentos que mandan sobre la spec, con su `prioridad` (1 manda sobre 2). Si no hay decisiones previas del dueño, quita `resoluciones` y el verificador de resoluciones no corre.
   - `ids`: las familias de IDs que usa el producto (expresiones regulares). El índice las busca en la fuente y en la spec.
   - `manifiesto.asignacion`: qué agente lee cada archivo de la spec. En la spec canónica casi siempre basta `por_omision`, porque una spec cabe en una unidad.
3. **`proveedores.md`**: el catálogo de servicios de terceros que ya decidió el área técnica (ver `proyectos/involve/proveedores.md` como ejemplo). Si aún no existe, crea uno vacío con la sección «Sin proveedor en el catálogo»: todo lo de proveedores se va a pendientes técnicos.
4. **Lineamientos propios del producto**: cada dueño de pieza agrega su sección 5.x en `lineamientos/0X-*.md` (stack, reglas de la plataforma). La parte genérica (sección 4) no se toca.
5. Prueba el alta:
   ```
   python revisor-specs/scripts/indice.py --proyecto proyectos/<producto>/proyecto.json --salida corridas/prueba
   python revisor-specs/scripts/manifiesto.py --proyecto proyectos/<producto>/proyecto.json --spec <ruta de la spec> --corrida corridas/prueba
   ```
