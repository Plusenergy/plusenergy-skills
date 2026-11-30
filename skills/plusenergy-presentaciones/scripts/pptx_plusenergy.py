#!/usr/bin/env python3
"""Ayudas para crear presentaciones .pptx con la identidad Plusenergy (python-pptx).

Todas las coordenadas y tamaños van en px sobre el lienzo de 1920 × 1080,
igual que en SKILL.md. El script convierte a pulgadas (px / 144) y a puntos (px / 2).

Uso como librería:

    import sys
    sys.path.insert(0, "<carpeta de la skill>/scripts")
    from pptx_plusenergy import *

    prs = nueva_presentacion()
    s = diapositiva(prs, "bkg_3.png")
    logo(s, "negativo", 128, 112, 280)
    texto(s, "Título", 128, 560, 720, 320, 96, familia="Mona Sans", peso=800,
          color=OSCURO["titulo"], vertical="abajo", interlineado=1.02)
    prs.save("deck.pptx")

Prueba rápida (genera un deck de ejemplo de 4 diapositivas):

    python3 pptx_plusenergy.py --demo ejemplo.pptx

Requiere python-pptx (pip install python-pptx).
"""
from pathlib import Path
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Pt

SKILL_DIR = Path(__file__).resolve().parent.parent
FONDOS = SKILL_DIR / "assets" / "fondos"
LOGOS = SKILL_DIR / "assets" / "logos"

ANCHO, ALTO = 1920, 1080
MARGEN = 128
EMU_POR_PX = 6350  # 914400 EMU por pulgada / 144 px por pulgada

# Colores de texto por tema (SKILL.md, punto 4)
OSCURO = {"titulo": "FFFFFF", "cuerpo": "D9E2F0", "secundario": "B0BDD4", "acento": "92FFFC"}
CLARO = {"titulo": "0D1826", "cuerpo": "4F5F78", "secundario": "4F5F78", "acento": "1563FF"}

# Tema de cada fondo del catálogo (SKILL.md, punto 5)
TEMA_FONDO = {
    "bkg_1.png": "oscuro", "bkg_2.png": "claro", "bkg_3.png": "oscuro",
    "bkg_4.png": "oscuro", "bkg_5.png": "claro", "bkg_6.png": "oscuro",
    "pe-fondo-07-reticula-electrico.jpg": "oscuro",
    "pe-fondo-08-reticula-noche.jpg": "oscuro",
    "pe-fondo-09-reticula-claro.jpg": "claro",
    "pe-fondo-10-anillo-espejo.jpg": "oscuro",
    "pe-fondo-11-estela-espejo.jpg": "oscuro",
}

# (familia, peso) -> (nombre de fuente en PowerPoint, negrita).
# PowerPoint no admite pesos numéricos: los pesos intermedios son familias aparte
# cuando la fuente está instalada en versión estática.
FUENTES = {
    ("Poppins", 400): ("Poppins", False),
    ("Poppins", 500): ("Poppins Medium", False),
    ("Poppins", 600): ("Poppins SemiBold", False),
    ("Poppins", 700): ("Poppins", True),
    ("Poppins", 800): ("Poppins ExtraBold", False),
    ("Mona Sans", 600): ("Mona Sans SemiBold", False),
    ("Mona Sans", 700): ("Mona Sans", True),
    ("Mona Sans", 800): ("Mona Sans ExtraBold", False),
}

LOGO_ARCHIVO = {
    "color": "plusenergy-logo.png",
    "negativo": "plusenergy-logo-negativo.png",
    "blanco": "plusenergy-logo-blanco.png",
    "navy": "plusenergy-logo-navy.png",
    "isotipo": "plusenergy-isotipo.png",
}

_ALINEAR = {"izq": PP_ALIGN.LEFT, "centro": PP_ALIGN.CENTER, "der": PP_ALIGN.RIGHT}
_VERTICAL = {"arriba": MSO_ANCHOR.TOP, "medio": MSO_ANCHOR.MIDDLE, "abajo": MSO_ANCHOR.BOTTOM}


def px(valor):
    """Convierte px del lienzo 1920 × 1080 a unidades de PowerPoint."""
    return Emu(int(round(valor * EMU_POR_PX)))


def _color(hex_color):
    return RGBColor.from_string(hex_color.lstrip("#").upper())


def _ruta_fondo(fondo):
    ruta = Path(fondo)
    if not ruta.is_absolute() and not ruta.exists():
        ruta = FONDOS / fondo
    if not ruta.exists():
        raise FileNotFoundError(f"No encuentro el fondo {fondo} (buscado en {FONDOS})")
    return ruta


def tema_de(fondo):
    """'oscuro' o 'claro' según el catálogo; por defecto 'claro'."""
    return TEMA_FONDO.get(Path(fondo).name, "claro")


def nueva_presentacion():
    """Presentación vacía de 13,333 × 7,5 in (16:9)."""
    prs = Presentation()
    prs.slide_width = px(ANCHO)
    prs.slide_height = px(ALTO)
    return prs


def diapositiva(prs, fondo=None):
    """Añade una diapositiva en blanco con el fondo a sangre como primera forma.

    `fondo` puede ser un nombre del catálogo ("bkg_5.png") o una ruta a otra imagen.
    """
    s = prs.slides.add_slide(prs.slide_layouts[6])  # diseño en blanco
    if fondo:
        s.shapes.add_picture(str(_ruta_fondo(fondo)), 0, 0, px(ANCHO), px(ALTO))
    return s


def texto(s, contenido, x, y, ancho, alto, tam, familia="Poppins", peso=400,
          color="0D1826", alinear="izq", vertical="arriba", interlineado=None,
          espacio_despues=0, mayusculas=False, tracking_em=0.0):
    """Caja de texto sin márgenes internos. `contenido` puede ser str o lista de párrafos.

    tam: px (se convierte a pt = px / 2). tracking_em: espaciado entre letras en em
    (por ejemplo 0.12 para etiquetas, -0.02 para títulos de portada).
    """
    caja = s.shapes.add_textbox(px(x), px(y), px(ancho), px(alto))
    tf = caja.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = _VERTICAL[vertical]
    nombre, negrita = FUENTES.get((familia, peso), (familia, peso >= 700))
    parrafos = [contenido] if isinstance(contenido, str) else list(contenido)
    for i, linea in enumerate(parrafos):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = _ALINEAR[alinear]
        if interlineado:
            p.line_spacing = interlineado
        if espacio_despues and i < len(parrafos) - 1:
            p.space_after = Pt(espacio_despues / 2)
        run = p.add_run()
        run.text = linea.upper() if mayusculas else linea
        f = run.font
        f.name = nombre
        f.size = Pt(tam / 2)
        f.bold = negrita
        f.color.rgb = _color(color)
        if tracking_em:
            # spc va en centésimas de punto
            run._r.get_or_add_rPr().set("spc", str(int(round(tracking_em * tam / 2 * 100))))
    return caja


def logo(s, variante, x, y, ancho):
    """Logo en PNG. variante: color | negativo | blanco | navy | isotipo."""
    ruta = LOGOS / LOGO_ARCHIVO[variante]
    return s.shapes.add_picture(str(ruta), px(x), px(y), width=px(ancho))


def tarjeta(s, x, y, ancho, alto, tema="claro"):
    """Superficie con radio de 16 px y borde #EEF2F9 (claro) o relleno #1E2D45 (oscuro).
    No añade la sombra suave de la guía: si hace falta, se pone a mano en PowerPoint."""
    forma = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, px(x), px(y), px(ancho), px(alto))
    forma.adjustments[0] = 16 / min(ancho, alto)
    forma.shadow.inherit = False
    if tema == "claro":
        forma.fill.solid()
        forma.fill.fore_color.rgb = _color("FFFFFF")
        forma.line.color.rgb = _color("EEF2F9")
        forma.line.width = Pt(1)
    else:
        forma.fill.solid()
        forma.fill.fore_color.rgb = _color("1E2D45")
        forma.line.fill.background()
    forma.text_frame.text = ""
    return forma


def pie(s, numero, tema="claro", nota=None):
    """Fila de pie a bottom: 64 px: logo de 176 px, nota y número de página."""
    fila_y = ALTO - 64 - 24  # parte superior de la fila de 24 px
    alto_logo = 176 * 217 / 1200  # proporción de los PNG del logo
    logo(s, "color" if tema == "claro" else "negativo", MARGEN, fila_y + 12 - alto_logo / 2, 176)
    col = CLARO if tema == "claro" else OSCURO
    if nota:
        texto(s, nota, MARGEN + 176 + 48, fila_y - 4, 1100, 32, 24, peso=500,
              color=col["secundario"], vertical="medio")
    texto(s, str(numero), ANCHO - MARGEN - 200, fila_y - 4, 200, 32, 24, peso=500,
          color=col["secundario"], alinear="der", vertical="medio")


def _demo(salida):
    """Deck de ejemplo: portada, contenido, tres ideas y cierre."""
    prs = nueva_presentacion()

    # 1. Portada (Anillo): columna izquierda de 720 px, bloque anclado a bottom: 200
    s = diapositiva(prs, "bkg_3.png")
    logo(s, "negativo", 128, 112, 280)
    texto(s, "Informe trimestral", 128, 420, 720, 40, 24, peso=600,
          color=OSCURO["acento"], mayusculas=True, tracking_em=0.12)
    texto(s, "Así ahorramos energía en la planta Norte", 128, 470, 720, 330, 96,
          familia="Mona Sans", peso=800, color=OSCURO["titulo"], vertical="abajo",
          interlineado=1.02, tracking_em=-0.02)
    texto(s, "Resultados del piloto de eficiencia", 128, 832, 720, 48, 32,
          color=OSCURO["cuerpo"])
    texto(s, "[fecha] · [autor]", 128, 992, 720, 32, 24, color=OSCURO["secundario"])

    # 2. Contenido (texto + visual) sobre Retícula clara
    s = diapositiva(prs, "bkg_5.png")
    texto(s, "El consumo baja [__ %] tras la auditoría", 128, 128, 1664, 80, 64,
          familia="Mona Sans", peso=700, color=CLARO["titulo"], interlineado=1.1)
    texto(s, "Medimos tres meses antes y después de los cambios.", 128, 256, 920, 90, 32,
          color=CLARO["cuerpo"], interlineado=1.4)
    texto(s, ["• Iluminación LED en naves: [__ kWh] menos al mes",
              "• Compresores con variador: [__ %] de ahorro",
              "• Paradas nocturnas automatizadas"],
          128, 370, 920, 400, 28, color=CLARO["cuerpo"], interlineado=1.5, espacio_despues=16)
    tarjeta(s, 1112, 256, 680, 600)
    texto(s, "[Gráfico o imagen]", 1112, 256, 680, 600, 28, color=CLARO["secundario"],
          alinear="centro", vertical="medio")
    pie(s, 2, "claro", nota="Fuente: [__]")

    # 3. Tres ideas
    s = diapositiva(prs, "bkg_5.png")
    texto(s, "Tres palancas para el próximo trimestre", 128, 128, 1664, 80, 64,
          familia="Mona Sans", peso=700, color=CLARO["titulo"], interlineado=1.1)
    ancho_t = (1664 - 2 * 32) / 3
    ideas = [("01", "Medir", "Contadores por línea", "Datos por máquina cada 15 minutos."),
             ("02", "Ajustar", "Consignas por turno", "Cada turno con su perfil de carga."),
             ("03", "Mantener", "Alertas tempranas", "Aviso cuando el consumo se desvía.")]
    for i, (num, etiqueta, h3, cuerpo) in enumerate(ideas):
        x = 128 + i * (ancho_t + 32)
        tarjeta(s, x, 300, ancho_t, 580)
        texto(s, num, x + 48, 348, ancho_t - 96, 90, 72, familia="Mona Sans", peso=700,
              color=CLARO["acento"])
        texto(s, etiqueta, x + 48, 640, ancho_t - 96, 32, 24, peso=600,
              color=CLARO["acento"], mayusculas=True, tracking_em=0.12)
        texto(s, h3, x + 48, 680, ancho_t - 96, 48, 32, peso=600, color=CLARO["titulo"])
        texto(s, cuerpo, x + 48, 740, ancho_t - 96, 100, 26, color=CLARO["cuerpo"],
              interlineado=1.5)
    pie(s, 3, "claro")

    # 4. Cierre
    s = diapositiva(prs, "bkg_1.png")
    logo(s, "negativo", 128, 112, 280)
    texto(s, "Hablemos del siguiente paso", 128, 330, 920, 260, 112, familia="Mona Sans",
          peso=800, color=OSCURO["titulo"], vertical="abajo", interlineado=1.02,
          tracking_em=-0.02)
    texto(s, ["[correo@plusenergy]", "[web]"], 128, 620, 920, 100, 28,
          color=OSCURO["cuerpo"], interlineado=1.5)

    prs.save(salida)
    print(salida)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--demo":
        _demo(sys.argv[2])
    else:
        print(__doc__)
