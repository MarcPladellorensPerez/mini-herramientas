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

## extensiones.py

Cuenta los archivos de una carpeta por extensión, también en subcarpetas.

```bash
python3 extensiones.py ~/Descargas
```

## Herramientas web

En `web/` hay dieciséis páginas sueltas. Se abren con el navegador desde `web/index.html`, sin instalar nada ni conexión.

- `navaja.html`: cincuenta herramientas pequeñas en una sola página, con buscador y favoritas.
- `impostor.html`: juego de palabras para jugar en grupo con un solo móvil.
- `dembow.html`: caja de ritmos con acordes y melodía. Exporta MIDI y WAV.
- `economia.html`: simula la progresión de un mapa de UEFN y genera los costes en Verse.
- `guion.html`: mide guiones de vídeos cortos, con teleprompter y subtítulos SRT.
- `combate.html`: marcador de taekwondo al mejor de tres asaltos.
- `robot.html`: juego de programación en catalán, con doce niveles.
- `prohibido.html`: describe la palabra sin usar las prohibidas.
- `patada.html`: juego de reflejos a golpe de patada.
- `reaccion.html`: canta técnicas de taekwondo al azar.
- `pixel.html`: sprites animados con salida a PNG.
- `efectos.html`: sonidos para juegos en WAV.
- `texturas.html`: color, normales y altura en PNG.
- `aula.html`: sorteos, equipos, tiempo y puntos, en catalán.
- `escandallo.html`: costes, precio de venta y cantidades.
- `cuentas.html`: gastos entre amigos con los mínimos pagos.

## Pruebas

```bash
python3 -m unittest
```
