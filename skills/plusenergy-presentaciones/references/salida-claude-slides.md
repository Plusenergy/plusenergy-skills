# Salida en el tipo Slides de Claude

Usa esta guía solo cuando el entorno ofrezca el tipo de artifact Slides de Claude. Es la opción por defecto allí, salvo que el usuario pida otro formato.

1. Sigue las instrucciones propias del tipo Slides (llegan al crear el artifact).
2. Sube como assets del deck los fondos y logos que vayas a usar, desde `assets/fondos/` y `assets/logos/` de esta skill, y usa la URL `/_blob/…` que devuelve cada subida.
3. El fondo es el primer hijo de cada `<section>`:
   `<img src="/_blob/…" alt="" style="position:absolute;left:0;top:0;width:1920px;height:1080px;object-fit:cover">`
   Pon también `background` en la sección con el color base del fondo: `#0D1826` en oscuros, `#F5F7FB` en claros.
4. Fuentes en `faces`:
   - `mona-sans` → `https://fonts.googleapis.com/css2?family=Mona+Sans:wdth,wght@75..125,200..900&display=swap`
   - `poppins` → `https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap`
5. Si existe un Design System "Plusenergy" en la cuenta, úsalo además de esta skill.

Todo lo demás (fondos por tipo de diapositiva, tipografía, colores, logo, tono y revisión) está en el `SKILL.md`.
