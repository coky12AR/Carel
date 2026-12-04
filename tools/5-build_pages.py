#!/usr/bin/env python3
"""Genera las páginas estáticas indexables del catálogo (para SEO):
  catalogo/<cat>/index.html, catalogo/<cat>/<sub>/index.html, producto/<slug>-<id>/index.html
  + sitemap.xml y llms.txt.
Se corre después de 2-build_data.py (lee data/productos.js). Luego correr 4-build-css.sh.
"""
import json, os, re, shutil, unicodedata
from html import escape as e

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SITE = 'https://carelsrl.com.ar'
WA = '541134857763'
TEL = '+541146595506'

def slug(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

txt = open(os.path.join(RAIZ, 'data', 'productos.js'), encoding='utf-8').read()
IMGS = json.loads(re.search(r'window\.CAREL_IMGS = (\[.*?\]);\n', txt, re.S).group(1))
PRODS = json.loads(re.search(r'window\.CAREL_PRODUCTOS = (\[.*\]);', txt, re.S).group(1))
for p in PRODS:
    p['img'] = '/' + IMGS[p['i']].lstrip('/')
    p['url'] = f"/producto/{slug(p['n'])}-{p['id']}/"
    p['cs'] = slug(p['c']); p['us'] = slug(p['u']) if p.get('u') else ''

BLURB = {
 'Bulonería': 'Bulones hexagonales en grado 2, grado 5 y 8.8, bulones cabeza redonda cuello cuadrado, de rueda, moleteados y prisioneros. Medidas métricas y en pulgadas, en acabados zincado, dicromatado y natural, para estructuras, maquinaria, carrocerías y mantenimiento industrial.',
 'Tuercas': 'Tuercas hexagonales standard, pesadas, torneadas e inoxidables, además de autofrenantes, ciegas, castillo, flange y contratuercas. Para unir con bulones y varillas roscadas en aplicaciones donde la vibración o la carga exigen una fijación confiable.',
 'Tornillos': 'Tornillos allen (cabeza cilíndrica, botón, fresada y sin cabeza), autoperforantes, fix para madera, parker, tanque, Phillips e inoxidables. Una línea amplia para fijar chapa, madera, metal y plásticos.',
 'Arandelas': 'Arandelas planas, grower, cónicas, biseladas y estrella. Reparten la carga y evitan el aflojamiento de la unión abulonada.',
 'Tirafondos': 'Tirafondos de cabeza hexagonal para fijar en madera y estructuras livianas, en distintas medidas y largos.',
 'Varillas roscadas': 'Varillas roscadas en distintas medidas y largos, para anclajes, suspensiones, instalaciones y uniones con tuercas y arandelas.',
 'Remaches': 'Remaches para unión permanente de chapas y perfiles. Consultá medidas y disponibilidad.',
 'Tarugos': 'Tarugos para fijación en mampostería y hormigón. Consultá medidas y disponibilidad.',
 'Clavos': 'Clavos Punta París en distintas medidas, para carpintería y construcción.',
 'Ganchos J': 'Ganchos J para techo y para alambrados, en distintas medidas.',
 'Precintos': 'Precintos de nylon para agrupar y asegurar cables y cañerías.',
 'Alemites': 'Alemites (graseras) para lubricación de maquinaria y vehículos. Consultá medidas y roscas.',
}

# ---- piezas comunes tomadas de index.html para mantener el mismo diseño ----
idx = open(os.path.join(RAIZ, 'index.html'), encoding='utf-8').read()
def absurl(h):
    h = h.replace('href="index.html"', 'href="/"').replace('href="categorias.html', 'href="/categorias.html')
    h = h.replace('href="contacto.html', 'href="/contacto.html').replace('src="assets/', 'src="/assets/')
    return h
HEADER = absurl(re.search(r'<header.*?</header>', idx, re.S).group(0))
HEADER = HEADER.replace('text-primary font-semibold transition-colors" href="/"', 'hover:text-primary transition-colors" href="/"')
HEADER = re.sub(r'class="hover:text-primary transition-colors" href="/categorias.html"', 'class="text-primary font-semibold transition-colors" href="/categorias.html"', HEADER)
FOOTER = absurl(re.search(r'<footer.*?</footer>', idx, re.S).group(0))
WAFLOAT = re.search(r'<!-- Botón WhatsApp Flotante -->\s*<a.*?</a>', idx, re.S).group(0)
SEARCH_JS = "<script>document.getElementById('header-search').addEventListener('keydown',function(e){if(e.key==='Enter'&&e.target.value.trim())location.href='/productos.html?q='+encodeURIComponent(e.target.value.trim());});</script>"

def ld(o):
    return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False).replace('</', '<\\/') + '</script>'

def wa(msg):
    from urllib.parse import quote
    return f'https://wa.me/{WA}?text={quote(msg)}'

def page(title, desc, path, body, schema=(), img=None, noindex=False):
    url = SITE + path
    return f'''<!DOCTYPE html>
<html class="scroll-smooth" lang="es">
<head>
  <meta charset="utf-8">
  <meta content="width=device-width, initial-scale=1.0" name="viewport">
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc, True)}">
  <link rel="icon" type="image/png" href="/assets/logo.png">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Carel SRL">
  <meta property="og:title" content="{e(title, True)}">
  <meta property="og:description" content="{e(desc, True)}">
  <meta property="og:image" content="{SITE}{img or '/assets/hero.png'}">
  <meta property="og:locale" content="es_AR">
  <link href="https://fonts.googleapis.com" rel="preconnect">
  <link crossorigin="" href="https://fonts.gstatic.com" rel="preconnect">
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=swap" rel="stylesheet">
  <link href="/assets/tailwind.css" rel="stylesheet">
  {''.join(ld(s) for s in schema)}
</head>
<body class="bg-white text-slate-800 font-sans antialiased selection:bg-slate-200">
  {HEADER}
  <main>
{body}
  </main>
  {FOOTER}
  {WAFLOAT}
  {SEARCH_JS}
</body>
</html>
'''

def crumbs(items):
    """items: [(nombre, ruta)]; el último es la página actual."""
    vis = ' <span class="mx-1 text-slate-300">/</span> '.join(
        f'<a class="hover:text-primary" href="{u}">{e(n)}</a>' if i < len(items) - 1 else f'<span class="text-slate-700">{e(n)}</span>'
        for i, (n, u) in enumerate(items))
    nav = f'<nav aria-label="Migas de pan" class="text-xs text-slate-500 mb-4">{vis}</nav>'
    sch = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u} for i, (n, u) in enumerate(items)]}
    return nav, sch

def lista(items):
    # Móvil: cada fila es una tarjeta (nombre arriba, datos abajo). Escritorio: tabla.
    filas = ''.join(
        f'<tr class="flex flex-wrap items-baseline gap-x-4 gap-y-1 py-3 border-t border-slate-100 sm:table-row sm:py-0 hover:bg-slate-50">'
        f'<td class="w-full sm:w-auto sm:table-cell sm:py-2 sm:pr-4"><a class="text-primary font-medium hover:underline break-words" href="{p["url"]}">{e(p["n"])}</a></td>'
        f'<td class="font-mono text-xs text-slate-500 sm:table-cell sm:py-2 sm:pr-4">{e(p.get("s", ""))}</td>'
        f'<td class="text-xs text-slate-600 sm:table-cell sm:py-2 sm:pr-4">{e(p.get("a", ""))}</td>'
        f'<td class="text-xs text-slate-600 sm:table-cell sm:py-2">{e(p.get("g", ""))}</td></tr>' for p in items)
    return ('<table class="block sm:table w-full text-sm text-left"><thead class="hidden sm:table-header-group"><tr class="text-xs uppercase tracking-wide text-slate-500">'
            '<th class="pb-2 pr-4">Producto</th><th class="pb-2 pr-4">Código</th><th class="pb-2 pr-4">Acabado</th><th class="pb-2">Grado</th></tr></thead>'
            f'<tbody class="block sm:table-row-group">{filas}</tbody></table>')

def cta(texto):
    return (f'<a class="inline-flex items-center gap-2 px-6 py-3 rounded-lg bg-primary text-white text-sm font-semibold hover:bg-slate-800 transition-colors" '
            f'href="{wa(texto)}" rel="noopener noreferrer" target="_blank"><span class="material-symbols-outlined text-[20px]">chat</span><span>Consultar por WhatsApp</span></a>')

def tarjetas(rows):
    return '<div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-4 mb-10">' + ''.join(
        f'<a class="block p-4 rounded-xl border border-border-subtle hover:border-slate-400 transition-colors" href="{u}">'
        f'<span class="block font-semibold text-primary">{e(n)}</span><span class="block text-xs text-slate-500 mt-1">{c} {'artículo' if c == 1 else 'artículos'}</span></a>'
        for n, u, c in rows) + '</div>'

SHELL = '<section class="max-w-7xl mx-auto px-6 py-10">{}</section>'
def write(path, html):
    d = os.path.join(RAIZ, path.strip('/'))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(html)

for d in ('catalogo', 'producto'):
    shutil.rmtree(os.path.join(RAIZ, d), ignore_errors=True)

urls = ['/', '/categorias.html', '/contacto.html']
cats = {}
for p in PRODS:
    cats.setdefault(p['c'], []).append(p)

for cat, items in sorted(cats.items(), key=lambda kv: -len(kv[1])):
    cs = slug(cat); cpath = f'/catalogo/{cs}/'
    subs = {}
    for p in items:
        if p['u']: subs.setdefault(p['u'], []).append(p)
    nav, bc = crumbs([('Inicio', '/'), ('Catálogo', '/categorias.html'), (cat, cpath)])
    body = f'<h1 class="text-3xl sm:text-4xl font-extrabold tracking-tight text-primary mb-3">{e(cat)} — venta mayorista</h1>' \
           f'<p class="text-slate-600 max-w-3xl mb-6">{e(BLURB[cat])}</p><div class="mb-8">{cta(f"Hola Carel SRL, quiero consultar por {cat}")}</div>'
    if subs:
        rows = [(n, f'{cpath}{slug(n)}/', len(v)) for n, v in sorted(subs.items(), key=lambda kv: -len(kv[1]))]
        body += '<h2 class="text-xl font-bold text-primary mb-4">Tipos de ' + e(cat.lower()) + '</h2>' + tarjetas(rows)
        sin = [p for p in items if not p['u']]
        if sin: body += '<h2 class="text-xl font-bold text-primary mb-4">Otros artículos</h2>' + lista(sin)
    else:
        body += f'<h2 class="text-xl font-bold text-primary mb-4">{len(items)} artículos</h2>' + lista(items)
    write(cpath, page(f'{cat}: catálogo mayorista | Carel SRL', f'{cat} en venta mayorista: {len(items)} artículos. {BLURB[cat][:110].rsplit(" ", 1)[0]}… Consultá disponibilidad con Carel SRL.',
                      cpath, SHELL.format(nav + body), [bc], items[0]['img']))
    urls.append(cpath)
    for sub, sitems in subs.items():
        spath = f'{cpath}{slug(sub)}/'
        nav, bc = crumbs([('Inicio', '/'), ('Catálogo', '/categorias.html'), (cat, cpath), (sub, spath)])
        body = f'<h1 class="text-3xl sm:text-4xl font-extrabold tracking-tight text-primary mb-3">{e(sub)}</h1>' \
               f'<p class="text-slate-600 max-w-3xl mb-6">{len(sitems)} artículos de la línea {e(cat.lower())}. Venta mayorista, por bulto cerrado. Consultá disponibilidad y precios por WhatsApp o desde el formulario de contacto.</p>' \
               f'<div class="mb-8">{cta(f"Hola Carel SRL, quiero consultar por {sub}")}</div>' + lista(sitems)
        write(spath, page(f'{sub} | {cat} | Carel SRL', f'{sub}: {len(sitems)} artículos en venta mayorista. Consultá medidas, acabados y disponibilidad con Carel SRL.',
                          spath, SHELL.format(nav + body), [bc], sitems[0]['img']))
        urls.append(spath)

for cat, items in cats.items():
    for k, p in enumerate(items):
        group = [q for q in items if q['u'] == p['u']]
        if len(group) < 4: group = items
        j = group.index(p); rel = (group[max(0, j - 3):j] + group[j + 1:j + 4])[:6]
        cpath = f'/catalogo/{p["cs"]}/'
        trail = [('Inicio', '/'), ('Catálogo', '/categorias.html'), (p['c'], cpath)]
        if p['u']: trail.append((p['u'], f'{cpath}{p["us"]}/'))
        trail.append((p['n'], p['url']))
        nav, bc = crumbs(trail)
        det = [('Categoría', p['c']), ('Tipo', p['u']), ('Código', p.get('s', '')), ('Acabado', p.get('a', '')), ('Grado / calidad', p.get('g', ''))]
        det = ''.join(f'<tr class="border-t border-slate-100"><th class="py-2 pr-6 text-left text-xs font-semibold text-slate-500">{k_}</th><td class="py-2 text-sm">{e(v)}</td></tr>' for k_, v in det if v)
        desc = p.get('d') or f'{p["n"]}. {p["u"] or p["c"]}. Venta mayorista por bulto cerrado: consultá disponibilidad, medidas y precio.'
        body = f'''{nav}<div class="grid md:grid-cols-2 gap-10">
<div class="rounded-xl bg-slate-50 border border-border-subtle p-6 flex items-center justify-center"><img alt="{e(p["n"], True)}" class="max-h-80 w-auto object-contain" src="{p["img"]}"></div>
<div><h1 class="text-2xl sm:text-3xl font-extrabold tracking-tight text-primary mb-4">{e(p["n"])}</h1>
<table class="mb-6"><tbody>{det}</tbody></table>
<div class="flex flex-wrap gap-3">{cta(f"Hola Carel SRL, quiero consultar por {p['n']}" + (f" (cód. {p['s']})" if p.get('s') else ''))}
<a class="inline-flex items-center gap-2 px-6 py-3 rounded-lg border border-slate-300 text-slate-700 text-sm font-semibold hover:bg-slate-50" href="/contacto.html#formulario-contacto">Pedir presupuesto</a></div></div></div>
<div class="mt-10 max-w-3xl"><h2 class="text-lg font-bold text-primary mb-2">Descripción</h2><p class="text-slate-600 text-sm leading-relaxed">{e(desc)}</p></div>
{'<div class="mt-10"><h2 class="text-lg font-bold text-primary mb-3">Productos relacionados</h2>' + lista(rel) + '</div>' if rel else ''}'''
        prod = {'@context': 'https://schema.org', '@type': 'Product', 'name': p['n'], 'description': desc[:500],
                'image': SITE + p['img'], 'category': ' > '.join(x for x in (p['c'], p['u']) if x), 'url': SITE + p['url']}
        if p.get('s'): prod['sku'] = p['s']
        title = f'{p["n"]} | {p["c"]} | Carel SRL'
        write(p['url'], page(title if len(title) <= 70 else f'{p["n"]} | Carel SRL',
                             f'{p["n"]}: venta mayorista por bulto cerrado. Consultá disponibilidad, medidas y precio con Carel SRL.',
                             p['url'], SHELL.format(body), [bc, prod], p['img']))
        urls.append(p['url'])

with open(os.path.join(RAIZ, 'sitemap.xml'), 'w', encoding='utf-8') as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    f.writelines(f'  <url><loc>{SITE}{u}</loc></url>\n' for u in urls)
    f.write('</urlset>\n')

lines = ['# Carel SRL', '',
 '> Distribuidora mayorista de bulonería, tornillos, tuercas, arandelas, varillas roscadas y fijaciones industriales en Argentina. 45 años abasteciendo a la industria nacional. Distribuidor oficial de Fischer y Línea PY.', '',
 '- Dirección: Ombú 270, B1753AYF Villa Luzuriaga, Provincia de Buenos Aires, Argentina',
 f'- Teléfono: {TEL} · WhatsApp: +{WA} · Email: info@carelsrl.com.ar',
 '- Venta mayorista (bulto cerrado), envíos a todo el país', '', '## Catálogo']
lines += [f'- [{c} ({len(v)} artículos)]({SITE}/catalogo/{slug(c)}/)' for c, v in sorted(cats.items(), key=lambda kv: -len(kv[1]))]
lines += ['', '## Páginas', f'- [Inicio]({SITE}/)', f'- [Catálogo]({SITE}/categorias.html)', f'- [Contacto y presupuestos]({SITE}/contacto.html)', '']
open(os.path.join(RAIZ, 'llms.txt'), 'w', encoding='utf-8').write('\n'.join(lines))
print(len(urls), 'URLs;', len(PRODS), 'productos')
