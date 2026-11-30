---
name: "plusenergy-design"
description: "Identidad de marca Plusenergy para web y móvil (tokens, logo, tipografía, componentes, patrones de app y accesibilidad). Úsala al diseñar o programar pantallas, landings, dashboards, apps, emails o piezas digitales de Plusenergy, o al revisar si cumplen la marca."
---

# Plusenergy — marca para web y móvil

Fuente de verdad: **Plusenergy Design System (Overview)**, nueva identidad. Esta skill reemplaza la paleta anterior: si encuentras `#00D98E`, `#0A1B2E`, `#00B8FF`, `#FF6B35` o "Segoe UI" como fuente de marca, son de la versión antigua y se sustituyen. Para presentaciones usa la skill `plusenergy-presentaciones`.

Los valores marcados **(derivado)** no están en el DS original; se calcularon a partir de él para cubrir un hueco (hover, modo oscuro, contraste). Si el equipo de diseño define otros, mandan los suyos.

## 1. Archivos de marca

**Kit de marca Plusenergy**: `https://claude.ai/artifact/DKNfMFojZV2t3R8FGLJoXT`. Descarga con la herramienta Artifact (`action: "read"`, `url` del kit, `paths: [...]`) solo lo que vayas a usar:

- `logos/plusenergy-logo.svg` (color), `logos/plusenergy-logo-negativo.svg` (texto blanco + anillo degradado), `logos/plusenergy-logo-blanco.svg`, `logos/plusenergy-logo-navy.svg`, `logos/plusenergy-isotipo.svg`
- `tokens/plusenergy-tokens.css` (web) y `tokens/plusenergy-tokens.json` (móvil: React Native, Flutter, SwiftUI, Compose)
- `fuentes/Poppins-*.ttf`, `fuentes/MonaSans-latin.woff2` (para renderizar sin Google Fonts o empaquetar en la app)
- `fondos/*` (imágenes de fondo de marca; útiles para heros y splash, ver punto 9)

Si no hay acceso al kit, pide el logo al usuario. Nunca redibujes el logo con texto o formas.

## 2. Marca, tono y voz

Plusenergy es una compañía española de servicios energéticos, "La nueva era de la energía": un HUB inteligente de eficiencia energética para industrias en España y el mundo, con plataforma web y app móvil.

- **Sobrio y ejecutivo**: autoridad, profesionalismo, confianza.
- **Técnico pero accesible**: habla a ingenieros y a decisores de negocio.
- **Confiado**: frases cortas y declarativas, sin relleno.
- **Con visión de futuro**: "nueva era", "inteligente", "eficiencia".

Microcopy: botones con verbo que dice lo que pasa ("Conectar", "Ver detalles", "Guardar punto", "Cancelar"). Errores que explican qué pasó y cómo arreglarlo ("No hay lectura del contador desde las 08:15. Revisa la conexión del sensor."). Nada de exclamaciones ni emojis en la interfaz.

Formato es-ES: `1.240 kWh` (punto de miles), `8,2 %` (coma decimal, espacio antes de %), `1.250 €`, `35 kW`, `5 nov 2026`, `14:30`. El ejemplo del DS "8.2%" es inconsistente con esto; usa el formato es-ES.

## 3. Logo

| Variante | Archivo | Cuándo |
|---|---|---|
| Color | `plusenergy-logo.svg` | Fondos blancos o `#F5F7FB` (por defecto) |
| Negativo | `plusenergy-logo-negativo.svg` | Fondos navy/oscuros y sobre fondos de marca oscuros |
| Blanco | `plusenergy-logo-blanco.svg` | Sobre `#1563FF` sólido o el gradiente hero |
| Navy monocromo | `plusenergy-logo-navy.svg` | Impresión a una tinta, sellos, marcas de agua claras |
| Isotipo | `plusenergy-isotipo.svg` | Favicon, icono de app, avatar, espacios < 96 px de ancho |

- Proporción 354 × 64 (5,53 : 1). Ancho mínimo: 96 px en pantalla; por debajo, isotipo (mín. 16 px, recomendado ≥ 24 px).
- Área de respeto: la mitad de la altura del anillo en todos los lados.
- Cabecera web: 140 px de ancho (32 px de alto aprox.). App: 112–120 px en barras superiores.
- No: recolorear el anillo, cambiar la tipografía del texto, estirar, rotar, añadir sombras o contornos, ponerlo sobre zonas con mucho detalle.
- Icono de app y favicon: isotipo centrado sobre `#FFFFFF` o sobre `#0D1826`, con margen interno del 20 %.

## 4. Tokens

Copia este bloque tal cual (es el contenido de `tokens/plusenergy-tokens.css`):

```css
:root {
  /* Marca */
  --pe-primary: #1563FF;          /* acción principal, enlaces, foco */
  --pe-primary-hover: #145AE5;    /* derivado: 12 % de #0D1826 sobre primary */
  --pe-primary-dark: #224D8C;     /* superficies de marca; texto info sobre claro */
  --pe-cyan: #92FFFC;             /* acento SOLO sobre fondos oscuros */
  --pe-gradient-brand: linear-gradient(135deg, #ABFBFA 0%, #2F62F5 50%, #2D4C87 100%);
  --pe-gradient-hero: linear-gradient(160deg, #0D1826 0%, #224D8C 60%, #1563FF 100%);
  /* Neutros */
  --pe-n-0: #FFFFFF;  --pe-n-50: #F5F7FB;  --pe-n-100: #EEF2F9; --pe-n-200: #D9E2F0;
  --pe-n-300: #B0BDD4; --pe-n-400: #7A8BAA; --pe-n-500: #4F5F78; --pe-n-800: #1E2D45; --pe-n-900: #0D1826;
  /* Extendida */
  --pe-violet: #8B5CF6; --pe-violet-dark: #6D28D9; --pe-green: #10B981; --pe-green-dark: #059669; --pe-orange: #F97316;
  /* Semántico: fondo / texto / punto */
  --pe-success-bg: #D1FAE5; --pe-success-fg: #065F46; --pe-success-dot: #10B981;
  --pe-warning-bg: #FFEDD5; --pe-warning-fg: #9A3412; --pe-warning-dot: #F97316;
  --pe-danger-bg:  #FDE8E8; --pe-danger-fg:  #B91C1C; --pe-danger-dot:  #E53E3E;
  --pe-info-bg:    #E8EFFE; --pe-info-fg:    #224D8C; --pe-info-dot:    #1563FF; /* fg derivado */
  --pe-purple-bg:  #EDE9FE; --pe-purple-fg:  #6D28D9; --pe-purple-dot:  #8B5CF6;
  /* Tipografía */
  --pe-font-display: "Mona Sans", "Poppins", system-ui, sans-serif;
  --pe-font-ui: "Poppins", system-ui, -apple-system, "Segoe UI", sans-serif;
  /* Espaciado (grid 8) */
  --pe-space-1: 4px; --pe-space-2: 8px; --pe-space-3: 12px; --pe-space-4: 16px;
  --pe-space-5: 24px; --pe-space-6: 32px; --pe-space-7: 48px; --pe-space-8: 64px;
  /* Radios */
  --pe-radius-xs: 4px; --pe-radius-sm: 8px; --pe-radius-md: 12px; --pe-radius-lg: 16px; --pe-radius-full: 9999px;
  /* Sombras (tinte azul) */
  --pe-shadow-xs: 0 1px 2px rgba(21,99,255,.06);  --pe-shadow-sm: 0 2px 6px rgba(21,99,255,.08);
  --pe-shadow-md: 0 4px 16px rgba(21,99,255,.10); --pe-shadow-lg: 0 8px 32px rgba(21,99,255,.12);
  --pe-shadow-xl: 0 16px 48px rgba(21,99,255,.16); --pe-shadow-card: 0 2px 8px rgba(21,99,255,.06);
  --pe-focus-ring: 0 0 0 3px rgba(21,99,255,.35);
}
```

Para móvil, los mismos valores están en `tokens/plusenergy-tokens.json` (colores en hex, tamaños en px/pt/dp sin unidad). Mapea `n-900` a texto primario, `n-500` a secundario, `n-50` a fondo de pantalla y `primary` al color de acento/tint de la plataforma.

## 5. Color: cómo se usa

- Base clara: fondo de página `#F5F7FB`, superficies `#FFFFFF`, texto `#0D1826`, secundario `#4F5F78`, bordes `#EEF2F9` (tarjetas) y `#D9E2F0` (controles).
- `#1563FF` es la única acción principal por pantalla y el color de enlaces, selección y foco. No lo uses para grandes superficies salvo heros o banners.
- Navy `#0D1826` y el gradiente hero para bandas de marca (hero, cabecera de dashboard, splash).
- Cyan `#92FFFC` solo sobre fondos oscuros: palabras clave, iconos, gráficos. Sobre blanco no se lee (1,2:1).
- El gradiente de marca (`#ABFBFA → #2F62F5 → #2D4C87`) es del anillo del logo: úsalo en detalles pequeños (anillos de progreso, avatar del isotipo, bordes destacados), no como fondo de bloques.
- Verde, naranja y violeta son de la paleta extendida: estados y series de datos, no decoración.
- Prohibido: gradientes violeta-azul genéricos, verdes neón, sombras negras duras.

### Contraste comprobado (WCAG)

| Par | Ratio | Uso |
|---|---|---|
| `#0D1826` / `#FFFFFF` | 17,9 | Texto principal |
| `#4F5F78` / `#FFFFFF` · `#F5F7FB` | 6,5 · 6,0 | Texto secundario y etiquetas pequeñas |
| `#1563FF` / `#FFFFFF` | 4,9 | Enlaces, botón primario (texto blanco sobre azul: 4,9) |
| `#7A8BAA` / `#FFFFFF` | 3,4 | **Solo** texto ≥ 18,7 px semibold o ≥ 24 px; nunca etiquetas de 10–11 px (el DS lo hace: corregido a `#4F5F78`) |
| `#10B981` / `#FFFFFF` | 2,5 | **No** para texto. Variaciones positivas en texto: `#065F46` (7,7) |
| `#F97316` / `#FFFFFF` | 2,8 | **No** para texto. Avisos en texto: `#9A3412` (7,3) |
| `#1563FF` / `#E8EFFE` | 4,3 | No llega a 4,5: texto de badge info en `#224D8C` (7,3) |
| `#FFFFFF` / `#0D1826` | 17,9 | Texto sobre oscuro |
| `#B0BDD4` / `#0D1826` | 9,4 | Secundario sobre oscuro |
| `#92FFFC` / `#0D1826` | 15,3 | Acento sobre oscuro |
| `#1563FF` / `#0D1826` | 3,6 | Sobre oscuro solo como relleno de botón o gráfico, nunca como texto/enlace (usa cyan) |

## 6. Tipografía

**Poppins** es la principal (UI, cuerpo, etiquetas, botones, cifras de tarjeta). **Mona Sans** es la secundaria, para display y titulares.

Web: `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mona+Sans:wdth,wght@75..125,200..900&family=Poppins:wght@400;500;600;700;800&display=swap">`. En apps, empaqueta los archivos de `fuentes/` del kit.

| Estilo | Familia | Web | Móvil | Peso | Notas |
|---|---|---|---|---|---|
| Hero | Mona Sans | clamp(36px, 5vw, 64px) | 32–36 | 800 | -0.02em, `text-wrap: balance` |
| Display | Mona Sans | 32 | 28 | 800 | -0.02em |
| H1 | Mona Sans | 24 | 22 | 700 | -0.01em |
| H2 / título de sección | Mona Sans | 20–24 | 20 | 700 | |
| H3 | Poppins | 16 | 16 | 600 | |
| Cuerpo | Poppins | 14 (UI) · 16 (lectura) | 15–16 | 400 | interlineado 1.6, color `#4F5F78` en secundario |
| Botón | Poppins | 14 | 15–16 | 600 | |
| Etiqueta | Poppins | 11 | 11–12 | 600 | MAYÚSCULAS, +0.12em, `#4F5F78` |
| Cifra de tarjeta | Poppins | 26 | 24–28 | 800 | `font-variant-numeric: tabular-nums`; unidad 14 px/500 `#4F5F78` |

Inputs en móvil web a 16 px como mínimo (evita el zoom automático de iOS). Texto de lectura a ~65 caracteres por línea.

## 7. Espaciado, radios, sombras, retícula

- Escala 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64. Padding de tarjeta 24 (20 en móvil); entre secciones 48–64; entre tarjetas 12–16.
- Radios: xs 4 (chips pequeños), sm 8 (botones, inputs), md 12 (tarjetas), lg 16 (modales, hojas inferiores, tarjetas destacadas), full (badges, avatares).
- Sombras con tinte azul. Tarjeta: borde `#EEF2F9` + `shadow-card`. Elevación al hover: `shadow-md`. Modales: `shadow-xl`.
- Breakpoints (derivado): móvil < 640, tablet 640–1023, escritorio ≥ 1024, ancho ≥ 1280. Contenedor de contenido 1100 px (como el DS) con 24 px de margen lateral (16 en móvil). Columnas: 4 / 8 / 12, medianil 16 / 24 / 24.

## 8. Componentes

**Botones** (alto 40 px web; 44 pt iOS / 48 dp Android en móvil; padding 10×20; radio 8; Poppins 14/600):
- Primario: fondo `#1563FF`, texto blanco; hover `#145AE5`; activo `#224D8C`.
- Secundario: fondo blanco, texto `#1563FF`, borde 1.5 px `#1563FF`; hover fondo `#E8EFFE`.
- Ghost: transparente, texto `#4F5F78`, borde 1.5 px `#D9E2F0`; hover fondo `#F5F7FB`.
- Sobre oscuro: primario igual; secundario con borde y texto blanco.
- Foco (todos): `box-shadow: var(--pe-focus-ring)` o `outline: 2px solid #1563FF; outline-offset: 2px`. Deshabilitado: opacidad 0,4, sin hover. Cargando: spinner en el lugar del icono, el texto se mantiene.
- Un solo primario por vista. Verbos concretos: "Conectar", "Ver detalles", "Cancelar".

```css
.pe-btn{font:600 14px/1 var(--pe-font-ui);height:40px;padding:0 20px;border-radius:var(--pe-radius-sm);border:1.5px solid transparent;cursor:pointer}
.pe-btn--primary{background:var(--pe-primary);color:#fff}
.pe-btn--primary:hover{background:var(--pe-primary-hover)}
.pe-btn--secondary{background:#fff;color:var(--pe-primary);border-color:var(--pe-primary)}
.pe-btn--ghost{background:transparent;color:var(--pe-n-500);border-color:var(--pe-n-200)}
.pe-btn:focus-visible{outline:none;box-shadow:var(--pe-focus-ring)}
.pe-btn:disabled{opacity:.4;cursor:not-allowed}
```

**Badges de estado** (11 px/600, radio full, padding 4×10, punto de 6 px): Activo (success), Pendiente (warning), Inactivo/Error (danger), Info, Purple. Siempre texto + punto, nunca solo color.

**Inputs**: etiqueta 11–12 px/600 `#0D1826` encima; campo 14 px (16 en móvil), borde 1.5 px `#D9E2F0`, radio 8, padding 9×12, placeholder `#7A8BAA` (ej. "Ej. Fábrica Norte"). Foco: borde `#1563FF` + focus ring. Error: borde `#E53E3E`, mensaje 12 px `#B91C1C` debajo con cómo corregirlo. Ayuda: 12 px `#4F5F78`.

**Tarjeta métrica** (patrón clave del producto): fondo blanco, radio 12, padding 20, borde `#EEF2F9`, `shadow-md`. Etiqueta 10–11 px/700 mayúsculas `#4F5F78` ("CONSUMO TOTAL"); valor 26 px/800 tabular ("1.240") + unidad 14 px/500 ("kWh"); variación 11–12 px/600 con flecha: favorable `#065F46`, desfavorable `#B91C1C` (en el DS aparece `#10B981`, que no llega a 3:1 como texto). Recuerda que en energía bajar el consumo es favorable.

**Tarjeta genérica**: blanco, borde `#EEF2F9`, radio 12, `shadow-card`, padding 24; título 14 px/700 mayúsculas +0.06em `#4F5F78`. Úsala para agrupar, no envuelvas cada bloque en una tarjeta.

**Tablas**: cabecera 11 px/600 mayúsculas `#4F5F78` sobre `#F5F7FB`; filas 14 px, alto 48, separador `#EEF2F9`; números a la derecha y tabulares; estado como badge; hover de fila `#F5F7FB`.

**Gráficos**: una serie protagonista en `#1563FF` y el resto en `#B0BDD4`; varias series: `#1563FF`, `#224D8C`, `#8B5CF6`, `#059669`, `#F97316` (por este orden, naranja con etiqueta directa). Rejilla `#EEF2F9`, ejes 12 px `#4F5F78`. Sobre oscuro: protagonista `#92FFFC`, rejilla `rgba(255,255,255,.08)`. Unidades siempre visibles (kWh, kW, €, %).

**Navegación web**: cabecera blanca de 64 px, borde inferior `#EEF2F9`, logo a color de 140 px a la izquierda, enlaces 14/500 `#4F5F78` (activo `#1563FF` con subrayado de 2 px), CTA primario a la derecha. Landing con hero oscuro: cabecera transparente con logo negativo.

**App web / dashboard**: barra lateral de 248 px en `#0D1826` con logo negativo arriba; ítems de 40 px, icono 20 px `#B0BDD4`, texto 14/500 blanco al 80 %; activo con fondo `rgba(21,99,255,.18)`, icono `#92FFFC` y texto blanco. Contenido sobre `#F5F7FB`, fila superior de 3–4 tarjetas métricas, luego gráfico principal y tabla.

**Toasts y alertas**: fondo semántico claro + texto semántico + icono; en toasts, fondo `#0D1826` con texto blanco y acción en `#92FFFC`. Mensajes cortos que dicen lo que pasó ("Punto guardado").

**Modales y hojas inferiores**: radio 16 (solo esquinas superiores en hoja inferior), `shadow-xl`, overlay `rgba(13,24,38,.5)`, título H1 Mona Sans, acciones abajo a la derecha (escritorio) o apiladas a ancho completo (móvil, primario arriba).

**Estados vacíos**: icono lineal en `#B0BDD4`, una frase de qué aparecerá aquí y un botón con la primera acción ("Conectar primer punto").

**Iconos**: el DS no define un set. Hasta que exista uno oficial, usa un set lineal de trazo 1.5–2 px con extremos redondeados (p. ej. Lucide), 20 px en web y 24 en móvil, color heredado del texto. Avisa de que es una propuesta.

## 9. Patrones

**Hero de landing**: fondo `--pe-gradient-hero` o una imagen de fondo de marca (`fondos/bkg_4.png`, `bkg_6.png`, `bkg_3.png` con texto a la izquierda) con `background-size: cover`; logo negativo; titular Mona Sans 800 en blanco, máx. 2–3 líneas; entradilla 16–18 px blanco al 80 %; CTA primario + secundario blanco. Alto según el contenido, no `100vh`. Etiquetas tipo píldora con borde cyan al 35 % y texto `#92FFFC` para claims ("La nueva era de la energía").

**Secciones**: alterna fondo `#F5F7FB` y `#FFFFFF`; título de sección Mona Sans 24–32/700; entradilla `#4F5F78` máx. 600 px.

**App móvil**:
- Barra superior 56 px (iOS 44 pt + área segura) blanca, título 17–18 px/600 Poppins centrado (iOS) o a la izquierda (Android), acciones con icono de 24.
- Barra de pestañas inferior: 4–5 destinos, alto 56–64 + área segura inferior, fondo blanco con borde superior `#EEF2F9`, icono 24, etiqueta 11 px/600; activo `#1563FF`, inactivo `#4F5F78`.
- Pantalla de inicio: saludo breve, 2 tarjetas métricas por fila (cifra 24–28 px), gráfico de consumo a ancho completo, lista de puntos con badge de estado.
- Listas: filas de 56–72 px, separador `#EEF2F9` con sangría, chevron `#B0BDD4`.
- Splash / onboarding: fondo `#0D1826` o fondo de marca, logo negativo centrado; el anillo del isotipo puede animarse (rotación del degradado, ≤ 1,2 s, respetando "reducir movimiento").
- Respeta áreas seguras, objetivos táctiles de 44 pt / 48 dp con 8 px entre ellos, y tamaño de texto dinámico del sistema.
- Modo oscuro (derivado): fondo `#0D1826`, superficie `#15233A`, superficie elevada `#1E2D45`, borde `#22334F`, texto `#FFFFFF`, secundario `#B0BDD4`, acento de texto `#92FFFC`, botón primario `#1563FF`. Estados: badge con fondo semántico claro o punto de color + texto blanco (los rojos/verdes de texto no llegan a 4,5 sobre oscuro).

**Email**: ancho 600 px, cabecera con logo a color sobre blanco (o negativo sobre `#0D1826`), Poppins con respaldo Arial, botón primario como tabla con fondo `#1563FF`, texto 14–16 px `#0D1826`/`#4F5F78`, pie `#F5F7FB`.

## 10. Accesibilidad y movimiento

- Contraste: texto ≥ 4,5:1 (≥ 3:1 a 24 px+ o 18,7 px semibold); bordes de control, iconos y anillos de foco ≥ 3:1. Usa la tabla del punto 5.
- El color nunca es la única señal: estados con texto e icono; series de gráfico distinguibles también por luminosidad o etiqueta.
- Foco visible en todo lo interactivo. Orden de tabulación lógico. Etiquetas reales en inputs.
- Transiciones 150–250 ms `ease-out`; hover de tarjetas con elevación de 2 px como mucho. Respeta `prefers-reduced-motion`.

## 11. Revisión de un diseño

- [ ] Solo colores de los tokens; nada de la paleta antigua.
- [ ] Poppins para UI y cuerpo, Mona Sans solo en display/titulares.
- [ ] Un solo botón primario por vista; cyan solo sobre oscuro.
- [ ] Etiquetas pequeñas en `#4F5F78`, no `#7A8BAA`; variaciones en `#065F46` / `#B91C1C`, no `#10B981`.
- [ ] Logo en la variante correcta para su fondo, ≥ 96 px de ancho o isotipo.
- [ ] Espaciado en la escala de 8; radios 4/8/12/16/full; sombras con tinte azul.
- [ ] Cifras es-ES con unidad (`1.240 kWh`, `8,2 %`).
- [ ] Responsive probado a 375 px y 1280 px; objetivos táctiles 44/48; áreas seguras.
- [ ] Foco visible, contraste verificado, reducir movimiento respetado.