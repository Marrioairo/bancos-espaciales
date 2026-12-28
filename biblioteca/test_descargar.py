"""Pruebas sin internet: python -m unittest -v (desde esta carpeta)."""
import hashlib
import http.server
import os
import tempfile
import threading
import unittest

import descargar

DATOS = bytes(range(256)) * 4096
SHA = hashlib.sha256(DATOS).hexdigest()


class Servidor(http.server.BaseHTTPRequestHandler):
    rangos = True
    pedidos = []

    def do_GET(self):
        rango = self.headers.get("Range")
        Servidor.pedidos.append(rango)
        if rango and Servidor.rangos:
            inicio = int(rango.split("=")[1].split("-")[0])
            if inicio >= len(DATOS):
                self.send_response(416)
                self.end_headers()
                return
            cuerpo = DATOS[inicio:]
            self.send_response(206)
        else:
            cuerpo = DATOS
            self.send_response(200)
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def log_message(self, *a):
        pass


class Descarga(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        os.environ["no_proxy"] = os.environ["NO_PROXY"] = "127.0.0.1"
        cls.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Servidor)
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
        cls.url = f"http://127.0.0.1:{cls.srv.server_port}/a.bin"

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def setUp(self):
        Servidor.rangos, Servidor.pedidos = True, []
        self.dir = tempfile.TemporaryDirectory()
        self.destino = os.path.join(self.dir.name, "sub", "a.bin")

    def tearDown(self):
        self.dir.cleanup()

    def parcial(self, contenido):
        os.makedirs(os.path.dirname(self.destino))
        with open(self.destino + ".parcial", "wb") as f:
            f.write(contenido)

    def leer(self):
        with open(self.destino, "rb") as f:
            return f.read()

    def test_descarga_y_verifica(self):
        self.assertEqual(descargar.bajar(self.url, self.destino, SHA), "descargado")
        self.assertEqual(self.leer(), DATOS)

    def test_no_repite_lo_que_ya_esta(self):
        descargar.bajar(self.url, self.destino, SHA)
        self.assertEqual(descargar.bajar(self.url, self.destino, SHA), "ya estaba")
        self.assertEqual(len(Servidor.pedidos), 1)

    def test_reanuda(self):
        self.parcial(DATOS[:1000])
        descargar.bajar(self.url, self.destino, SHA)
        self.assertEqual(Servidor.pedidos, ["bytes=1000-"])
        self.assertEqual(self.leer(), DATOS)

    def test_servidor_sin_reanudacion_empieza_de_cero(self):
        Servidor.rangos = False
        self.parcial(b"basura")
        descargar.bajar(self.url, self.destino, SHA)
        self.assertEqual(self.leer(), DATOS)

    def test_parcial_que_sobra(self):
        self.parcial(DATOS + b"x")
        descargar.bajar(self.url, self.destino, SHA)
        self.assertEqual(self.leer(), DATOS)

    def test_codigo_equivocado_no_deja_archivo(self):
        with self.assertRaises(OSError):
            descargar.bajar(self.url, self.destino, "0" * 64)
        self.assertFalse(os.path.exists(self.destino))
        self.assertFalse(os.path.exists(self.destino + ".parcial"))


class Catalogo(unittest.TestCase):
    INDICE = ('<a href="x_2025-06.zim">x</a> <a href="x_2026-10.zim">x</a> '
              '<a href="x_2026-07a.zim">x</a> <a href="x_nopic_2027-01.zim">y</a>')

    def test_elige_la_fecha_mas_nueva_del_nombre_exacto(self):
        self.assertEqual(descargar.ultimo_nombre(self.INDICE, "x"), "x_2026-10.zim")

    def test_nombre_ausente(self):
        self.assertIsNone(descargar.ultimo_nombre(self.INDICE, "z"))

    def test_los_niveles_son_acumulativos(self):
        uno, dos = {p for _, p, _ in descargar.tareas(1)}, {p for _, p, _ in descargar.tareas(2)}
        self.assertTrue(uno < dos)

    def test_nivel_3_no_duplica_wikipedia(self):
        textos = [p for _, p, _ in descargar.tareas(3)]
        self.assertEqual(sum("Wikipedia completa" in t or "con imágenes" in t for t in textos), 1)


if __name__ == "__main__":
    unittest.main()
