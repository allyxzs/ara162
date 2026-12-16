import json
import os
import sys
import threading
import unittest
import urllib.request
from http.server import ThreadingHTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from documentos_profissionais import core  # noqa: E402
from documentos_profissionais.server import fazer_handler  # noqa: E402


class TestAnalise(unittest.TestCase):
    def test_email_demo_nota_alta(self):
        r = core.analisar(core.EMAIL_DEMO)
        self.assertGreaterEqual(r["nota"], 70)
        self.assertEqual(r["checklist_total"], 6)

    def test_curriculo_demo_checklist(self):
        r = core.analisar(core.CURRICULO_DEMO)
        self.assertEqual(r["checklist_cumpridos"], r["checklist_total"])
        self.assertEqual(r["checklist_total"], 7)

    def test_email_fraco_gera_sugestoes(self):
        r = core.analisar({"tipo": "email", "titulo": "oi",
                           "texto": "preciso daquilo que combinamos ontem na reunião longa"})
        self.assertLess(r["nota"], 60)
        self.assertTrue(r["sugestoes"])

    def test_tipo_invalido(self):
        with self.assertRaises(core.ErroDocumento):
            core.analisar({"tipo": "poema", "titulo": "x", "texto": "um dois três quatro cinco"})

    def test_texto_curto(self):
        with self.assertRaises(core.ErroDocumento):
            core.analisar({"tipo": "email", "titulo": "x", "texto": "oi"})

    def test_metricas_frases_longas(self):
        texto = " ".join(["palavra"] * 30) + ". Frase curta aqui."
        m = core.metricas(texto)
        self.assertEqual(m["frases_longas"], 1)
        self.assertGreater(m["palavras"], 30)

    def test_legibilidade_texto_simples_maior(self):
        simples = core.metricas("O gato dorme no sofá. A casa é azul e calma.")
        denso = core.metricas(
            "A implementação de mecanismos extraordinariamente complexos de "
            "governança corporativa contemporânea demanda reconsiderações "
            "institucionais aprofundadas e articulações interdepartamentais.")
        self.assertGreater(simples["legibilidade"], denso["legibilidade"])

    def test_apresentacao(self):
        r = core.analisar({
            "tipo": "apresentacao", "titulo": "Menos retrabalho, mais entregas",
            "texto": ("Imagine perder a sexta-feira refazendo relatórios. "
                      "Nesta apresentação, vamos ver o problema, a proposta e o "
                      "próximo passo. Por exemplo, em março foram 40 horas de "
                      "retrabalho. A proposta automatiza a coleta e revisa os "
                      "números. Proponho um piloto de duas semanas; decisão hoje?")})
        self.assertEqual(r["checklist_total"], 6)
        self.assertGreaterEqual(r["checklist_cumpridos"], 4)

    def test_modelo_todos_tipos(self):
        for tipo in core.TIPOS:
            self.assertTrue(core.modelo(tipo)["modelo"])

    def test_modelo_invalido(self):
        with self.assertRaises(core.ErroDocumento):
            core.modelo("carta")

    def test_demo_deterministica(self):
        self.assertEqual(core.demo(), core.demo())
        self.assertEqual(core.demo()["referencia"], "2026-12-16")

    def test_grafico_deterministico(self):
        svg = core.grafico_svg()
        self.assertEqual(svg, core.grafico_svg())
        self.assertIn("ARA 162", svg)


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = ThreadingHTTPServer(("127.0.0.1", 0), fazer_handler())
        cls.porta = cls.servidor.server_address[1]
        cls.thread = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()

    def _get(self, caminho):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.porta}{caminho}") as r:
            return r.status, r.read().decode("utf-8")

    def test_health(self):
        _, corpo = self._get("/api/health")
        d = json.loads(corpo)
        self.assertEqual(d, {"ok": True, "agente": "ara162", "porta": 1620})

    def test_pagina(self):
        status, corpo = self._get("/")
        self.assertEqual(status, 200)
        self.assertIn("Documentos Profissionais", corpo)

    def test_demo_api(self):
        _, corpo = self._get("/api/demo")
        self.assertEqual(json.loads(corpo)["agente"], "ara162")

    def test_post_analisar(self):
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}/api/analisar",
            data=json.dumps(core.EMAIL_DEMO).encode("utf-8"),
            headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req) as r:
            d = json.loads(r.read().decode("utf-8"))
        self.assertIn("nota", d)

    def test_post_invalido_400(self):
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}/api/analisar",
            data=b'{"tipo":"email","texto":"oi"}',
            headers={"Content-Type": "application/json"}, method="POST")
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(req)
        self.assertEqual(ctx.exception.code, 400)


if __name__ == "__main__":
    unittest.main()
