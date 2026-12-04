#!/usr/bin/env python3
"""Descarga las imágenes de productos desde el WordPress actual a assets/productos/
y reescribe data/productos.js para que apunten a rutas locales.

Correr ANTES de dar de baja WordPress:   python3 tools/3-descargar-imagenes.py
"""
import os, re, sys, json, urllib.request

raiz = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
js = os.path.join(raiz, 'data', 'productos.js')
dest = os.path.join(raiz, 'assets', 'productos')
os.makedirs(dest, exist_ok=True)

texto = open(js, encoding='utf-8').read()
m = re.search(r'window\.CAREL_IMGS = (\[.*?\]);\n', texto, re.S)
urls = json.loads(m.group(1))

nuevas, fallos = [], []
for u in urls:
    if not u.startswith('http'):
        nuevas.append(u); continue
    nombre = os.path.basename(u.split('?')[0])
    ruta = os.path.join(dest, nombre)
    try:
        if not os.path.exists(ruta):
            req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=30) as r, open(ruta, 'wb') as f:
                f.write(r.read())
        nuevas.append('assets/productos/' + nombre)
    except Exception as e:
        fallos.append((u, e)); nuevas.append(u)

if fallos:
    print('NO se pudieron descargar:'); [print(' ', u, e) for u, e in fallos]
    print('No se modificó data/productos.js'); sys.exit(1)

texto = texto.replace(m.group(1), json.dumps(nuevas, ensure_ascii=False))
open(js, 'w', encoding='utf-8').write(texto)
print(f'OK: {len(nuevas)} imágenes en assets/productos/ y data/productos.js actualizado')
