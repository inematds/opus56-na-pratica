# Playbook: Compare your prompt from text to gallery

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

## 1. What you’ll build

A test using **your** own work. Run the same prompt on one or more versions of Claude, with and without direction, and compare screenshots side by side.

```text
pedido.txt ──┬─▶ seco ───────┐
             ├─▶ + frase ────┼─▶ pages ─▶ screenshots ─▶ blind review ─▶ table ─▶ you decide
direcao.txt ─┴─▶ + direction ┘
```

## 2. Before you start

| What you need | How to check | Cost (22/12/2026) |
|---|---|---|
| Claude Code, signed in | `claude --version` | your existing plan |
| Python 3.10 or newer | `python3 --version` | free |
| Node, Playwright, and ffmpeg (screenshots) | `node --version` · `ffmpeg -version` | free |
| Codex, signed in (optional, for blind review) | `codex --version` | your existing plan |

The output folder must be inside your home directory.

The Opus 5.6 in Practice kit’s outputs, `direcao.md`, and `RESULTADOS.md` are in Portuguese.

## 3. The folders

```text
opus56-na-pratica/      the kit
~/meu-teste/
├── pedido.txt          what you want
├── direcao.txt         the six lines in one paragraph
└── saida/              created by the test
    ├── pastas/         each page, in index.html
    ├── bruto/          time and token counts
    ├── fotos/          screenshots and the issues they revealed
    └── juri/           scores
```

## 4. Step by step

### 4.1 Download and test the kit · 🧠

```bash
git clone https://github.com/inematds/opus56-na-pratica && cd opus56-na-pratica
python3 -m unittest discover -s tests
```

The last line should read `OK`.

### 4.2 Write the prompt and direction · 🧠

```bash
mkdir -p ~/meu-teste
echo "Create a digital poster for the neighborhood book swap on Saturday at 9 a.m." > ~/meu-teste/pedido.txt
echo "Use a cut-paper style, three colors, and a huge headline. Make an open book the focal point. Avoid gradients and emojis." > ~/meu-teste/direcao.txt
```

Use the six questions in [direcao.md](direcao.md). The program automatically adds a requirement to put everything in a single self-contained file.

### 4.3 Count the calls before spending · ⚙️

```bash
python3 bancada/bancada.py --modelos claude-opus-5-6 --meu ~/meu-teste --jeitos seco,direcao --rodadas 1 --saida ~/meu-teste/saida --ensaio
```

You should see `2 chamadas` (2 calls).

### 4.4 Generate the pages · 🤖

Run the same command without `--ensaio`. You should see `2 de 2 ok` (2 of 2 succeeded). In our test, each page took 1 to 10 minutes. If the run stops partway through, rerun the command to generate only the missing pages. If you change the prompt or direction, the program regenerates the affected pages and discards their old screenshots and scores.

### 4.5 Take screenshots · ⚙️

```bash
NODE_PATH=$(npm root -g) node bancada/fotos.mjs ~/meu-teste/saida
```

Each line shows the page name, error count, number of files fetched from external sources, and width on mobile. The expected values are `0 0 390`. A width greater than 390 means the page extends beyond the screen.

### 4.6 Run an optional blind review · 🤖

```bash
python3 bancada/juri.py ~/meu-teste/saida --modelo <MODELO_DO_CODEX>
python3 bancada/resumo.py ~/meu-teste/saida
```

Use an AI that did not generate the pages. With only a few rounds, treat a difference of less than 1 point as a tie.

### 4.7 Decide · 🧠

Open `saida/pastas/*/index.html` on your computer and phone. Is the main subject visible? Can you read everything? Did the AI make up any details?

## 5. Troubleshooting

| What happened | How to fix it |
|---|---|
| The reviewer says `PULOU … faltam folhas` (SKIPPED … pages are missing) | Run the screenshot step again. The reviewer only scores complete rounds. |
| A 3D scene takes a long time to capture | This is normal without a graphics card. The program waits up to 4 minutes per screenshot. |
| The reviewer says `ERRO` (ERROR) | The AI did not return scores, usually because you reached a usage limit on your plan. Try again when the limit resets. |
| The page is missing the main subject | Update the direction to specify what must appear, then run the test again. |

## 6. Next steps

Run three rounds (`--rodadas 3`) for a more reliable comparison. When a new version comes out, update `--modelos` and keep the same prompt so you can compare the results.
