# Skills de Plusenergy

Skills internas de Plusenergy en formato **Agent Skills**, el estándar abierto de skills. La misma carpeta funciona en Claude (app y Claude Code), ChatGPT, Codex y otras herramientas compatibles.

## Skills disponibles

| Skill | Para qué sirve |
|---|---|
| [`plusenergy-presentaciones`](skills/plusenergy-presentaciones/SKILL.md) | Presentaciones con la identidad de marca: fondos, logo, tipografía, colores y layouts 16:9. Salida en PowerPoint, PDF/HTML, Google Slides o el tipo Slides de Claude, y creación de fondos nuevos. |
| [`plusenergy-design`](skills/plusenergy-design/SKILL.md) | Identidad de marca para web y móvil: tokens, logo, tipografía, componentes, patrones de app y accesibilidad. |

## Estructura

```
plusenergy-skills/
├── .claude-plugin/
│   ├── marketplace.json        ← catálogo para Claude (marketplace "plusenergy-skills")
│   ├── plugin.json             ← plugin "plusenergy": carga todo lo que hay en skills/
│   └── icon.png
├── skills/                     ← una carpeta por skill (estándar Agent Skills)
│   ├── plusenergy-design/
│   │   ├── SKILL.md
│   │   └── assets/             ← logos, tokens, fuentes y fondos de marca
│   └── plusenergy-presentaciones/
│       ├── SKILL.md
│       ├── assets/             ← fondos, logos, fuentes, tokens
│       ├── references/         ← guías por formato de salida y fondos nuevos
│       └── scripts/            ← generador de fondos y ayudas para .pptx
├── plantillas/nueva-skill/     ← punto de partida para añadir skills
├── herramientas/               ← validar y empaquetar skills
├── .github/workflows/skills.yml
├── LICENSE.txt
└── README.md
```

En los comandos de abajo, cambia `Plusenergy` por tu usuario u organización de GitHub.

## Instalar

### Claude (app web o de escritorio)

1. Ve a **Customize > Plugins > Add > Add marketplace** y escribe `Plusenergy/plusenergy-skills`.
2. Instala el plugin **Plusenergy**.
3. Para recibir cambios, pulsa **Update** en el marketplace.

Si el repositorio es privado y la app no puede leerlo, usa la otra vía: descarga `plusenergy-presentaciones.zip` de la última [Release](../../releases) y súbelo en **Customize > Skills > + > Create skill > Upload a skill**.

### Claude Code

```bash
claude plugin marketplace add Plusenergy/plusenergy-skills
claude plugin install plusenergy@plusenergy-skills
```

La skill aparece como `plusenergy:plusenergy-presentaciones`. Para actualizar: `claude plugin marketplace update plusenergy-skills`, o activa la actualización automática en `/plugin` > Marketplaces.

Con el repositorio privado, cada persona necesita acceso de lectura en GitHub y credenciales guardadas en su equipo (`gh auth login` y luego `gh auth setup-git`).

### ChatGPT

1. Descarga `plusenergy-presentaciones.zip` de la última [Release](../../releases).
2. En ChatGPT ve a **Skills > Create > Upload from your computer** y súbelo.

Las skills de ChatGPT están disponibles en los planes de empresa (Business, Enterprise, Edu). Cada actualización hay que volver a subirla.

### Codex

Pídele a Codex que instale la skill desde el repositorio:

```
$skill-installer instala la skill de Plusenergy/plusenergy-skills, ruta skills/plusenergy-presentaciones
```

También puedes copiar la carpeta `skills/plusenergy-presentaciones/` a `~/.codex/skills/`. Reinicia Codex después de instalarla.

### Otras herramientas

Cualquier herramienta compatible con Agent Skills: copia la carpeta de la skill a su carpeta de skills.

## Añadir una skill nueva

1. Copia `plantillas/nueva-skill/` a `skills/<nombre>/`. El nombre va en minúsculas y con guiones, por ejemplo `plusenergy-design`.
2. En `SKILL.md`, pon en `name` el mismo nombre que la carpeta y escribe la `description`: qué hace y cuándo usarla.
3. Mete dentro de la carpeta todo lo que la skill necesite (logos, plantillas, fuentes, guías) y cítalo con rutas relativas.
4. Comprueba que está bien:
   ```bash
   python3 herramientas/validar_skills.py
   ```
5. Añade la skill a la tabla "Skills disponibles" de este README.
6. Haz commit y push a `main`.

Claude la recoge sola en la siguiente actualización, porque el plugin carga todo lo que hay en `skills/`. Para ChatGPT y Codex, publica una versión (siguiente apartado).

**Para que funcione en todas las herramientas:**
- Sin rutas absolutas ni variables propias de una herramienta: todo relativo a la carpeta de la skill.
- Describe acciones ("busca la página", "crea el archivo"), no nombres de herramientas de un asistente concreto. Lo que solo exista en una herramienta va en `references/<herramienta>.md`, enlazado desde el `SKILL.md`.
- Frontmatter solo con `name`, `description` y, si quieres, `license`, `compatibility` y `metadata`.
- `SKILL.md` por debajo de 500 líneas; lo largo va a `references/`.
- Nada de carpeta `bin/` en la raíz del repositorio: Claude rechaza el plugin.

## Publicar una versión

```bash
git tag v1.0.0
git push origin v1.0.0
```

GitHub Actions valida las skills, crea un ZIP por skill y los adjunta a una Release con esa etiqueta. En cada push a `main` también genera los ZIP como artefacto de la ejecución (pestaña Actions). Para crearlos en tu equipo: `python3 herramientas/empaquetar_skills.py` (quedan en `dist/`).

### Cómo llegan los cambios a cada herramienta

| Herramienta | Cómo se actualiza |
|---|---|
| Claude (app) | Botón **Update** en el marketplace |
| Claude Code | Actualización automática o `claude plugin marketplace update plusenergy-skills` |
| ChatGPT | Volver a subir el ZIP de la nueva Release |
| Codex | Volver a instalar la skill |

`plugin.json` no lleva `version` a propósito: así Claude detecta cada commit como una versión nueva. Si algún día se añade `version`, hay que subirla en cada cambio o los usuarios no recibirán las actualizaciones.

## Primera subida a GitHub

1. Crea en GitHub un repositorio vacío llamado `plusenergy-skills`, público o privado. Privado mantiene los recursos de marca dentro de la empresa; público facilita instalarlo en la app de Claude.
2. Desde la carpeta descomprimida:
   ```bash
   cd plusenergy-skills
   git init -b main
   git add .
   git commit -m "Primera versión: skill plusenergy-presentaciones"
   git remote add origin https://github.com/Plusenergy/plusenergy-skills.git
   git push -u origin main
   git tag v1.0.0 && git push origin v1.0.0
   ```

Usa git o GitHub Desktop, no la subida por arrastre en la web: las carpetas `.claude-plugin` y `.github` están ocultas en Mac y Windows, y si no se suben el repositorio deja de funcionar como marketplace.

## Origen de los recursos de marca

Los fondos, logos, fuentes, tokens y el generador de fondos de `skills/plusenergy-presentaciones/assets/` y `scripts/` vienen del "Kit de marca Plusenergy". Si el kit cambia, actualiza esas carpetas aquí. Los logos en PNG se generaron desde los SVG a 1200 px de ancho (`rsvg-convert -w 1200 logo.svg -o logo.png`).

## Licencia

Material propiedad de Plusenergy, de uso interno: ver [LICENSE.txt](LICENSE.txt). Las fuentes Poppins y Mona Sans tienen licencia SIL Open Font License 1.1 (incluida en `assets/fuentes/`).
