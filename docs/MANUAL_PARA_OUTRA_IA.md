# Kit de Transferência — Como Levar o Mascote Mandacaru da Kaktu para Outra IA

Este arquivo é o **manual oficial de contexto ("handoff")** do mascote da **Kaktu** (`kaktu.com.br`).  
Envie este arquivo junto com os arquivos da pasta `mascote_espinhos` para **qualquer outra IA** (ChatGPT, Claude, Gemini, Cursor, etc.) para que ela produza **novas animações Lottie, novas poses, apresentações ou vídeos MP4 com 100% de fidelidade visual**.

---

## 1. Quais arquivos anexar na outra IA (dependendo do que você quer fazer)

| Objetivo na outra IA | Arquivos que você deve subir/anexar |
| :--- | :--- |
| **Criar novas animações Lottie (`.json`)** *(ChatGPT, Claude, Cursor, Antigravity)* | `MANUAL_PARA_OUTRA_IA.md` + `mascote_kaktu_rig.svg` + `kaktu_aceno.json` *(ou toda a pasta `codigo_gerador/`)* |
| **Criar novos vídeos narrados (`.mp4`)** *(IAs que rodam Python)* | `MANUAL_PARA_OUTRA_IA.md` + pasta `codigo_gerador/` |
| **Gerar novas ilustrações/poses estáticas** *(Gemini, ChatGPT Imagem, Recraft, Midjourney)* | `mascote_kaktu_model_sheet.jpg` (ou `mascote_kaktu_referencia.png`) + o **Prompt de Imagem** da Seção 4 |
| **Animar visualmente sem código** *(Figma, Lottie Creator, Jitter, Rive)* | Apenas `mascote_kaktu_rig.svg` (as camadas já estão separadas e nomeadas!) |

---

## 2. DNA Oficial do Personagem (Especificação Técnica Exata)

- **Marca:** Kaktu (`kaktu.com.br`) — aplicativo brasileiro de jardinagem e cultivo com 3 pilares: **Rede Social/Comunidade**, **Ferramenta de Cultivo (lembretes de rega, diário, IA Waska)** e **Marketplace (Kaktu Shop)**.
- **Conceito:** Cacto **Mandacaru** nordestino (*Cereus jamacaru*), trazendo brasilidade, acolhimento e o simbolismo da flor branca da Caatinga (esperança e cuidado recompensado).
- **Artboard padrão:** `512 × 512 px` (fundo **100% transparente**).

### Paleta Oficial (Hex exato)
| Elemento | Hex |
| :--- | :--- |
| Corpo do cacto (verde-petróleo) | `#529E96` |
| Ranhuras verticais do cacto | `#0E5C53` |
| Contorno, braços, pernas, olhos e pequenos espinhos | `#111617` |
| Margarida — pétalas | `#FFFFFF` |
| Margarida — miolo amarelo | `#F7AC16` |
| Margarida — pontinhos do miolo | `#D6820A` |
| Terra do vaso | `#442E24` |
| Vaso terracota (base) | `#ED965D` |
| Vaso terracota (reflexo claro à esquerda) | `#F9BE95` |
| Vaso terracota (sombra suave à direita) | `#DD824A` |
| Linguinha (boca aberta) | `#E86C5D` |
| Coração K-Pop (destaque) | `#E95744` / brilho `#FF8B7B` |
| Gota d'água (lembrete de rega) | `#5BC0EB` / brilho `#CBEFFF` |
| Sombra oval no chão | `#111617` com **12% de opacidade** |

### Regras Invioláveis de Fidelidade
1. **Rosto SEMPRE no centro do vaso de terracota** (nunca no corpo do cacto).
2. **Silhueta assimétrica fixa:** braço esquerdo do cacto menor e mais baixo; braço direito maior e mais alto.
3. **Flor margarida branca de 10 pétalas** fixa no canto superior direito, com contorno externo contínuo (sem linhas pretas cruzando o meio das pétalas).
4. **Pequenos espinhos pretos** pontiagudos apenas no contorno externo do cacto (limpo para telas pequenas).
5. **Membros finos estilo *rubber hose*:** traço uniforme `#111617` (`6px` no artboard `512×512`), mãozinhas arredondadas com polegar e pezinhos ovais.
6. **Traços e estilo:** 2D flat vetorial limpo, `stroke-width: 5px` (contorno principal), `3.2px` (ranhuras), **sem 3D, sem gradientes complexos, sem textura realista, sem fundo branco**.

### Coordenadas de Pivô do Rig (`512 × 512`)
*(Essenciais para qualquer IA animar sem "soltar" braços, pernas ou flor do corpo!)*
- **Base do vaso (pivô do balanço do corpo):** `(254, 396)`
- **Nível do chão (pivô para pulo / squash & stretch):** `(254, 446)`
- **Centro da sombra no chão:** `(256, 456)`
- **Ombro esquerdo (`braco_esq`):** `(178, 326)`
- **Ombro direito (`braco_dir`):** `(328, 326)`
- **Quadril esquerdo (`perna_esq`):** `(233, 396)`
- **Quadril direito (`perna_dir`):** `(279, 396)`
- **Centro da flor (`flor`):** `(300, 121)`
- **Centro dos olhos (para piscar em escala Y):** `(254, 328)`

---

## 3. Padrões Técnicos de Entrega (O que exigir da outra IA)

### A) Para novas animações Lottie (`.json`)
- Formato **Bodymovin / Lottie `v5.12.2`**, `512×512`, `30 fps`, loop perfeito (`primeiro frame == último frame`).
- **100% vetorial** (`"assets": []` — proibido embutir PNGs ou vídeos!).
- **Fundo 100% transparente** (sem retângulo de fundo) e sombra no chão em `#111617` a `12%` de opacidade.
- Peso alvo: **abaixo de 65 KB** por arquivo `.json`.
- **Reaproveitar exatamente os vetores** de `mascote_kaktu_rig.svg` ou `codigo_gerador/build_kaktu_lottie.py` — nunca redesenhar o cacto do zero!
- Sempre validar visualmente em `lottie-web` antes de entregar (checar se nada corta nas bordas do `512×512`).

### B) Para novos vídeos MP4 narrados
- Resolução **1920×1080** (16:9 apresentações) ou **1080×1920** (9:16 Reels/WhatsApp), **30 fps**, codec `H.264 (yuv420p)` + áudio `AAC 192k` (`+faststart`).
- Voz padrão do mascote: **`edge-tts`** voz neural brasileira **`pt-BR-AntonioNeural`** com `rate="+4%"` e `pitch="+11Hz"`.
- Sincronia labial (*lip-sync*) automática pela amplitude RMS da voz quadro a quadro.
- Legendas em português na base + trilha acústica brasileira leve atrás da voz.

---

## 4. Prompts Prontos para Copiar e Colar em Outra IA

### Prompt A — Para IA de Código criar uma NOVA animação Lottie (`.json`)
*(Anexe `MANUAL_PARA_OUTRA_IA.md` + `codigo_gerador/build_kaktu_lottie.py` + `mascote_kaktu_rig.svg`)*
```text
Leia o arquivo MANUAL_PARA_OUTRA_IA.md e o código-base build_kaktu_lottie.py anexados.
Quero criar uma NOVA animação Lottie (.json) 100% vetorial usando EXATAMENTE o mesmo rig, cores Hex, proporções, pivôs e padrão Lottie v5.12.2 (512x512, 30 fps, fundo 100% transparente, assets vazio, sombra #111617 a 12%, abaixo de 65 KB).

NÃO redesenhe o cacto, a flor nem o vaso — reutilize exatamente a geometria do build_kaktu_lottie.py.
Modifique apenas os braços, pernas, expressão facial e acessórios para criar a seguinte cena:

[DESCREVA A NOVA CENA AQUI — ex.: "Mascote pensativo com a mão no queixo e uma lâmpada amarela com folhinha flutuando acima, para a IA Waska do app Kaktu"]

Ao final, valide o JSON (hierarquia de parents e schema) e gere uma tira de prévia renderizada no lottie-web para conferirmos que nada está cortando nas bordas.
```

### Prompt B — Para IA de Código criar um NOVO vídeo MP4 narrado do mascote
*(Anexe `MANUAL_PARA_OUTRA_IA.md` + toda a pasta `codigo_gerador/`)*
```text
Leia o arquivo MANUAL_PARA_OUTRA_IA.md e os scripts na pasta codigo_gerador/ (build_kaktu_lottie.py, generate_voiceover.py e render_intro_video.py).
Mantenha EXATAMENTE o mesmo mascote Mandacaru, a mesma identidade visual da Kaktu, a mesma voz (edge-tts pt-BR-AntonioNeural, rate="+4%", pitch="+11Hz"), o mesmo lip-sync por áudio e a trilha acústica suave.

Crie um novo vídeo MP4 em [1920x1080 horizontal OU 1080x1920 vertical] com o seguinte tema e roteiro:
[COLOQUE AQUI O TEMA OU FALA DESEJADA]
```

### Prompt C — Para IA de Imagem (Gemini / ChatGPT / Recraft) gerar uma nova pose mantendo 100% de fidelidade
*(Anexe `mascote_kaktu_model_sheet.jpg` ou `mascote_kaktu_referencia.png`)*
```text
Usando a imagem anexada como referência absoluta de personagem, mantenha 100% da fidelidade visual deste mascote cacto Mandacaru da marca Kaktu:
- Cacto 2D flat kawaii verde-petróleo (#529E96) com ranhuras verticais verde-escuro (#0E5C53), corpo central arredondado, braço esquerdo menor e mais baixo, braço direito maior e mais alto, e pequenos espinhos pretos sutis apenas no contorno externo.
- Flor margarida branca (#FFFFFF) com miolo amarelo-ouro (#F7AC16) fixa no canto superior direito do cacto.
- Vaso de terracota (#ED965D) com borda superior, terra marrom (#442E24), reflexo claro à esquerda (#F9BE95) e sombra suave à direita (#DD824A).
- O rosto fofo fica SEMPRE no centro do vaso (NUNCA no cacto), com traços simples em preto (#111617).
- Braços e pernas pretos finos com mãozinhas arredondadas e pés ovais.
- Estilo 2D flat vetorial limpo, contorno preto uniforme (#111617), sem 3D, sem gradientes complexos, sem sombra borrada no fundo, fundo branco puro (#FFFFFF).

NOVA CENA / POSE:
[DESCREVA A POSE AQUI]
```
