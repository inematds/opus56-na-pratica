# Resultados da bancada (22/12/2026)

Dois trabalhos visuais (a página de uma padaria e uma cena 3D de um farol), pedidos de três jeitos, no Opus 5.5 e no Opus 5.6, três rodadas de cada. São 36 páginas, mais 6 mensagens de WhatsApp. As 42 chamadas terminaram.

- **Seco:** só o pedido.
- **Frase:** o pedido + `Make visuals look better.`, a frase que a [documentação do Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) sugere.
- **Direção:** o pedido + um parágrafo com estilo, cores, composição e o que evitar.

Claude Code pela assinatura, esforço `medium` nos dois, sem regras, skills ou memória pessoais. O modelo só podia ler e escrever arquivos: não via a própria página pronta.

## Tempo e texto gerado (mediana de 3)

| Trabalho | Jeito | Opus 5.5 | Opus 5.6 |
|---|---|---|---|
| Página | seco | 153,6 s · 18.904 tokens | 107,9 s · 14.413 tokens |
| Página | frase | 208,7 s · 26.196 | 153,3 s · 19.318 |
| Página | direção | 152,0 s · 16.419 | 117,6 s · 14.826 |
| Cena 3D | seco | 273,6 s · 30.355 | 183,9 s · 23.792 |
| Cena 3D | frase | 448,1 s · 48.289 | 316,5 s · 38.712 |
| Cena 3D | direção | 550,1 s · 57.934 | 338,0 s · 41.052 |

- O Opus 5.6 terminou antes nos 18 pares (mesmo trabalho, jeito e rodada). Na soma, 3.723 s contra 5.482 s: 32% menos tempo e 23% menos tokens.
- No Opus 5.6, a frase custou 36% mais tokens na página e 71% mais na cena. A direção custou 6% mais na página e 85% mais na cena.

## Nota do júri, às cegas (0 a 10)

O Codex recebeu as seis páginas de cada rodada com letras sorteadas, sem saber versão nem jeito, em duas passadas com sorteios diferentes. A nota de cada página é a média das duas. Entre parênteses, a menor e a maior das três páginas.

| Trabalho | Jeito | Opus 5.5 | Opus 5.6 |
|---|---|---|---|
| Página | seco | 5,75 (5,0–6,25) | 7,33 (6,25–8,0) |
| Página | frase | 7,25 (7,0–7,5) | 8,92 (8,75–9,25) |
| Página | direção | 8,83 (8,5–9,0) | 8,00 (6,25–9,0) |
| Cena 3D | seco | 5,00 (4,0–6,75) | 6,75 (5,75–7,5) |
| Cena 3D | frase | 7,08 (5,25–8,5) | 5,92 (1,25–9,0) |
| Cena 3D | direção | 6,25 (6,0–6,75) | 8,83 (8,25–9,5) |

- Trocar a versão (média de tudo): de 6,69 para 7,63, ou +0,9.
- Trocar o pedido (média das duas versões): seco 6,21 · frase 7,29 · direção 7,98. Do seco para a direção, +1,8.
- O ganho não é igual em todo lugar: na cena do farol, o 5.5 com direção (6,25) ficou abaixo do 5.6 seco (6,75).
- Nas duas passadas, a mesma página recebeu notas que diferem em 0,6 ponto, em média. Diferenças desse tamanho não dizem nada.
- O júri viu três fotos de cada página, na tela de computador. Não leu o código nem navegou.

## O que deu errado

- **Opus 5.6:** 1 das 18 páginas saiu sem o assunto: uma cena com a frase, na 2ª rodada, tem céu, mar e luz, mas não tem farol. O defeito se repetiu em dois motores gráficos por software. Não testamos numa placa de vídeo.
- **Opus 5.5:** as 3 páginas pedidas com a frase passam da largura do celular (390 px).
- Nenhuma das 36 páginas deu erro de JavaScript ou buscou arquivo de fora.

## Mensagem de WhatsApp (3 de cada)

O negrito do WhatsApp usa um asterisco. O Opus 5.5 escreveu com dois em 2 de 3 mensagens; o Opus 5.6, em nenhuma.

## Limites

São poucas rodadas e só dois trabalhos. O mesmo nome de esforço não quer dizer a mesma quantidade de raciocínio nos dois modelos. O júri é uma IA, não um designer. As 36 páginas estão na [galeria](https://inematds.github.io/opus56-na-pratica/galeria/) para você julgar.
