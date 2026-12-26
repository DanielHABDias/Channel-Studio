import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

import variedade

LIVRE = ["Cara, o Knull perdeu pro próprio filho.", "Em 2018, na Venom 3, ele aparece preso num planeta inteiro feito de simbionte, e ninguém ali sabe que está pisando em cima dele.", "Pô.", "Aí vem o Eddie."]


def projeto(pasta, falas, beats, tipo="long"):
    d = Path(pasta); d.mkdir()
    d.joinpath("project.json").write_text(json.dumps({"productionId": d.name, "type": tipo, "motion": {"beats": beats},
        "creative": {"script": {"chapters": [{"id": "c", "blocks": [{"id": f"b{i}", "type": "narration", "text": t} for i, t in enumerate(falas)]}]}}}))
    return str(d)


def beat(i, cena, dur, **k):
    return {"id": f"b{i}", "scene": cena, "duration": dur, "props": {"midia": f"media:{i}"}, **k}


def rodar(*a):
    s = io.StringIO()
    with contextlib.redirect_stdout(s):
        variedade.main(list(a))
    return s.getvalue()


class Variedade(unittest.TestCase):
    def test_video_variado_passa(self):
        cenas = ["evidencia", "titulo", "evidencia", "aparte", "comparacao", "evidencia", "numero", "evidencia", "frase", "evidencia", "pagina", "cta"]
        b = [beat(i, c, 1 + (i * 7 % 5) * 1.3, transicao=["fluida", "empurrar", "corte"][i % 3]) for i, c in enumerate(cenas)]
        with tempfile.TemporaryDirectory() as t:
            self.assertIn("nada encontrado", rodar(projeto(f"{t}/A", LIVRE, b)))

    def test_marcas_e_ritmo_igual(self):
        b = [beat(i, "titulo", 2) for i in range(14)]
        with tempfile.TemporaryDirectory() as t:
            r = rodar(projeto(f"{t}/A", ["O Thanos não é um vilão, é um espelho.", "E isso muda tudo."], b))
        for x in ("contraste pronto", "fecho vazio", "beats quase iguais", "mesmo tipo de cena", "das passagens"):
            self.assertIn(x, r)

    def test_formula_repetida(self):
        b = [beat(i, c, 2 + i) for i, c in enumerate(["titulo", "evidencia", "aparte", "numero", "frase", "cta"])]
        with tempfile.TemporaryDirectory() as t:
            v, *ant = [projeto(f"{t}/{n}", LIVRE, b) for n in "ABCD"]
            curto = projeto(f"{t}/S", LIVRE, b, "short")
            r = rodar(v, *ant, curto)
        self.assertIn("[FÓRMULA] abertura", r)
        self.assertIn("com 3 anterior", r)


if __name__ == "__main__":
    unittest.main()
