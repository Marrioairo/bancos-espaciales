"""Pruebas de la búsqueda y del cliente del modelo: python -m unittest -v"""
import contextlib
import http.server
import io
import json
import threading
import unittest

import preguntar

# pregunta -> parte del título que debe salir entre las dos primeras
CASOS = {
    "¿Cómo desinfecto agua con cloro?": "Desinfectar",
    "Mi familiar está mareado y hay un anafre encendido": "Monóxido",
    "¿Puedo probar un hongo?": "silvestres",
    "me mordió un perro callejero": "Mordida de perro",
    "qué resistencia uso para un LED": "Electrónica",
    "como curtir una piel": "Pieles",
    "mi bebé tiene diarrea": "Diarrea",
    "cómo se arma un biodigestor": "Biodigestor",
    "alguien no respira": "No respira",
    "se atragantó un niño": "Atragantado",
    "como hago alcohol": "Alcohol",
    "el motor no arranca": "Mecánica",
}


class Busqueda(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.todas = preguntar.secciones(preguntar.manuales())

    def test_cada_pregunta_encuentra_su_seccion(self):
        for pregunta, esperado in CASOS.items():
            with self.subTest(pregunta):
                titulos = [t for _, t, _ in preguntar.buscar(pregunta, self.todas)]
                self.assertTrue(any(esperado in t for t in titulos), titulos)

    def test_sin_coincidencias(self):
        self.assertEqual(preguntar.buscar("xilofono zarzuela", self.todas), [])


class Modelo(unittest.TestCase):
    def test_envia_el_texto_del_manual_y_apaga_el_razonamiento(self):
        recibido = {}

        class Falso(http.server.BaseHTTPRequestHandler):
            def do_POST(self):
                recibido.update(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
                cuerpo = json.dumps({"choices": [{"message": {"content": " listo "}}]}).encode()
                self.send_response(200)
                self.send_header("Content-Length", str(len(cuerpo)))
                self.end_headers()
                self.wfile.write(cuerpo)

            def log_message(self, *a):
                pass

        srv = http.server.HTTPServer(("127.0.0.1", 0), Falso)
        threading.Thread(target=srv.handle_request, daemon=True).start()
        url = f"http://127.0.0.1:{srv.server_port}/v1/chat/completions"
        self.assertEqual(preguntar.resumir("¿agua?", [("a", "Agua", "hervir 1 minuto")], url), "listo")
        srv.server_close()
        self.assertIn("hervir 1 minuto", recibido["messages"][1]["content"])
        self.assertFalse(recibido["chat_template_kwargs"]["enable_thinking"])

    def test_sin_modelo_muestra_el_manual_y_avisa(self):
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            codigo = preguntar.main(["--ia", "--servidor", "http://127.0.0.1:1/x", "diarrea"])
        self.assertEqual(codigo, 1)
        self.assertIn("suero", salida.getvalue().lower())
        self.assertIn("Arráncalo", salida.getvalue())


if __name__ == "__main__":
    unittest.main()
