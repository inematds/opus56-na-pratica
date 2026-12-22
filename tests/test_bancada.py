import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

B = Path(__file__).resolve().parent.parent / "bancada"
sys.path.insert(0, str(B))
import bancada
import resumo


class Bancada(unittest.TestCase):
    def ensaio(self, *extra):
        return subprocess.run([sys.executable, str(B / "bancada.py"), "--modelos", "a,b", "--saida", "~/x", "--ensaio", *extra], capture_output=True, text=True).stdout.strip()

    def test_conta_sem_chamar_o_claude(self):
        self.assertEqual(self.ensaio(), "42 chamadas")
        self.assertEqual(self.ensaio("--tarefas", "site", "--jeitos", "seco,direcao", "--rodadas", "1"), "4 chamadas")

    def test_meu_pedido_substitui_os_nossos(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "pedido.txt").write_text("Crie um cartaz."); (Path(d) / "direcao.txt").write_text("Azul.")
            self.assertEqual(self.ensaio("--meu", d, "--rodadas", "1"), "6 chamadas")

    def test_pedido_mudado_joga_fora_o_resultado_velho(self):
        with tempfile.TemporaryDirectory() as d:
            S, nome = Path(d), "meu__seco__m__1"
            for f in (f"bruto/{nome}.json", f"fotos/{nome}-a.png", f"fotos/{nome}.json", "juri/meu__1__1.json", "juri/meu__2__1.json"):
                (S / f).parent.mkdir(exist_ok=True); (S / f).write_text(json.dumps({"pedido": "velho"}))
            bancada.TAREFAS["meu"] = {"pedido": "velho", "direcao": ""}
            chamou, original = [], bancada.subprocess.run
            def falso(cmd, **k):
                chamou.append(cmd[0]); return original(["true"], capture_output=True, text=True)
            bancada.subprocess.run = falso
            try:
                self.assertEqual(bancada.roda(("meu", "seco", "m", 1), S, "low"), {"pedido": "velho"})
                self.assertEqual(chamou, [])
                bancada.TAREFAS["meu"]["pedido"] = "novo"
                bancada.roda(("meu", "seco", "m", 1), S, "low")
            finally:
                bancada.subprocess.run = original; del bancada.TAREFAS["meu"]
            self.assertIn("claude", chamou)
            self.assertEqual(sorted(p.name for p in S.glob("*/*") if p.is_file()), ["meu__2__1.json"])

    def test_os_tres_jeitos_partem_do_mesmo_pedido(self):
        for t in bancada.TAREFAS.values():
            seco = bancada.JEITOS["seco"](t)
            self.assertEqual(seco, t["pedido"])
            for j in ("frase", "direcao"):
                self.assertTrue(bancada.JEITOS[j](t).startswith(seco) and len(bancada.JEITOS[j](t)) > len(seco))

    def test_ambiente_nao_leva_chave_de_api(self):
        import os
        os.environ["ANTHROPIC_API_KEY"] = "x"
        self.assertNotIn("ANTHROPIC_API_KEY", bancada.ambiente())
        del os.environ["ANTHROPIC_API_KEY"]

    def test_resumo_junta_as_passadas_do_juri_por_pagina(self):
        with tempfile.TemporaryDirectory() as d:
            S = Path(d)
            for p in ("bruto", "fotos", "juri"):
                (S / p).mkdir()
            for n, nota in ((1, (4, 6)), (2, (8, 10))):
                nome = f"site__seco__m__{n}"
                (S / "bruto" / f"{nome}.json").write_text(json.dumps(dict(tarefa="site", jeito="seco", modelo="m", rodada=n, esforco="medium", segundos=10 * n, tokens_saida=100)))
                (S / "fotos" / f"{nome}.json").write_text(json.dumps(dict(erros=[], estoura_no_celular=n == 2)))
                for k, v in enumerate(nota):
                    (S / "juri" / f"site__{n}__{k}.json").write_text(json.dumps({nome: {"nota": v}}))
            l = resumo.consolida(S)["linhas"][0]
            self.assertEqual((l["nota_media"], l["nota_min"], l["nota_max"], l["estoura_no_celular"], l["segundos_mediana"]), (7, 5, 9, 1, 15))


if __name__ == "__main__":
    unittest.main()
