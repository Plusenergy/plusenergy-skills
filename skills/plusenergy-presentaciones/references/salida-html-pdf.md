# Salida en HTML o PDF

## Estructura

Una `<section>` de 1920 × 1080 px por diapositiva, con `position: relative; overflow: hidden`. El fondo es el primer hijo de cada sección y ocupa todo el lienzo:

```html
<section class="slide" style="background:#F5F7FB">
  <img src="fondos/bkg_5.png" alt="" style="position:absolute;left:0;top:0;width:1920px;height:1080px;object-fit:cover">
  <!-- contenido con position:absolute y las coordenadas del SKILL.md -->
</section>
```

Pon también el color base del fondo en la sección (`#0D1826` en oscuros, `#F5F7FB` en claros), para que no se vea un hueco blanco mientras carga la imagen.

Copia junto al HTML las carpetas que uses de `assets/` (`fondos/`, `logos/`, `fuentes/`) y enlázalas con rutas relativas. Los logos van en SVG.

## Fuentes

No dependas de Google Fonts: en muchos entornos de trabajo está bloqueado. Declara las fuentes locales:

```css
@font-face { font-family: "Mona Sans"; font-weight: 200 900; font-stretch: 75% 125%;
  src: url("fuentes/MonaSans-latin.woff2") format("woff2");
  unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD; }
@font-face { font-family: "Mona Sans"; font-weight: 200 900; font-stretch: 75% 125%;
  src: url("fuentes/MonaSans-latin-ext.woff2") format("woff2");
  unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C0, U+2113, U+2C60-2C7F, U+A720-A7FF; }
@font-face { font-family: "Poppins"; font-weight: 400; src: url("fuentes/Poppins-Regular.ttf") format("truetype"); }
@font-face { font-family: "Poppins"; font-weight: 500; src: url("fuentes/Poppins-Medium.ttf") format("truetype"); }
@font-face { font-family: "Poppins"; font-weight: 600; src: url("fuentes/Poppins-SemiBold.ttf") format("truetype"); }
@font-face { font-family: "Poppins"; font-weight: 700; src: url("fuentes/Poppins-Bold.ttf") format("truetype"); }
@font-face { font-family: "Poppins"; font-weight: 800; src: url("fuentes/Poppins-ExtraBold.ttf") format("truetype"); }
```

Si el HTML se va a publicar en la web y Google Fonts sí está disponible, también sirve:
`https://fonts.googleapis.com/css2?family=Mona+Sans:wdth,wght@75..125,200..900&family=Poppins:wght@400;500;600;700;800&display=swap`

Los tokens de color, tipo y espaciado están listos en `assets/tokens/plusenergy-tokens.css`.

## Exportar

Con Playwright (Node o Python):

- **PNG por diapositiva**: viewport de 1920 × 1080 y captura de cada sección.
- **PDF**: `page.pdf({ width: "1920px", height: "1080px", printBackground: true })`, con `section { page-break-after: always; }` en el CSS. Espera a `document.fonts.ready` antes de exportar.

Sin Playwright, entrega el HTML y explica cómo pasarlo a PDF desde Chrome: Imprimir > Guardar como PDF, con márgenes en "Ninguno" y "Gráficos de fondo" activado.

Mira el resultado antes de entregar.
