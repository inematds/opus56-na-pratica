#!/usr/bin/env python3
"""galeria.py — monta galeria/ com todas as páginas da bancada lado a lado.  uso: python3 galeria.py <pasta --saida>"""
import json
import re
import subprocess
import sys
from pathlib import Path

S, G = Path(sys.argv[1]).expanduser(), Path(__file__).resolve().parent / "galeria"
R = json.loads((Path(__file__).resolve().parent / "bancada/resultados.json").read_text())["paginas"]
nota = {(x["tarefa"], x["jeito"], x["modelo"], x["rodada"]): sum(x["notas"]) / len(x["notas"]) for x in R if x["notas"]}
(G / "paginas").mkdir(parents=True, exist_ok=True); (G / "fotos").mkdir(exist_ok=True)
JEITO = {"seco": "Pedido seco", "frase": "Com a frase", "direcao": "Com direção"}
TAREFA = {"site": "A página da padaria", "cena": "A cena 3D do farol"}
corpo = ""
for t in TAREFA:
    corpo += f'<h2 id="{t}">{TAREFA[t]}</h2>'
    for j in JEITO:
        corpo += f"<h3>{JEITO[j]}</h3><div class=g>"
        for m in ("claude-opus-5-5", "claude-opus-5-6"):
            for n in (1, 2, 3):
                nome = f"{t}__{j}__{m}__{n}"; curto = f"{t}-{j}-{m[-3:]}-{n}"
                h = (S / "pastas" / nome / "index.html").read_text()
                h = re.sub(r"(?<!\d)55[1-9]\d9\d{8}(?!\d)", "5500000000000", h)   # telefone inventado pode ser de alguém
                h = re.sub(r"\([1-9]\d\) ?9\d{4}[- ]\d{4}", "(00) 00000-0000", h)
                (G / "paginas" / f"{curto}.html").write_text(h)
                foto = S / "fotos" / f"{nome}-{'a' if t == 'site' else 'b'}.png"
                subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(foto), "-vf", "scale=640:-1", "-q:v", "4", str(G / "fotos" / f"{curto}.jpg")], check=True)
                v = m[-3:].replace("-", "."); q = f"{int(nota[t, j, m, n] * 10 + .5) / 10:.1f}".replace(".", ",")   # 1,25 vira 1,3, como no guia
                corpo += f'<a href="paginas/{curto}.html" target="_blank" rel="noopener"><img loading="lazy" width="640" height="360" src="fotos/{curto}.jpg" alt="{TAREFA[t]}, {JEITO[j].lower()}, Opus {v}, rodada {n}"><span><b>Opus {v}</b> · rodada {n} · nota {q}</span></a>'
        corpo += "</div>"
(G / "index.html").write_text(f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Galeria — Opus 5.6 na prática</title><style>
body{{margin:0;background:#0c0c10;color:#f5f5f7;font:16px/1.5 Inter,system-ui,sans-serif}}main{{max-width:1240px;margin:auto;padding:32px 20px}}
h1,h2,h3{{font-family:Sora,Inter,sans-serif}}h1,h3{{color:#FACC15}}h2{{margin-top:56px}}a{{color:#FACC15}}
.g{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}}.g a{{color:inherit;text-decoration:none;background:#17171d;border-radius:12px;overflow:hidden}}
.g a:focus-visible,.g a:hover{{outline:2px solid #FACC15}}img{{width:100%;height:auto;display:block}}.g span{{display:block;padding:10px 12px;font-size:.92rem}}
@media(max-width:700px){{.g{{grid-template-columns:1fr}}}}</style></head><body><main>
<p><a href="../guia/">← Opus 5.6 na prática</a></p><h1>As 36 páginas do teste</h1>
<p>Toque para abrir a página como o Claude entregou; só trocamos por zeros os telefones que ele inventou. São exemplos: a padaria, os preços e os contatos foram inventados pelo modelo. As cenas do farol pesam em celular simples. A nota é a média de duas avaliações às cegas.</p>
<p><a href="#site">Padaria</a> · <a href="#cena">Farol</a></p>{corpo}</main></body></html>""")
print("ok", len(list((G / "paginas").glob("*.html"))))
