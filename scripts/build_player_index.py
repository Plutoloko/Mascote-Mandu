import json
import os
import subprocess

PROJ = r"C:\Users\Plutox\.gemini\antigravity\scratch\mascote_espinhos"
VERIFY_DIR = r"C:\Users\Plutox\.gemini\antigravity\brain\cf384558-e91e-4d1a-939d-aabb695643a2\scratch\rig_verify"
LOTTIE_JS = os.path.join(VERIFY_DIR, "lottie.min.js")
CATALOG_SKINS_JSON = os.path.join(PROJ, "rig", "skins", "flores_catalogo.json")
INDEX_OUT = os.path.join(PROJ, "index.html")

CATALOG = [
    {
        "id": "sol_pleno",
        "title": "Sol Pleno",
        "cat": "luminosidade",
        "catLabel": "☀️ Luminosidade",
        "desc": "De óculos escuros com brilho nas lentes, mãos na cintura e postura ereta enchendo o peito feliz tomando sol.",
        "path": "lottie/luminosidade/kaktu_sol_pleno.json",
        "dur": "2,4s",
    },
    {
        "id": "meia_sombra",
        "title": "Meia-Sombra",
        "cat": "luminosidade",
        "catLabel": "☀️ Luminosidade",
        "desc": "Sol forte brilhando o tempo todo; após alguns segundos, o Mandu abre seu guarda-chuva listrado e relaxa na meia-sombra.",
        "path": "lottie/luminosidade/kaktu_meia_sombra.json",
        "dur": "4,0s",
    },
    {
        "id": "luz_indireta",
        "title": "Luz Indireta",
        "cat": "luminosidade",
        "catLabel": "☀️ Luminosidade",
        "desc": "Janelinha minimalista com sol suave ao fundo enquanto o Mandu flutua sereno meditando em posição de lótus.",
        "path": "lottie/luminosidade/kaktu_luz_indireta.json",
        "dur": "3,6s",
    },
    {
        "id": "sombra",
        "title": "Sombra / Pouca Luz",
        "cat": "luminosidade",
        "catLabel": "☀️ Luminosidade & Clima",
        "desc": "Luminária minimalista de leitura com luz fraca e o Mandu lendo seu livrinho com páginas virando.",
        "path": "lottie/luminosidade/kaktu_sombra.json",
        "dur": "3,6s",
    },
    {
        "id": "vento_forte",
        "title": "Vento Forte (Redemoinho)",
        "cat": "luminosidade",
        "catLabel": "☀️ Luminosidade & Clima",
        "desc": "Zero linhas de vento: Mandu inclina contra a rajada, gira 2 voltas no ar e aterrissa com a flor balançando feito palmeira.",
        "path": "lottie/luminosidade/kaktu_vento_forte.json",
        "dur": "4,0s",
    },
    {
        "id": "chuva_poca",
        "title": "Chuva (Pulando na Poça)",
        "cat": "luminosidade",
        "catLabel": "☀️ Luminosidade & Clima",
        "desc": "1 único elemento externo (poça azulzinha): bracinhos pro alto pulando em círculo com ondinha e mini splash.",
        "path": "lottie/luminosidade/kaktu_chuva_poca.json",
        "dur": "4,0s",
    },
    {
        "id": "chuva_guardachuva",
        "title": "Chuva (Mandacaru & Guarda-Chuva)",
        "cat": "luminosidade",
        "catLabel": "☀️ Luminosidade & Clima",
        "desc": "Mandú caminha alegre sem flor; quando a flor nasce (sinal de chuva!), ele abre o guarda-chuva e segue feliz na chuva leve.",
        "path": "lottie/luminosidade/kaktu_chuva_guardachuva.json",
        "dur": "6,0s",
    },
    {
        "id": "sede_agua",
        "title": "Lembrete de Rega (Sede)",
        "cat": "cuidados",
        "catLabel": "🌱 Cuidados",
        "desc": "Olhinhos pedindo água, linguinha ofegante, gotinha de suor e balão flutuante com gota d'água.",
        "path": "lottie/cuidados/kaktu_sede_agua.json",
        "dur": "2,4s",
    },
    {
        "id": "troca_vaso",
        "title": "Troca de Vaso",
        "cat": "cuidados",
        "catLabel": "🌱 Cuidados",
        "desc": "O Mandu cresce ficando mais gordinho até o vaso ficar apertado, estufar e rachar soltando lasquinhas de terracota.",
        "path": "lottie/cuidados/kaktu_troca_vaso.json",
        "dur": "4,0s",
    },
    {
        "id": "se_rega",
        "title": "Mandú se Rega",
        "cat": "cuidados",
        "catLabel": "🌱 Cuidados",
        "desc": "Começa sem flor, usa um regadorzinho vermelho fazendo carinha de banho feliz e a flor Mandacaru nasce pétala por pétala.",
        "path": "lottie/cuidados/kaktu_se_rega.json",
        "dur": "6,0s",
    },
    {
        "id": "livro_crescimento",
        "title": "Quem Lê, Cresce! (Livro)",
        "cat": "cuidados",
        "catLabel": "🌱 Cuidados",
        "desc": "Começa só o vasinho lendo; a cada página virada nascem o broto, o cacto completo com espinhos e a flor Mandacaru.",
        "path": "lottie/cuidados/kaktu_livro_crescimento.json",
        "dur": "6,0s",
    },
    {
        "id": "aceno",
        "title": "Boas-Vindas (Aceno)",
        "cat": "interacoes",
        "catLabel": "💬 Interações",
        "desc": "Sorriso acolhedor, mão na cintura e aceno simpático para onboarding e boas-vindas do app.",
        "path": "lottie/interacoes/kaktu_aceno.json",
        "dur": "2,0s",
    },
    {
        "id": "coracao_kpop",
        "title": "Like / Coração K-Pop",
        "cat": "interacoes",
        "catLabel": "💬 Interações",
        "desc": "Gesto de coração coreano com os dedos (🫰) soltando coração coral e brilhos para curtidas e Indique e Ganhe.",
        "path": "lottie/interacoes/kaktu_coracao_kpop.json",
        "dur": "2,4s",
    },
    {
        "id": "loading",
        "title": "Loading (Pulinho)",
        "cat": "interacoes",
        "catLabel": "💬 Interações",
        "desc": "Pulinho alegre com squash & stretch, piscadinha fofa e sombra dinâmica no chão.",
        "path": "lottie/interacoes/kaktu_loading.json",
        "dur": "1,4s",
    },
    {
        "id": "splashscreen",
        "title": "Splashscreen Kaktu",
        "cat": "interacoes",
        "catLabel": "💬 Interações",
        "desc": "Tela de abertura oficial sem rosto: vaso, cacto Mandacaru, flor e aura pêssego orgânica (#FDCB8C) em loop infinito.",
        "path": "lottie/interacoes/kaktu_splashscreen.json",
        "dur": "5,3s",
    },
    {
        "id": "abraca_plantinhas",
        "title": "Mandú Abraça Amigos (Marketplace)",
        "cat": "interacoes",
        "catLabel": "💬 Interações",
        "desc": "Mandú clica no celular, surgem uma Espada-de-São-Jorge e um Ipê Amarelo pequenos e ele os abraça por trás com um coração subindo.",
        "path": "lottie/interacoes/kaktu_abraca_plantinhas.json",
        "dur": "6,0s",
    },
]

TOTAL_COUNT = len(CATALOG)
CNT_LUM = sum(1 for c in CATALOG if c["cat"] == "luminosidade")
CNT_CUI = sum(1 for c in CATALOG if c["cat"] == "cuidados")
CNT_INT = sum(1 for c in CATALOG if c["cat"] == "interacoes")

# Load all 9 real JSON payloads + modular flower skins catalog so index.html works BOTH online AND offline!
items_js = []
for item in CATALOG:
    full = os.path.join(PROJ, item["path"].replace("/", os.sep))
    size_kb = round(os.path.getsize(full) / 1024.0, 1)
    with open(full, "r", encoding="utf-8") as f:
        data = json.load(f)
    items_js.append({
        **item,
        "sizeKB": size_kb,
        "filename": os.path.basename(full),
        "data": data,
    })

with open(CATALOG_SKINS_JSON, "r", encoding="utf-8") as f:
    skins_catalog = json.load(f)

with open(LOTTIE_JS, "r", encoding="utf-8") as f:
    lottie_js = f.read()

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Mandu (Kaktu) — Leitor Interativo de Animações Lottie + Flores Modulares</title>
<style>
  :root {{
    --teal: #529E96; --teal-dark: #0E5C53; --teal-soft: #E6F4F2;
    --terra: #ED965D; --terra-soft: #FDF0E6; --gold: #FDAD0C;
    --bg: #F7FAF9; --card: #FFFFFF; --text: #142220; --sub: #546966; --border: #DCE5E3;
  }}
  body.dark {{
    --bg: #101817; --card: #182322; --text: #EEF5F4; --sub: #9BB0AD; --border: #2A3A38;
    --teal-soft: #1B3431; --terra-soft: #332319;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, Roboto, sans-serif;
    background: var(--bg); color: var(--text);
    padding: 24px 20px 56px; transition: background .25s, color .25s;
  }}
  .wrap {{ max-width: 1120px; margin: 0 auto; }}

  /* Header */
  header {{
    display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between;
    gap: 16px; margin-bottom: 20px;
  }}
  .brand {{ display: flex; align-items: center; gap: 12px; }}
  .brand-badge {{
    width: 44px; height: 44px; border-radius: 14px; background: var(--teal-soft);
    display: flex; align-items: center; justify-content: center; font-size: 24px;
  }}
  h1 {{ font-size: 22px; font-weight: 800; letter-spacing: -0.015em; }}
  .sub {{ font-size: 13.5px; color: var(--sub); margin-top: 2px; }}
  .top-actions {{ display: flex; flex-wrap: wrap; gap: 8px; }}
  button, a.btn {{
    display: inline-flex; align-items: center; gap: 6px;
    border: 1.5px solid var(--border); background: var(--card); color: var(--text);
    padding: 8px 13px; border-radius: 10px; font-weight: 600; font-size: 13px;
    cursor: pointer; text-decoration: none; transition: all .15s;
  }}
  button:hover, a.btn:hover {{ border-color: var(--teal); }}
  button.primary, a.btn.primary {{
    background: var(--teal-dark); color: #fff; border-color: var(--teal-dark);
  }}
  button.primary:hover, a.btn.primary:hover {{ background: var(--teal); border-color: var(--teal); }}
  button.active-pill {{
    background: var(--teal-soft); color: var(--teal-dark); border-color: var(--teal);
  }}
  body.dark button.active-pill {{ color: #8AE0D6; }}

  /* Modular Flower Switcher Bar */
  .flower-bar {{
    background: var(--card); border: 1.5px solid var(--border); border-radius: 18px;
    padding: 14px 18px; margin-bottom: 20px;
    display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px;
    box-shadow: 0 6px 18px rgba(14,92,83,0.04);
  }}
  .flower-bar-title {{
    display: flex; align-items: center; gap: 10px;
  }}
  .flower-bar-title strong {{ font-size: 14px; font-weight: 800; }}
  .flower-bar-title span {{ font-size: 12.5px; color: var(--sub); display: block; }}
  .flower-pills {{ display: flex; flex-wrap: wrap; gap: 8px; }}
  .skin-btn {{
    display: inline-flex; align-items: center; gap: 7px;
    padding: 7px 12px; border-radius: 99px; font-size: 12.5px; font-weight: 700;
    border: 1.5px solid var(--border); background: var(--bg); color: var(--text);
    cursor: pointer; transition: all .15s;
  }}
  .skin-btn:hover {{ border-color: var(--teal); transform: translateY(-1px); }}
  .skin-btn.active {{
    background: var(--teal-dark); color: #FFFFFF; border-color: var(--teal-dark);
    box-shadow: 0 4px 12px rgba(14,92,83,0.22);
  }}
  .swatch {{
    width: 14px; height: 14px; border-radius: 50%; border: 2px solid #111617;
    display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;
  }}
  .swatch-dot {{ width: 6px; height: 6px; border-radius: 50%; }}

  /* Hero Carousel Player */
  .hero {{
    background: var(--card); border: 1.5px solid var(--border); border-radius: 24px;
    padding: 24px; display: grid; grid-template-columns: 360px 1fr; gap: 28px;
    align-items: center; box-shadow: 0 12px 32px rgba(14,92,83,0.06);
    margin-bottom: 24px; position: relative; overflow: hidden;
  }}
  @media (max-width: 820px) {{
    .hero {{ grid-template-columns: 1fr; text-align: center; }}
    .hero-meta-row, .hero-controls {{ justify-content: center; }}
  }}

  /* Stage backgrounds (Light, Dark, Checkerboard for transparency proof!) */
  .stage-box {{
    width: 100%; aspect-ratio: 1; border-radius: 20px; border: 1.5px solid var(--border);
    display: flex; align-items: center; justify-content: center; position: relative;
    overflow: hidden; background: #FFFFFF; transition: background .25s;
  }}
  .stage-box.bg-dark {{ background: #141E1D; border-color: #2B3D3B; }}
  .stage-box.bg-check {{
    background-color: #F2F5F4;
    background-image:
      linear-gradient(45deg, #DDE4E2 25%, transparent 25%),
      linear-gradient(-45deg, #DDE4E2 25%, transparent 25%),
      linear-gradient(45deg, transparent 75%, #DDE4E2 75%),
      linear-gradient(-45deg, transparent 75%, #DDE4E2 75%);
    background-size: 20px 20px;
    background-position: 0 0, 0 10px, 10px -10px, -10px 0;
  }}
  #main-stage {{ width: 92%; height: 92%; }}

  .hero-kicker {{
    display: inline-flex; align-items: center; gap: 6px;
    background: var(--teal-soft); color: var(--teal-dark);
    font-size: 12px; font-weight: 700; padding: 4px 12px; border-radius: 99px;
  }}
  body.dark .hero-kicker {{ color: #8AE0D6; }}
  .hero-title {{ font-size: 30px; font-weight: 800; margin-top: 10px; letter-spacing: -0.02em; }}
  .hero-desc {{ font-size: 15px; line-height: 1.55; color: var(--sub); margin-top: 8px; max-width: 560px; }}
  .hero-meta-row {{ display: flex; flex-wrap: wrap; gap: 8px; margin-top: 14px; }}
  .chip {{
    font-size: 12px; font-weight: 700; padding: 4px 10px; border-radius: 8px;
    background: var(--bg); border: 1px solid var(--border); color: var(--sub);
  }}
  .chip.skin-chip {{
    background: var(--terra-soft); border-color: var(--terra); color: var(--text);
  }}
  .hero-controls {{ display: flex; flex-wrap: wrap; gap: 8px; margin-top: 18px; align-items: center; }}

  /* Auto-play progress bar along bottom of hero */
  .progress-track {{
    position: absolute; bottom: 0; left: 0; right: 0; height: 4px; background: var(--border);
  }}
  .progress-fill {{
    height: 100%; width: 0%; background: linear-gradient(90deg, var(--teal), var(--terra));
    transition: width 80ms linear;
  }}

  /* Filter tabs */
  .section-bar {{
    display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between;
    gap: 12px; margin-bottom: 14px;
  }}
  .filters {{ display: flex; flex-wrap: wrap; gap: 8px; }}

  /* Thumbnail live grid */
  .grid {{
    display: grid; grid-template-columns: repeat(auto-fill, minmax(210px, 1fr)); gap: 16px;
  }}
  .card {{
    background: var(--card); border: 2px solid var(--border); border-radius: 18px;
    padding: 14px; display: flex; flex-direction: column; align-items: center;
    cursor: pointer; transition: transform .15s, border-color .15s, box-shadow .15s;
  }}
  .card:hover {{ transform: translateY(-2px); border-color: var(--teal); }}
  .card.selected {{
    border-color: var(--teal-dark); box-shadow: 0 10px 24px rgba(14,92,83,0.14);
  }}
  .mini-stage-wrap {{
    width: 100%; aspect-ratio: 1; border-radius: 14px; display: flex;
    align-items: center; justify-content: center; background: #FFFFFF;
    border: 1px solid var(--border); overflow: hidden;
  }}
  .mini-stage-wrap.bg-dark {{ background: #141E1D; border-color: #2B3D3B; }}
  .mini-stage-wrap.bg-check {{
    background-color: #F2F5F4;
    background-image:
      linear-gradient(45deg, #DDE4E2 25%, transparent 25%),
      linear-gradient(-45deg, #DDE4E2 25%, transparent 25%),
      linear-gradient(45deg, transparent 75%, #DDE4E2 75%),
      linear-gradient(-45deg, transparent 75%, #DDE4E2 75%);
    background-size: 14px 14px;
    background-position: 0 0, 0 7px, 7px -7px, -7px 0;
  }}
  .mini-stage {{ width: 92%; height: 92%; }}
  .card-title {{ font-weight: 700; font-size: 14.5px; margin-top: 10px; text-align: center; }}
  .card-sub {{ font-size: 12px; color: var(--sub); margin-top: 2px; text-align: center; }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div class="brand">
      <div class="brand-badge">🌵</div>
      <div>
        <h1>Mandu — Leitor de Animações Lottie</h1>
        <p class="sub">Biblioteca oficial do mascote da Kaktu · {TOTAL_COUNT} animações 100% vetoriais com flor modular</p>
      </div>
    </div>
    <div class="top-actions">
      <button id="stageBgBtn" onclick="cycleStageBg()">🎨 Fundo: Branco</button>
      <button onclick="document.body.classList.toggle('dark')">🌓 Tema Página</button>
      <a class="btn" href="https://github.com/Plutoloko/Mascote-Mandu" target="_blank">GitHub ↗</a>
    </div>
  </header>

  <!-- Live Modular Flower Switcher Bar -->
  <section class="flower-bar">
    <div class="flower-bar-title">
      <span style="font-size:22px;">🌼</span>
      <div>
        <strong>Flor Modular do Rig (Troca ao Vivo)</strong>
        <span>Clique para trocar a camada <code>flor</code> em todas as {TOTAL_COUNT} animações sem refazer nenhum movimento</span>
      </div>
    </div>
    <div class="flower-pills" id="flowerPills"></div>
  </section>

  <!-- Main Showcase Carousel Player -->
  <section class="hero">
    <div class="stage-box" id="heroStageWrap">
      <div id="main-stage"></div>
    </div>
    <div>
      <div class="hero-kicker" id="heroCat">☀️ Luminosidade</div>
      <h2 class="hero-title" id="heroTitle">Sol Pleno</h2>
      <p class="hero-desc" id="heroDesc"></p>
      <div class="hero-meta-row" id="heroMeta"></div>
      <div class="hero-controls">
        <button onclick="prevItem()">← Anterior</button>
        <button id="playPauseBtn" onclick="togglePlay()">⏸ Pausar</button>
        <button onclick="nextItem()">Próxima →</button>
        <button id="autoBtn" class="active-pill" onclick="toggleAuto()">🔁 Auto-troca: ON</button>
        <button id="speedBtn" onclick="cycleSpeed()">⚡ 1x</button>
        <button class="primary" id="downloadBtn" onclick="downloadCurrent()">⬇ Baixar .json</button>
      </div>
    </div>
    <div class="progress-track"><div class="progress-fill" id="progressFill"></div></div>
  </section>

  <!-- Filter Bar + All Live Cards -->
  <div class="section-bar">
    <div class="filters">
      <button class="active-pill" data-cat="all" onclick="setFilter('all', this)">Todas ({TOTAL_COUNT})</button>
      <button data-cat="luminosidade" onclick="setFilter('luminosidade', this)">☀️ Clima &amp; Luz ({CNT_LUM})</button>
      <button data-cat="cuidados" onclick="setFilter('cuidados', this)">🌱 Cuidados ({CNT_CUI})</button>
      <button data-cat="interacoes" onclick="setFilter('interacoes', this)">💬 Interações ({CNT_INT})</button>
    </div>
    <span class="sub" id="counterLabel">1 de {TOTAL_COUNT} · Use ← → no teclado</span>
  </div>

  <div class="grid" id="grid"></div>
</div>

<script>{lottie_js}</script>
<script>
const ITEMS = {json.dumps(items_js, separators=(",", ":"))};
const SKINS = {json.dumps(skins_catalog["skins"], separators=(",", ":"))};

let activeSkinId = "{skins_catalog["default_skin"]}";
let filtered = [...ITEMS];
let curIdx = 0;
let mainAnim = null;
let playing = true;
let autoAdvance = true;
let speedIdx = 1;
const speeds = [0.5, 1.0, 1.5];
let bgMode = 0;
const bgClasses = ['', 'bg-check', 'bg-dark'];
const bgLabels  = ['🎨 Fundo: Branco', '🏁 Fundo: Transparente', '🌙 Fundo: Escuro'];

const AUTO_MS = 4800;
let autoElapsed = 0;
let lastTick = performance.now();

const miniAnims = [];

function getActiveSkin() {{
  return SKINS.find(s => s.id === activeSkinId) || SKINS[0];
}}

function applyFlowerSkin(rawData, skinId) {{
  const cloned = JSON.parse(JSON.stringify(rawData));
  const skin = SKINS.find(s => s.id === skinId) || SKINS[0];
  if (cloned.layers) {{
    const florLayer = cloned.layers.find(l => l.nm === 'flor');
    if (florLayer) {{
      florLayer.shapes = JSON.parse(JSON.stringify(skin.shapes));
    }}
  }}
  return cloned;
}}

function renderFlowerPills() {{
  const box = document.getElementById('flowerPills');
  box.innerHTML = '';
  SKINS.forEach(sk => {{
    const btn = document.createElement('button');
    btn.className = 'skin-btn' + (sk.id === activeSkinId ? ' active' : '');
    btn.title = sk.desc;
    btn.onclick = () => selectSkin(sk.id);
    btn.innerHTML = `
      <span class="swatch" style="background:${{sk.swatch}};">
        <span class="swatch-dot" style="background:${{sk.accent}};"></span>
      </span>
      <span>${{sk.name}}</span>
    `;
    box.appendChild(btn);
  }});
}}

function selectSkin(skinId) {{
  activeSkinId = skinId;
  renderFlowerPills();
  renderGrid();
  selectItem(curIdx);
}}

function renderGrid() {{
  miniAnims.forEach(a => a.destroy());
  miniAnims.length = 0;
  const grid = document.getElementById('grid');
  grid.innerHTML = '';

  filtered.forEach((item, idx) => {{
    const card = document.createElement('div');
    card.className = 'card' + (idx === curIdx ? ' selected' : '');
    card.onclick = () => {{ selectItem(idx); autoElapsed = 0; }};
    card.innerHTML = `
      <div class="mini-stage-wrap ${{bgClasses[bgMode]}}"><div class="mini-stage" id="mini-${{item.id}}"></div></div>
      <div class="card-title">${{item.title}}</div>
      <div class="card-sub">${{item.catLabel}} · ${{item.sizeKB}} KB</div>
    `;
    grid.appendChild(card);

    const anim = lottie.loadAnimation({{
      container: card.querySelector('.mini-stage'),
      renderer: 'svg',
      loop: true,
      autoplay: playing,
      animationData: applyFlowerSkin(item.data, activeSkinId)
    }});
    anim.setSpeed(speeds[speedIdx]);
    miniAnims.push(anim);
  }});
}}

function selectItem(idx) {{
  curIdx = (idx + filtered.length) % filtered.length;
  const item = filtered[curIdx];
  const skin = getActiveSkin();

  if (mainAnim) mainAnim.destroy();
  const stage = document.getElementById('main-stage');
  stage.innerHTML = '';
  mainAnim = lottie.loadAnimation({{
    container: stage,
    renderer: 'svg',
    loop: true,
    autoplay: playing,
    animationData: applyFlowerSkin(item.data, activeSkinId)
  }});
  mainAnim.setSpeed(speeds[speedIdx]);

  document.getElementById('heroCat').textContent = item.catLabel;
  document.getElementById('heroTitle').textContent = item.title;
  document.getElementById('heroDesc').textContent = item.desc;
  document.getElementById('heroMeta').innerHTML = `
    <span class="chip">${{item.filename}}</span>
    <span class="chip">${{item.sizeKB}} KB</span>
    <span class="chip">512×512 · 30 fps</span>
    <span class="chip">Loop ${{item.dur}}</span>
    <span class="chip skin-chip">${{skin.emoji}} Flor: ${{skin.name}}</span>
  `;
  document.getElementById('counterLabel').textContent = `${{curIdx + 1}} de ${{filtered.length}} · Use ← → no teclado`;

  document.querySelectorAll('.card').forEach((c, i) => c.classList.toggle('selected', i === curIdx));
}}

function nextItem() {{ autoElapsed = 0; selectItem(curIdx + 1); }}
function prevItem() {{ autoElapsed = 0; selectItem(curIdx - 1); }}

function togglePlay() {{
  playing = !playing;
  if (mainAnim) playing ? mainAnim.play() : mainAnim.pause();
  miniAnims.forEach(a => playing ? a.play() : a.pause());
  document.getElementById('playPauseBtn').textContent = playing ? '⏸ Pausar' : '▶ Reproduzir';
}}

function toggleAuto() {{
  autoAdvance = !autoAdvance;
  autoElapsed = 0;
  const btn = document.getElementById('autoBtn');
  btn.textContent = autoAdvance ? '🔁 Auto-troca: ON' : '🔁 Auto-troca: OFF';
  btn.classList.toggle('active-pill', autoAdvance);
  if (!autoAdvance) document.getElementById('progressFill').style.width = '0%';
}}

function cycleSpeed() {{
  speedIdx = (speedIdx + 1) % speeds.length;
  const sp = speeds[speedIdx];
  if (mainAnim) mainAnim.setSpeed(sp);
  miniAnims.forEach(a => a.setSpeed(sp));
  document.getElementById('speedBtn').textContent = `⚡ ${{sp}}x`;
}}

function cycleStageBg() {{
  bgMode = (bgMode + 1) % 3;
  document.getElementById('stageBgBtn').textContent = bgLabels[bgMode];
  const heroBox = document.getElementById('heroStageWrap');
  heroBox.className = 'stage-box ' + bgClasses[bgMode];
  document.querySelectorAll('.mini-stage-wrap').forEach(el => {{
    el.className = 'mini-stage-wrap ' + bgClasses[bgMode];
  }});
}}

function setFilter(cat, btnEl) {{
  document.querySelectorAll('.filters button').forEach(b => b.classList.remove('active-pill'));
  btnEl.classList.add('active-pill');
  filtered = cat === 'all' ? [...ITEMS] : ITEMS.filter(i => i.cat === cat);
  curIdx = 0;
  autoElapsed = 0;
  renderGrid();
  selectItem(0);
}}

function downloadCurrent() {{
  const item = filtered[curIdx];
  const payload = applyFlowerSkin(item.data, activeSkinId);
  const outName = activeSkinId === 'mandacaru_original'
    ? item.filename
    : item.filename.replace('.json', '_' + activeSkinId + '.json');
  const blob = new Blob([JSON.stringify(payload)], {{ type: 'application/json' }});
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url; a.download = outName;
  document.body.appendChild(a); a.click(); a.remove();
  URL.revokeObjectURL(url);
}}

// Auto-advance carousel timer
function loopTimer(now) {{
  const dt = now - lastTick;
  lastTick = now;
  if (playing && autoAdvance && filtered.length > 1) {{
    autoElapsed += dt;
    const pct = Math.min(100, (autoElapsed / AUTO_MS) * 100);
    document.getElementById('progressFill').style.width = pct.toFixed(1) + '%';
    if (autoElapsed >= AUTO_MS) {{
      autoElapsed = 0;
      selectItem(curIdx + 1);
    }}
  }}
  requestAnimationFrame(loopTimer);
}}

window.addEventListener('keydown', e => {{
  if (e.key === 'ArrowRight') nextItem();
  else if (e.key === 'ArrowLeft') prevItem();
  else if (e.key === ' ') {{ e.preventDefault(); togglePlay(); }}
}});

renderFlowerPills();
renderGrid();
selectItem(0);
requestAnimationFrame(loopTimer);
</script>
</body>
</html>"""

with open(INDEX_OUT, "w", encoding="utf-8") as f:
    f.write(html)

with open(os.path.join(PROJ, "apresentacao", "kaktu_preview.html"), "w", encoding="utf-8") as f:
    f.write(html)

print(f"Wrote interactive player with {TOTAL_COUNT} approved animations: {INDEX_OUT} ({os.path.getsize(INDEX_OUT)/1024:.1f} KB)")
