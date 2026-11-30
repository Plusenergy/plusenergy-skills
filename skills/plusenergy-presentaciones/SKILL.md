---
name: plusenergy-presentaciones
description: Diseña presentaciones con la identidad de marca de Plusenergy (fondos, logo, tipografía, colores y layouts 16:9) y crea fondos nuevos de la misma familia. Úsala para cualquier deck, diapositiva, pitch o informe en formato de presentación de Plusenergy, ya sea en PowerPoint (.pptx), PDF, HTML, Google Slides o el tipo de presentación propio del entorno.
license: Propietaria. Uso interno de Plusenergy (ver LICENSE.txt en la raíz del repositorio)
metadata:
  author: Plusenergy
  version: "1.0.0"
---

# Presentaciones Plusenergy

Esta skill convierte cualquier contenido en un deck con la identidad nueva de Plusenergy: qué fondo va en cada tipo de diapositiva, dónde va el texto sobre cada fondo, la escala tipográfica, el logo y cómo crear fondos nuevos de la misma familia. Para colores, componentes de interfaz y tono de voz completos, la referencia es la skill `plusenergy-design` (marca web y móvil) si está instalada; aquí está todo lo necesario para slides.

## 1. Archivos de marca (incluidos en esta skill)

Todos los archivos están dentro de la carpeta de esta skill. Las rutas son relativas a ella. Copia a tu carpeta de trabajo solo los que vayas a usar.

| Ruta | Contenido |
|---|---|
| `assets/fondos/bkg_1.png` … `bkg_6.png` | Fondos originales (1672×941 o 1280×720, 16:9) |
| `assets/fondos/pe-fondo-07…11-*.jpg` | Fondos generados con la receta (1920×1080) |
| `assets/logos/plusenergy-logo.svg` / `.png` | Logo a color (texto #252525) para fondos claros |
| `assets/logos/plusenergy-logo-negativo.svg` / `.png` | Anillo degradado + texto blanco, para fondos oscuros |
| `assets/logos/plusenergy-logo-blanco.svg` / `.png` | Todo blanco, sobre azul sólido o degradado |
| `assets/logos/plusenergy-logo-navy.*`, `plusenergy-isotipo.*` | Monocromo navy / solo el anillo |
| `assets/fuentes/Poppins-*.ttf` | Poppins para instalar o incrustar (licencia OFL incluida) |
| `assets/fuentes/MonaSans-*.woff2` | Mona Sans para HTML/PDF (formato web, no se instala en el sistema) |
| `assets/tokens/plusenergy-tokens.css` / `.json` | Tokens de color, tipo y espaciado |
| `scripts/` | Generador de fondos y ayudas para .pptx (ver punto 8) |

Los logos en PNG miden 1200 px de ancho (isotipo, 256 px). Úsalos donde no se admita SVG, como PowerPoint o Google Slides.

**Si no encuentras los archivos** (por ejemplo, solo se cargó el `SKILL.md`), pide al usuario la carpeta completa de la skill o que adjunte los fondos y el logo. Mientras tanto usa los fondos de respaldo en CSS (punto 7). Nunca redibujes ni aproximes el logo con texto o formas: sin archivo de logo, deja su hueco y avisa.

## 2. Lienzo y retícula

- **1920 × 1080 px** (16:9). En PowerPoint: 13,333 × 7,5 in. Conversión: `in = px / 144`, `pt = px / 2`.
- **Márgenes: 128 px** en los cuatro lados (área útil 1664 × 824). Con pie de página, el contenido termina en y = 920.
- **Pie de página**: una sola fila de 24 px fijada a `bottom: 64px` → logo pequeño a la izquierda, fuente/nota al centro-izquierda, número de página a la derecha.
- Retícula de 12 columnas dentro de los márgenes, medianil de 32 px. Los títulos de las diapositivas de contenido siempre arrancan en la misma posición (arriba a la izquierda, y = 128) para que no "salten" al pasar de una a otra.

## 3. Tipografía en slides

Familias: **Mona Sans** (titulares, cifras) y **Poppins** (todo lo demás). Nada por debajo de 24 px.

| Rol | Familia | Tamaño px (pt) | Peso | Interlineado / tracking |
|---|---|---|---|---|
| Título de portada | Mona Sans | 112 (56) | 800 | 1.02 / -0.02em |
| Título de diapositiva | Mona Sans | 64 (32) | 700 | 1.1 / -0.01em |
| Cifra destacada (KPI) | Mona Sans | 160 (80) | 800 | 1.0 / -0.03em |
| Subtítulo / entradilla | Poppins | 32 (16) | 400 | 1.4 |
| Título de bloque (h3) | Poppins | 32 (16) | 600 | 1.3 |
| Cuerpo | Poppins | 28 (14) | 400 | 1.5 |
| Etiqueta / eyebrow | Poppins | 24 (12) | 600 | MAYÚSCULAS, +0.12em |
| Pie, fuente, nº de página | Poppins | 24 (12) | 500 | — |

Una idea por diapositiva. Máximo ~40 palabras de cuerpo por slide; si hay más, divide. Para énfasis usa peso o color, no otro tamaño.

## 4. Color sobre fondo oscuro y claro

| Elemento | Sobre fondo oscuro | Sobre fondo claro |
|---|---|---|
| Título | `#FFFFFF` | `#0D1826` |
| Cuerpo | `#D9E2F0` | `#4F5F78` |
| Secundario, pie, etiquetas | `#B0BDD4` | `#4F5F78` |
| Acento de texto (eyebrow, palabra clave, cifra) | `#92FFFC` cyan | `#1563FF` |
| Superficies (tarjetas) | `#0D1826` al 60 % o `#1E2D45` | `#FFFFFF` con borde `#EEF2F9`, radio 16 px, sombra `0 4px 16px rgba(21,99,255,0.10)` |
| Positivo / negativo en cifras | `#10B981` / `#F97316` | `#065F46` / `#B91C1C` |

Reglas: el cyan `#92FFFC` nunca sobre fondo claro (1,2:1). `#7A8BAA` no se usa para texto en slides. Sobre la zona azul brillante de Constelación (abajo a la derecha) todo el texto va en blanco.

## 5. Catálogo de fondos

Todos están en `assets/fondos/`. La zona de texto está en fracciones del lienzo (x, y, ancho, alto) e incluye ya los márgenes. Fuera de ella no va texto.

| Archivo | Nombre | Tema | Zona de texto | Usos | Logo |
|---|---|---|---|---|---|
| `bkg_1.png` | Estela | oscuro | (0.067, 0.10, 0.50, 0.56): mitad izquierda, dos tercios superiores | Portada, cierre, separador | negativo |
| `bkg_2.png` | Bruma | claro | (0.067, 0.10, 0.53, 0.45): arriba a la izquierda; nada en el tercio inferior | Portada clara, agenda, una idea con poco texto | color |
| `bkg_3.png` | Anillo | oscuro | (0.067, 0.12, 0.38, 0.76): columna izquierda. **Hueco del anillo**: centro (0.704, 0.489), radio útil 0.15 × ancho (≈ 288 px a 1920) | Portada principal, cifra estrella dentro del anillo, frase clave, cierre | negativo |
| `bkg_4.png` | Constelación | oscuro (navy → azul) | Toda el área útil | Separadores de sección, agenda, citas | negativo |
| `bkg_5.png` | Retícula clara | claro | Toda el área útil | **Por defecto para contenido**: texto, datos, tablas, gráficos | color |
| `bkg_6.png` | Retícula noche | oscuro | Toda el área útil | Contenido sobre oscuro, datos, producto/app | negativo |
| `pe-fondo-07-reticula-electrico.jpg` | Retícula eléctrica | oscuro | Toda | Variante de separador (arcos desde arriba) | negativo |
| `pe-fondo-08-reticula-noche.jpg` | Noche con nodos | oscuro | Toda | Contenido oscuro con más textura | negativo |
| `pe-fondo-09-reticula-claro.jpg` | Retícula clara izquierda | claro | Toda | Alternar con `bkg_5` dentro de una sección larga | color |
| `pe-fondo-10-anillo-espejo.jpg` | Anillo izquierdo | oscuro | (0.55, 0.12, 0.383, 0.76): columna derecha. Hueco del anillo: centro (0.29, 0.46), radio útil 0.155 | Como Anillo, con texto a la derecha | negativo |
| `pe-fondo-11-estela-espejo.jpg` | Estela izquierda | oscuro | (0.433, 0.10, 0.50, 0.56): arriba a la derecha | Como Estela, texto a la derecha | negativo |

Los originales 1, 2 y 3 son imágenes fotográficas de luz: úsalos para los momentos fuertes (portada, cifra estrella, cierre), cada uno una vez por deck como máximo (la portada y el cierre pueden compartir fondo). Los de retícula son el fondo de trabajo.

## 6. Tipos de diapositiva

Coordenadas en px sobre 1920×1080. "Pie" = fila del punto 2.

**Portada** — `bkg_3` (o `bkg_1` si el título es largo).
Logo negativo de 280 px de ancho en (128, 112). Bloque de texto anclado abajo (`bottom: 200px`, crece hacia arriba, nunca por encima de y = 300): eyebrow cyan (cliente, tipo de documento), título, y subtítulo 32 px `#D9E2F0` a 32 px del título. Con Anillo la columna mide 720 px: título a **96 px**, máx. 3 líneas (~40 caracteres); con Estela mide 920 px y admite 112 px. Si el título no cabe en 3 líneas, acórtalo o cambia a Estela. Fecha y autor en 24 px `#B0BDD4` a `bottom: 64px`. Nada dentro del anillo en la portada.

**Agenda** — `bkg_4` o `bkg_2`.
Título 64 px arriba. Lista de 3–6 puntos en 1 o 2 columnas: número `01` en Mona Sans 700 48 px (cyan en oscuro, `#1563FF` en claro) y texto 32 px. La numeración es correcta aquí porque la agenda es una secuencia.

**Separador de sección** — `bkg_4` o `pe-fondo-07`.
Número de sección Mona Sans 800 200 px cyan, alineado abajo a la izquierda (baseline y ≈ 760); debajo, nombre de la sección en 88 px blanco; una línea de contexto 32 px `#D9E2F0`. Nada más.

**Contenido (texto + visual)** — `bkg_5`.
Título 64 px `#0D1826` en (128, 128). Debajo, a 48 px, rejilla 7/5: texto a la izquierda (entradilla 32 px + 2–4 puntos de 28 px), imagen, diagrama o tarjeta a la derecha (radio 16 px). Pie con logo a color de 176 px.

**Tres ideas** — `bkg_5`.
Título arriba; tres tarjetas blancas iguales (flex 1, gap 32, padding 48, radio 16, borde `#EEF2F9`, sombra md) que ocupan el alto disponible, de y ≈ 300 hasta el pie (y = 880), con `justify-content: space-between`: arriba un número o icono grande (Mona Sans 700 72 px `#1563FF`), abajo etiqueta 24 px `#1563FF`, h3 32 px 600 `#0D1826` y cuerpo 26–28 px `#4F5F78`. Así la diapositiva no queda medio vacía. Mismo largo de texto en las tres; si una se alarga, recorta en las tres.

**Cifras (2–4 KPI)** — `bkg_5` (claro) o `bkg_6` (oscuro).
Fila de tarjetas métricas: etiqueta 24 px mayúsculas, valor Mona Sans 800 con unidad Poppins 500 40 px pegada, variación 26 px con flecha ↑/↓ (cambio favorable `#065F46` / desfavorable `#B91C1C` en claro; `#10B981` / `#F97316` en oscuro) y comparación ("vs. mes anterior"). Valores con cifras tabulares. La cifra y su unidad nunca se separan (`white-space: nowrap`). Tamaño del valor según la tarjeta más larga: con 3 tarjetas, 120 px hasta 5 caracteres y 96 px para 6–7 (`96.400 €`); con 2 tarjetas, 160 px; con 4, 96 px. Todas las tarjetas usan el mismo tamaño. El verde/naranja indica si el cambio es bueno o malo, no si sube o baja (menos consumo es bueno).

**Cifra estrella** — `bkg_3` (o `pe-fondo-10`).
Columna izquierda: eyebrow cyan + título 64 px + explicación 28 px (máx. 3 líneas). Dentro del anillo, centrado en (1352, 528): la cifra en Mona Sans 800 160 px blanco, ancho máx. 520 px (≤ 5 caracteres a ese tamaño; si es más larga, baja a 120 px), y debajo la unidad/etiqueta 28 px `#B0BDD4`.

**Gráfico** — `bkg_5`.
Título que diga la conclusión ("El consumo cae un 18 % tras la auditoría"), no el tema. Área del gráfico 1664 × 600. Serie protagonista en `#1563FF`, el resto en `#B0BDD4`; si hacen falta varias series: `#1563FF`, `#224D8C`, `#8B5CF6`, `#059669`, `#F97316` (por este orden, la naranja siempre con etiqueta directa). Rejilla `#EEF2F9`, ejes y etiquetas Poppins 24 px `#4F5F78`. Sin 3D, sin sombras, etiquetas directas mejor que leyenda. En oscuro (`bkg_6`): protagonista `#92FFFC`, resto `#4F5F78`, rejilla `rgba(255,255,255,0.08)`, texto `#B0BDD4`.

**Tabla** — `bkg_5`.
Tabla dentro de una tarjeta blanca. Cabecera 24 px 600 mayúsculas `#4F5F78` sobre `#EEF2F9`; filas 26 px `#0D1826`, alto ≈ 64 px, separadores `#EEF2F9`; números alineados a la derecha. Máx. 7 filas × 5 columnas; más, a anexo.

**Cita o frase clave** — `bkg_1` o `bkg_4`.
Frase en Mona Sans 600 64 px blanco, máx. 3 líneas, dentro de la zona de texto; atribución 26 px cyan.

**Cierre** — `bkg_3`, `bkg_1` o el mismo de portada.
Mensaje final o llamada a la acción en 112 px, datos de contacto 28 px `#D9E2F0` (correo y web como texto), logo negativo 280 px.

**Ritmo recomendado** (deck de 10–14): Portada (oscuro) → Agenda → [Separador → 2–4 contenido claro] × secciones → Cifra estrella → Cierre (oscuro). Dentro de una sección todas las de contenido comparten fondo. Como máximo una diapositiva oscura de impacto por cada cuatro de contenido.

### Logo en las slides
- Portada y cierre: negativo, 280 px de ancho, en (128, 112).
- Interiores: 176 px de ancho en el pie, a la izquierda (color en claros, negativo en oscuros). No pongas logo en separadores ni en la cifra estrella.
- Área de respeto: la mitad de la altura del anillo alrededor de todo el logo. Mínimo 140 px de ancho; por debajo usa el isotipo (≥ 40 px).
- Nunca sobre la luz de Estela ni dentro/encima del Anillo; nunca recoloreado, estirado, con sombra o rotado.

## 7. Fondos nuevos y respaldo

Para crear un fondo nuevo de la familia (generador con receta, reglas de estilo y prompt para generadores de imagen), lee `references/fondos-nuevos.md`.

**Respaldo en CSS**, solo si no tienes los archivos de fondo:
- Oscuro: `background: radial-gradient(60% 80% at 80% 15%, rgba(62,134,184,.35), transparent 60%), linear-gradient(135deg, #0D1826 0%, #1B3D6E 45%, #1563FF 100%);`
- Noche: `linear-gradient(170deg, #0D1826 0%, #17325A 55%, #214B8A 100%)`
- Claro: `radial-gradient(50% 70% at 100% 0%, #C9DAFE, transparent 70%), linear-gradient(180deg, #FFFFFF 0%, #F1F4FB 100%)`
- Retícula encima: `background-image: linear-gradient(rgba(255,255,255,.05) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,.05) 1px, transparent 1px); background-size: 80px 80px;` (en claro, `rgba(21,99,255,.035)`).

## 8. Según el entorno y el formato de salida

Elige el formato en este orden:
1. Si el usuario pide un formato concreto, usa ese.
2. Si el entorno tiene un tipo de presentación propio (por ejemplo, el tipo Slides de los artifacts de Claude), úsalo.
3. Si no, entrega un archivo .pptx.

Después lee solo la guía del formato elegido:

| Formato | Guía |
|---|---|
| PowerPoint (.pptx) | `references/salida-pptx.md` (con ayudas en `scripts/pptx_plusenergy.py`) |
| HTML o PDF | `references/salida-html-pdf.md` |
| Tipo Slides de Claude | `references/salida-claude-slides.md` |
| Google Slides | Poppins está en el menú de fuentes; Mona Sans también si aparece, si no usa Poppins 700/800 para titulares. Pon cada fondo como imagen de fondo de su diapositiva y usa los logos en PNG. |

## 9. Tono de los textos

Sobrio y ejecutivo, técnico pero accesible, confiado y con visión de futuro. Frases cortas y declarativas. Títulos que afirman ("Reducimos un 18 % el consumo de la planta Norte") mejor que temas ("Resultados"). Una misma gramática en todos los títulos del deck. Cifras en formato es-ES: `1.240 kWh`, `8,2 %`, `1.250 €`, `5 nov 2026`. Sin datos inventados: si falta una cifra, deja un marcador `[__ kWh]` y avísalo.

## 10. Revisión antes de entregar

- [ ] Cada diapositiva usa un fondo del catálogo (o generado con receta) acorde a su tipo, y el texto está dentro de su zona.
- [ ] Logo correcto según fondo (color en claros, negativo en oscuros), tamaño y posición fijos.
- [ ] Mona Sans solo en titulares y cifras; Poppins en el resto; nada por debajo de 24 px.
- [ ] Cyan solo sobre oscuro; `#1563FF` como acento en claro; contraste de texto ≥ 4,5:1.
- [ ] Títulos en la misma posición en todas las de contenido; pie con número de página.
- [ ] Fondos fotográficos (1–3) una vez cada uno como máximo; ritmo oscuro/claro según el punto 6.
- [ ] Cifras en formato es-ES y con fuente cuando procedan; marcadores `[__]` listados al usuario.
- [ ] Ningún color de la paleta antigua (`#00D98E`, `#0A1B2E`, `#00B8FF`, `#FF6B35`).
- [ ] Si puedes, renderiza las diapositivas a imagen y míralas antes de entregar.
