# Guia do Mascote Kaktu — Fidelidade Visual & Kit de Prompts para Animações Lottie

Este guia foi montado especificamente para o **mascote cacto da Kaktu** (já na versão atualizada com pequenos espinhos), pensado para quem está começando do zero e precisa criar **animações leves em Lottie (`.lottie` / `.json`)** para o aplicativo mantendo **100% de consistência visual**.

![Mascote oficial de referência Kaktu](C:/Users/Plutox/.gemini/antigravity/brain/cf384558-e91e-4d1a-939d-aabb695643a2/mascote_kaktu_referencia.png)

---

## 1. Bíblia Visual do Personagem (DNA Oficial)

Toda vez que você gerar uma nova imagem, pose ou vetor, estas características **nunca podem mudar**:

### Paleta de Cores Exata (extraída do mascote)

| Elemento | Cor | Hex |
| :--- | :--- | :--- |
| Corpo do cacto | Verde-petróleo (teal) | `#529E96` |
| Ranhuras verticais do cacto | Verde-petróleo escuro | `#0E5C53` |
| Contorno, braços, pernas e espinhos | Preto carvão | `#111617` |
| Margarida — pétalas | Branco puro | `#FFFFFF` |
| Margarida — miolo | Amarelo-ouro | `#F7AC16` |
| Terra dentro do vaso | Marrom-escuro | `#442E24` |
| Vaso terracota (base) | Terracota suave | `#ED965D` |
| Vaso terracota (brilho à esquerda) | Pêssego claro | `#F9BE95` |
| Vaso terracota (sombra à direita) | Terracota médio | `#DD824A` |

### Regras Anatômicas Fixas (o que trava a identidade)
1. **Rosto sempre no VASO (nunca no cacto):** olhos pretos redondos ou felizes em arco (`^ ^`) e boca sorridente simples desenhados no centro do vaso de terracota.
2. **Silhueta assimétrica do cacto:** corpo central arredondado com 5 ranhuras verticais; **braço esquerdo menor e mais baixo**; **braço direito maior e mais alto**, parcialmente atrás da flor.
3. **Margarida fixa no canto superior direito:** flor branca de ~10 pétalas com miolo amarelo-ouro e pequenos pontinhos sutis, posicionada na junção entre o corpo principal e o braço direito.
4. **Pequenos espinhos:** pequenos espinhos pretos pontiagudos e delicados saindo do contorno externo + minúsculos espinhos em formato de `v` distribuídos ao longo das ranhuras internas.
5. **Vaso de terracota clássico:** borda superior saliente, reflexo vertical claro do lado esquerdo (`#F9BE95`) e faixa de sombra suave no lado direito (`#DD824A`).
6. **Membros estilo *rubber hose* / palito fofo:** braços e pernas pretos finos com traço uniforme, mãozinhas pretas arredondadas (estilo luva/mitten) e pezinhos pretos ovais.
7. **Estilo gráfico:** ilustração 2D *flat vector* kawaii, traço preto uniforme e arredondado (`#111617`), cores chapadas sem textura realista e sem 3D.

---

## 2. Como Ir do Zero até Lottie (`.json` / `.lottie`) Sendo Leigo

> [!IMPORTANT]
> **Erro mais comum de iniciantes:** tentar converter um vídeo `.mp4` diretamente em Lottie. Um arquivo Lottie de verdade é feito de **vetores (SVG)** animados por matemática — pesa de **15 KB a 100 KB** e fica nítido em qualquer tela de celular. Converter MP4 em Lottie apenas embute dezenas de imagens pesadas (vários MB), deixando o app lento.

### Fluxo recomendado (sem precisar saber After Effects)

```mermaid
flowchart LR
    A["1. Imagem-Mãe + Prompt Mestre"] --> B["2. Gerar Poses e Peças em Vetor (SVG)"]
    B --> C["3. Separar Camadas no Figma"]
    C --> D["4. Animar no Lottie Creator ou Jitter"]
    D --> E["5. Exportar .lottie / .json para o App Kaktu"]
```

### Passo a passo prático (ferramentas gratuitas ou freemium)
1. **Sempre use a mesma Imagem-Mãe:** use o arquivo `mascote_kaktu_referencia.png` como anexo de referência em **todas** as gerações. Nunca gere uma imagem nova usando como referência a anterior (isso distorce o personagem aos poucos, como um "telefone sem fio").
2. **Gere o vetor limpo (SVG) uma única vez:**
   - Use **Recraft V3** (modo *Vector Art* — exporta direto em **SVG** real!) ou gere em PNG limpo no **Gemini / ChatGPT** e vetorize no **Vectorizer.ai** / **Figma**.
   - Para Lottie, peça **fundo branco chapado e sem sombra borrada** (*no drop shadow*). Sombra borrada vira imagem pesada no Lottie.
3. **Separe em grupos no Figma (10 minutos):**
   - Agrupe o SVG em camadas nomeadas: `flor`, `cacto_corpo`, `vaso`, `rosto_olhos`, `rosto_boca`, `braco_esq`, `braco_dir`, `perna_esq`, `perna_dir`.
   - Com esse único "boneco articulado" (*rig*), você consegue criar **20 animações diferentes** sem redesenhar o personagem!
4. **Anime em poucos cliques sem código:**
   - **Lottie Creator** (`creator.lottiefiles.com`): importe o SVG do Figma, aplique movimentos prontos (pulinho, aceno, piscar olhos, girar a flor devagar, balançar o corpo) e exporte direto em `.lottie` ou `.json`.
   - **Alternativa muito fácil:** **Jitter** (`jitter.video`) — importa do Figma com 1 clique, tem animações prontas e exporta em Lottie.

---

## 3. Bloco Mestre de Consistência (Copie e Cole SEMPRE)

Sempre anexe `mascote_kaktu_referencia.png` e comece seu prompt colando o bloco abaixo. Depois, adicione apenas o **Bloco de Cena/Ação** da seção 4.

### Versão em Português (ideal para Gemini e ChatGPT)
```text
Usando a imagem anexada como referência absoluta de personagem, mantenha 100% da fidelidade visual deste mascote cacto da marca Kaktu:
- Cacto 2D flat kawaii verde-petróleo (#529E96) com ranhuras verticais verde-escuro (#0E5C53), corpo central arredondado, braço esquerdo menor e mais baixo, braço direito maior e mais alto.
- Pequenos espinhos pretos sutis ao longo do contorno externo e minúsculos espinhos em "v" nas ranhuras internas.
- Uma flor margarida branca (#FFFFFF) com miolo amarelo-ouro (#F7AC16) fixa no canto superior direito do cacto.
- Plantado em um vaso de terracota (#ED965D) com borda superior, terra marrom (#442E24), reflexo vertical claro à esquerda (#F9BE95) e sombra suave à direita (#DD824A).
- O rosto fofo fica SEMPRE desenhado no centro do vaso (nunca no cacto), com traços simples em preto (#111617).
- Braços e pernas pretos finos com mãozinhas arredondadas e pés ovais.
- Estilo: ilustração vetorial 2D limpa, cores chapadas, contorno preto carvão uniforme (#111617), sem 3D, sem gradientes complexos, sem textura realista, sem sombra borrada no fundo, fundo branco puro (#FFFFFF).

CENA / AÇÃO DESTA IMAGEM:
[COLE AQUI O PROMPT DA CENA DESEJADA]
```

### Versão em Inglês (melhor fidelidade em Recraft V3 SVG, Midjourney e ferramentas de vetor)
```text
Using the attached image as the strict character reference, keep 100% visual consistency with this exact 2D flat kawaii cactus mascot:
- Teal-green cactus (#529E96) with darker teal vertical ribs (#0E5C53), rounded central dome, smaller lower left arm, larger higher right arm.
- Small delicate dark spines (#111617) along the outer contour and tiny "v" spine marks on the vertical ribs.
- A white daisy flower (#FFFFFF) with a golden-yellow center (#F7AC16) fixed on the upper-right side of the cactus.
- Planted in a terracotta pot (#ED965D) with rim, dark brown soil (#442E24), vertical light peach highlight on the left (#F9BE95), and soft darker terracotta shading on the right (#DD824A).
- The cute minimalist black face is ALWAYS on the terracotta pot (NEVER on the cactus body).
- Thin black stick arms and legs with rounded black mitten hands and oval feet.
- Art style: clean 2D flat vector sticker illustration, uniform bold dark outline (#111617), flat solid colors, clean edges suitable for SVG/Lottie animation, NO 3D, NO photorealistic texture, NO complex gradients, NO drop shadow, isolated on pure solid white background (#FFFFFF).

ACTION / POSE FOR THIS GENERATION:
[PASTE SCENE PROMPT HERE]
```

---

## 4. Kit de Prompts Prontos para o App Kaktu

> [!TIP]
> Cada prompt abaixo foi desenhado pensando nas telas reais do aplicativo **Kaktu** (lembrete de rega, diário de plantas, assistente Waska, Kaktu Shop, comunidade e indique e ganhe). Basta colar o **Bloco Mestre** + o bloco da cena desejada!

### Prompt 1 — Folha de Referência Oficial (Model Sheet)
*Use para criar o "manual oficial" do personagem com várias poses mantendo proporções idênticas.*
```text
Crie uma folha de referência (character model sheet) em grade 2x2 sobre fundo branco puro, mostrando exatamente o mesmo mascote em 4 poses:
1) De frente, neutro e sorrindo com olhos redondos abertos.
2) Rindo alegremente com olhos fechados em arco (^ ^) e um braço acenando.
3) De lado (3/4), andando feliz com um pé levantado.
4) Comemorando com os dois braços para cima.
Mesma altura, mesma espessura de contorno e mesmas cores nos 4 quadros. Sem texto e sem sombra no fundo.
```

### Prompt 2 — Kit de Peças Separadas para Rig Lottie (Sprite Sheet)
*Ouro puro para montar seu boneco articulado no Figma e animar no Lottie Creator!*
```text
Crie uma prancha organizada (vector sprite sheet) em fundo branco puro separando os elementos do mascote com espaço entre eles para animação 2D:
- Linha superior: corpo completo do cacto com espinhos (sem flor e sem vaso), a flor margarida separada, e o vaso de terracota vazio sem rosto e sem braços/pernas.
- Linha do meio: 5 variações isoladas de expressões faciais pretas para o vaso (neutro sorrindo, rindo com olhos em arco ^ ^, piscando um olho, surpreso/curioso com boca "o", e tristinho fofo).
- Linha inferior: braços em 3 posições (relaxado, acenando, fazendo coração com os dedos) e pernas em 2 posições (parado e andando).
Estilo 2D flat vetorial ultra limpo, sem sombra, sem texto.
```

---

### Prompts de Telas e Microanimações do App Kaktu

#### Prompt 3 — Boas-Vindas / Onboarding (Acenando)
```text
O mascote está de frente, levemente inclinado para o lado em postura acolhedora, com olhos felizes em arco (^ ^), boca aberta em sorriso simpático, mão esquerda na cintura do vaso e mão direita levantada acenando amigavelmente. Corpo inteiro visível e centralizado, fundo branco puro, sem sombra.
```
- **Como animar no Lottie (1,5s em loop):** rotacione só o `braco_dir` entre `-12°` e `+18°` (eixo no ombro) e dê um leve balanço de `3°` na `flor`.

#### Prompt 4 — Loading / Carregando
```text
O mascote está no meio de um pulinho alegre e leve, com os dois pezinhos ligeiramente fora do chão, braços abertos para cima em entusiasmo, olhos felizes em arco (^ ^) e sorriso pequeno. Corpo inteiro bem centralizado com margem branca ao redor, estilo flat vetorial limpo, sem sombra.
```
- **Como animar no Lottie (1,0s em loop):** faça o personagem inteiro subir e descer suavemente com um leve *squash & stretch* (achatar 4% ao tocar o chão, esticar 4% no ar) + giro lento na `flor`.

#### Prompt 5 — Lembrete de Rega (Cuidados com Plantas)
```text
O mascote está sorrindo feliz, segurando um pequeno regador azul-claro (#6EC6E8) estilo 2D flat com contorno preto igual ao do personagem, inclinado na mão direita com 3 gotinhas de água azul-claro caindo suavemente ao lado. Olhos redondos brilhantes de alegria, corpo inteiro centralizado, fundo branco puro, sem sombra.
```
- **Como animar no Lottie (1,6s em loop):** incline o regador `10°` para frente e anime as 3 gotinhas descendo em loop com *fade out*.

#### Prompt 6 — Diário de Plantas / Adubação e Crescimento
```text
O mascote está muito orgulhoso e sorrindo com olhos em arco (^ ^), segurando com a mão direita uma pequena pazinha de jardinagem em estilo 2D flat (cabo madeira claro e pá cinza-azulado) e com 2 pequenos brilhos estrelados amarelos (#F7AC16) flutuando perto da flor margarida. Corpo inteiro centralizado, fundo branco puro, sem sombra.
```
- **Como animar no Lottie (2,0s em loop):** faça os brilhos estrelados pulsarem em escala (`0% → 100% → 0%`) alternadamente enquanto o mascote dá um leve balanço suave.

#### Prompt 7 — Assistente IA Waska (Pensando / Respondendo Dúvidas)
```text
O mascote está em pose curiosa e inteligente: mão esquerda na cintura do vaso, mão direita apoiada próxima ao "queixo" do vaso como quem pensa, expressão simpática com olhinhos olhando levemente para cima e sorrisinho pensativo. Acima do lado direito da cabeça flutua um pequeno balão/ícone minimalista de lâmpada amarela (#F7AC16) com uma folhinha verde dentro, no mesmo traço preto 2D flat. Fundo branco puro, sem sombra.
```
- **Como animar no Lottie (2,0s em loop):** a lâmpada sobe e desce `8px` flutuando devagar e pulsa um leve brilho; olhos piscam a cada `1,8s`.

#### Prompt 8 — Sucesso / Pedido Confirmado (Kaktu Shop)
```text
O mascote está comemorando feliz com os dois braços erguidos, olhos fechados sorrindo (^ ^), boca aberta alegre, segurando na mão direita uma pequena sacolinha de compras verde-claro com ícone minimalista de folha, cercado por 4 pequenos confetes/folhinhas coloridas nas cores da marca (#529E96, #F7AC16, #ED965D). Corpo inteiro centralizado, fundo branco puro, sem sombra.
```
- **Como animar no Lottie (1,5s sem loop / *play once*):** entrada com *pop* elástico (*overshoot* `0% → 108% → 100%`) e os 4 confetes subindo e sumindo suavemente.

#### Prompt 9 — Estado Vazio / Sem Plantas ou Sem Conexão (`Empty State`)
```text
O mascote está com expressão fofa de dúvida/curiosidade (sobrancelha levemente inclinada, olhinhos redondos e boquinha pequena), inclinado levemente para a frente segurando uma pequena lupa 2D flat com a mão direita como se estivesse procurando algo. Corpo inteiro centralizado, fundo branco puro, sem sombra.
```
- **Como animar no Lottie (2,2s em loop):** mova a lupa suavemente para esquerda e direita enquanto o corpo acompanha levemente a rotação.

#### Prompt 10 — Indique e Ganhe / Comunidade
```text
O mascote está radiante, sorrindo com olhos felizes em arco (^ ^), mão esquerda na cintura do vaso e mão direita erguida fazendo o gesto de coração com os dedos (finger heart), com um coração vermelho coral (#E95744) flutuando acima da mão. Corpo inteiro centralizado, fundo branco puro, sem sombra.
```
- **Como animar no Lottie (1,8s em loop):** o coração nasce pequeno (`0%`), cresce até `100%` subindo suavemente e desaparece em *fade out*, igual ao seu vídeo original!

---

## 5. Checklist de Ouro para Nunca Perder a Fidelidade

- **Nunca peça "o rosto no cacto":** reforce sempre *"face on the terracotta pot, never on the cactus"*.
- **Bloqueie o estilo de linha:** peça sempre *"uniform bold black outline, flat 2D vector, no 3D, no gradients, no drop shadow"*.
- **Acessórios sempre no mesmo idioma visual:** qualquer objeto novo (regador, lupa, sacola, lâmpada) deve ter **a mesma grossura de contorno preto** e **cores chapadas** combinando com a paleta da Kaktu.
- **Para o app ficar leve (boas práticas Lottie):**
  - Tamanho da prancheta (*artboard*): `512×512 px` (quadrado) para ícones/estados vazios/loadings.
  - Duração: entre `1,0s` e `2,5s` a `30 fps`.
  - Peso alvo por arquivo `.lottie`: **abaixo de 100 KB**.
  - Sempre teste no preview do **LottieFiles** em modo claro e modo escuro (se o app Kaktu tiver *dark mode*, teste o contraste do contorno preto `#111617`).
