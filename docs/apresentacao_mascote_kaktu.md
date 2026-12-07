# Roteiro do Apresentador — Mascote Mandacaru da Kaktu

Este roteiro acompanha a apresentação interativa **[apresentacao_mascote_kaktu.html](file:///C:/Users/Plutox/.gemini/antigravity/scratch/mascote_espinhos/apresentacao_mascote_kaktu.html)** (10 slides com animações Lottie rodando ao vivo).  
**Duração sugerida da apresentação:** 5 a 7 minutos + espaço para feedback do time.

---

## Como apresentar na reunião
1. Abra `apresentacao_mascote_kaktu.html` no **Chrome** ou **Edge** (funciona 100% offline, basta levar esse único arquivo).
2. Aperte a tecla **`F`** (ou clique em **Tela Cheia**) para projetar limpo.
3. Use as setas **`←`** e **`→`** do teclado para passar os slides.
4. Se alguém pedir o material em **PDF**, aperte **`Ctrl + P`** → Destino: *Salvar como PDF* → Layout: *Paisagem* → marque **Gráficos de plano de fundo**.

---

## O que falar em cada slide (Cola rápida)

### Slide 1 — Capa (30s)
> *"Pessoal, trouxe hoje a proposta do mascote oficial do app da Kaktu: o nosso cacto Mandacaru. Além da identidade visual, já montamos a estrutura técnica em Lottie vetorial — inclusive essa animação acenando na tela já é o arquivo real, levíssimo, pronto para rodar no aplicativo."*

### Slide 2 — Por que um Cacto Mandacaru Nordestino? (1 min)
> *"A maioria dos aplicativos de plantas lá fora usa ícones frios ou plantas genéricas. Como a Kaktu é uma marca brasileira, escolhemos o **Mandacaru**, símbolo do Nordeste e da nossa Caatinga. Na cultura nordestina, o mandacaru florido é sinal de chuva, esperança e vida nova — que é exatamente a sensação que a gente quer entregar quando alguém cuida bem da sua planta no app. Ele tem pequenos espinhos para honrar o cacto real, mas o sorriso no vaso de terracota traz acolhimento, calor humano e brasilidade logo no primeiro contato."*

### Slide 3 — DNA Visual & Consistência (45s)
> *"Para o personagem nunca perder a cara da marca, criamos uma Bíblia Visual e essa folha de referência com 8 poses. Travamos a paleta exata, a posição fixa da flor branca no canto superior direito, a silhueta assimétrica e a regra de ouro: o rosto fica sempre no vaso. Isso deixa o personagem super legível mesmo pequenininho na tela do celular e com fundo 100% transparente."*

### Slide 4 — O Processo Técnico: Por que Lottie? (45s)
> *"Um ponto muito importante para o time de produto e tecnologia: não estamos falando de vídeos pesados nem GIFs que deixam o app lento. Reconstruímos o personagem em um único **Rig vetorial SVG** de 19 KB com todas as peças separadas — flor, cacto, vaso, olhos, boca, braços e pernas. A partir desse único boneco, geramos arquivos **Lottie (`.json`)** com cerca de **55 KB** cada: 20 vezes mais leves que vídeo, com nitidez infinita e compatíveis com Android, iOS, Flutter, React Native e Web."*

### Slide 5 — Pilar 1: Rede Social & Comunidade (45s)
> *"Na nossa Rede Social, o Mandacaru é o anfitrião da comunidade. Aqui ao lado já temos rodando ao vivo a animação de **Like / Curtir**, onde ele faz o coração coreano (K-pop) com os dedos e solta um coraçãozinho — ótimo também para o **Indique e Ganhe**. Além disso, já temos o aceno de boas-vindas e prevemos para a Fase 2 o estado de feed vazio com lupa e celebração de conquistas."*

### Slide 6 — Pilar 2: Ferramenta de Cultivo de Plantas (1 min)
> *"Aqui é onde o mascote mais gera retenção. Em vez de mandar só um texto frio dizendo 'regue sua planta', olha o impacto dessa animação ao vivo: o Mandacaru com olhinhos pedindo água, linguinha ofegante, gotinha de suor e o balãozinho de água. Isso cria vínculo emocional — estilo Duolingo — e faz o usuário querer abrir o app para cuidar da planta. Na Fase 2, podemos incluir ele comemorando a rega concluída, pensando junto com a nossa IA Waska e acompanhando o Diário de Plantas."*

### Slide 7 — Pilar 3: Marketplace — Kaktu Shop (45s)
> *"No Kaktu Shop, o papel dele é tirar o peso das telas de espera e celebrar a compra. Esse pulinho leve ao lado já está pronto para telas de carregamento (loading) de vitrine e checkout. Para a próxima fase, usando o mesmo Rig, colocamos ele comemorando pedido aprovado com sacolinha da Kaktu, andando no rastreio da entrega e ajudando em telas de carrinho vazio."*

### Slide 8 — Mapa Completo (30s)
> *"Aqui temos o resumo geral ligando cada tela dos três pilares às expressões do mascote. Quatro animações estratégicas já estão prontas hoje, e as próximas nascem super rápido reutilizando a mesma base vetorial."*

### Slide 9 — Valor para o Negócio & Performance (30s)
> *"Resumindo os ganhos: tecnologia levíssima (~55 KB por arquivo, integração em minutos), maior retenção nos lembretes de cultivo e uma identidade 100% brasileira, afetiva e impossível de confundir com concorrentes."*

### Slide 10 — Demo Ao Vivo & Próximos Passos (1 min)
> *"Para fechar, estão aqui as 4 animações rodando juntas ao vivo — e se eu clicar neste botão aqui em cima (clique em **Testar Transparência — Modo Escuro**), vocês veem que o fundo é 100% transparente e a sombrinha se adapta a qualquer cor de tela do app. Os próximos passos que proponho são: 1) aprovar a identidade e escolher um nome bem brasileiro para ele com o time; 2) fazer o piloto integrando esses 4 arquivos no app; e 3) planejar a Fase 2 com a Waska e o Kaktu Shop."*

---

## Perguntas que podem surgir na reunião (Respostas prontas)
- **"Isso vai deixar o app pesado?"**  
  *Não! Os 4 arquivos juntos pesam ~220 KB (menos que uma única foto de banner). Se compactados em `.lottie`, caem para menos de 40 KB no total.*
- **"Funciona tanto no Android quanto no iOS?"**  
  *Sim, 100% nativo no padrão Lottie oficial (`v5.12.2`), sem imagens externas embutidas.*
- **"É demorado criar novas expressões depois?"**  
  *Não. Como já temos o Rig SVG com todas as peças separadas e a Bíblia de Prompts documentada, novas expressões aproveitam o mesmo esqueleto mantendo 100% de fidelidade visual.*
