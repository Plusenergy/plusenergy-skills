#!/usr/bin/env python3
"""Valida las skills de este repositorio contra el estándar Agent Skills (agentskills.io).

Uso:  python3 herramientas/validar_skills.py
Sale con código 1 si hay errores. Solo usa la biblioteca estándar de Python.

Comprueba, para cada carpeta de skills/:
  - que exista SKILL.md con frontmatter YAML entre líneas '---';
  - name: minúsculas, números y guiones, máx. 64, sin '--' y igual al nombre de la carpeta;
  - description: entre 1 y 1024 caracteres;
  - que no haya claves fuera de las del estándar;
  - que cada ruta citada entre comillas invertidas (assets/…, scripts/…, references/…) exista;
  - que SKILL.md no pase de 500 líneas (aviso).
Y en la raíz del repositorio, que no exista una carpeta bin/ (Claude rechaza el plugin).
"""
from pathlib import Path
import re
import sys

RAIZ = Path(__file__).resolve().parent.parent
SKILLS = RAIZ / "skills"
CLAVES = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NOMBRE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
RUTA = re.compile(r"`((?:assets|scripts|references)/[^`\s]+)`")


def leer_frontmatter(texto):
    """Parser mínimo: claves de primer nivel 'clave: valor' y un mapa anidado (metadata)."""
    if not texto.startswith("---\n"):
        return None, "SKILL.md debe empezar con '---' en la primera línea"
    fin = texto.find("\n---", 4)
    if fin == -1:
        return None, "falta el '---' que cierra el frontmatter"
    datos, actual = {}, None
    for linea in texto[4:fin].splitlines():
        if not linea.strip() or linea.lstrip().startswith("#"):
            continue
        if linea.startswith((" ", "\t")):
            if actual is None or not isinstance(datos.get(actual), dict):
                return None, f"línea con sangría inesperada: {linea!r}"
            clave, _, valor = linea.strip().partition(":")
            datos[actual][clave.strip()] = valor.strip().strip('"').strip("'")
            continue
        clave, sep, valor = linea.partition(":")
        if not sep:
            return None, f"línea sin 'clave: valor': {linea!r}"
        clave, valor = clave.strip(), valor.strip()
        actual = clave
        datos[clave] = {} if valor == "" else valor.strip('"').strip("'")
    return datos, None


def validar_skill(carpeta):
    errores, avisos = [], []
    skill_md = carpeta / "SKILL.md"
    if not skill_md.exists():
        return [f"falta {skill_md.relative_to(RAIZ)}"], avisos
    texto = skill_md.read_text(encoding="utf-8")
    datos, error = leer_frontmatter(texto)
    if error:
        return [error], avisos

    nombre = datos.get("name", "")
    if not nombre:
        errores.append("falta 'name'")
    else:
        if not NOMBRE.match(nombre) or len(nombre) > 64:
            errores.append(f"name '{nombre}' no cumple: minúsculas, números y guiones, máx. 64")
        if nombre != carpeta.name:
            errores.append(f"name '{nombre}' debe ser igual al nombre de la carpeta '{carpeta.name}'")

    descripcion = datos.get("description", "")
    if not descripcion or not isinstance(descripcion, str):
        errores.append("falta 'description'")
    elif len(descripcion) > 1024:
        errores.append(f"description tiene {len(descripcion)} caracteres (máx. 1024)")

    extra = set(datos) - CLAVES
    if extra:
        errores.append(f"claves no estándar en el frontmatter: {', '.join(sorted(extra))}")

    lineas = texto.count("\n") + 1
    if lineas > 500:
        avisos.append(f"SKILL.md tiene {lineas} líneas; el estándar recomienda menos de 500")

    documentos = [skill_md] + sorted((carpeta / "references").glob("*.md"))
    for doc in documentos:
        for ruta in RUTA.findall(doc.read_text(encoding="utf-8")):
            if any(c in ruta for c in "…*<>{}"):
                continue  # patrones, no rutas concretas
            if not (carpeta / ruta).exists():
                errores.append(f"{doc.relative_to(carpeta)} cita '{ruta}', que no existe")
    return errores, avisos


def main():
    total_errores = 0
    if (RAIZ / "bin").exists():
        print("✗ La raíz del repositorio tiene una carpeta bin/: Claude rechaza el plugin. Muévela.")
        total_errores += 1
    carpetas = sorted(p for p in SKILLS.iterdir() if p.is_dir()) if SKILLS.exists() else []
    if not carpetas:
        print("✗ No hay skills en skills/")
        return 1
    for carpeta in carpetas:
        errores, avisos = validar_skill(carpeta)
        estado = "✗" if errores else "✓"
        print(f"{estado} {carpeta.name}")
        for e in errores:
            print(f"    error: {e}")
        for a in avisos:
            print(f"    aviso: {a}")
        total_errores += len(errores)
    print(f"\n{len(carpetas)} skill(s), {total_errores} error(es)")
    return 1 if total_errores else 0


if __name__ == "__main__":
    sys.exit(main())
