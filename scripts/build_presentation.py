import base64
import json
import os
import subprocess

PROJECT_DIR = r"C:\Users\Plutox\.gemini\antigravity\scratch\mascote_espinhos"
VERIFY_DIR = r"C:\Users\Plutox\.gemini\antigravity\brain\cf384558-e91e-4d1a-939d-aabb695643a2\scratch\rig_verify"
DECK_OUT = os.path.join(PROJECT_DIR, "apresentacao_mascote_kaktu.html")

# Load all 4 real Lottie JSONs + lottie-web + model sheet image (100% self-contained single HTML file!)
def load_json_str(filename):
    with open(os.path.join(PROJECT_DIR, filename), "r", encoding="utf-8") as f:
        return json.dumps(json.load(f), separators=(",", ":"))

wave_json = load_json_str("kaktu_aceno.json")
load_json_str_val = load_json_str("kaktu_loading.json")
kpop_json = load_json_str("kaktu_coracao_kpop.json")
thirsty_json = load_json_str("kaktu_sede_agua.json")

with open(os.path.join(VERIFY_DIR, "lottie.min.js"), "r", encoding="utf-8") as f:
    lottie_js = f.read()

with open(os.path.join(PROJECT_DIR, "mascote_kaktu_model_sheet.jpg"), "rb") as f:
    sheet_b64 = base64.b64encode(f.read()).decode("ascii")

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Kaktu — Apresentação do Mascote Mandacaru</title>
<style>
  :root {{
    --teal: #529E96;
    --teal-dark: #0E5C53;
    --teal-soft: #E6F4F2;
    --terra: #ED965D;
    --terra-dark: #C86C35;
    --terra-soft: #FDF0E6;
    --gold: #F7AC16;
    --gold-soft: #FEF6E0;
    --ink: #111617;
    --text: #1B2826;
    --muted: #566B68;
    --bg: #FBF9F5;
    --card: #FFFFFF;
    --border: #E5E9E7;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 100%; height: 100%;
    font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif;
    background: #182220;
    color: var(--text);
    overflow: hidden;
  }}

  /* Viewport wrapper keeping crisp 16:9 aspect ratio */
  .deck-shell {{
    width: 100vw; height: 100vh;
    display: flex; align-items: center; justify-content: center;
    position: relative;
  }}
  .slide {{
    display: none;
    width: min(100vw, 177.78vh);
    height: min(100vh, 56.25vw);
    background: var(--bg);
    position: relative;
    overflow: hidden;
    padding: 48px 64px 68px;
    flex-direction: column;
    justify-content: space-between;
    box-shadow: 0 24px 70px rgba(0,0,0,0.45);
  }}
  .slide.active {{ display: flex; }}

  /* Subtle botanical background accents */
  .blob-tr {{
    position: absolute; top: -110px; right: -110px; width: 340px; height: 340px;
    border-radius: 50%; background: radial-gradient(circle, rgba(82,158,150,0.14) 0%, rgba(82,158,150,0) 70%);
    pointer-events: none;
  }}
  .blob-bl {{
    position: absolute; bottom: -120px; left: -120px; width: 360px; height: 360px;
    border-radius: 50%; background: radial-gradient(circle, rgba(237,150,93,0.14) 0%, rgba(237,150,93,0) 70%);
    pointer-events: none;
  }}

  /* Header & Typography */
  .kicker {{
    display: inline-flex; align-items: center; gap: 8px;
    font-size: 13px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase;
    color: var(--teal-dark); background: var(--teal-soft);
    padding: 6px 14px; border-radius: 99px; width: fit-content;
  }}
  .kicker.terra {{ color: #9C4E1F; background: var(--terra-soft); }}
  .kicker.gold {{ color: #8F5E00; background: var(--gold-soft); }}

  h1 {{ font-size: 46px; line-height: 1.12; font-weight: 800; color: var(--ink); letter-spacing: -0.02em; }}
  h2 {{ font-size: 34px; line-height: 1.16; font-weight: 800; color: var(--ink); letter-spacing: -0.015em; margin-top: 10px; }}
  h3 {{ font-size: 18px; font-weight: 700; color: var(--ink); margin-bottom: 6px; }}
  p.lead {{ font-size: 18px; line-height: 1.5; color: var(--muted); margin-top: 12px; max-width: 680px; }}
  p.body {{ font-size: 15px; line-height: 1.5; color: var(--muted); }}

  /* Layouts */
  .split {{ display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 40px; align-items: center; flex: 1; margin-top: 16px; }}
  .split-eq {{ display: grid; grid-template-columns: 1fr 1fr; gap: 36px; align-items: center; flex: 1; margin-top: 16px; }}
  .cols-3 {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin-top: 20px; flex: 1; align-items: stretch; }}
  .cols-4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; margin-top: 18px; }}

  /* Cards */
  .card {{
    background: var(--card); border: 1.5px solid var(--border);
    border-radius: 20px; padding: 20px 22px;
    box-shadow: 0 8px 24px rgba(17,22,23,0.04);
  }}
  .card.teal-border {{ border-color: rgba(82,158,150,0.45); }}
  .card.terra-border {{ border-color: rgba(237,150,93,0.5); }}
  .card.gold-border {{ border-color: rgba(247,172,22,0.55); }}

  /* Live Lottie Showcase Box */
  .lottie-stage {{
    background: #FFFFFF; border: 2px solid var(--border); border-radius: 28px;
    display: flex; flex-direction: column; align-items: center; justify-content: center;
    padding: 18px; box-shadow: 0 16px 40px rgba(14,92,83,0.08);
    position: relative;
  }}
  .lottie-stage.dark-bg {{ background: #162120; border-color: #2B3D3B; }}
  .lottie-box {{ width: 320px; height: 320px; }}
  .lottie-box-sm {{ width: 185px; height: 185px; }}
  .badge-live {{
    position: absolute; top: 14px; right: 16px;
    background: #E6F4F2; color: #0E5C53; font-size: 11px; font-weight: 700;
    padding: 4px 10px; border-radius: 99px; display: inline-flex; align-items: center; gap: 6px;
  }}
  .dot-live {{ width: 7px; height: 7px; border-radius: 50%; background: #10B981; display: inline-block; }}

  /* Quote box */
  .quote {{
    background: linear-gradient(135deg, #E6F4F2 0%, #FDF0E6 100%);
    border-left: 5px solid var(--teal);
    border-radius: 14px; padding: 16px 20px; margin-top: 16px;
    font-style: italic; font-size: 16px; color: var(--ink); line-height: 1.45;
  }}
  .quote span {{ display: block; font-style: normal; font-size: 12px; font-weight: 700; color: var(--teal-dark); margin-top: 6px; }}

  /* Swatches */
  .swatch-row {{ display: flex; gap: 10px; flex-wrap: wrap; margin-top: 12px; }}
  .swatch {{
    display: flex; align-items: center; gap: 8px;
    background: var(--card); border: 1px solid var(--border); border-radius: 10px; padding: 6px 10px;
    font-size: 12px; font-weight: 600;
  }}
  .swatch i {{ width: 18px; height: 18px; border-radius: 5px; display: inline-block; border: 1px solid rgba(0,0,0,0.12); }}

  /* Feature list */
  .feat-list {{ display: flex; flex-direction: column; gap: 11px; margin-top: 14px; }}
  .feat-item {{
    background: var(--card); border: 1px solid var(--border); border-radius: 14px;
    padding: 12px 16px; display: flex; align-items: flex-start; gap: 12px;
  }}
  .feat-item.ready {{ border-left: 4px solid var(--teal); }}
  .feat-item.next {{ border-left: 4px solid var(--terra); }}
  .feat-icon {{ font-size: 20px; line-height: 1.2; flex-shrink: 0; }}
  .feat-title {{ font-size: 14.5px; font-weight: 700; color: var(--ink); display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
  .feat-desc {{ font-size: 13px; color: var(--muted); margin-top: 2px; line-height: 1.4; }}
  .tag-ok {{ font-size: 10.5px; font-weight: 700; background: #DCFCE7; color: #166534; padding: 2px 8px; border-radius: 99px; }}
  .tag-next {{ font-size: 10.5px; font-weight: 700; background: var(--terra-soft); color: #9C4E1F; padding: 2px 8px; border-radius: 99px; }}

  /* Process Pipeline */
  .step-num {{
    width: 32px; height: 32px; border-radius: 10px;
    background: var(--teal); color: #fff; font-weight: 800; font-size: 15px;
    display: flex; align-items: center; justify-content: center; margin-bottom: 10px;
  }}
  .step-num.terra {{ background: var(--terra); }}
  .step-num.gold {{ background: var(--gold); color: var(--ink); }}
  .step-num.dark {{ background: var(--teal-dark); }}

  /* Table */
  table.matrix {{
    width: 100%; border-collapse: separate; border-spacing: 0;
    margin-top: 14px; background: var(--card); border-radius: 16px;
    overflow: hidden; border: 1.5px solid var(--border); font-size: 13.5px;
  }}
  table.matrix th {{
    background: var(--teal-dark); color: #fff; text-align: left;
    padding: 11px 14px; font-weight: 700; font-size: 12.5px; letter-spacing: 0.03em;
  }}
  table.matrix td {{ padding: 10px 14px; border-top: 1px solid var(--border); color: var(--text); vertical-align: middle; }}
  table.matrix tr:nth-child(even) td {{ background: #FAFDFC; }}

  /* Stat cards */
  .stat-big {{ font-size: 36px; font-weight: 800; color: var(--teal-dark); line-height: 1.05; }}
  .stat-big.terra {{ color: var(--terra-dark); }}

  /* Footer & Nav */
  .slide-footer {{
    position: absolute; bottom: 18px; left: 64px; right: 64px;
    display: flex; align-items: center; justify-content: space-between;
    font-size: 12px; color: var(--muted); border-top: 1px solid var(--border); padding-top: 10px;
  }}
  .brand-mark {{ font-weight: 800; color: var(--teal-dark); letter-spacing: 0.04em; }}

  .nav-bar {{
    position: fixed; bottom: 16px; left: 50%; transform: translateX(-50%);
    background: rgba(17,22,23,0.86); backdrop-filter: blur(8px);
    color: #fff; padding: 6px 12px; border-radius: 99px;
    display: flex; align-items: center; gap: 10px; z-index: 99;
    font-size: 13px; box-shadow: 0 8px 24px rgba(0,0,0,0.3);
  }}
  .nav-bar button {{
    background: transparent; border: 1px solid rgba(255,255,255,0.22); color: #fff;
    padding: 5px 11px; border-radius: 99px; cursor: pointer; font-size: 12px; font-weight: 600;
  }}
  .nav-bar button:hover {{ background: rgba(255,255,255,0.15); }}
  .nav-bar .counter {{ font-variant-numeric: tabular-nums; font-weight: 700; min-width: 48px; text-align: center; }}

  /* Print / Export to PDF (Ctrl+P -> Landscape, Background graphics ON) */
  @media print {{
    @page {{ size: 1280px 720px; margin: 0; }}
    html, body {{ overflow: visible; background: #fff; }}
    .nav-bar {{ display: none !important; }}
    .deck-shell {{ display: block; width: auto; height: auto; }}
    .slide {{
      display: flex !important;
      width: 1280px; height: 720px;
      page-break-after: always; break-after: page;
      box-shadow: none;
    }}
  }}
</style>
</head>
<body>
<div class="deck-shell">

  <!-- ==================== SLIDE 1: CAPA ==================== -->
  <section class="slide active" id="s1">
    <div class="blob-tr"></div><div class="blob-bl"></div>
    <div style="display:flex;align-items:center;justify-content:space-between;">
      <div class="kicker">🌵 Proposta de Identidade &amp; Produto · Kaktu</div>
      <div style="font-size:13px;font-weight:700;color:var(--muted);">kaktu.com.br</div>
    </div>
    <div class="split">
      <div>
        <h1>O Mascote Mandacaru da <span style="color:var(--teal-dark);">Kaktu</span></h1>
        <p class="lead">
          Brasilidade, afeto e tecnologia leve em <strong>Lottie vetorial</strong> para conectar os três pilares do nosso aplicativo: <strong>Rede Social</strong>, <strong>Ferramenta de Cultivo</strong> e <strong>Marketplace</strong>.
        </p>
        <div style="display:flex;gap:12px;margin-top:26px;flex-wrap:wrap;">
          <div class="card" style="padding:12px 16px;border-radius:14px;">
            <div style="font-size:11px;font-weight:700;color:var(--muted);text-transform:uppercase;">Raiz Cultural</div>
            <div style="font-size:15px;font-weight:800;color:var(--teal-dark);margin-top:2px;">Mandacaru Nordestino</div>
          </div>
          <div class="card" style="padding:12px 16px;border-radius:14px;">
            <div style="font-size:11px;font-weight:700;color:var(--muted);text-transform:uppercase;">Formato no App</div>
            <div style="font-size:15px;font-weight:800;color:var(--terra-dark);margin-top:2px;">Lottie JSON (~55 KB)</div>
          </div>
          <div class="card" style="padding:12px 16px;border-radius:14px;">
            <div style="font-size:11px;font-weight:700;color:var(--muted);text-transform:uppercase;">Protótipos Prontos</div>
            <div style="font-size:15px;font-weight:800;color:var(--ink);margin-top:2px;">4 Animações Ao Vivo</div>
          </div>
        </div>
      </div>
      <div class="lottie-stage">
        <div class="badge-live"><span class="dot-live"></span>Lottie Vetorial Ao Vivo</div>
        <div id="lottie-s1" class="lottie-box"></div>
        <div style="font-size:13px;font-weight:700;color:var(--muted);margin-top:4px;">Boas-vindas · kaktu_aceno.json (47,5 KB)</div>
      </div>
    </div>
    <div class="slide-footer">
      <span class="brand-mark">KAKTU · MASCOTE MANDACARU</span>
      <span>Use ← → para navegar · F para tela cheia · Ctrl+P para PDF</span>
    </div>
  </section>

  <!-- ==================== SLIDE 2: MANDACARU & BRASILIDADE ==================== -->
  <section class="slide" id="s2">
    <div class="blob-tr"></div><div class="blob-bl"></div>
    <div>
      <div class="kicker terra">☀️ Identidade &amp; Raízes Brasileiras</div>
      <h2>Por que um Cacto Mandacaru Nordestino?</h2>
    </div>
    <div class="split-eq" style="margin-top:12px;">
      <div>
        <p class="body" style="font-size:16px;color:var(--text);">
          O <strong>Mandacaru (<em>Cereus jamacaru</em>)</strong> é uma planta nativa do Nordeste brasileiro e um dos maiores símbolos da nossa flora. Diferente dos aplicativos gringos que usam ícones genéricos, ele traz <strong>alma, calor humano e brasilidade autêntica</strong> para a Kaktu.
        </p>
        <div class="quote">
          “Mandacaru quando fulora na seca, é o sinal que a chuva chega no sertão.”
          <span>Simbolismo Nordestino — Cuidado recompensado, esperança e vida florescendo</span>
        </div>
        <div class="feat-list">
          <div class="feat-item ready">
            <div class="feat-icon">🌼</div>
            <div>
              <div class="feat-title">A Flor Branca do Mandacaru</div>
              <div class="feat-desc">Símbolo direto da recompensa de cuidar bem de uma planta — quando o usuário cuida, ela floresce.</div>
            </div>
          </div>
          <div class="feat-item next">
            <div class="feat-icon">🏺</div>
            <div>
              <div class="feat-title">Vaso de Terracota &amp; Acolhimento</div>
              <div class="feat-desc">Remete à cerâmica artesanal brasileira, ao lar e ao carinho de cultivar plantas dentro de casa.</div>
            </div>
          </div>
        </div>
      </div>
      <div class="cols-1" style="display:flex;flex-direction:column;gap:14px;">
        <div class="card teal-border">
          <h3>🌿 Diferenciação imediata no mercado</h3>
          <p class="body">Enquanto apps internacionais usam gráficos frios ou espécies estrangeiras, o Mandacaru cria conexão cultural instantânea com o público brasileiro — carismático, resistente e acolhedor.</p>
        </div>
        <div class="card terra-border">
          <h3>🌵 Personalidade da Marca Kaktu</h3>
          <p class="body"><strong>Alegre, resiliente e companheiro:</strong> tem pequenos espinhos reais (respeitando sua natureza botânica), mas o rosto no vaso transmite simpatia, zero intimidação e proximidade para iniciantes na jardinagem.</p>
        </div>
        <div class="card gold-border">
          <h3>💡 Conexão direta com o nome “Kaktu”</h3>
          <p class="body">Reforça o <em>brand recall</em> em 1 segundo: o usuário vê o cacto mandacaru florido e lembra imediatamente da Kaktu.</p>
        </div>
      </div>
    </div>
    <div class="slide-footer">
      <span class="brand-mark">KAKTU · MASCOTE MANDACARU</span>
      <span>Slide 2 / 10</span>
    </div>
  </section>

  <!-- ==================== SLIDE 3: DNA VISUAL & MODEL SHEET ==================== -->
  <section class="slide" id="s3">
    <div class="blob-tr"></div>
    <div>
      <div class="kicker">🎨 Bíblia Visual &amp; Consistência</div>
      <h2>DNA Visual: Fidelidade em 100% das Telas</h2>
    </div>
    <div class="split" style="margin-top:12px;">
      <div>
        <div class="card" style="padding:14px;text-align:center;">
          <img src="data:image/jpeg;base64,{sheet_b64}" alt="Model Sheet Oficial Kaktu" style="width:100%;max-height:290px;object-fit:contain;border-radius:10px;"/>
          <div style="font-size:12px;color:var(--muted);margin-top:6px;font-weight:600;">Model Sheet Oficial — 8 poses consistentes aprovadas</div>
        </div>
        <div class="swatch-row">
          <div class="swatch"><i style="background:#529E96;"></i>Cacto #529E96</div>
          <div class="swatch"><i style="background:#0E5C53;"></i>Ranhuras #0E5C53</div>
          <div class="swatch"><i style="background:#ED965D;"></i>Vaso #ED965D</div>
          <div class="swatch"><i style="background:#F7AC16;"></i>Flor #F7AC16</div>
          <div class="swatch"><i style="background:#111617;"></i>Traço #111617</div>
        </div>
      </div>
      <div class="feat-list" style="margin-top:0;">
        <div class="feat-item ready">
          <div class="feat-icon">😊</div>
          <div>
            <div class="feat-title">Rosto sempre no vaso</div>
            <div class="feat-desc">Garante leitura limpa em telas pequenas e mantém o corpo do cacto fiel à silhueta do Mandacaru.</div>
          </div>
        </div>
        <div class="feat-item ready">
          <div class="feat-icon">🌵</div>
          <div>
            <div class="feat-title">Pequenos espinhos no contorno</div>
            <div class="feat-desc">Acrescentados para trazer autenticidade de cacto sem poluir o ícone quando reduzido no celular.</div>
          </div>
        </div>
        <div class="feat-item ready">
          <div class="feat-icon">📐</div>
          <div>
            <div class="feat-title">Silhueta assimétrica reconhecível</div>
            <div class="feat-desc">Braço esquerdo mais baixo, direito mais alto e flor branca fixa no topo direito — reconhecível até em silhueta.</div>
          </div>
        </div>
        <div class="feat-item ready">
          <div class="feat-icon">🌓</div>
          <div>
            <div class="feat-title">Fundo 100% transparente</div>
            <div class="feat-desc">Funciona perfeitamente sobre fundos brancos, coloridos, cartões ou Modo Escuro do app.</div>
          </div>
        </div>
      </div>
    </div>
    <div class="slide-footer">
      <span class="brand-mark">KAKTU · MASCOTE MANDACARU</span>
      <span>Slide 3 / 10</span>
    </div>
  </section>

  <!-- ==================== SLIDE 4: PROCESSO DE CRIAÇÃO ==================== -->
  <section class="slide" id="s4">
    <div class="blob-bl"></div>
    <div>
      <div class="kicker">⚙️ Do Conceito ao Aplicativo</div>
      <h2>Nosso Processo: Escalável, Leve e Profissional</h2>
      <p class="body" style="margin-top:6px;">Em vez de vídeos pesados (MP4/GIF), estruturamos um fluxo vetorial reutilizável para criar novas animações em poucas horas.</p>
    </div>
    <div class="cols-4" style="flex:1;align-items:stretch;margin-top:20px;">
      <div class="card">
        <div class="step-num">1</div>
        <h3>Conceito &amp; Espinhos</h3>
        <p class="body">Definição do Mandacaru nordestino, adição dos pequenos espinhos característicos e paleta oficial travada em Hex.</p>
      </div>
      <div class="card">
        <div class="step-num terra">2</div>
        <h3>Prompt Mestre &amp; Model Sheet</h3>
        <p class="body">Guia de prompts de consistência visual garantindo que toda nova pose respeite 100% as proporções e o traço da marca.</p>
      </div>
      <div class="card">
        <div class="step-num gold">3</div>
        <h3>Rig Vetorial (.SVG)</h3>
        <p class="body">Personagem reconstruído em <strong>19 KB</strong> com camadas separadas (flor, cacto, vaso, olhos, boca, braços e pernas).</p>
      </div>
      <div class="card teal-border">
        <div class="step-num dark">4</div>
        <h3>Animação Lottie (.JSON)</h3>
        <p class="body">Arquivos de <strong>47 a 60 KB</strong>, 100% vetoriais, fundo transparente e prontos para Flutter, React Native, iOS, Android e Web.</p>
      </div>
    </div>
    <div class="card" style="margin-top:16px;padding:14px 20px;display:flex;align-items:center;justify-content:space-between;background:var(--teal-soft);border-color:rgba(82,158,150,0.35);">
      <div style="font-size:14px;color:var(--teal-dark);font-weight:700;">🚀 Por que Lottie em vez de vídeo MP4 ou GIF?</div>
      <div style="font-size:13.5px;color:var(--text);"><strong>20× mais leve</strong> · Nitidez infinita em qualquer resolução · Controle interativo por código (tocar ao clicar/curtir)</div>
    </div>
    <div class="slide-footer">
      <span class="brand-mark">KAKTU · MASCOTE MANDACARU</span>
      <span>Slide 4 / 10</span>
    </div>
  </section>

  <!-- ==================== SLIDE 5: PILAR 1 - REDE SOCIAL ==================== -->
  <section class="slide" id="s5">
    <div class="blob-tr"></div>
    <div>
      <div class="kicker">💬 Pilar 1 · Rede Social &amp; Comunidade</div>
      <h2>Conexão, Carinho e Engajamento entre Cultivadores</h2>
    </div>
    <div class="split">
      <div>
        <p class="body" style="font-size:15.5px;color:var(--text);">
          Na comunidade Kaktu, o Mandacaru age como o <strong>anfitrião caloroso</strong> que celebra amizades, incentiva interações e transforma curtidas em gestos cheios de personalidade.
        </p>
        <div class="feat-list">
          <div class="feat-item ready">
            <div class="feat-icon">🫰</div>
            <div>
              <div class="feat-title">Curtir / Like &amp; Indique e Ganhe <span class="tag-ok">PRONTO EM LOTTIE</span></div>
              <div class="feat-desc">Faz o gesto de coração coreano (K-pop) com coração coral subindo e brilhos — perfeito para reações, elogios e convites.</div>
            </div>
          </div>
          <div class="feat-item ready">
            <div class="feat-icon">👋</div>
            <div>
              <div class="feat-title">Boas-Vindas &amp; Primeiro Post <span class="tag-ok">PRONTO EM LOTTIE</span></div>
              <div class="feat-desc">Aceno simpático recebendo novos membros na comunidade e incentivando a primeira foto de planta.</div>
            </div>
          </div>
          <div class="feat-item next">
            <div class="feat-icon">🔍</div>
            <div>
              <div class="feat-title">Feed Vazio / Sem Seguidores <span class="tag-next">FASE 2</span></div>
              <div class="feat-desc">Expressão curiosa segurando lupa convidando o usuário a descobrir outros cultivadores.</div>
            </div>
          </div>
          <div class="feat-item next">
            <div class="feat-icon">🎉</div>
            <div>
              <div class="feat-title">Conquistas &amp; Post em Destaque <span class="tag-next">FASE 2</span></div>
              <div class="feat-desc">Braços erguidos celebrando marcos da comunidade (ex.: 10 plantas cadastradas ou 1º mês ativo).</div>
            </div>
          </div>
        </div>
      </div>
      <div class="lottie-stage">
        <div class="badge-live"><span class="dot-live"></span>Lottie Real · 55,4 KB</div>
        <div id="lottie-s5" class="lottie-box"></div>
        <div style="font-size:13px;font-weight:700;color:var(--muted);">Coração K-Pop / Like · kaktu_coracao_kpop.json</div>
      </div>
    </div>
    <div class="slide-footer">
      <span class="brand-mark">KAKTU · MASCOTE MANDACARU</span>
      <span>Slide 5 / 10</span>
    </div>
  </section>

  <!-- ==================== SLIDE 6: PILAR 2 - CULTIVO DE PLANTAS ==================== -->
  <section class="slide" id="s6">
    <div class="blob-bl"></div>
    <div>
      <div class="kicker terra">💧 Pilar 2 · Ferramenta de Cultivo &amp; Diário</div>
      <h2>Transformando Rotina de Cuidados em Hábito Afetivo</h2>
    </div>
    <div class="split">
      <div>
        <p class="body" style="font-size:15.5px;color:var(--text);">
          Cuidar de plantas fica muito mais fácil quando existe <strong>empatia visual</strong>. O mascote traduz o estado das plantas do usuário em emoções instantâneas — aumentando retenção e retorno diário.
        </p>
        <div class="feat-list">
          <div class="feat-item ready">
            <div class="feat-icon">💧</div>
            <div>
              <div class="feat-title">Lembrete de Rega / Planta com Sede <span class="tag-ok">PRONTO EM LOTTIE</span></div>
              <div class="feat-desc">Olhinhos pedindo água, linguinha ofegante, gotinha de suor, flor murchinha e balão de água — impossível ignorar o lembrete!</div>
            </div>
          </div>
          <div class="feat-item next">
            <div class="feat-icon">🚿</div>
            <div>
              <div class="feat-title">Tarefa Concluída (Rega / Adubação) <span class="tag-next">FASE 2</span></div>
              <div class="feat-desc">Segurando regadorzinho com sorriso radiante e brilhos na flor — recompensa imediata após marcar o cuidado.</div>
            </div>
          </div>
          <div class="feat-item next">
            <div class="feat-icon">💡</div>
            <div>
              <div class="feat-title">Assistente IA (Waska) Pensando <span class="tag-next">FASE 2</span></div>
              <div class="feat-desc">Mão no queixo e lâmpada com folhinha brilhando enquanto a Waska analisa dúvidas de cultivo e diagnóstico.</div>
            </div>
          </div>
          <div class="feat-item next">
            <div class="feat-icon">🌱</div>
            <div>
              <div class="feat-title">Diário de Crescimento <span class="tag-next">FASE 2</span></div>
              <div class="feat-desc">Com pazinha de jardim celebrando fotos novas e a evolução histórica de cada planta.</div>
            </div>
          </div>
        </div>
      </div>
      <div class="lottie-stage">
        <div class="badge-live"><span class="dot-live"></span>Lottie Real · 60,3 KB</div>
        <div id="lottie-s6" class="lottie-box"></div>
        <div style="font-size:13px;font-weight:700;color:var(--muted);">Pedindo Água (Regar) · kaktu_sede_agua.json</div>
      </div>
    </div>
    <div class="slide-footer">
      <span class="brand-mark">KAKTU · MASCOTE MANDACARU</span>
      <span>Slide 6 / 10</span>
    </div>
  </section>

  <!-- ==================== SLIDE 7: PILAR 3 - MARKETPLACE ==================== -->
  <section class="slide" id="s7">
    <div class="blob-tr"></div>
    <div>
      <div class="kicker gold">🛍️ Pilar 3 · Marketplace (Kaktu Shop)</div>
      <h2>Humanizando a Jornada de Compra e Entrega</h2>
    </div>
    <div class="split">
      <div>
        <p class="body" style="font-size:15.5px;color:var(--text);">
          No Kaktu Shop, o Mandacaru reduz o atrito em telas de espera, gera confiança no pagamento e traz leveza para cada etapa entre o cliente e as floriculturas parceiras.
        </p>
        <div class="feat-list">
          <div class="feat-item ready">
            <div class="feat-icon">⚡</div>
            <div>
              <div class="feat-title">Loading de Vitrine &amp; Pagamento <span class="tag-ok">PRONTO EM LOTTIE</span></div>
              <div class="feat-desc">Pulinho alegre com piscadinha e sombra dinâmica — suaviza carregamentos e deixa o app com sensação fluida.</div>
            </div>
          </div>
          <div class="feat-item next">
            <div class="feat-icon">🛍️</div>
            <div>
              <div class="feat-title">Pedido Confirmado / Sucesso <span class="tag-next">FASE 2</span></div>
              <div class="feat-desc">Comemorando com sacolinha Kaktu Shop e confetes nas cores da marca para celebrar a nova planta comprada.</div>
            </div>
          </div>
          <div class="feat-item next">
            <div class="feat-icon">🚶</div>
            <div>
              <div class="feat-title">Pedido a Caminho (Rastreio) <span class="tag-next">FASE 2</span></div>
              <div class="feat-desc">Pose andando feliz (já aprovada no Model Sheet!) ilustrando a entrega saindo do viveiro até a casa do usuário.</div>
            </div>
          </div>
          <div class="feat-item next">
            <div class="feat-icon">🧺</div>
            <div>
              <div class="feat-title">Carrinho Vazio / Sem Resultado <span class="tag-next">FASE 2</span></div>
              <div class="feat-desc">Expressão simpática com lupa incentivando explorar categorias sem sensação de erro frio.</div>
            </div>
          </div>
        </div>
      </div>
      <div class="lottie-stage">
        <div class="badge-live"><span class="dot-live"></span>Lottie Real · 56,3 KB</div>
        <div id="lottie-s7" class="lottie-box"></div>
        <div style="font-size:13px;font-weight:700;color:var(--muted);">Pulinho Loading · kaktu_loading.json</div>
      </div>
    </div>
    <div class="slide-footer">
      <span class="brand-mark">KAKTU · MASCOTE MANDACARU</span>
      <span>Slide 7 / 10</span>
    </div>
  </section>

  <!-- ==================== SLIDE 8: MATRIZ RESUMO ==================== -->
  <section class="slide" id="s8" style="justify-content:flex-start;gap:14px;">
    <div>
      <div class="kicker">🗺️ Visão Geral do Ecossistema</div>
      <h2>Mapa de Expressões × Funcionalidades do App</h2>
    </div>
    <table class="matrix">
      <thead>
        <tr>
          <th style="width:18%;">Pilar do App</th>
          <th style="width:24%;">Tela / Gatilho</th>
          <th style="width:36%;">Expressão &amp; Ação do Mandacaru</th>
          <th style="width:22%;">Status</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Rede Social</strong></td>
          <td>Curtir / Indique e Ganhe</td>
          <td>Coração coreano K-pop (🫰) + coração flutuante</td>
          <td><span class="tag-ok">✅ Pronto (55,4 KB)</span></td>
        </tr>
        <tr>
          <td><strong>Rede Social</strong></td>
          <td>Boas-vindas / Onboarding</td>
          <td>Sorriso aberto (^ ^) + aceno acolhedor</td>
          <td><span class="tag-ok">✅ Pronto (47,5 KB)</span></td>
        </tr>
        <tr>
          <td><strong>Cultivo</strong></td>
          <td>Lembrete de Rega</td>
          <td>Sede fofa, linguinha ofegante, suor + balão 💧</td>
          <td><span class="tag-ok">✅ Pronto (60,3 KB)</span></td>
        </tr>
        <tr>
          <td><strong>Cultivo</strong></td>
          <td>Assistente IA (Waska)</td>
          <td>Pensativo (mão no queixo) + lâmpada com folha</td>
          <td><span class="tag-next">🗺️ Fase 2 (mesmo Rig)</span></td>
        </tr>
        <tr>
          <td><strong>Cultivo</strong></td>
          <td>Cuidado Concluído</td>
          <td>Regador + flor radiante com brilhos</td>
          <td><span class="tag-next">🗺️ Fase 2 (mesmo Rig)</span></td>
        </tr>
        <tr>
          <td><strong>Marketplace</strong></td>
          <td>Carregando / Loading</td>
          <td>Pulinho alegre com squash &amp; stretch e piscada</td>
          <td><span class="tag-ok">✅ Pronto (56,3 KB)</span></td>
        </tr>
        <tr>
          <td><strong>Marketplace</strong></td>
          <td>Pedido Confirmado</td>
          <td>Comemorando com sacola Kaktu Shop + confetes</td>
          <td><span class="tag-next">🗺️ Fase 2 (mesmo Rig)</span></td>
        </tr>
        <tr>
          <td><strong>Global</strong></td>
          <td>Empty State / Sem Internet</td>
          <td>Dúvida simpática segurando lupa</td>
          <td><span class="tag-next">🗺️ Fase 2 (mesmo Rig)</span></td>
        </tr>
      </tbody>
    </table>
    <div class="slide-footer">
      <span class="brand-mark">KAKTU · MASCOTE MANDACARU</span>
      <span>Slide 8 / 10</span>
    </div>
  </section>

  <!-- ==================== SLIDE 9: IMPACTO NO NEGÓCIO & TECH ==================== -->
  <section class="slide" id="s9">
    <div class="blob-tr"></div><div class="blob-bl"></div>
    <div>
      <div class="kicker">📈 Valor para a Marca e para o Produto</div>
      <h2>Por que Investir no Mascote Mandacaru Agora?</h2>
    </div>
    <div class="cols-3">
      <div class="card teal-border" style="display:flex;flex-direction:column;justify-content:space-between;">
        <div>
          <div class="stat-big">~55 KB</div>
          <h3 style="margin-top:10px;">Ultra-leve &amp; Multiplataforma</h3>
          <p class="body">Cada animação Lottie pesa menos que uma foto pequena, tem fundo 100% transparente e roda pronta em Android, iOS, Flutter, React Native e Web sem travar celulares simples.</p>
        </div>
        <div style="font-size:12px;font-weight:700;color:var(--teal-dark);margin-top:14px;">✔ Integração em &lt; 5 min pelo time de dev</div>
      </div>
      <div class="card terra-border" style="display:flex;flex-direction:column;justify-content:space-between;">
        <div>
          <div class="stat-big terra">+Retenção</div>
          <h3 style="margin-top:10px;">Vínculo Emocional no Cultivo</h3>
          <p class="body">Transformar alertas frios (“Regue sua planta”) em um mascote carismático com sede cria hábito, carinho e maior taxa de retorno diário ao aplicativo.</p>
        </div>
        <div style="font-size:12px;font-weight:700;color:var(--terra-dark);margin-top:14px;">✔ Modelo validado por apps líderes (ex.: Duolingo)</div>
      </div>
      <div class="card gold-border" style="display:flex;flex-direction:column;justify-content:space-between;">
        <div>
          <div class="stat-big" style="color:#B07400;">100% BR</div>
          <h3 style="margin-top:10px;">Identidade Única &amp; Escalável</h3>
          <p class="body">O Mandacaru nordestino carrega a brasilidade da Kaktu para o app, redes sociais, notificações, embalagens e campanhas — com um único Rig SVG pronto para escalar.</p>
        </div>
        <div style="font-size:12px;font-weight:700;color:#8F5E00;margin-top:14px;">✔ Bíblia Visual + Kit de Prompts já documentados</div>
      </div>
    </div>
    <div class="slide-footer">
      <span class="brand-mark">KAKTU · MASCOTE MANDACARU</span>
      <span>Slide 9 / 10</span>
    </div>
  </section>

  <!-- ==================== SLIDE 10: DEMO AO VIVO + PRÓXIMOS PASSOS ==================== -->
  <section class="slide" id="s10">
    <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:12px;">
      <div>
        <div class="kicker">✨ Demonstração Ao Vivo · 4 Lotties Prontos</div>
        <h2>Pronto para Testar no App da Kaktu!</h2>
      </div>
      <button id="demoThemeBtn" onclick="toggleDemoDark()" style="background:var(--card);border:1.5px solid var(--border);padding:8px 14px;border-radius:10px;font-weight:700;font-size:13px;cursor:pointer;color:var(--ink);">
        🌓 Testar Transparência (Modo Escuro)
      </button>
    </div>

    <div class="cols-4" style="margin-top:14px;">
      <div class="lottie-stage demo-tile" style="padding:12px;border-radius:20px;">
        <div id="lottie-s10-1" class="lottie-box-sm"></div>
        <div style="font-size:13px;font-weight:700;margin-top:4px;">Boas-Vindas</div>
        <div style="font-size:11px;color:var(--muted);">47,5 KB · Loop 2,0s</div>
      </div>
      <div class="lottie-stage demo-tile" style="padding:12px;border-radius:20px;">
        <div id="lottie-s10-2" class="lottie-box-sm"></div>
        <div style="font-size:13px;font-weight:700;margin-top:4px;">Like K-Pop</div>
        <div style="font-size:11px;color:var(--muted);">55,4 KB · Loop 2,4s</div>
      </div>
      <div class="lottie-stage demo-tile" style="padding:12px;border-radius:20px;">
        <div id="lottie-s10-3" class="lottie-box-sm"></div>
        <div style="font-size:13px;font-weight:700;margin-top:4px;">Pedindo Água</div>
        <div style="font-size:11px;color:var(--muted);">60,3 KB · Loop 2,4s</div>
      </div>
      <div class="lottie-stage demo-tile" style="padding:12px;border-radius:20px;">
        <div id="lottie-s10-4" class="lottie-box-sm"></div>
        <div style="font-size:13px;font-weight:700;margin-top:4px;">Loading Pulinho</div>
        <div style="font-size:11px;color:var(--muted);">56,3 KB · Loop 1,4s</div>
      </div>
    </div>

    <div class="card" style="margin-top:16px;padding:14px 20px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px;">
      <div>
        <div style="font-size:12px;font-weight:800;color:var(--teal-dark);">PASSO 1 · APROVAÇÃO</div>
        <div style="font-size:13px;color:var(--muted);margin-top:2px;">Validar visual oficial do Mandacaru e escolher o <strong>nome do mascote</strong> com o time.</div>
      </div>
      <div>
        <div style="font-size:12px;font-weight:800;color:var(--terra-dark);">PASSO 2 · PILOTO NO APP</div>
        <div style="font-size:13px;color:var(--muted);margin-top:2px;">Integrar os 4 arquivos <code>.json</code> prontos (Onboarding, Like, Rega e Loading).</div>
      </div>
      <div>
        <div style="font-size:12px;font-weight:800;color:#8F5E00;">PASSO 3 · FASE 2</div>
        <div style="font-size:13px;color:var(--muted);margin-top:2px;">Expandir para Waska IA, Kaktu Shop (sucesso/entrega) e Empty States usando o mesmo Rig.</div>
      </div>
    </div>

    <div class="slide-footer">
      <span class="brand-mark">KAKTU · MASCOTE MANDACARU</span>
      <span>Slide 10 / 10 · Obrigado! 🌵🌼</span>
    </div>
  </section>

</div>

<!-- Floating Presenter Controls -->
<div class="nav-bar">
  <button onclick="go(-1)">← Anterior</button>
  <span class="counter" id="counter">1 / 10</span>
  <button onclick="go(1)">Próximo →</button>
  <button onclick="toggleFS()">⛶ Tela Cheia</button>
</div>

<script>{lottie_js}</script>
<script>
  const WAVE = {wave_json};
  const LOAD = {load_json_str_val};
  const KPOP = {kpop_json};
  const THIRSTY = {thirsty_json};

  function mount(id, data) {{
    return lottie.loadAnimation({{
      container: document.getElementById(id),
      renderer: 'svg',
      loop: true,
      autoplay: true,
      animationData: JSON.parse(JSON.stringify(data))
    }});
  }}

  mount('lottie-s1', WAVE);
  mount('lottie-s5', KPOP);
  mount('lottie-s6', THIRSTY);
  mount('lottie-s7', LOAD);
  mount('lottie-s10-1', WAVE);
  mount('lottie-s10-2', KPOP);
  mount('lottie-s10-3', THIRSTY);
  mount('lottie-s10-4', LOAD);

  const slides = Array.from(document.querySelectorAll('.slide'));
  let cur = 0;

  function show(idx) {{
    cur = Math.max(0, Math.min(slides.length - 1, idx));
    slides.forEach((s, i) => s.classList.toggle('active', i === cur));
    document.getElementById('counter').textContent = (cur + 1) + ' / ' + slides.length;
  }}
  function go(delta) {{ show(cur + delta); }}

  // Support URL hash #s5 for direct jump / verification
  if (location.hash && /^#s(\\d+)$/.test(location.hash)) {{
    show(parseInt(location.hash.slice(2), 10) - 1);
  }}

  window.addEventListener('keydown', e => {{
    if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown') {{ e.preventDefault(); go(1); }}
    else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {{ e.preventDefault(); go(-1); }}
    else if (e.key.toLowerCase() === 'f') {{ toggleFS(); }}
  }});

  function toggleFS() {{
    if (!document.fullscreenElement) document.documentElement.requestFullscreen?.();
    else document.exitFullscreen?.();
  }}

  let demoDark = false;
  function toggleDemoDark() {{
    demoDark = !demoDark;
    document.querySelectorAll('.demo-tile').forEach(el => {{
      el.classList.toggle('dark-bg', demoDark);
      el.style.color = demoDark ? '#F0F5F4' : '';
    }});
    document.getElementById('demoThemeBtn').textContent = demoDark
      ? '☀️ Voltar ao Fundo Claro'
      : '🌓 Testar Transparência (Modo Escuro)';
  }}
</script>
</body>
</html>"""

with open(DECK_OUT, "w", encoding="utf-8") as f:
    f.write(html)
print(f"Wrote self-contained presentation deck: {DECK_OUT} ({os.path.getsize(DECK_OUT):,} bytes)")

# Render verification screenshots of key slides via headless Edge at 1280x720!
edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
slides_dir = os.path.join(VERIFY_DIR, "slides")
os.makedirs(slides_dir, exist_ok=True)
for s_num in [1, 2, 3, 5, 6, 8, 10]:
    out_png = os.path.join(slides_dir, f"slide_{s_num:02d}.png")
    url = f"file:///{DECK_OUT.replace(os.sep, '/')}#s{s_num}"
    subprocess.run([
        edge, "--headless=new", "--disable-gpu",
        f"--screenshot={out_png}",
        "--window-size=1280,720",
        "--hide-scrollbars",
        "--virtual-time-budget=2500",
        url
    ], check=True, capture_output=True)
print("Rendered verification screenshots for slides 1, 2, 3, 5, 6, 8, 10!")
