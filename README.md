# 🎯 Opus 5.6 na prática

[![Opus 5.6 na prática: aprenda a pedir com direção](guia/assets/banner.jpg)](https://inematds.github.io/opus56-na-pratica/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Um guia e um kit gratuitos para quem pede páginas, telas e cenas ao Claude e quer sair do visual de sempre. Pedimos o mesmo trabalho de três jeitos ao Opus 5.5 e ao Opus 5.6 e pusemos as 36 páginas lado a lado. Trocar a versão ajudou; escrever a direção no pedido ajudou mais. O kit traz a folha com as seis linhas da direção e o teste, para você repetir com o seu próprio pedido.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/opus56-na-pratica/guia/**

## Três visões

| Visão | Onde | Para quê |
|---|---|---|
| **Roadmap (trilha)** | [o guia](https://inematds.github.io/opus56-na-pratica/guia/) | entender os três jeitos e quando usar cada um |
| **Playbook** | [PLAYBOOK.md](PLAYBOOK.md) | montar a sua comparação, do pedido à galeria |
| **Kit** | este repositório | a folha de direção, o teste e a [galeria](https://inematds.github.io/opus56-na-pratica/galeria/) |

## Para começar: cole este pedido no Claude

```text
Quero criar uma página, tela ou cena, e quero que ela não pareça com as outras. Antes de fazer, me ajude a dar a direção. Pergunte o que eu quero criar e para quem. Depois faça estas seis perguntas, uma por vez, com dois exemplos em cada: 1) com o que isso deve parecer, fora da internet? 2) qual o fundo e qual a única cor de destaque? 3) o que a pessoa vê primeiro? 4) como as coisas se arrumam na tela? 5) qual é a única ação, ou o único movimento? 6) o que eu já cansei de ver e quero evitar? Junte tudo num parágrafo de até 90 palavras, me mostre e só comece depois do meu sim. Não invente preço, telefone, endereço nem depoimento. No fim, confira se o assunto principal aparece, se dá para ler tudo e se cabe na tela do celular; se você não consegue ver o resultado, me passe a lista do que eu devo olhar.
```

**Onde baixar o kit?** Não há instalador, é uma pasta de arquivos: **https://github.com/inematds/opus56-na-pratica**

## O que medimos (22/12/2026)

Nota média de um júri às cegas, de 0 a 10:

| Trabalho | Versão | Pedido seco | Com a frase da Anthropic | Com direção |
|---|---|---|---|---|
| Página de padaria | Opus 5.5 | 5,8 | 7,3 | 8,8 |
| Página de padaria | Opus 5.6 | 7,3 | 8,9 | 8,0 |
| Cena 3D de farol | Opus 5.5 | 5,0 | 7,1 | 6,3 |
| Cena 3D de farol | Opus 5.6 | 6,8 | 5,9 | 8,8 |

O Opus 5.6 terminou antes nas 18 comparações (32% menos tempo na soma). Uma das 18 páginas dele saiu sem o assunto: um farol sem farol. São três rodadas de dois trabalhos: exemplo, não promessa. Tudo em [bancada/RESULTADOS.md](bancada/RESULTADOS.md).

## Quanto custa

O guia e o kit são gratuitos. Para pedir a página, você precisa de um plano pago do Claude; confira o preço no site oficial. O pedido gasta o limite do plano, e o kit não usa chave de API. O teste é opcional e gasta bem mais; o júri usa também o seu plano do ChatGPT.

- **🧠 IA:** Ajudar a escrever a direção e fazer as páginas, no Claude. No teste opcional, o Codex dá as notas do júri.
- **⚙️ Programa, sem IA:** Contar os pedidos antes do teste, fotografar as páginas e somar notas e tempo. Nada disso gasta IA.

## O que vem no kit

Este kit serve para você dizer ao Claude como quer o visual de uma página, tela ou cena, e comparar o resultado do seu pedido com e sem essa direção. Para isso, você recebe:

**As peças principais**

- **[Folha de direção](direcao.md)**: traz seis perguntas para responder antes de pedir, com dois exemplos prontos e três pontos para conferir no fim.
- **[Teste dos três jeitos](bancada/bancada.py)**: pede o mesmo trabalho ao Claude de três jeitos e guarda cada página; aceita o seu pedido e conta as chamadas antes.
- **[Fotógrafo das páginas](bancada/fotos.mjs)**: fotografa cada página no computador e no celular; anota erros, se tenta baixar algo da internet e se passa da largura da tela.
- **[Júri às cegas](bancada/juri.py)**: mostra as fotos a outra IA, o Codex, com letras sorteadas, e guarda a nota de 0 a 10 e o motivo de cada página.
- **[Tabela final](bancada/resumo.py)**: junta notas, tempo, tokens (pedaços de texto gerados), erros e páginas largas demais no celular numa só tabela.

**O que vem junto**

- **[Playbook](PLAYBOOK.md)**: ensina a montar a sua comparação passo a passo, com o resultado esperado e o que fazer quando algo dá errado.
- **[Galeria com 36 páginas](galeria/index.html)**: mostra lado a lado as páginas do Opus 5.5 e do 5.6, com foto e nota; você toca e abre cada uma.
- **[Resultados do nosso teste](bancada/RESULTADOS.md)**: explica o que medimos em 22/12/2026: notas, tempo, o que deu errado e os limites do teste.
- **[Dados do teste](bancada/resultados.json)**: guarda os números de cada página e as mensagens de WhatsApp do teste, para quem quer refazer as contas.
- **[Montador da galeria](galeria.py)**: remonta a galeria das nossas 36 páginas a partir da pasta do teste; não foi feito para o seu próprio pedido.
- **[Testes do kit](tests/test_bancada.py)**: confere se o programa conta as chamadas, refaz o que mudou e soma as notas direito, sem gastar o seu plano.

---

## O processo, do início ao fim

Quem faz: 🧠 você, com a IA ao lado · ⚙️ script · 🤖 `claude -p` ou `codex exec`.

| # | Passo | Comando | Quem |
|---|---|---|---|
| 1 | Baixar o kit | `git clone https://github.com/inematds/opus56-na-pratica && cd opus56-na-pratica` | 🧠 |
| 2 | Escrever a direção | preencher as seis linhas de [direcao.md](direcao.md) | 🧠 |
| 3 | Pedir | o pedido + o parágrafo da direção | 🧠 |
| 4 | Contar as chamadas do teste (opcional) | `python3 bancada/bancada.py --modelos claude-opus-5-5,claude-opus-5-6 --saida ~/teste-direcao --ensaio` | ⚙️ |
| 5 | Rodar o teste (gasta o plano) | o mesmo comando, sem `--ensaio` | 🤖 |
| 6 | Fotografar as páginas | `NODE_PATH=$(npm root -g) node bancada/fotos.mjs ~/teste-direcao` | ⚙️ |
| 7 | Júri às cegas (gasta o plano do ChatGPT) | `python3 bancada/juri.py ~/teste-direcao --modelo <MODELO_DO_CODEX>` | 🤖 |
| 8 | Somar tudo | `python3 bancada/resumo.py ~/teste-direcao` | ⚙️ |
| 9 | Abrir e decidir | olhar as páginas no computador e no celular | 🧠 |

## Instalação técnica

**Para usar a direção:** nada para instalar. **Para o teste:** Claude Code com login feito e Python 3.10 ou mais novo. **Para as fotos:** Node, Playwright com Chromium (`npm i -g playwright && npx playwright install chromium`) e ffmpeg. **Para o júri:** Codex com login feito. Testado em Linux com Claude Code 2.1.355.

| Caminho | Para quê |
|---|---|
| `direcao.md` | as seis linhas e os dois textos que usamos |
| `bancada/bancada.py` | faz cada página, sem as suas regras e skills pessoais |
| `bancada/fotos.mjs` | fotografa e anota erro, busca externa e largura no celular |
| `bancada/juri.py` | nota às cegas, com letras sorteadas |
| `bancada/resumo.py` | a tabela final |
| `bancada/RESULTADOS.md` · `bancada/resultados.json` | o que medimos e os dados |
| `galeria/` | as 36 páginas e as fotos |
| `galeria.py` | monta a galeria |
| `tests/` | `python3 -m unittest discover -s tests` |

O teste chama o Claude só com leitura e escrita de arquivos: ele não abre a página para conferir. As páginas da galeria foram feitas por IA; padaria, preços e contatos são inventados, e os telefones foram trocados por zeros.

## Baseado em (lido em 22/12/2026)

| Fonte | O que diz |
|---|---|
| [Como pedir ao Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) | faz o visual simples, a não ser que você peça mais; sugere a frase "Make visuals look better." |
| [Anúncio do Opus 5.6](https://www.anthropic.com/news/claude-opus-5-6) | data, preço e testes da própria Anthropic |

Projeto do INEMA, sem vínculo com a Anthropic.

---

Grátis no [inema.club](https://inema.club), direto na internet. Licença MIT.
