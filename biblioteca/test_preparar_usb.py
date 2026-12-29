"""Pruebas del armado de la USB: python -m unittest -v"""
import os
import tempfile
import unittest
import zipfile

import preparar_usb


class Armado(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.usb = os.path.join(self.dir.name, "usb")

    def tearDown(self):
        self.dir.cleanup()

    def existe(self, *partes):
        return os.path.exists(os.path.join(self.usb, *partes))

    def paquete(self, nombre, archivos):
        with zipfile.ZipFile(os.path.join(self.usb, "programas", nombre), "w") as z:
            for ruta in archivos:
                z.writestr(ruta, "x")

    def test_copia_programas_fuentes_y_lanzadores(self):
        preparar_usb.copiar_contenido(self.usb)
        for partes in (("cuaderno", "cuaderno.py"), ("fuentes", "Manual-supervivencia.md"), ("INICIAR.bat",),
                       ("iniciar.sh",), ("LEEME.txt",)):
            self.assertTrue(self.existe(*partes), partes)
        with open(os.path.join(self.usb, "INICIAR.bat"), "rb") as f:
            self.assertIn(b"\r\n", f.read())
        with open(os.path.join(self.usb, "iniciar.sh"), "rb") as f:
            self.assertNotIn(b"\r", f.read())

    def test_desempaca_y_dice_lo_que_falta(self):
        preparar_usb.copiar_contenido(self.usb)
        self.assertEqual(len(preparar_usb.desempacar(self.usb)), 4)
        self.paquete("python-1.nupkg", ["tools/python.exe", "tools/Lib/os.py", "otra/no.txt"])
        self.paquete("pypdf-1-py3-none-any.whl", ["pypdf/__init__.py"])
        faltan = preparar_usb.desempacar(self.usb)
        self.assertEqual(faltan, ["motor de IA", "modelo de IA"])
        self.assertTrue(self.existe("programas", "python-windows", "Lib", "os.py"))
        self.assertTrue(self.existe("programas", "vendor", "pypdf", "__init__.py"))
        self.assertFalse(self.existe("programas", "python-windows", "otra"))

    def test_rechaza_rutas_que_salen_de_la_carpeta(self):
        preparar_usb.copiar_contenido(self.usb)
        self.paquete("python-1.nupkg", ["tools/../../fuera.txt"])
        with self.assertRaises(ValueError):
            preparar_usb.desempacar(self.usb)


if __name__ == "__main__":
    unittest.main()
