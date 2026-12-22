#!/usr/bin/env python3
"""Cuenta los archivos de una carpeta por extensión, incluidas las subcarpetas."""

import argparse
import os
import sys
from collections import Counter
from pathlib import Path


def avisar(error):
    print(f"Aviso: no se pudo leer {error.filename}", file=sys.stderr)


def contar_extensiones(carpeta):
    """Devuelve un Counter de extensiones en minúsculas, sin carpetas ocultas."""
    cuenta = Counter()
    for _, subcarpetas, nombres in os.walk(carpeta, onerror=avisar):
        subcarpetas[:] = [s for s in subcarpetas if not s.startswith(".")]
        cuenta.update(Path(nombre).suffix.lower() for nombre in nombres)
    return cuenta


def main(argumentos=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("carpeta", type=Path, help="carpeta que se revisa")
    opciones = parser.parse_args(argumentos)
    if not opciones.carpeta.is_dir():
        parser.error(f"no es una carpeta: {opciones.carpeta}")

    for extension, total in contar_extensiones(opciones.carpeta).most_common():
        print(f"{total:>8}  {extension or '(sin extensión)'}")


if __name__ == "__main__":
    main()
