# 🎯 Opus 5.6 en la Práctica

[![Opus 5.6 en la Práctica: aprende a pedir con dirección](guia/assets/banner-es.jpg)](https://inematds.github.io/opus56-na-pratica/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Una guía y un kit gratuitos para quienes le piden páginas, pantallas y escenas a Claude y quieren salir del estilo visual de siempre. Le pedimos el mismo trabajo de tres maneras a Opus 5.5 y a Opus 5.6 y pusimos las 36 páginas lado a lado. Cambiar de versión ayudó. Escribir la dirección en la solicitud ayudó más. El kit incluye una hoja con las seis líneas de la dirección y la prueba para que puedas repetirla con tu propia solicitud.

## 📖 Guía de uso

Guía completa (página de inicio y pasos): **https://inematds.github.io/opus56-na-pratica/guia/es/**

## Tres perspectivas

| Perspectiva | Dónde | Para qué |
|---|---|---|
| **Roadmap (ruta)** | [la guía](https://inematds.github.io/opus56-na-pratica/guia/es/) | entender las tres maneras de pedir y cuándo usar cada una |
| **Playbook** | [PLAYBOOK.es.md](PLAYBOOK.es.md) | armar tu propia comparación, desde la solicitud hasta la galería |
| **Kit** | este repositorio | la hoja de dirección, la prueba y la [galería](https://inematds.github.io/opus56-na-pratica/galeria/) |

## Para empezar, pega esta solicitud en Claude

```text
Quiero crear una página, pantalla o escena y quiero que se vea distinta de las demás. Antes de hacerla, ayúdame a definir la dirección. Pregúntame qué quiero crear y para quién. Después hazme estas seis preguntas, una por una, con dos ejemplos en cada una: 1) ¿a qué debería parecerse esto fuera de internet? 2) ¿cuál será el fondo y cuál será el único color de acento? 3) ¿qué verá primero la persona? 4) ¿cómo se distribuyen los elementos en la pantalla? 5) ¿cuál será la única acción o el único movimiento? 6) ¿qué me cansé de ver y quiero evitar? Reúne todo en un párrafo de hasta 90 palabras, muéstramelo y empieza solo cuando te diga que sí. No inventes precios, teléfonos, direcciones postales ni testimonios. Al final, revisa que el elemento principal aparezca, que se pueda leer todo y que el contenido quepa en la pantalla del celular. Si no puedes ver el resultado, dame una lista de lo que debo revisar.
```

**¿Dónde descargo el kit?** El kit viene en una carpeta de archivos y se puede usar sin instalador. **https://github.com/inematds/opus56-na-pratica**

## Qué medimos (22/12/2026)

Calificación promedio de un jurado a ciegas, de 0 a 10.

| Trabajo | Versión | Solicitud directa | Con la frase de Anthropic | Con dirección |
|---|---|---|---|---|
| Página de una panadería | Opus 5.5 | 5,8 | 7,3 | 8,8 |
| Página de una panadería | Opus 5.6 | 7,3 | 8,9 | 8,0 |
| Escena 3D de un faro | Opus 5.5 | 5,0 | 7,1 | 6,3 |
| Escena 3D de un faro | Opus 5.6 | 6,8 | 5,9 | 8,8 |

Opus 5.6 terminó antes en las 18 comparaciones (32% menos de tiempo en total). En una de sus 18 páginas faltó el elemento principal: se pidió un faro y no apareció. Las tres rondas de dos trabajos ilustran lo que ocurrió en esta prueba. Todos los detalles están en [bancada/RESULTADOS.md](bancada/RESULTADOS.md).

## Cuánto cuesta

La guía y el kit son gratuitos. Para pedir la página, necesitas un plan de pago de Claude; revisa el precio en el sitio oficial. Pedirla consume el límite del plan, y el kit no usa clave de API. La prueba es opcional y consume bastante más; el jurado usa también tu plan de ChatGPT.

- **🧠 IA:** Ayudar a escribir la dirección y hacer las páginas, en Claude. En la prueba opcional, Codex da los puntajes del jurado.
- **⚙️ Programa, sin IA:** Contar las solicitudes antes de la prueba, fotografiar las páginas y sumar puntajes y tiempo. Nada de eso consume IA.

## Qué incluye el kit

Este kit te ayuda a decirle a Claude cómo quieres que se vea una página, pantalla o escena, y a comparar el resultado de tu instrucción con y sin esa dirección. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Hoja de dirección (en portugués)](direcao.md)**: trae seis preguntas para responder antes de dar la instrucción, con dos ejemplos listos y tres puntos para revisar al final.
- **[Prueba de las tres formas](bancada/bancada.py)**: le pide el mismo trabajo a Claude de tres formas y guarda cada página; acepta tu instrucción y cuenta las llamadas antes.
- **[Fotógrafo de las páginas](bancada/fotos.mjs)**: fotografía cada página en la computadora y en el celular; anota errores, si la página intenta descargar algo de internet y si se pasa del ancho de la pantalla.
- **[Jurado a ciegas](bancada/juri.py)**: le muestra las fotos a otra IA, Codex, con letras sorteadas, y guarda el puntaje de 0 a 10 y el motivo de cada página.
- **[Tabla final](bancada/resumo.py)**: reúne puntajes, tiempo, tokens (fragmentos de texto generados), errores y páginas demasiado anchas para el celular en una sola tabla.

**Qué más incluye**

- **[Playbook](PLAYBOOK.es.md)**: enseña a armar tu comparación paso a paso, con el resultado esperado y qué hacer cuando algo sale mal.
- **[Galería con 36 páginas](galeria/index.html)**: muestra lado a lado las páginas de Opus 5.5 y de 5.6, con foto y puntaje; tocas y abres cada una.
- **[Resultados de nuestra prueba (en portugués)](bancada/RESULTADOS.md)**: explica lo que medimos el 22/12/2026: puntajes, tiempo, lo que salió mal y los límites de la prueba.
- **[Datos de la prueba](bancada/resultados.json)**: guarda los números de cada página y los mensajes de WhatsApp de la prueba, para quien quiera rehacer las cuentas.
- **[Armador de la galería](galeria.py)**: vuelve a armar la galería de nuestras 36 páginas a partir de la carpeta de la prueba; no está hecho para tu propia instrucción.
- **[Pruebas del kit](tests/test_bancada.py)**: revisa si el programa cuenta las llamadas, rehace lo que cambió y suma bien los puntajes, sin gastar tu plan.

---

## El proceso, de principio a fin

🧠 Tú, con ayuda de la IA · ⚙️ script · 🤖 `claude -p` o `codex exec`.

| # | Paso | Comando | Quién |
|---|---|---|---|
| 1 | Descargar el kit | `git clone https://github.com/inematds/opus56-na-pratica && cd opus56-na-pratica` | 🧠 |
| 2 | Escribir la dirección | completar las seis líneas de [direcao.md](direcao.md) | 🧠 |
| 3 | Hacer la solicitud | la solicitud + el párrafo de dirección | 🧠 |
| 4 | Contar las llamadas de la prueba (opcional) | `python3 bancada/bancada.py --modelos claude-opus-5-5,claude-opus-5-6 --saida ~/teste-direcao --ensaio` | ⚙️ |
| 5 | Ejecutar la prueba (consume parte de la cuota del plan) | el mismo comando, sin `--ensaio` | 🤖 |
| 6 | Tomar capturas de las páginas | `NODE_PATH=$(npm root -g) node bancada/fotos.mjs ~/teste-direcao` | ⚙️ |
| 7 | Evaluar a ciegas (consume parte de la cuota del plan de ChatGPT) | `python3 bancada/juri.py ~/teste-direcao --modelo <MODELO_DO_CODEX>` | 🤖 |
| 8 | Sumar los resultados | `python3 bancada/resumo.py ~/teste-direcao` | ⚙️ |
| 9 | Abrir y decidir | revisar las páginas en la computadora y en el celular | 🧠 |

## Instalación técnica

**Para usar la dirección**, puedes empezar sin instalar nada. **Para la prueba**, necesitas Claude Code con sesión iniciada y Python 3.10 o posterior. **Para las capturas**, necesitas Node, Playwright con Chromium (`npm i -g playwright && npx playwright install chromium`) y ffmpeg. **Para el jurado**, necesitas Codex con sesión iniciada. Probado en Linux con Claude Code 2.1.355.

 Las salidas del kit y los archivos `direcao.md` y `RESULTADOS.md` están en portugués.

| Ruta | Para qué |
|---|---|
| `direcao.md` | las seis líneas y los dos textos que usamos |
| `bancada/bancada.py` | genera cada página sin aplicar tus reglas ni skills personales |
| `bancada/fotos.mjs` | toma capturas y registra los errores, las búsquedas externas y el ancho en el celular |
| `bancada/juri.py` | califica a ciegas con letras asignadas al azar |
| `bancada/resumo.py` | genera la tabla final |
| `bancada/RESULTADOS.md` · `bancada/resultados.json` | documentan lo que medimos y contienen los datos |
| `galeria/` | contiene las 36 páginas y las capturas |
| `galeria.py` | arma la galería |
| `tests/` | `python3 -m unittest discover -s tests` |

En la prueba, Claude solo tiene permisos para leer y escribir archivos y no abre la página para revisarla. Las páginas de la galería se generaron con IA. La panadería, los precios y los datos de contacto son ficticios, y los números de teléfono se reemplazaron por ceros.

## Fuentes consultadas el 22/12/2026

| Fuente | Qué dice |
|---|---|
| [Cómo hacer solicitudes a Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) | genera diseños visuales sencillos de forma predeterminada y sugiere la frase "Make visuals look better." para pedir un mejor acabado visual |
| [Anuncio de Opus 5.6](https://www.anthropic.com/news/claude-opus-5-6) | fecha, precio y pruebas de la propia Anthropic |

Proyecto de INEMA, sin vínculo con Anthropic.

---

Gratis en [inema.club](https://inema.club), directamente en internet. Licencia MIT.
