import asyncio
import json
import os
import subprocess
import wave
import numpy as np
import edge_tts
import imageio_ffmpeg

WORK_DIR = r"C:\Users\Plutox\.gemini\antigravity\brain\cf384558-e91e-4d1a-939d-aabb695643a2\scratch\intro_video"
os.makedirs(WORK_DIR, exist_ok=True)
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

VOICE = "pt-BR-AntonioNeural"
RATE = "+4%"
PITCH = "+11Hz"  # Cheerful, youthful, charismatic mascot tone!

SCENES = [
    {
        "id": "s1_intro",
        "mood": "wave",
        "tag": "NOVO MASCOTE · KAKTU",
        "title": "Oi! Eu sou o novo\nmascote da Kaktu!",
        "subtitle_lines": [
            "Oi, pessoal! Eu sou o novo mascote da Kaktu,",
            "o aplicativo brasileiro feito pra quem ama plantas!"
        ],
        "text": "Oi, pessoal! Eu sou o novo mascote da Kaktu, o aplicativo brasileiro feito pra quem ama plantas!",
        "chips": ["App Nacional", "Feito no Brasil", "100% Vetorial"],
        "pad_before": 0.45,
        "pad_after": 0.45,
    },
    {
        "id": "s2_origem",
        "mood": "mandacaru",
        "tag": "ORIGEM NORDESTINA · BRASILIDADE",
        "title": "Um Cacto Mandacaru\ncom alma brasileira!",
        "subtitle_lines": [
            "Eu sou um cacto Mandacaru, lá do Nordeste do Brasil!",
            "Quando o Mandacaru floresce, traz esperança, vida e cuidado."
        ],
        "text": "Eu sou um cacto Mandacaru, lá do Nordeste do Brasil! Na nossa cultura, quando o Mandacaru floresce, traz esperança, vida e cuidado. É essa brasilidade que eu trago pro nosso app!",
        "chips": ["Flora da Caatinga", "Flor da Esperança", "Calor Humano"],
        "pad_before": 0.30,
        "pad_after": 0.50,
    },
    {
        "id": "s3_cultivo",
        "mood": "thirsty",
        "tag": "FERRAMENTA DE CULTIVO",
        "title": "Te ajudo a cuidar\ndas suas plantas!",
        "subtitle_lines": [
            "No cultivo, eu te lembro da hora de regar,",
            "acompanho o diário das plantas e te ajudo com a Waska!"
        ],
        "text": "No dia a dia do cultivo, eu te lembro da hora de regar, acompanho o diário das suas plantas e ajudo você junto com a nossa inteligência artificial, a Waska!",
        "chips": ["Lembretes de Rega", "Diário de Plantas", "Assistente IA Waska"],
        "pad_before": 0.30,
        "pad_after": 0.45,
    },
    {
        "id": "s4_social",
        "mood": "kpop",
        "tag": "REDE SOCIAL & COMUNIDADE",
        "title": "Conectando quem\nama plantas no Brasil!",
        "subtitle_lines": [
            "Na nossa rede social, eu celebro cada brotinho novo",
            "e mando um coração especial pra nossa comunidade!"
        ],
        "text": "Na nossa rede social, eu celebro cada foto, cada brotinho novo e ainda mando aquele coração especial pra conectar apaixonados por plantas no Brasil inteiro!",
        "chips": ["Curtidas K-Pop", "Comunidade Kaktu", "Indique e Ganhe"],
        "pad_before": 0.30,
        "pad_after": 0.45,
    },
    {
        "id": "s5_shop",
        "mood": "loading",
        "tag": "MARKETPLACE · KAKTU SHOP",
        "title": "Com você no\nKaktu Shop!",
        "subtitle_lines": [
            "E no Kaktu Shop, eu te acompanho descobrindo",
            "viveiros, floriculturas e novas plantinhas!"
        ],
        "text": "E no Kaktu Shop, eu te acompanho enquanto você descobre viveiros, floriculturas e novas plantinhas pro seu cantinho!",
        "chips": ["Kaktu Shop", "Viveiros & Lojas", "Leve em Lottie"],
        "pad_before": 0.30,
        "pad_after": 0.45,
    },
    {
        "id": "s6_outro",
        "mood": "outro",
        "tag": "KAKTU.COM.BR",
        "title": "Vamos juntos fazer\na Kaktu florescer!",
        "subtitle_lines": [
            "Sou brasileiro, leve em Lottie e pronto pra florescer.",
            "Vamos juntos fazer a Kaktu crescer!"
        ],
        "text": "Sou brasileiro, leve em Lottie e pronto pra florescer com vocês. Vamos juntos fazer a Kaktu crescer!",
        "chips": ["kaktu.com.br", "Orgulho Nacional"],
        "pad_before": 0.30,
        "pad_after": 1.10,
    },
]

async def gen_all_tts():
    for s in SCENES:
        mp3_path = os.path.join(WORK_DIR, f"{s['id']}.mp3")
        comm = edge_tts.Communicate(s["text"], voice=VOICE, rate=RATE, pitch=PITCH)
        await comm.save(mp3_path)
        # Convert to 44100 Hz mono WAV for exact timing & lip-sync analysis
        wav_path = os.path.join(WORK_DIR, f"{s['id']}.wav")
        subprocess.run([
            FFMPEG, "-y", "-i", mp3_path,
            "-ar", "44100", "-ac", "1", "-c:a", "pcm_s16le", wav_path
        ], check=True, capture_output=True)
        with wave.open(wav_path, "rb") as wf:
            dur = wf.getnframes() / wf.getframerate()
        s["speech_dur"] = round(dur, 4)
        print(f"{s['id']}: speech={dur:.2f}s")

asyncio.run(gen_all_tts())

# Assemble master voice track + compute per-frame (30 fps) lip-sync amplitude envelope!
SR = 44100
FPS = 30
voice_chunks = []
timeline = []
cur_t = 0.0

for s in SCENES:
    t_start = cur_t
    pad_b = np.zeros(int(round(s["pad_before"] * SR)), dtype=np.float32)
    with wave.open(os.path.join(WORK_DIR, f"{s['id']}.wav"), "rb") as wf:
        pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    pad_a = np.zeros(int(round(s["pad_after"] * SR)), dtype=np.float32)
    chunk = np.concatenate([pad_b, pcm, pad_a])
    voice_chunks.append(chunk)
    dur_total = len(chunk) / SR
    timeline.append({
        **s,
        "t_start": round(t_start, 4),
        "t_end": round(t_start + dur_total, 4),
        "t_speech_start": round(t_start + s["pad_before"], 4),
        "t_speech_end": round(t_start + s["pad_before"] + len(pcm) / SR, 4),
        "dur": round(dur_total, 4),
    })
    cur_t += dur_total

voice_full = np.concatenate(voice_chunks)
# Normalize voice cleanly to -1.5 dB peak
peak = np.max(np.abs(voice_full)) + 1e-9
voice_full = voice_full * (0.84 / peak)

total_dur = len(voice_full) / SR
total_frames = int(round(total_dur * FPS))
print(f"Total video duration: {total_dur:.2f}s ({total_frames} frames @ {FPS} fps)")

# Compute smooth per-frame lip-sync openness (0.0 to 1.0) from voice RMS!
spf = SR / FPS
lipsync = []
for f_idx in range(total_frames):
    i0 = int(f_idx * spf)
    i1 = min(len(voice_full), int((f_idx + 1) * spf))
    seg = voice_full[i0:i1]
    rms = float(np.sqrt(np.mean(seg ** 2))) if len(seg) else 0.0
    # Map RMS smoothly to 0..1 mouth opening
    val = np.clip((rms - 0.022) / 0.14, 0.0, 1.0)
    lipsync.append(round(float(val), 3))

# Smooth lipsync slightly (3-frame weighted average) for natural cartoon speech
ls_arr = np.array(lipsync)
ls_smooth = np.convolve(np.pad(ls_arr, 1, mode="edge"), [0.22, 0.56, 0.22], mode="valid")
lipsync = [round(float(v), 3) for v in ls_smooth]

# Synthesize warm, cheerful, subtle Brazilian acoustic baião/xote background music (100% royalty-free!)
def make_brazilian_bgm(n_samples, sr=44100):
    t = np.arange(n_samples, dtype=np.float32) / sr
    bpm = 104.0
    beat_sec = 60.0 / bpm
    bar_sec = beat_sec * 4.0
    bgm = np.zeros(n_samples, dtype=np.float32)

    # Sunny major Brazilian progression: Cmaj7 -> Am7 -> Fmaj7 -> G6 (warm, happy, welcoming!)
    chords = [
        [261.63, 329.63, 392.00, 493.88],  # Cmaj7
        [220.00, 261.63, 329.63, 392.00],  # Am7
        [174.61, 220.00, 261.63, 329.63],  # Fmaj7
        [196.00, 246.94, 329.63, 392.00],  # G6
    ]
    bass_roots = [130.81, 110.00, 87.31, 98.00]
    bass_fifths = [196.00, 164.81, 130.81, 146.83]

    # Baião syncopated acoustic guitar strum offsets inside a 4-beat bar (in beats):
    # Classic gentle xote/baião bounce: 0.0, 0.75, 1.5, 2.0, 2.75, 3.5
    strum_beats = [0.0, 0.75, 1.5, 2.0, 2.75, 3.5]
    strum_vols  = [1.0, 0.65, 0.80, 0.90, 0.60, 0.75]

    n_bars = int(np.ceil((n_samples / sr) / bar_sec))
    for bar in range(n_bars):
        c_idx = bar % 4
        notes = chords[c_idx]
        bar_t0 = bar * bar_sec

        # 1. Warm plucked nylon-guitar / ukulele chord strums
        for sb, sv in zip(strum_beats, strum_vols):
            for ni, freq in enumerate(notes):
                nt = bar_t0 + sb * beat_sec + ni * 0.014  # tiny natural strum roll!
                i0 = int(nt * sr)
                dur = 0.55
                i1 = min(n_samples, i0 + int(dur * sr))
                if i0 >= n_samples or i1 <= i0:
                    continue
                lt = np.arange(i1 - i0, dtype=np.float32) / sr
                # Warm nylon string harmonic blend (fundamental + soft 2nd + tiny 3rd)
                env = np.exp(-lt * 5.8) * (1.0 - np.exp(-lt * 180.0))
                sig = (0.72 * np.sin(2 * np.pi * freq * lt)
                       + 0.22 * np.sin(2 * np.pi * 2 * freq * lt) * np.exp(-lt * 3.0)
                       + 0.06 * np.sin(2 * np.pi * 3 * freq * lt) * np.exp(-lt * 6.0))
                bgm[i0:i1] += 0.055 * sv * env * sig

        # 2. Classic soft baião zabumba-inspired warm bass pulse (beats 0.0, 1.5, 2.0, 3.5)
        for bb, bf, bv in [
            (0.0, bass_roots[c_idx], 1.0),
            (1.5, bass_fifths[c_idx], 0.7),
            (2.0, bass_roots[c_idx], 0.85),
            (3.5, bass_fifths[c_idx], 0.65),
        ]:
            nt = bar_t0 + bb * beat_sec
            i0 = int(nt * sr)
            dur = 0.42
            i1 = min(n_samples, i0 + int(dur * sr))
            if i0 >= n_samples or i1 <= i0:
                continue
            lt = np.arange(i1 - i0, dtype=np.float32) / sr
            env = np.exp(-lt * 6.5) * (1.0 - np.exp(-lt * 120.0))
            bgm[i0:i1] += 0.09 * bv * env * (0.85 * np.sin(2 * np.pi * bf * lt) + 0.15 * np.sin(2 * np.pi * 2 * bf * lt))

        # 3. Delicate Nordestino triangle shimmer (triângulo suave nos contratempos!)
        for tb, tv in [(0.5, 0.35), (1.0, 0.55), (1.5, 0.35), (2.5, 0.35), (3.0, 0.55), (3.5, 0.35)]:
            nt = bar_t0 + tb * beat_sec
            i0 = int(nt * sr)
            dur = 0.14
            i1 = min(n_samples, i0 + int(dur * sr))
            if i0 >= n_samples or i1 <= i0:
                continue
            lt = np.arange(i1 - i0, dtype=np.float32) / sr
            env = np.exp(-lt * 26.0) * (1.0 - np.exp(-lt * 600.0))
            tri = np.sin(2 * np.pi * 3520 * lt) * 0.6 + np.sin(2 * np.pi * 5280 * lt) * 0.4
            bgm[i0:i1] += 0.011 * tv * env * tri

    # Gentle fade-in (0.8s) and fade-out (1.6s)
    fi = min(n_samples, int(0.8 * sr))
    fo = min(n_samples, int(1.6 * sr))
    bgm[:fi] *= np.linspace(0, 1, fi, dtype=np.float32)
    bgm[-fo:] *= np.linspace(1, 0, fo, dtype=np.float32)
    return bgm

bgm = make_brazilian_bgm(len(voice_full), SR)
# Duck BGM slightly softer so narration is crystal clear!
mix = np.clip(voice_full * 0.96 + bgm * 0.68, -0.98, 0.98)

audio_out = os.path.join(WORK_DIR, "master_audio.wav")
with wave.open(audio_out, "wb") as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes((mix * 32767.0).astype(np.int16).tobytes())

meta = {
    "fps": FPS,
    "total_dur": round(total_dur, 4),
    "total_frames": total_frames,
    "scenes": timeline,
    "lipsync": lipsync,
}
with open(os.path.join(WORK_DIR, "timeline.json"), "w", encoding="utf-8") as f:
    json.dump(meta, f, ensure_ascii=False, indent=2)

print("Saved master_audio.wav and timeline.json!")
