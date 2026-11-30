# Salida en PowerPoint (.pptx)

## Medidas

- Diapositiva de 13,333 × 7,5 in (16:9).
- Posiciones en pulgadas = px / 144; tamaños de letra en pt = px / 2. Todas las medidas del `SKILL.md` están en px sobre 1920 × 1080.
- El fondo va como imagen a sangre: primera forma de la diapositiva (o fondo de diapositiva), de (0, 0) a 1920 × 1080.
- Logos en PNG desde `assets/logos/` (1200 px de ancho). No uses los SVG en PowerPoint.

## Ayudas en Python

`scripts/pptx_plusenergy.py` (requiere `python-pptx`) ya aplica estas medidas. Trabaja en px, como el `SKILL.md`:

```python
import sys
sys.path.insert(0, "<carpeta de la skill>/scripts")
from pptx_plusenergy import (nueva_presentacion, diapositiva, texto, logo,
                             tarjeta, pie, OSCURO, CLARO, tema_de)

prs = nueva_presentacion()
s = diapositiva(prs, "bkg_5.png")            # fondo del catálogo
texto(s, "Título que afirma", 128, 128, 1664, 80, 64,
      familia="Mona Sans", peso=700, color=CLARO["titulo"], interlineado=1.1)
pie(s, 2, tema_de("bkg_5.png"), nota="Fuente: …")
prs.save("deck.pptx")
```

| Función | Qué hace |
|---|---|
| `diapositiva(prs, fondo)` | Diapositiva en blanco con el fondo a sangre |
| `texto(s, contenido, x, y, ancho, alto, tam, familia, peso, color, alinear, vertical, interlineado, espacio_despues, mayusculas, tracking_em)` | Caja sin márgenes; `contenido` puede ser una lista de párrafos |
| `logo(s, variante, x, y, ancho)` | `color`, `negativo`, `blanco`, `navy` o `isotipo` |
| `tarjeta(s, x, y, ancho, alto, tema)` | Superficie con radio de 16 px |
| `pie(s, numero, tema, nota)` | Logo de 176 px, nota y número de página a `bottom: 64px` |
| `tema_de(fondo)` | `"oscuro"` o `"claro"` según el catálogo |

`python3 scripts/pptx_plusenergy.py --demo ejemplo.pptx` genera un deck de muestra (portada, contenido, tres ideas y cierre) que sirve de punto de partida.

## Fuentes

PowerPoint no admite pesos numéricos. Las ayudas usan estos nombres, que corresponden a las fuentes instaladas en versión estática:

| Peso en la guía | Nombre en PowerPoint |
|---|---|
| Poppins 400 / 500 / 600 / 700 / 800 | `Poppins` / `Poppins Medium` / `Poppins SemiBold` / `Poppins` en negrita / `Poppins ExtraBold` |
| Mona Sans 600 / 700 / 800 | `Mona Sans SemiBold` / `Mona Sans` en negrita / `Mona Sans ExtraBold` |

Avisa siempre al usuario de que las dos familias deben estar instaladas en el equipo donde se abra el archivo, o incrustadas al guardar (en PowerPoint para Windows: Archivo > Opciones > Guardar > Incrustar fuentes). Si faltan, PowerPoint las sustituye y el diseño cambia.

- **Poppins**: los `.ttf` están en `assets/fuentes/`.
- **Mona Sans**: los archivos de `assets/fuentes/` son `.woff2` para web y no se instalan en Windows ni en Mac. Hay que descargarla de Google Fonts (fonts.google.com/specimen/Mona+Sans) o de github.com/github/mona-sans.

## Gráficos y tablas

- Para gráficos, mejor un gráfico nativo de PowerPoint (editable) con los colores del punto 6 del `SKILL.md`. Si no es posible, una imagen PNG a 2× con fondo transparente.
- Tablas dentro de una `tarjeta`, con las medidas del punto 6.

## Comprobación

Si el entorno tiene LibreOffice, convierte el .pptx a PDF o a imágenes y míralas antes de entregar (`soffice --headless --convert-to pdf deck.pptx`). Ten en cuenta que, si Mona Sans no está instalada en el entorno, la vista previa la sustituye por otra fuente aunque el archivo esté bien.
