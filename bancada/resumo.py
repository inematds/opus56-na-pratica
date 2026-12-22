#!/usr/bin/env python3
"""resumo.py — junta tempo, tokens, abertura sem erro e notas do júri numa tabela e num JSON sem as páginas.

  python3 resumo.py <pasta --saida da bancada> [--grava resultados.json]
"""
import argparse
import json
import statistics as st
from collections import defaultdict
from pathlib import Path


def le(pasta):
    return {p.stem: json.loads(p.read_text()) for p in sorted(pasta.glob("*.json"))} if pasta.exists() else {}


def consolida(S):
    bruto, fotos, juri = le(S / "bruto"), le(S / "fotos"), le(S / "juri")
    notas = defaultdict(list)
    for folha in juri.values():
        for nome, v in folha.items():
            notas[nome].append(float(v["nota"]))
    grupos = defaultdict(list)
    for nome, r in bruto.items():
        x = {k: r[k] for k in ("tarefa", "jeito", "modelo", "rodada", "esforco", "segundos", "tokens_saida")}
        x["notas"] = notas.get(nome, [])
        x.update(fotos.get(nome, {}))
        if r["tarefa"] == "texto":
            x["resposta"] = r["resposta"]
        grupos[(r["tarefa"], r["jeito"], r["modelo"])].append(x)
    linhas = []
    for (t, j, m), xs in sorted(grupos.items()):
        por_pagina = [st.mean(x["notas"]) for x in xs if x["notas"]]
        linhas.append({"tarefa": t, "jeito": j, "modelo": m, "n": len(xs),
                       "nota_media": round(st.mean(por_pagina), 2) if por_pagina else None,
                       "nota_min": round(min(por_pagina), 2) if por_pagina else None, "nota_max": round(max(por_pagina), 2) if por_pagina else None,
                       "segundos_mediana": round(st.median(x["segundos"] for x in xs), 1), "tokens_mediana": round(st.median(x["tokens_saida"] for x in xs)),
                       "com_erro_js": sum(bool(x.get("erros")) for x in xs), "estoura_no_celular": sum(bool(x.get("estoura_no_celular")) for x in xs)})
    return {"linhas": linhas, "paginas": [x for xs in grupos.values() for x in xs]}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("saida"); ap.add_argument("--grava")
    a = ap.parse_args(); d = consolida(Path(a.saida).expanduser())
    print("| tarefa | jeito | modelo | n | nota (mín–máx) | tempo | tokens | erro JS | estoura no celular |\n|---|---|---|---|---|---|---|---|---|")
    for l in d["linhas"]:
        nota = "–" if l["nota_media"] is None else f"{l['nota_media']} ({l['nota_min']}–{l['nota_max']})"
        print(f"| {l['tarefa']} | {l['jeito']} | {l['modelo']} | {l['n']} | {nota} | {l['segundos_mediana']} s | {l['tokens_mediana']} | {l['com_erro_js']} | {l['estoura_no_celular']} |")
    if a.grava:
        Path(a.grava).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n")


if __name__ == "__main__":
    main()
