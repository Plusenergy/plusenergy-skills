---
name: nueva-skill
description: Qué hace la skill y cuándo usarla, en una o dos frases. Incluye las palabras que diría alguien que la necesita (por ejemplo "informe", "propuesta", "Notion", "HU"). Máximo 1024 caracteres.
license: Propietaria. Uso interno de Plusenergy (ver LICENSE.txt en la raíz del repositorio)
metadata:
  author: Plusenergy
  version: "1.0.0"
---

# Título de la skill

Una o dos frases sobre qué consigue esta skill y para quién.

## Archivos de la skill

Rutas relativas a esta carpeta. Cita cada archivo para que el asistente sepa cuándo abrirlo.

| Ruta | Contenido |
|---|---|
| `references/...` | Documentación que se lee solo cuando hace falta |
| `assets/...` | Plantillas, imágenes, datos |
| `scripts/...` | Código que se ejecuta (indica sus dependencias) |

## Pasos

1. ...
2. ...
3. ...

## Revisión antes de entregar

- [ ] ...

<!--
Reglas para que funcione en Claude, ChatGPT, Codex y otras herramientas:
- La carpeta y el campo name deben llamarse igual: minúsculas, números y guiones.
- Rutas relativas a la carpeta de la skill; nada de rutas absolutas ni variables de una herramienta concreta.
- Describe acciones ("busca la página", "crea el archivo"), no nombres de herramientas de un asistente concreto.
  Si algo solo existe en una herramienta, ponlo en references/<herramienta>.md y enlázalo desde aquí.
- Todo lo que la skill necesite (logos, plantillas, fuentes) va dentro de la carpeta.
- Mantén este archivo por debajo de 500 líneas; lo largo va a references/.
-->
