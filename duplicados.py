#!/usr/bin/env python3
"""Busca archivos con contenido idéntico dentro de una carpeta. No borra nada."""

import argparse
import hashlib
import os
import sys
from collections import defaultdict
from pathlib import Path


def huella(ruta):
    """Devuelve el SHA-256 del contenido de un archivo."""
    with open(ruta, "rb") as archivo:
        return hashlib.file_digest(archivo, "sha256").hexdigest()


def avisar(error):
    print(f"Aviso: no se pudo leer {error.filename}", file=sys.stderr)


def buscar_duplicados(carpeta, minimo=1):
    """Devuelve listas de rutas con el mismo contenido.

    Ignora los enlaces simbólicos, las subcarpetas ocultas y los archivos de
    menos de `minimo` bytes.
    """
    por_tamano = defaultdict(list)
    for raiz, subcarpetas, nombres in os.walk(carpeta, onerror=avisar):
        # Modificar la lista evita que os.walk entre en carpetas como .git.
        subcarpetas[:] = [s for s in subcarpetas if not s.startswith(".")]
        for nombre in nombres:
            ruta = Path(raiz, nombre)
            try:
                if ruta.is_file() and not ruta.is_symlink():
                    por_tamano[ruta.stat().st_size].append(ruta)
            except OSError as error:
                avisar(error)

    grupos = []
    for tamano, rutas in por_tamano.items():
        # Solo se lee el contenido de los archivos que coinciden en tamaño.
        if tamano < minimo or len(rutas) < 2:
            continue
        por_huella = defaultdict(list)
        for ruta in rutas:
            try:
                por_huella[huella(ruta)].append(ruta)
            except OSError as error:
                avisar(error)
        grupos += [sorted(g) for g in por_huella.values() if len(g) > 1]
    return sorted(grupos)


def espacio_recuperable(grupos):
    """Bytes que se liberarían dejando una sola copia de cada grupo."""
    return sum(g[0].stat().st_size * (len(g) - 1) for g in grupos)


def legible(octetos):
    """Convierte un número de bytes en un texto como '1.5 MB'."""
    for unidad in ("B", "kB", "MB", "GB"):
        if octetos < 1000:
            break
        octetos /= 1000
    else:
        unidad = "TB"
    return f"{octetos} B" if unidad == "B" else f"{octetos:.1f} {unidad}"


def main(argumentos=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("carpeta", type=Path, help="carpeta que se revisa")
    parser.add_argument(
        "--minimo",
        type=int,
        default=1,
        metavar="BYTES",
        help="ignora los archivos más pequeños (por defecto, solo los vacíos)",
    )
    opciones = parser.parse_args(argumentos)
    if not opciones.carpeta.is_dir():
        parser.error(f"no es una carpeta: {opciones.carpeta}")

    grupos = buscar_duplicados(opciones.carpeta, opciones.minimo)
    if not grupos:
        print("No hay duplicados.")
    for numero, grupo in enumerate(grupos, 1):
        print(f"Grupo {numero}:")
        for ruta in grupo:
            print(f"  {ruta}")
    if grupos:
        print(f"Espacio recuperable: {legible(espacio_recuperable(grupos))}")


if __name__ == "__main__":
    main()
