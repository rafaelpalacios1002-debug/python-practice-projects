"""
Organizador de archivos: mueve archivos de una carpeta a subcarpetas
según su extensión (Documentos, Imágenes, Hojas de cálculo, etc).

Uso:
    python file_organizer.py /ruta/a/organizar          # organiza de verdad
    python file_organizer.py /ruta/a/organizar --dry-run # solo simula, no mueve nada
"""
import argparse
import shutil
import sys
from pathlib import Path

CATEGORIAS = {
    "Documentos": {".pdf", ".docx", ".doc", ".txt", ".md", ".odt"},
    "Hojas_de_calculo": {".xlsx", ".xls", ".csv", ".ods"},
    "Imagenes": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"},
    "Presentaciones": {".pptx", ".ppt", ".odp"},
    "Comprimidos": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Codigo": {".py", ".js", ".html", ".css", ".sql", ".json", ".ipynb"},
}


def categoria_para(extension: str) -> str:
    ext = extension.lower()
    for categoria, extensiones in CATEGORIAS.items():
        if ext in extensiones:
            return categoria
    return "Otros"


def organizar(carpeta: Path, dry_run: bool = False) -> dict:
    """Organiza los archivos sueltos de `carpeta` en subcarpetas por tipo.
    Devuelve un resumen {categoria: cantidad_movida}."""
    if not carpeta.is_dir():
        raise NotADirectoryError(f"{carpeta} no es una carpeta válida")

    resumen: dict[str, int] = {}
    archivos = [f for f in carpeta.iterdir() if f.is_file()]

    for archivo in archivos:
        categoria = categoria_para(archivo.suffix)
        destino_carpeta = carpeta / categoria
        destino = destino_carpeta / archivo.name

        resumen[categoria] = resumen.get(categoria, 0) + 1

        if dry_run:
            print(f"[DRY-RUN] {archivo.name} -> {categoria}/")
            continue

        destino_carpeta.mkdir(exist_ok=True)
        # evitar sobrescribir si ya existe un archivo con el mismo nombre
        if destino.exists():
            destino = destino_carpeta / f"{archivo.stem}_copia{archivo.suffix}"
        shutil.move(str(archivo), str(destino))
        print(f"Movido: {archivo.name} -> {categoria}/")

    return resumen


def main():
    parser = argparse.ArgumentParser(description="Organiza archivos por tipo/extensión.")
    parser.add_argument("carpeta", type=str, help="Carpeta a organizar")
    parser.add_argument("--dry-run", action="store_true",
                         help="Muestra qué se movería sin mover nada")
    args = parser.parse_args()

    carpeta = Path(args.carpeta).expanduser().resolve()
    try:
        resumen = organizar(carpeta, dry_run=args.dry_run)
    except NotADirectoryError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    print("\n=== Resumen ===")
    if not resumen:
        print("No se encontraron archivos sueltos para organizar.")
    for categoria, cantidad in sorted(resumen.items()):
        print(f"{categoria}: {cantidad} archivo(s)")


if __name__ == "__main__":
    main()
