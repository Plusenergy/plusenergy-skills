#!/usr/bin/env python3
"""Crea un ZIP por skill en dist/, listo para subir a ChatGPT o a Claude (Customize > Skills).

Uso:  python3 herramientas/empaquetar_skills.py            # todas las skills
      python3 herramientas/empaquetar_skills.py <nombre>   # solo una

Cada ZIP contiene la carpeta de la skill como única entrada de primer nivel
(por ejemplo plusenergy-presentaciones/SKILL.md). Solo usa la biblioteca estándar.
"""
from pathlib import Path
import sys
import zipfile

RAIZ = Path(__file__).resolve().parent.parent
SKILLS = RAIZ / "skills"
DIST = RAIZ / "dist"
IGNORAR = {".DS_Store", "Thumbs.db", "__pycache__", "node_modules", ".pytest_cache"}


def empaquetar(carpeta):
    DIST.mkdir(exist_ok=True)
    destino = DIST / f"{carpeta.name}.zip"
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        for ruta in sorted(carpeta.rglob("*")):
            if ruta.is_dir() or any(parte in IGNORAR for parte in ruta.parts):
                continue
            z.write(ruta, Path(carpeta.name) / ruta.relative_to(carpeta))
    print(f"{destino.relative_to(RAIZ)}  ({destino.stat().st_size / 1_048_576:.1f} MB)")


def main():
    nombres = sys.argv[1:]
    carpetas = [p for p in sorted(SKILLS.iterdir()) if p.is_dir() and (p / "SKILL.md").exists()]
    if nombres:
        carpetas = [p for p in carpetas if p.name in nombres]
        if not carpetas:
            print(f"No encuentro la skill: {', '.join(nombres)}")
            return 1
    for carpeta in carpetas:
        empaquetar(carpeta)
    return 0


if __name__ == "__main__":
    sys.exit(main())
