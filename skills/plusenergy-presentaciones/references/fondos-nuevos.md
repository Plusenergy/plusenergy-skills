# Crear fondos nuevos de la familia Plusenergy

Antes de crear uno, revisa si alguno de los once fondos de `assets/fondos/` sirve. Un fondo nuevo solo tiene sentido para un formato distinto (redes, vertical) o para una variante que el catálogo no cubre.

## 1. Con el generador (recomendado)

El generador está en `scripts/pe-fondos.js`. Es JavaScript sin dependencias: dada una receta, devuelve el fondo en SVG. La misma receta produce siempre el mismo fondo.

**Opción A: PNG directo con Playwright** (Node + Playwright con Chromium):

```bash
node scripts/render.js '<receta JSON>' salida.png
```

Si `require('playwright')` falla, ejecuta antes `export NODE_PATH=$(npm root -g)`.

**Opción B: SVG sin navegador** (solo Node), y conversión a PNG con lo que haya en el entorno:

```bash
node scripts/fondo-svg.js '<receta JSON>' salida.svg
rsvg-convert -w 1920 salida.svg -o salida.png
# o: inkscape salida.svg --export-type=png --export-filename=salida.png
```

No uses `cairosvg` para Anillo ni Estela, porque no aplica los desenfoques de la luz.

**Si no hay Node**, no generes fondos: usa uno del catálogo o el respaldo en CSS del `SKILL.md`, y avisa al usuario.

Después de generar, mira el PNG y comprueba que la zona de texto queda limpia.

### Opciones de la receta

| Clave | Valores | Efecto |
|---|---|---|
| `familia` | `"reticula"` · `"anillo"` · `"estela"` | Retícula = bkg_4/5/6; Anillo = bkg_3; Estela = bkg_1 |
| `tema` (retícula) | `"electrico"` · `"noche"` · `"claro"` | Navy→azul con brillo / navy profundo / blanco hielo |
| `esquina` (retícula) | `"br"` · `"tr"` · `"bl"` · `"tl"` | Origen de los arcos concéntricos |
| `constelacion`, `puntos` | `true/false`, número (≈55) | Nodos conectados (por defecto solo en eléctrico) |
| `anillo` | `{"cx":0.71,"cy":0.46,"r":0.205}` | Posición y radio del anillo (fracciones) |
| `espejo` | `true` | Voltea horizontalmente: luz/anillo a la izquierda, texto a la derecha |
| `semilla` | entero | Cambia la disposición aleatoria; misma receta = mismo fondo |
| `ancho`, `alto` | px (1920×1080 por defecto) | Otros formatos (p. ej. 1080×1350 para redes) |

Ejemplos:

- `{"familia":"reticula","tema":"claro","esquina":"tl","semilla":21}`
- `{"familia":"anillo","semilla":8,"anillo":{"cx":0.5,"cy":0.45,"r":0.2}}` (anillo centrado para una cifra)
- `{"familia":"estela","semilla":3,"espejo":true}`

Al entregar un fondo nuevo, indica siempre su receta para poder reproducirlo, y nómbralo `pe-fondo-NN-<familia>-<tema>.png`. Si el equipo quiere conservarlo, debe añadirse a `assets/fondos/` del repositorio y a la tabla del punto 5 del `SKILL.md`.

## 2. Reglas para que un fondo nuevo sea "de la familia"

- Solo colores de marca: navy `#0D1826`, `#224D8C`, `#1563FF`, cyan `#92FFFC` y sus mezclas; blanco hielo `#F5F7FB`/`#F1F4FB` en claros.
- Un único foco de luz o brillo por fondo, en una esquina o en el anillo; el resto oscuro y tranquilo.
- Retícula de 24 columnas (celda = ancho/24) con opacidad ≤ 6 %; arcos concéntricos desde una esquina.
- La zona de texto ocupa al menos el 55 % del lienzo y no tiene detalles brillantes.
- Nada de fotos de stock, paneles solares literales, rayos ni bombillas; nada de otros colores (verde, violeta) en los fondos.

## 3. Estilo fotográfico (como bkg_1 y bkg_3) con un generador de imágenes

Si el equipo crea fondos con una herramienta de IA de imagen, usa esta base y cambia solo el motivo:

> Abstract dark navy background (#0A1A45 to #00062E), glowing electric blue (#1563FF) and cyan (#92FFFC) light [streaks rising to the right | ring of light on the right third], subtle perspective grid floor with tiny glowing nodes, soft bloom, clean empty space on the left 50% for text, no text, no logos, 16:9, 4K.

Revisa que la mitad izquierda quede limpia.
