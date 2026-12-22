# Playbook: compara tu pedido, del texto a la galería

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

## 1. Lo que vas a construir

Una prueba con **tu** trabajo: el mismo pedido sin dirección y con dirección, en una o más versiones de Claude, con capturas lado a lado.

```text
pedido.txt ──┬─▶ seco ─────┐
             ├─▶ + frase ──┼─▶ páginas ─▶ capturas ─▶ jurado a ciegas ─▶ tabla ─▶ tú decides
direcao.txt ─┴─▶ + dirección ┘
```

## 2. Antes de empezar

| Qué necesitas | Cómo verificarlo | Costo (22/12/2026) |
|---|---|---|
| Claude Code con la sesión iniciada | `claude --version` | el plan que ya tienes |
| Python 3.10 o posterior | `python3 --version` | gratis |
| Node, Playwright y ffmpeg (capturas) | `node --version` · `ffmpeg -version` | gratis |
| Codex con la sesión iniciada (jurado, opcional) | `codex --version` | el plan que ya tienes |

La carpeta de salida debe estar dentro de tu carpeta personal.

Las salidas del kit y los archivos `direcao.md` y `RESULTADOS.md` están en portugués.

## 3. Las carpetas

```text
opus56-na-pratica/      el kit
~/meu-teste/
├── pedido.txt          lo que quieres
├── direcao.txt         las seis líneas en un párrafo
└── saida/              la crea la prueba
    ├── pastas/         cada página en index.html
    ├── bruto/          tiempo y tokens
    ├── fotos/          las capturas y los problemas que detectaron
    └── juri/           las calificaciones
```

## 4. Paso a paso

### 4.1 Descargar y probar el kit · 🧠

```bash
git clone https://github.com/inematds/opus56-na-pratica && cd opus56-na-pratica
python3 -m unittest discover -s tests
```

La última línea debe ser `OK` (correcto).

### 4.2 Escribir el pedido y la dirección · 🧠

```bash
mkdir -p ~/meu-teste
echo "Crea un cartel para mostrar en pantalla para la feria de intercambio de libros del barrio, el sábado a las 9:00." > ~/meu-teste/pedido.txt
echo "Cartel de papel recortado, tres colores, título enorme y un libro abierto como elemento principal. Evita los degradados y los emojis." > ~/meu-teste/direcao.txt
```

Usa las seis preguntas de [direcao.md](direcao.md). El programa agrega automáticamente la instrucción de que todo debe quedar en un solo archivo, sin recursos externos.

### 4.3 Contar antes de gastar · ⚙️

```bash
python3 bancada/bancada.py --modelos claude-opus-5-6 --meu ~/meu-teste --jeitos seco,direcao --rodadas 1 --saida ~/meu-teste/saida --ensaio
```

Deberías ver `2 chamadas` (2 llamadas).

### 4.4 Crear las páginas · 🤖

Ejecuta el mismo comando sin `--ensaio`. Deberías ver `2 de 2 ok` (2 de 2 correctas). En nuestra prueba, cada página tardó de 1 a 10 minutos. Si el proceso se interrumpe, repite el comando. Solo hará lo que falta. Si cambias el pedido o la dirección, el programa vuelve a generar las páginas afectadas y elimina sus capturas y calificaciones anteriores.

### 4.5 Tomar capturas · ⚙️

```bash
NODE_PATH=$(npm root -g) node bancada/fotos.mjs ~/meu-teste/saida
```

Cada línea muestra el nombre, la cantidad de errores, la cantidad de archivos solicitados externamente y el ancho en el celular. Deberías ver `0 0 390` (0 errores, 0 archivos externos y 390 de ancho). Si el ancho supera 390, la página se sale de la pantalla.

### 4.6 Jurado a ciegas, opcional · 🤖

```bash
python3 bancada/juri.py ~/meu-teste/saida --modelo <MODELO_DO_CODEX>
python3 bancada/resumo.py ~/meu-teste/saida
```

Usa una IA que no haya creado las páginas. Con pocas rondas, una diferencia menor de 1 punto cuenta como empate.

### 4.7 Decidir · 🧠

Abre `saida/pastas/*/index.html` en la computadora y en el celular. ¿Se ve el tema principal? ¿Se puede leer todo? ¿Hay algún dato inventado?

## 5. Si algo sale mal

| Qué pasó | Cómo corregirlo |
|---|---|
| El jurado muestra `PULOU … faltam folhas` (omitió la ronda … faltan hojas) | vuelve a tomar las capturas. El jurado solo evalúa rondas completas |
| Una escena 3D tarda mucho en capturarse | es normal si no tienes una tarjeta gráfica. El programa espera hasta 4 minutos por captura |
| El jurado muestra `ERRO` (error) | la IA no devolvió las calificaciones, por lo general debido al límite del plan. Vuelve a intentarlo cuando se restablezca el cupo |
| La página quedó sin el tema principal | ajusta la dirección para indicar qué debe aparecer y vuelve a generar la página |

## 6. Próximos pasos

Con tres rondas (`--rodadas 3`), la comparación es más confiable. Cambia `--modelos` cuando salga otra versión y conserva el mismo pedido para poder comparar los resultados.
