<p align="center">
  <img src="rig/mascote_kaktu_rig.svg" alt="Mandu — Mascote Oficial da Kaktu" width="210" />
</p>

<h1 align="center">🌵 Mascote Mandu — Kaktu</h1>

<p align="center">
  <strong>Rig vetorial oficial, biblioteca de animações Lottie (.json), sistema de flores modulares e materiais de apresentação do mascote da <a href="https://kaktu.com.br/home">Kaktu</a>.</strong>
</p>

<p align="center">
  <a href="https://plutoloko.github.io/Mascote-Mandu/">
    <img src="https://img.shields.io/badge/%E2%96%B6%20Abrir%20Leitor%20Interativo-Troca%20de%20Flor%20ao%20Vivo%20%2B%20Download%20.json-0E5C53?style=for-the-badge" alt="Abrir Leitor Interativo" />
  </a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Lottie-9%20Anima%C3%A7%C3%B5es-529E96?style=flat-square" alt="9 Animações Lottie" />
  <img src="https://img.shields.io/badge/Flores%20Modulares-6%20Op%C3%A7%C3%B5es%20(Slot%20flor)-FDAD0C?style=flat-square" alt="6 Flores Modulares" />
  <img src="https://img.shields.io/badge/Fundo-100%25%20Transparente-0E5C53?style=flat-square" alt="Fundo Transparente" />
  <img src="https://img.shields.io/badge/Formato-Vetorial%20512x512-ED965D?style=flat-square" alt="Vetorial 512x512" />
</p>

---

## ▶️ Prévia Ao Vivo das 9 Animações

<p align="center">
  <a href="https://plutoloko.github.io/Mascote-Mandu/">
    <img src="rig/mandu_showcase.gif" alt="Prévia animada das 9 animações Lottie do Mandu" width="660" />
  </a>
  <br/>
  <em>Clique na imagem acima (ou abra <code>index.html</code>) para usar o <strong>Leitor Interativo</strong> com <strong>troca de flor ao vivo</strong>, auto-troca, filtros, velocidade, teste de fundo transparente/escuro e download direto de cada <code>.json</code>.</em>
</p>

---

## 🌼 Sistema de Flores Modulares (Troca sem Refazer Animações)

Todas as **9 animações Lottie** e o **Rig Vetorial** (`rig/mascote_kaktu_rig.svg`) possuem a flor separada em uma camada padronizada chamada **`flor`** (ponto de encaixe fixo em `(300, 121)`).  
Isso permite trocar a flor do Mandu no app — para temporadas, conquistas, skins ou loja — **reaproveitando 100% dos movimentos originais**!

| Mandacaru (Original) | Hibisco Rosa | Girassol | Orquídea Lilás | Flor Sertão |
| :---: | :---: | :---: | :---: | :---: |
| <img src="rig/skins/flores/mandacaru_original.svg" width="76" /> | <img src="rig/skins/flores/hibisco_rosa.svg" width="76" /> | <img src="rig/skins/flores/girassol.svg" width="76" /> | <img src="rig/skins/flores/orquidea_roxa.svg" width="76" /> | <img src="rig/skins/flores/flor_coral.svg" width="76" /> |
| [`mandacaru_original.svg`](rig/skins/flores/mandacaru_original.svg) | [`hibisco_rosa.svg`](rig/skins/flores/hibisco_rosa.svg) | [`girassol.svg`](rig/skins/flores/girassol.svg) | [`orquidea_roxa.svg`](rig/skins/flores/orquidea_roxa.svg) | [`flor_coral.svg`](rig/skins/flores/flor_coral.svg) |

*Também inclui a opção [`sem_flor.svg`](rig/skins/flores/sem_flor.svg) (visual minimalista sem flor) e o pacote pronto para app em [`rig/skins/flores_catalogo.json`](rig/skins/flores_catalogo.json).*

```js
// Exemplo: trocar a flor em qualquer uma das 9 animações em 3 linhas
const florSlot = animacaoJson.layers.find(l => l.nm === "flor");
const novaFlor = catalogoFlores.skins.find(s => s.id === "girassol");
florSlot.shapes = novaFlor.shapes;
```

---

## ☀️ Quem é o Mandu?

O **Mandu** é um cacto **Mandacaru** (*Cereus jamacaru*) nordestino, criado para trazer **brasilidade, afeto e personalidade única** ao aplicativo brasileiro de jardinagem **Kaktu** (`kaktu.com.br`).  
Na cultura nordestina, quando o Mandacaru floresce, traz sinal de esperança, vida e cuidado recompensado — conectando de forma carismática os 3 pilares do app: **Ferramenta de Cultivo**, **Rede Social** e **Marketplace (Kaktu Shop)**.

<p align="center">
  <img src="rig/mascote_kaktu_model_sheet.jpg" alt="Model Sheet Oficial do Mandu" width="760" />
</p>

---

## 🎬 Catálogo das Animações Lottie (`.json`)

Todas as animações seguem rigorosamente o padrão oficial **Lottie `v5.12.2`**:
- **100% vetoriais** (`"assets": []`, sem PNGs embutidos — nitidez infinita em qualquer tela)
- **Camada modular `flor` padronizada** em todas as 9 animações (`anchor: [300, 121]`)
- **Fundo 100% transparente** (sombra de chão em `#111617` a 12% de opacidade, adaptável ao Modo Claro e Modo Escuro)
- **Pranchas `512 × 512 px` a `30 fps`** em loop perfeito, leves (~50 a 79 KB cada)

### ☀️ Luminosidade (`lottie/luminosidade/`)

| Animação | Arquivo | Descrição | Duração | Peso |
| :--- | :--- | :--- | :---: | :---: |
| **Sol Pleno** | [`kaktu_sol_pleno.json`](lottie/luminosidade/kaktu_sol_pleno.json) | De óculos escuros com brilho nas lentes, mãos na cintura e enchendo o peito feliz sob o sol | 2,4s | 71,5 KB |
| **Meia-Sombra** | [`kaktu_meia_sombra.json`](lottie/luminosidade/kaktu_meia_sombra.json) | Sol forte brilhando o tempo todo; Mandu abre seu guarda-chuva listrado e relaxa na meia-sombra | 4,0s | 78,8 KB |
| **Luz Indireta** | [`kaktu_luz_indireta.json`](lottie/luminosidade/kaktu_luz_indireta.json) | Janelinha minimalista com sol suave ao fundo e Mandu flutuando zen meditando de olhinhos fechados | 3,6s | 74,0 KB |
| **Sombra / Pouca Luz** | [`kaktu_sombra.json`](lottie/luminosidade/kaktu_sombra.json) | Luminária minimalista de leitura com luz fraca e Mandu lendo um livrinho com página virando | 3,6s | 69,5 KB |

### 🌱 Cuidados com Plantas (`lottie/cuidados/`)

| Animação | Arquivo | Descrição | Duração | Peso |
| :--- | :--- | :--- | :---: | :---: |
| **Lembrete de Rega / Sede** | [`kaktu_sede_agua.json`](lottie/cuidados/kaktu_sede_agua.json) | Olhinhos pedindo água, linguinha ofegante, gotinha de suor e balão com gota d'água | 2,4s | 63,6 KB |
| **Troca de Vaso** | [`kaktu_troca_vaso.json`](lottie/cuidados/kaktu_troca_vaso.json) | Cacto cresce ficando mais gordinho até o vaso estufar, rachar e soltar lasquinhas de terracota | 4,0s | 77,5 KB |

### 💬 Interações do App (`lottie/interacoes/`)

| Animação | Arquivo | Descrição | Duração | Peso |
| :--- | :--- | :--- | :---: | :---: |
| **Boas-Vindas / Onboarding** | [`kaktu_aceno.json`](lottie/interacoes/kaktu_aceno.json) | Sorriso acolhedor (`^ ^`), mão na cintura e aceno simpático | 2,0s | 50,9 KB |
| **Curtir / Like K-Pop** | [`kaktu_coracao_kpop.json`](lottie/interacoes/kaktu_coracao_kpop.json) | Gesto de coração coreano (`🫰`) soltando coração coral com brilhos (Comunidade / Indique e Ganhe) | 2,4s | 58,8 KB |
| **Loading / Carregando** | [`kaktu_loading.json`](lottie/interacoes/kaktu_loading.json) | Pulinho alegre com *squash & stretch*, piscadinha e sombra dinâmica no chão | 1,4s | 59,7 KB |

---

## 📁 Estrutura do Repositório

```text
Mascote-Mandu/
├── index.html                         # Leitor interativo (carrossel + troca de flor ao vivo + grade — GitHub Pages!)
├── README.md                          # Visão geral, prévia animada, flores modulares e catálogo
├── lottie/                            # Animações .json prontas para produção no app
│   ├── luminosidade/                  # Sol Pleno, Meia-Sombra, Luz Indireta, Sombra
│   ├── cuidados/                      # Lembrete de Rega (Sede), Troca de Vaso
│   └── interacoes/                    # Boas-vindas (Aceno), Like K-Pop, Loading
├── rig/                               # Verdade única visual do personagem
│   ├── mascote_kaktu_rig.svg          # Vetor em camadas separadas (Figma / Lottie Creator)
│   ├── mascote_kaktu_model_sheet.jpg  # Folha oficial de 8 poses consistentes
│   ├── mascote_kaktu_referencia.png   # Imagem-mãe oficial com espinhos
│   ├── mandu_showcase.gif             # Prévia animada usada no README
│   └── skins/                         # Sistema modular de flores (slot "flor")
│       ├── flores_catalogo.json       # Pacote Lottie com todas as 6 flores prontas para troca
│       └── flores/*.svg               # SVGs individuais de cada flor
├── apresentacao/                      # Materiais prontos para reunião e divulgação
│   ├── apresentacao_mascote_kaktu.html # Slides interativos (10 slides com Lotties ao vivo)
│   ├── apresentacao_mascote_kaktu.mp4 # Vídeo Full HD narrado com lip-sync
│   ├── kaktu_preview.html             # Galeria interativa com troca de flor ao vivo
│   └── mascote_com_espinhos.mp4       # Animação original atualizada com espinhos
├── docs/                              # Manuais, Bíblia Visual, roteiro e prompts
│   ├── MANUAL_PARA_OUTRA_IA.md        # Handoff técnico para continuar em qualquer IA
│   ├── guia_mascote_kaktu_lottie.md   # Bíblia Visual + 10 prompts prontos
│   ├── apresentacao_mascote_kaktu.md  # Roteiro de fala slide a slide
│   └── LEIA_ME_PRIMEIRO.txt           # Guia rápido para quem baixar o repositório
└── scripts/                           # Código-fonte Python gerador do Rig, Flores, Lotties e Vídeo
```

---

## 🎨 Paleta Oficial do Mandu

| Elemento | Cor | Hex |
| :--- | :--- | :---: |
| Corpo do cacto | Verde-petróleo | `#529E96` |
| Ranhuras verticais | Verde-petróleo escuro | `#0E5C53` |
| Contorno, membros e espinhos | Preto carvão | `#111617` |
| Flor Mandacaru — pétalas | Branco puro | `#FFFFFF` |
| Flor Mandacaru — miolo estrelado | Amarelo-ouro vibrante | `#FDAD0C` |
| Terra do vaso | Marrom-escuro | `#442E24` |
| Vaso terracota (base) | Terracota suave | `#ED965D` |
| Vaso (brilho / sombra) | Pêssego / Terracota médio | `#F9BE95` / `#DD824A` |

---

## 📱 Como Testar e Usar no App

- **Testar online agora (com troca de flor ao vivo):** abra **[plutoloko.github.io/Mascote-Mandu](https://plutoloko.github.io/Mascote-Mandu/)** ou dê duplo clique em [`index.html`](index.html).
- **Testar no celular via QR Code:** arraste qualquer `.json` da pasta `lottie/` para [app.lottiefiles.com/preview](https://app.lottiefiles.com/preview).
- **Integração direta no código:** compatível nativamente com **Flutter** (`lottie`), **React Native** (`lottie-react-native`), **Android** (`lottie-android`), **iOS** (`lottie-ios`) e **Web** (`lottie-web` / `dotlottie`).
- **Criar novas animações mantendo 100% de fidelidade:** leia [`docs/MANUAL_PARA_OUTRA_IA.md`](docs/MANUAL_PARA_OUTRA_IA.md) e reutilize [`rig/mascote_kaktu_rig.svg`](rig/mascote_kaktu_rig.svg) ou [`scripts/flores_skins.py`](scripts/flores_skins.py).
