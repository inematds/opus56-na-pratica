# 🎯 Opus 5.6 in Practice

[![Opus 5.6 in Practice: learn to prompt with direction](guia/assets/banner-en.jpg)](https://inematds.github.io/opus56-na-pratica/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

A free guide and kit for anyone who asks Claude to create pages, screens, or scenes and wants to get beyond the same old look. We gave Opus 5.5 and Opus 5.6 the same tasks in three different ways and put all 36 pages side by side. Switching versions helped. Adding direction to the prompt helped more. The kit includes a six-line direction worksheet and the test so you can run it again with your own prompt.

## 📖 User guide

The full guide, including the landing page and step-by-step instructions, is at **https://inematds.github.io/opus56-na-pratica/guia/en/**

## Three views

| View | Where | Purpose |
|---|---|---|
| **Roadmap (learning path)** | [the guide](https://inematds.github.io/opus56-na-pratica/guia/en/) | understand the three approaches and when to use each one |
| **Playbook** | [PLAYBOOK.en.md](PLAYBOOK.en.md) | run your own comparison, from the prompt to the gallery |
| **Kit** | this repository | the direction worksheet, the test, and the [gallery](https://inematds.github.io/opus56-na-pratica/galeria/) |

## To get started, paste this prompt into Claude

```text
I want to create a page, screen, or scene that looks different from the rest. Before you make it, help me set the direction. Ask me what I want to create and who it is for. Then ask me these six questions, one at a time, with two examples for each: 1) What should this look like in the world outside the internet? 2) What should the background be, and what should the single accent color be? 3) What should people see first? 4) How should the elements be arranged on the screen? 5) What is the single action or movement? 6) What am I tired of seeing and want to avoid? Put it all together in a paragraph of up to 90 words, show it to me, and wait for my approval before you start. Do not make up prices, phone numbers, addresses, or testimonials. At the end, check that the main subject is visible, that everything is readable, and that it all fits on a phone screen. If you cannot view the result, give me a checklist of what to look for.
```

**Where can I download the kit?** Download the folder of files from **https://github.com/inematds/opus56-na-pratica**. It requires no installer.

## What we measured (22/12/2026)

Average scores from a blind panel, on a scale of 0 to 10.

| Task | Version | Bare prompt | With Anthropic’s phrase | With direction |
|---|---|---|---|---|
| Bakery page | Opus 5.5 | 5.8 | 7.3 | 8.8 |
| Bakery page | Opus 5.6 | 7.3 | 8.9 | 8.0 |
| 3D lighthouse scene | Opus 5.5 | 5.0 | 7.1 | 6.3 |
| 3D lighthouse scene | Opus 5.6 | 6.8 | 5.9 | 8.8 |

Opus 5.6 finished faster in all 18 comparisons (32% less time overall). One of its 18 pages omitted the main subject, leaving a lighthouse scene without a lighthouse. These results come from three rounds across two tasks and illustrate what happened in this test. See the full results in [bancada/RESULTADOS.md](bancada/RESULTADOS.md).

## How much it costs

The guide and the kit are free. To ask for the page, you need a paid Claude plan; check the price on the official site. Each request counts against your plan's limit, and the kit doesn't use an API key. The test is optional and uses a lot more; the judging also uses your ChatGPT plan.

- **🧠 AI:** Help write the direction and build the pages, in Claude. In the optional test, Codex does the judging and gives the scores.
- **⚙️ Software, no AI:** Count the requests before the test, take screenshots of the pages, and add up scores and time. None of this uses AI.

## What’s in the kit

This kit helps you tell Claude how you want a page, screen, or scene to look, and compare the results of your prompt with and without that direction. Here’s what you get:

**The main pieces**

- **[Direction sheet (in Portuguese)](direcao.md)**: gives you six questions to answer before you ask, with two ready-made examples and three things to check at the end.
- **[Three-approach test](bancada/bancada.py)**: asks Claude for the same work three different ways and saves each page; it accepts your own prompt and counts the calls beforehand.
- **[Page photographer](bancada/fotos.mjs)**: takes a screenshot of each page on desktop and phone; notes errors, whether the page tries to load files from the internet, and whether it is wider than the screen.
- **[Blind jury](bancada/juri.py)**: shows the screenshots to another AI, Codex, under randomly assigned letters, and saves each page's 0 to 10 score and the reason for it.
- **[Final table](bancada/resumo.py)**: combines scores, time, tokens (chunks of generated text), errors, and pages too wide for a phone into a single table.

**What else is included**

- **[Playbook](PLAYBOOK.en.md)**: teaches you how to set up your own comparison step by step, with the expected result and what to do when something goes wrong.
- **[Gallery of 36 pages](galeria/index.html)**: shows the Opus 5.5 and Opus 5.6 pages side by side, with a screenshot and a score; tap any one to open it.
- **[Results from our test (in Portuguese)](bancada/RESULTADOS.md)**: explains what we measured on December 22, 2026: scores, time, what went wrong, and the limits of the test.
- **[Test data](bancada/resultados.json)**: stores the numbers for each page and the WhatsApp messages from the test, for anyone who wants to redo the math.
- **[Gallery builder](galeria.py)**: rebuilds the gallery of our 36 pages from the test folder; it was not made for your own prompt.
- **[Kit tests](tests/test_bancada.py)**: checks that the program counts the calls, redoes what changed, and adds up the scores correctly, without using up your plan.

---

## The process, from start to finish

🧠 You, with AI assistance · ⚙️ Script · 🤖 `claude -p` or `codex exec`.

| # | Step | Command | Who |
|---|---|---|---|
| 1 | Download the kit | `git clone https://github.com/inematds/opus56-na-pratica && cd opus56-na-pratica` | 🧠 |
| 2 | Write the direction | fill in the six lines in [direcao.md](direcao.md) | 🧠 |
| 3 | Send the prompt | the prompt + the direction paragraph | 🧠 |
| 4 | Count the test calls (optional) | `python3 bancada/bancada.py --modelos claude-opus-5-5,claude-opus-5-6 --saida ~/teste-direcao --ensaio` | ⚙️ |
| 5 | Run the test (uses your plan allowance) | the same command without `--ensaio` | 🤖 |
| 6 | Take screenshots of the pages | `NODE_PATH=$(npm root -g) node bancada/fotos.mjs ~/teste-direcao` | ⚙️ |
| 7 | Run the blind review (uses your ChatGPT plan allowance) | `python3 bancada/juri.py ~/teste-direcao --modelo <MODELO_DO_CODEX>` | 🤖 |
| 8 | Tally the results | `python3 bancada/resumo.py ~/teste-direcao` | ⚙️ |
| 9 | Open and decide | review the pages on desktop and mobile | 🧠 |

## Technical setup

**To use the direction worksheet**, there is nothing to install. **For the test**, you need Claude Code with an active login and Python 3.10 or later. **For screenshots**, you need Node, Playwright with Chromium (`npm i -g playwright && npx playwright install chromium`), and ffmpeg. **For the blind review**, you need Codex with an active login. Tested on Linux with Claude Code 2.1.355.

The kit’s outputs, `direcao.md`, and `RESULTADOS.md` are in Portuguese.

| Path | Purpose |
|---|---|
| `direcao.md` | the six lines and the two texts we used |
| `bancada/bancada.py` | creates each page without using your personal rules and skills |
| `bancada/fotos.mjs` | takes screenshots and records errors, external requests, and mobile width |
| `bancada/juri.py` | scores the pages blind using randomly assigned letters |
| `bancada/resumo.py` | produces the final table |
| `bancada/RESULTADOS.md` · `bancada/resultados.json` | what we measured and the data |
| `galeria/` | the 36 pages and their screenshots |
| `galeria.py` | builds the gallery |
| `tests/` | `python3 -m unittest discover -s tests` |

The test gives Claude file read and write access only, so it cannot open the page to inspect it. AI generated the gallery pages. The bakery, prices, and contact details are fictional, and the phone numbers were replaced with zeros.

## Sources (read on 22/12/2026)

| Source | What it says |
|---|---|
| [How to prompt Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) | uses simple visuals by default and suggests asking for more with the phrase "Make visuals look better." |
| [Opus 5.6 announcement](https://www.anthropic.com/news/claude-opus-5-6) | release date, pricing, and Anthropic’s own tests |

An independent INEMA project with no affiliation with Anthropic.

---

Free to use directly in your browser at [inema.club](https://inema.club). MIT License.
