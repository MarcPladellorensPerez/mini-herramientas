import tempfile
import unittest
from pathlib import Path

from extensiones import contar_extensiones


class PruebasExtensiones(unittest.TestCase):
    def test_cuenta_por_extension(self):
        with tempfile.TemporaryDirectory() as temporal:
            carpeta = Path(temporal)
            for nombre in ("a.txt", "sub/b.TXT", "LEEME", ".git/c.txt"):
                ruta = carpeta / nombre
                ruta.parent.mkdir(exist_ok=True)
                ruta.touch()
            self.assertEqual(contar_extensiones(carpeta), {".txt": 2, "": 1})


if __name__ == "__main__":
    unittest.main()
