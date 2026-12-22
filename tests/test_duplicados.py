import tempfile
import unittest
from pathlib import Path

from duplicados import buscar_duplicados


class PruebasDuplicados(unittest.TestCase):
    def setUp(self):
        temporal = tempfile.TemporaryDirectory()
        self.addCleanup(temporal.cleanup)
        self.carpeta = Path(temporal.name)

    def crear(self, nombre, texto):
        ruta = self.carpeta / nombre
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_text(texto)
        return ruta

    def test_encuentra_duplicados_en_subcarpetas(self):
        a = self.crear("a.txt", "hola")
        b = self.crear("sub/b.txt", "hola")
        self.crear("c.txt", "otro texto")
        self.assertEqual(buscar_duplicados(self.carpeta), [[a, b]])

    def test_tamano_minimo(self):
        self.crear("vacio1", "")
        self.crear("vacio2", "")
        a = self.crear("a.txt", "hola")
        b = self.crear("b.txt", "hola")
        self.assertEqual(buscar_duplicados(self.carpeta), [[a, b]])
        self.assertEqual(buscar_duplicados(self.carpeta, minimo=4), [[a, b]])
        self.assertEqual(buscar_duplicados(self.carpeta, minimo=5), [])

    def test_mismo_tamano_no_es_duplicado(self):
        self.crear("a.txt", "hola")
        self.crear("b.txt", "casa")
        self.assertEqual(buscar_duplicados(self.carpeta), [])

    def test_ignora_subcarpetas_ocultas(self):
        self.crear("a.txt", "hola")
        self.crear(".git/b.txt", "hola")
        self.assertEqual(buscar_duplicados(self.carpeta), [])


if __name__ == "__main__":
    unittest.main()
