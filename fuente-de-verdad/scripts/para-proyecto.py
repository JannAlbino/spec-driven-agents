"""Copia la fuente consultable a la carpeta que se sube a un Proyecto de Claude, en archivos planos.

  python para-proyecto.py <consultable> <destino> [--con-negocio]

Nombre: fuente-<carpeta>-<archivo>.md (fuente-connect-1-resoluciones.md). Sin negocio por omisión:
el redactor de specs no lo necesita y estorba en la búsqueda del Proyecto.
"""
import os, sys, shutil
src, dst = sys.argv[1], sys.argv[2]
neg = '--con-negocio' in sys.argv
os.makedirs(dst, exist_ok=True)
n = tam = 0
for d, subs, fs in os.walk(src):
    subs.sort()
    rel = os.path.relpath(d, src).replace(os.sep, '/')
    for f in sorted(fs):
        if not f.endswith('.md') or f.startswith('_'):
            continue
        if not neg and (rel == 'negocio' or f.startswith('4-negocio')):
            continue
        carpeta = 'general' if rel == 'transversal' else rel.split('/')[-1]
        nombre = f'fuente-{carpeta}-{f}'
        shutil.copyfile(os.path.join(d, f), os.path.join(dst, nombre))
        n += 1; tam += os.path.getsize(os.path.join(d, f))
shutil.copyfile(os.path.join(src, '_version.md'), os.path.join(dst, 'fuente-version.md'))
print(f'{n} archivos, {tam:,} bytes')
