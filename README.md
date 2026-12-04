# Carel SRL — sitio web (carelsrl.com.ar)

Sitio estático (HTML + Tailwind compilado + JS) alojado en Hostinger. **Cada merge a `main` se publica solo** en `carelsrl.com.ar` (auto-deploy desde GitHub). No hay build en el servidor: lo que está en `main` es lo que se sirve.

## Estructura
| Ruta | Qué es |
|---|---|
| `index.html`, `categorias.html`, `contacto.html` | Páginas principales (editables a mano) |
| `productos.html`, `subcategorias.html` | Buscador/listados dinámicos (`noindex`) |
| `catalogo/`, `producto/` | **Generadas** (no editar a mano): categorías, subcategorías y productos |
| `data/productos.js` | **Generado** desde el export de WooCommerce |
| `assets/` | Logo, imágenes, `tailwind.css` (generado) y `assets/productos/` (fotos del catálogo) |
| `utils/enviar.php` | Formulario de contacto (envía a `info@carelsrl.com.ar`) |
| `tools/` | Scripts de generación (bloqueado en producción por `.htaccess`) |
| `sitemap.xml`, `llms.txt` | Generados por `tools/5-build_pages.py` |
| `google04be4ef715c66687.html` | Verificación de Search Console — **no borrar** |

## Actualizar el catálogo
1. Exportar productos de WooCommerce a `tools/productos.csv` y convertir: `python3 tools/1-convertir.py` (desde `tools/`).
2. `python3 tools/2-build_data.py tools/productos.json` → regenera `data/productos.js`.
3. Si hay imágenes nuevas (URL de WordPress), `python3 tools/3-descargar-imagenes.py` las baja a `assets/productos/`.
4. `python3 tools/5-build_pages.py` → regenera `catalogo/`, `producto/`, `sitemap.xml` y `llms.txt`.
5. `sh tools/4-build-css.sh` → regenera `assets/tailwind.css` (requiere Node).
6. Commit, PR y merge a `main`.

## Notas
- Cambios de clases Tailwind en cualquier HTML/JS requieren el paso 5.
- `.htaccess` fuerza HTTPS/sin `www`, redirige URLs viejas de WordPress y oculta `tools/`.
- `cotizador.carelsrl.com.ar` es otra app (Node.js) y no forma parte de este repositorio.
