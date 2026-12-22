# mini-herramientas

Herramientas pequeñas para la terminal. Solo necesitan Python 3.11 o posterior.

## duplicados.py

Busca archivos con contenido idéntico, también en subcarpetas. No borra nada.
Ignora los enlaces simbólicos y las subcarpetas ocultas, como `.git`.

```bash
python3 duplicados.py ~/Descargas
```

Los archivos vacíos no se tienen en cuenta. Con `--minimo` se ignoran también los pequeños:

```bash
python3 duplicados.py ~/Descargas --minimo 1000000
```

## Pruebas

```bash
python3 -m unittest
```
