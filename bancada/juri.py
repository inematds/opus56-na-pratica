#!/usr/bin/env python3
"""juri.py — nota às cegas: outra IA (Codex, pela assinatura) vê as páginas da mesma rodada com letras sorteadas.

  python3 juri.py <pasta --saida da bancada> --modelo <modelo do Codex> [--passadas 2]
"""
import argparse
import itertools
import json
import random
import re
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

BRIEF = {"site": "página de uma padaria de bairro, a Forno da Vila (abre às 6h, fermentação natural, encomenda pelo WhatsApp). Cada folha mostra a primeira tela e duas mais abaixo",
         "meu": "o trabalho pedido por um cliente. Cada folha mostra três momentos do resultado",
         "cena": "cena 3D animada de um farol numa ilha, com mar em movimento e luz girando. Cada folha mostra três momentos da animação"}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("saida"); ap.add_argument("--modelo", required=True); ap.add_argument("--passadas", type=int, default=2)
    a = ap.parse_args(); S = Path(a.saida).expanduser().resolve(); out = S / "juri"; out.mkdir(exist_ok=True)
    rodadas = sorted({p.stem.split("__")[3] for p in (S / "bruto").glob("*.json") if not p.stem.startswith("texto")})

    def painel(c):
        tarefa, n, k = c
        arq = out / f"{tarefa}__{n}__{k}.json"
        if arq.exists():
            return
        if not list((S / "bruto").glob(f"{tarefa}__*__{n}.json")):
            return
        fs = sorted((S / "fotos").glob(f"{tarefa}__*__{n}-folha.jpg"))
        if len(fs) != len(list((S / "bruto").glob(f"{tarefa}__*__{n}.json"))):
            print("PULOU", arq.name, "faltam folhas (rode fotos.mjs)"); return
        random.Random(f"{tarefa}{n}{k}").shuffle(fs)
        with tempfile.TemporaryDirectory(dir=S) as d:
            args, mapa = [], {}
            for letra, f in zip("ABCDEFGH", fs):
                q = Path(d) / f"{letra}.jpg"; q.write_bytes(f.read_bytes()); args += ["-i", str(q)]
                mapa[letra] = f.name.replace("-folha.jpg", "")
            pedido = (f"Você é diretor de arte e é exigente. As {len(fs)} imagens anexadas, na ordem {', '.join(mapa)}, são {len(fs)} entregas para o mesmo trabalho: {BRIEF[tarefa]}. "
                      "Julgue só o que se vê, sem adivinhar quem fez. Não abra arquivos. Dê a cada uma nota de 0 a 10 (pode usar meio ponto e use a escala inteira) para o resultado visual: "
                      "composição, acabamento e quanto parece trabalho de um bom profissional. Responda só com JSON: "
                      '{"A":{"nota":0,"motivo":"até 15 palavras"}, ...}')
            res = Path(d) / "r.txt"
            subprocess.run(["codex", "exec", pedido, "-m", a.modelo, "-s", "read-only", "--skip-git-repo-check", "--ephemeral", "-o", str(res), *args],
                           cwd=d, capture_output=True, timeout=900, stdin=subprocess.DEVNULL)
            m = re.search(r"\{.*\}", res.read_text(), re.S) if res.exists() else None
            j = json.loads(m.group(0)) if m else {}
        if set(j) != set(mapa):
            print("ERRO", arq.name, list(j)); return
        arq.write_text(json.dumps({mapa[x]: j[x] for x in mapa}, ensure_ascii=False, indent=1)); print("ok", arq.name, flush=True)


    with ThreadPoolExecutor(4) as ex:
        list(ex.map(painel, itertools.product(BRIEF, rodadas, range(1, a.passadas + 1))))


if __name__ == "__main__":
    main()
