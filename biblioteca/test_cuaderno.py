"""Pruebas del cuaderno: python -m unittest -v"""
import http.server
import json
import os
import tempfile
import threading
import unittest
import urllib.error
import urllib.parse
import urllib.request

import cuaderno

RECETA = """## Recetas
### Atole de avena
Usa 1 taza de avena y 4 tazas de agua. Hierve a fuego lento 10 minutos moviendo.
### Frijoles de olla
Cubre 500 g de frijol con 2 litros de agua. Cuece 2 a 3 horas. Sal al final.
"""


def abridor():
    return urllib.request.build_opener(urllib.request.ProxyHandler({}))


class Base(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.fuentes = os.path.join(self.dir.name, "fuentes")
        os.makedirs(self.fuentes)
        self.escribir("recetas.md", RECETA)
        self.ruta_db = os.path.join(self.dir.name, "i.db")
        self.db = cuaderno.abrir_indice(self.ruta_db)
        cuaderno.indexar(self.fuentes, self.db, decir=lambda *_: None)

    def tearDown(self):
        self.db.close()
        self.dir.cleanup()

    def escribir(self, nombre, texto):
        with open(os.path.join(self.fuentes, nombre), "w", encoding="utf-8") as f:
            f.write(texto)


class Indice(Base):
    def test_encuentra_la_receta_aunque_no_lleve_acentos(self):
        self.assertIn("Atole", cuaderno.buscar(self.db, "¿cómo hago atóle?")[0][1])

    def test_no_devuelve_nada_de_un_tema_ausente(self):
        self.assertEqual(cuaderno.buscar(self.db, "¿cuál es la capital de Francia?"), [])

    def test_borrar_un_archivo_lo_saca_del_indice(self):
        os.remove(os.path.join(self.fuentes, "recetas.md"))
        cuaderno.indexar(self.fuentes, self.db, decir=lambda *_: None)
        self.assertEqual(cuaderno.buscar(self.db, "atole"), [])

    def test_un_pdf_roto_avisa_y_no_tumba_lo_demas(self):
        self.escribir("roto.pdf", "esto no es un pdf")
        avisos = cuaderno.indexar(self.fuentes, self.db, decir=lambda *_: None)
        self.assertIn("roto.pdf", avisos)
        self.assertTrue(cuaderno.buscar(self.db, "atole"))

    def test_partir_respeta_el_tamano(self):
        trozos = cuaderno.partir("palabra " * 1000, 200)
        self.assertTrue(all(len(t) <= 200 for t in trozos))
        self.assertEqual(sum(t.split().count("palabra") for t in trozos), 1000)


class Comprobacion(unittest.TestCase):
    F = [("recetas.md", "Atole", "Usa 1 taza de avena y 4 tazas de agua.\nHierve 10 minutos.")]

    def revisar(self, respuesta, *citas):
        return cuaderno.comprobar({"respuesta": respuesta, "citas": [{"fragmento": 1, "texto": c} for c in citas]}, self.F)

    def test_cita_real_y_cifras_respaldadas(self):
        r = self.revisar("1. Mezcla 1 taza de avena con 4 de agua.", "1 taza de avena y 4 tazas de agua")
        self.assertEqual(r["estado"], "comprobada")

    def test_cita_inventada(self):
        r = self.revisar("Agrega canela.", "Agrega una raja de canela")
        self.assertEqual(r["estado"], "dudosa")
        self.assertEqual(r["citas_falsas"], ["Agrega una raja de canela"])

    def test_cifra_inventada_con_cita_real(self):
        r = self.revisar("Hierve 45 minutos.", "Hierve 10 minutos")
        self.assertEqual(r["estado"], "dudosa")
        self.assertEqual(r["cifras_sin_respaldo"], ["45 min"])

    def test_respuesta_sin_citas(self):
        self.assertEqual(self.revisar("Se hace con leche.")["estado"], "dudosa")

    def test_el_modelo_dice_que_no_esta(self):
        self.assertEqual(self.revisar("")["estado"], "no_esta")

    def test_cita_que_une_pasos_numerados_es_valida(self):
        f = [("r.md", "Tortillas", "1. Amasa bien la masa.\n2. Haz bolas y aplástalas.")]
        r = cuaderno.comprobar({"respuesta": "Amasa y haz bolas; aplástalas bien la masa.",
                                "citas": [{"fragmento": 1, "texto": "Amasa bien la masa. Haz bolas y aplástalas."}]}, f)
        self.assertEqual(r["estado"], "comprobada")

    def test_senala_el_paso_omitido(self):
        f = [("m.md", "Mordida", "1. Lavar con agua y jabón.\n2. **Rabia:** la vacuna es urgente.")]
        r = cuaderno.comprobar({"respuesta": "Lavar con agua y jabón.",
                                "citas": [{"fragmento": 1, "texto": "Lavar con agua y jabón"}]}, f)
        self.assertEqual(r["omitidos"], ["Rabia: la vacuna es urgente."])

    def test_unidad_cambiada(self):
        r = self.revisar("Hierve 10 horas.", "Hierve 10 minutos")
        self.assertEqual(r["estado"], "dudosa")

    def test_respuesta_copiada_sin_citas_es_valida(self):
        self.assertEqual(self.revisar("Usa 1 taza de avena y 4 tazas de agua. Hierve 10 minutos.")["estado"], "comprobada")

    def test_una_frase_anadida_sin_citas_no_pasa(self):
        r = self.revisar("Usa 1 taza de avena y 4 tazas de agua. Ponle mucha canela.")
        self.assertEqual(r["estado"], "dudosa")

    def test_un_dato_suelto_no_marca_pasos_omitidos(self):
        f = [("r.md", "Nixtamal", "Lleva 10 g de cal.\n1. Disuelve en agua.\n2. Deja reposar toda la noche.")]
        r = cuaderno.comprobar({"respuesta": "10 g de cal.", "citas": [{"fragmento": 1, "texto": "Lleva 10 g de cal"}]}, f)
        self.assertEqual((r["estado"], r["omitidos"]), ("comprobada", []))

    def test_cita_demasiado_corta_no_vale(self):
        self.assertEqual(self.revisar("Usa agua.", "agua")["estado"], "dudosa")


class Pagina(Base):
    def setUp(self):
        super().setUp()
        self.salida = {"citas": [{"fragmento": 1, "texto": "1 taza de avena y 4 tazas de agua"}],
                       "respuesta": "1 taza de avena y 4 de agua"}
        prueba = self

        class Motor(http.server.BaseHTTPRequestHandler):
            def do_POST(self):
                self.rfile.read(int(self.headers["Content-Length"]))
                cuerpo = json.dumps({"choices": [{"message": {"content": json.dumps(prueba.salida)}}]}).encode()
                self.send_response(200)
                self.send_header("Content-Length", str(len(cuerpo)))
                self.end_headers()
                self.wfile.write(cuerpo)

            def log_message(self, *a):
                pass

        self.motor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Motor)
        url = f"http://127.0.0.1:{self.motor.server_port}/v1/chat/completions"
        self.web = cuaderno.crear_servidor(self.fuentes, self.ruta_db, url, 0)
        for s in (self.motor, self.web):
            threading.Thread(target=s.serve_forever, daemon=True).start()

    def tearDown(self):
        for s in (self.motor, self.web):
            s.shutdown()
            s.server_close()
        super().tearDown()

    def get(self, ruta, host=None):
        peticion = urllib.request.Request(f"http://127.0.0.1:{self.web.server_port}{ruta}",
                                          headers={"Host": host} if host else {})
        with abridor().open(peticion, timeout=30) as r:
            return r.read().decode()

    def test_muestra_respuesta_comprobada_y_resalta_la_cita(self):
        pagina = self.get("/?p=atole")
        self.assertIn('class="aviso comprobada"', pagina)
        self.assertIn("<mark>1 taza de avena y 4 tazas de agua</mark>", pagina)

    def test_respuesta_dudosa_queda_escondida(self):
        self.salida = {"citas": [], "respuesta": "Ponle 9 huevos"}
        pagina = self.get("/?p=atole")
        self.assertIn('class="aviso dudosa"', pagina)
        self.assertIn("<details><summary>", pagina)

    def test_escapa_html_de_la_pregunta(self):
        self.assertNotIn("<script>", self.get("/?p=" + urllib.parse.quote("<script>alert(1)</script>")))

    def test_solo_entrega_archivos_indexados(self):
        self.assertIn("Atole", self.get("/fuente?f=recetas.md"))
        with self.assertRaises(urllib.error.HTTPError) as e:
            self.get("/fuente?f=../i.db")
        self.assertEqual(e.exception.code, 404)

    def test_rechaza_otro_nombre_de_equipo(self):
        with self.assertRaises(urllib.error.HTTPError) as e:
            self.get("/", host="sitio-ajeno.example")
        self.assertEqual(e.exception.code, 403)


if __name__ == "__main__":
    unittest.main()
