# Playbook: compare o seu pedido, do texto à galeria

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

## 1. O que você vai construir

Um teste com o **seu** trabalho: o mesmo pedido, seco e com direção, em uma ou mais versões do Claude, com fotos lado a lado.

```text
pedido.txt ──┬─▶ seco ─────┐
             ├─▶ + frase ──┼─▶ páginas ─▶ fotos ─▶ júri às cegas ─▶ tabela ─▶ você decide
direcao.txt ─┴─▶ + direção ┘
```

## 2. Antes de começar

| Precisa | Conferir | Custo (22/12/2026) |
|---|---|---|
| Claude Code com login feito | `claude --version` | o plano que você já tem |
| Python 3.10 ou mais novo | `python3 --version` | grátis |
| Node, Playwright e ffmpeg (fotos) | `node --version` · `ffmpeg -version` | grátis |
| Codex com login feito (júri, opcional) | `codex --version` | o plano que você já tem |

A pasta de saída precisa ficar dentro da sua pasta pessoal.

## 3. As pastas

```text
opus56-na-pratica/      o kit
~/meu-teste/
├── pedido.txt          o que você quer
├── direcao.txt         as seis linhas, num parágrafo
└── saida/              criada pelo teste
    ├── pastas/         cada página, em index.html
    ├── bruto/          tempo e tokens
    ├── fotos/          as fotos e o que elas acusaram
    └── juri/           as notas
```

## 4. Passo a passo

### 4.1 Baixar e testar o kit · 🧠

```bash
git clone https://github.com/inematds/opus56-na-pratica && cd opus56-na-pratica
python3 -m unittest discover -s tests
```

Esperado: a última linha é `OK`.

### 4.2 Escrever o pedido e a direção · 🧠

```bash
mkdir -p ~/meu-teste
echo "Crie um cartaz de tela para a feira de troca de livros do bairro, no sábado às 9h." > ~/meu-teste/pedido.txt
echo "cartaz de papel recortado, três cores, título enorme, um livro aberto como assunto. Evite degradê e emoji." > ~/meu-teste/direcao.txt
```

Use as seis perguntas de [direcao.md](direcao.md). O programa acrescenta sozinho que tudo deve caber num só arquivo, sem nada de fora.

### 4.3 Contar antes de gastar · ⚙️

```bash
python3 bancada/bancada.py --modelos claude-opus-5-6 --meu ~/meu-teste --jeitos seco,direcao --rodadas 1 --saida ~/meu-teste/saida --ensaio
```

Esperado: `2 chamadas`.

### 4.4 Fazer as páginas · 🤖

O mesmo comando, sem `--ensaio`. Esperado: `2 de 2 ok`. No nosso teste, cada página levou de 1 a 10 minutos. Parou no meio? Repita: ele só faz o que falta. Se você mudar o pedido ou a direção, ele refaz as páginas que mudaram e joga fora as fotos e notas antigas delas.

### 4.5 Fotografar · ⚙️

```bash
NODE_PATH=$(npm root -g) node bancada/fotos.mjs ~/meu-teste/saida
```

Cada linha traz: nome, erros, arquivos buscados fora e largura no celular. Esperado: `0 0 390`. Largura maior que 390 quer dizer que a página passa da tela.

### 4.6 Júri às cegas, opcional · 🤖

```bash
python3 bancada/juri.py ~/meu-teste/saida --modelo <MODELO_DO_CODEX>
python3 bancada/resumo.py ~/meu-teste/saida
```

Use uma IA que não fez as páginas. Diferença menor que 1 ponto, com poucas rodadas, é empate.

### 4.7 Decidir · 🧠

Abra `saida/pastas/*/index.html` no computador e no celular. O assunto aparece? Dá para ler tudo? Algum dado foi inventado?

## 5. Quando der errado

| Aconteceu | Correção |
|---|---|
| O júri diz `PULOU … faltam folhas` | rode as fotos de novo; ele só avalia rodada completa |
| Uma cena 3D demora muito na foto | sem placa de vídeo é normal; o programa espera até 4 minutos por foto |
| O júri diz `ERRO` | a IA não devolveu as notas, em geral por limite do plano; repita quando o limite voltar |
| A página saiu sem o assunto | mude a direção para dizer o que tem de aparecer e faça de novo |

## 6. Próximos passos

Com três rodadas (`--rodadas 3`) a comparação fica mais firme. Troque `--modelos` quando sair outra versão e guarde o mesmo pedido: é ele que permite comparar.
