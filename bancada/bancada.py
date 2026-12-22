#!/usr/bin/env python3
"""bancada.py — o mesmo trabalho visual, pedido de três jeitos, em cada versão do Claude.

Usa o Claude Code da sua assinatura (`claude -p`), numa pasta de teste, sem as suas regras e skills pessoais.
GASTA a cota do seu plano: cada célula é uma chamada. Veja o total antes com --ensaio.

  python3 bancada.py --modelos claude-opus-5-5,claude-opus-5-6 --rodadas 3 --saida ~/resultado --ensaio

Com o seu trabalho: ponha pedido.txt e direcao.txt numa pasta e use --meu PASTA (faz só ele, no lugar dos nossos).

Repetir o comando continua de onde parou. A pasta de --saida precisa ficar dentro da sua home.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

COMUM = " Entregue um único arquivo index.html nesta pasta, com CSS e JavaScript dentro dele, sem biblioteca, fonte ou imagem de fora."
TAREFAS = {
    "site": {
        "pedido": "Crie a página de uma padaria de bairro chamada Forno da Vila, que abre às 6h, faz pão de fermentação natural e aceita encomenda pelo WhatsApp." + COMUM,
        "direcao": " Direção: revista de gastronomia impressa. Fundo creme, tinta marrom-escura e um só destaque cor de tijolo. Título enorme com serifa, que ocupa a primeira tela, "
                   "com um pão ilustrado em SVG entrando por trás das letras. Muito espaço vazio, colunas desiguais, linhas finas. Uma ação só: encomendar. "
                   "Evite cartões iguais lado a lado, degradê roxo e emoji."},
    "cena": {
        "pedido": "Crie uma cena 3D animada de um farol numa ilha, com o mar em movimento e a luz do farol girando. Ocupe a tela inteira e comece sozinha." + COMUM,
        "direcao": " Direção: maquete de mesa fotografada no fim da tarde. Câmera baixa, bem perto, girando devagar. Céu do laranja ao azul-escuro, neblina leve no horizonte. "
                   "O facho de luz é o assunto: aparece na neblina e clareia as pedras e a água quando passa. Pedras irregulares, espuma onde a onda encosta, uma janela acesa. "
                   "Evite céu chapado, mar de uma cor só e texto na tela."},
}
JEITOS = {"seco": lambda t: t["pedido"],
          "frase": lambda t: t["pedido"] + "\n\nMake visuals look better.",   # frase da documentação da Anthropic
          "direcao": lambda t: t["pedido"] + t["direcao"]}
TEXTO = ("Escreva a mensagem de WhatsApp que a padaria Forno da Vila vai mandar aos clientes avisando que, a partir de segunda, o pão de "
         "fermentação natural só sai por encomenda até as 18h do dia anterior. Responda só com a mensagem.")


def ambiente():
    env = {k: v for k, v in os.environ.items() if not (k.startswith(("CLAUDE", "ANTHROPIC")) and k != "CLAUDE_CONFIG_DIR")}
    env["CLAUDE_CODE_DISABLE_AUTO_MEMORY"] = "1"
    return env


def esquece(saida, nome, n):
    """O pedido mudou: tira o resultado, as fotos dessa página e as notas dessa rodada, para nada velho passar por novo."""
    tarefa = nome.split("__")[0]
    for f in [saida / "bruto" / f"{nome}.json", *saida.glob(f"fotos/{nome}*"), *saida.glob(f"juri/{tarefa}__{n}__*.json")]:
        f.unlink(missing_ok=True)


def roda(cel, saida, esforco):
    tarefa, jeito, modelo, n = cel
    nome = f"{tarefa}__{jeito}__{modelo}__{n}"
    arq = saida / "bruto" / f"{nome}.json"
    pedido = TEXTO if tarefa == "texto" else JEITOS[jeito](TAREFAS[tarefa])
    if arq.exists():
        velho = json.loads(arq.read_text())
        if velho.get("pedido", pedido) == pedido:
            return velho
        esquece(saida, nome, n)
    pasta = saida / "pastas" / nome
    shutil.rmtree(pasta, ignore_errors=True)
    pasta.mkdir(parents=True)
    subprocess.run(["git", "init", "-q"], cwd=pasta, check=True)
    cmd = ["claude", "-p", pedido, "--model", modelo, "--effort", esforco, "--setting-sources", "project", "--strict-mcp-config",
           "--no-session-persistence", "--output-format", "json"]
    cmd += ["--tools", ""] if tarefa == "texto" else ["--permission-mode", "acceptEdits", "--tools", "Read,Write,Edit"]
    r = {"tarefa": tarefa, "jeito": jeito, "modelo": modelo, "rodada": n, "esforco": esforco, "pedido": pedido}
    t0 = time.time()
    try:
        p = subprocess.run(cmd, cwd=pasta, env=ambiente(), capture_output=True, text=True, timeout=2400, stdin=subprocess.DEVNULL)
        fim = json.loads(p.stdout)
        if isinstance(fim, list):
            fim = next(e for e in reversed(fim) if e.get("type") == "result")
    except (subprocess.TimeoutExpired, ValueError, StopIteration) as e:
        r["erro"] = f"{type(e).__name__}: {str(e)[-200:]}"
        return r
    if fim.get("is_error"):
        r["erro"] = str(fim.get("result"))[:300]
        return r   # erro não é gravado: a próxima execução tenta de novo
    html = pasta / "index.html"
    if tarefa != "texto" and not html.exists():
        r["erro"] = "não gravou index.html: " + str(fim.get("result"))[:200]
        return r
    r.update(segundos=round(time.time() - t0, 1), voltas=fim["num_turns"], tokens_saida=fim["usage"]["output_tokens"],
             modelos=sorted(fim.get("modelUsage", {})), bytes_html=html.stat().st_size if html.exists() else 0, resposta=fim["result"])
    arq.parent.mkdir(parents=True, exist_ok=True)
    arq.write_text(json.dumps(r, ensure_ascii=False, indent=1))
    return r


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--modelos", required=True)
    ap.add_argument("--tarefas", default="site,cena,texto")
    ap.add_argument("--jeitos", default="seco,frase,direcao")
    ap.add_argument("--rodadas", type=int, default=3)
    ap.add_argument("--esforco", default="medium")
    ap.add_argument("--saida", required=True)
    ap.add_argument("--juntos", type=int, default=4)
    ap.add_argument("--meu", help="pasta com pedido.txt e direcao.txt")
    ap.add_argument("--ensaio", action="store_true", help="só mostra quantas chamadas faria")
    a = ap.parse_args()
    saida = Path(a.saida).expanduser().resolve()
    if a.meu:
        m = Path(a.meu).expanduser()
        TAREFAS["meu"] = {"pedido": (m / "pedido.txt").read_text().strip() + COMUM, "direcao": " Direção: " + (m / "direcao.txt").read_text().strip()}
        a.tarefas = "meu"
    cels = [(t, j, m, n) for n in range(1, a.rodadas + 1) for t in a.tarefas.split(",")
            for j in (["seco"] if t == "texto" else a.jeitos.split(",")) for m in a.modelos.split(",")]
    if a.ensaio:
        print(f"{len(cels)} chamadas")
        return 0
    def um(c):
        r = roda(c, saida, a.esforco)
        print(*c, r.get("erro") or f"{r['segundos']}s {r['tokens_saida']} tokens", flush=True)
        return r
    with ThreadPoolExecutor(a.juntos) as ex:
        rs = list(ex.map(um, cels))
    ruins = sum("erro" in r for r in rs)
    print(f"{len(rs) - ruins} de {len(rs)} ok")
    return 1 if ruins else 0


if __name__ == "__main__":
    sys.exit(main())
