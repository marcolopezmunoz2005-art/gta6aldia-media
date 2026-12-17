"""Editor automático de vídeos verticales para GTA 6 al Día.

Uso:
    python3 render.py spec.json --key-file KEY --work DIR --usage usage.json

spec.json:
{
  "id": "2026-11-24_a",
  "hook": "3 COSAS QUE GTA 6\\nNO TE EXPLICA",          # rótulo superior durante la 1ª frase
  "lines": [                                           # una entrada por frase de la voz
    {"text": "Frase que dice la voz.", "caption": "TEXTO\\nEN PANTALLA", "color": "#FFFFFF", "tags": ["police", "cars"],
     "shots": ["T_11"]}                                # opcional: planos elegidos a mano, en orden
  ],
  "outro_caption": "HASTA MAÑANA"
}

Hace (desde el 25/11 también: subtítulos palabra a palabra con la palabra que suena en amarillo, etiqueta con lo esencial de cada frase y movimiento distinto en cada plano; "word_captions": false en el spec vuelve al estilo antiguo): voz con ElevenLabs en una sola toma (entonación uniforme; tiempos de cada frase por alineado), elige planos del catálogo por etiquetas
(sin repetir dentro del vídeo y priorizando los menos usados), quita las franjas negras, recorta a 9:16
con un zoom suave, subtítulos con Inter Display, música con ducking bajo la voz y cierre animado.
"""
import argparse
import json
import random
import subprocess
import urllib.request
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
FONTS = HERE.parent / "fonts"
W, H, FPS = 1080, 1920, 30
LINE_GAP = 0.28      # pausa entre frases (s)
LEAD_IN = 0.15       # silencio antes de la primera frase (s)
BATCH_DATE = None    # fecha de la tanda (sale del id del spec, AAAA-MM-DD_x): la rutina corre la noche anterior


def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def probe_duration(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                   "-of", "csv=p=0", str(path)])
    return float(out.decode().strip())


def download(url, dest):
    if dest.exists() and dest.stat().st_size > 1000:
        return dest
    with urllib.request.urlopen(url, timeout=300) as r, open(dest, "wb") as f:
        f.write(r.read())
    return dest


def read_key(path):
    raw = Path(path).read_bytes().decode("utf-8-sig")
    return "".join(raw.split())


def tts_full(lines, key, voice_id, model, dest_mp3, dest_json):
    """Genera TODO el guion en una sola toma (entonación uniforme) y devuelve
    los tiempos de inicio/fin de cada frase a partir del alineado por caracteres."""
    import base64
    text = " ".join(l.strip() for l in lines)
    if not (dest_mp3.exists() and dest_json.exists()):
        body = json.dumps({
            "text": text, "model_id": model,
            "voice_settings": {"stability": 0.62, "similarity_boost": 0.8, "style": 0.12,
                               "use_speaker_boost": True}}).encode()
        req = urllib.request.Request(
            f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}/with-timestamps?output_format=mp3_44100_128",
            data=body, headers={"xi-api-key": key, "Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=180) as r:
            data = json.loads(r.read())
        dest_mp3.write_bytes(base64.b64decode(data["audio_base64"]))
        dest_json.write_text(json.dumps(data["alignment"]))
    al = json.loads(dest_json.read_text())
    starts, ends = al["character_start_times_seconds"], al["character_end_times_seconds"]
    spans, pos = [], 0
    for l in lines:
        l = l.strip()
        a, b = pos, pos + len(l) - 1
        spans.append((starts[min(a, len(starts) - 1)], ends[min(b, len(ends) - 1)]))
        pos += len(l) + 1
    return spans


# ---------- selección de planos ----------
def pick_shots(catalog, usage, tags, need, used_ids, rng, prefer=()):
    """Devuelve [(shot, start, dur)] que suman `need` segundos."""
    today = BATCH_DATE or date.today().isoformat()

    def score(s):
        overlap = len(set(s["tags"]) & set(tags))
        last = usage.get(s["id"], "2000-01-01")
        rank = prefer.index(s["id"]) if s["id"] in prefer else len(prefer)   # "shots" en la frase: planos elegidos a mano, en orden
        return (rank, last >= today, -overlap, last, rng.random())   # después, planos no usados hoy en otro vídeo

    pool = [s for s in catalog if s["id"] not in used_ids and not s.get("skip")]   # "skip": plano vetado (p. ej. primeros planos de cuerpo)
    pool.sort(key=score)
    picks, left = [], need
    for s in pool:
        if left <= 0.05:
            break
        seg = s["end"] - s["start"]
        if seg < (0.7 if s["id"] in prefer else 1.0):      # los elegidos a mano pueden ser más cortos
            continue
        dur = min(left if left < 2.3 else rng.uniform(1.3, 1.9), seg)
        if 0.05 < left - dur < 0.7:                          # evitar que el siguiente plano sea un destello
            if seg >= left:
                dur = left
            elif left - 0.8 >= 1.0:
                dur = min(seg, left - 0.8)
            else:
                continue                                     # este plano no encaja; probar con otro
        start = s["start"] + rng.uniform(0, max(0.0, seg - dur))
        picks.append((s, round(start, 2), round(dur, 3)))
        used_ids.add(s["id"])
        left = round(left - dur, 3)
    if left > 0.05:                                         # alarga el último plano si faltara algo
        s, st, d = picks[-1]
        picks[-1] = (s, st, round(d + left, 3))
    return picks


MOTIONS = ["in", "out", "left", "right", "punch"]


def motion_expr(kind, frames):
    """Expresiones de zoompan: cada plano se mueve distinto (acercar, alejar, desplazar o golpe de zoom)."""
    f = max(frames, 1)
    cx, cy = "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    if kind == "out":
        return f"1.10-0.08*on/{f}", cx, cy
    if kind == "left":
        return "1.10", f"(iw-iw/zoom)*(1-on/{f})", cy
    if kind == "right":
        return "1.10", f"(iw-iw/zoom)*on/{f}", cy
    if kind == "punch":                                  # entra con golpe de zoom y se asienta
        return f"1.04+0.10*max(0,1-on/6)+0.03*on/{f}", cx, cy
    return f"1+0.08*on/{f}", cx, cy                       # "in"


def render_shot(src, crop, start, dur, dest, motion="in"):
    frames = max(1, round(dur * FPS))
    z, x, y = motion_expr(motion, frames)
    vf = (f"crop={crop},scale=-2:{H},crop={W}:{H},setsar=1,fps={FPS},"
          f"zoompan=z='{z}':x='{x}':y='{y}':d=1:s={W}x{H}:fps={FPS},"
          f"eq=contrast=1.06:saturation=1.12")
    run(["ffmpeg", "-y", "-ss", f"{start:.2f}", "-t", f"{dur:.3f}", "-i", str(src), "-vf", vf,
         "-frames:v", str(frames), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
         "-pix_fmt", "yuv420p", str(dest)])


def word_times(lines, al, lead):
    """Tiempos de cada palabra (a partir del alineado por caracteres de ElevenLabs): [(linea, palabra, ini, fin)]."""
    starts, ends = al["character_start_times_seconds"], al["character_end_times_seconds"]
    out, pos = [], 0
    for li, l in enumerate(lines):
        l = l.strip()
        i = 0
        while i < len(l):
            if l[i] == " ":
                i += 1
                continue
            j = i
            while j < len(l) and l[j] != " ":
                j += 1
            a, b = min(pos + i, len(starts) - 1), min(pos + j - 1, len(ends) - 1)
            out.append((li, l[i:j], lead + starts[a], lead + ends[b]))
            i = j
        pos += len(l) + 1
    return out


def chunk_words(words, max_words=3, max_chars=16):
    """Agrupa palabras de la misma frase en bloques cortos para los subtítulos palabra a palabra."""
    chunks, cur = [], []
    for w in words:
        n = sum(len(x[1]) + 1 for x in cur) + len(w[1])
        if cur and (w[0] != cur[0][0] or len(cur) >= max_words or n > max_chars):
            chunks.append(cur)
            cur = []
        cur.append(w)
    if cur:
        chunks.append(cur)
    return chunks


# ---------- subtítulos ASS ----------
def ass_time(t):
    t = max(0.0, t)
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def ass_color(hex_rgb, alpha="00"):
    hex_rgb = hex_rgb.lstrip("#")
    r, g, b = hex_rgb[0:2], hex_rgb[2:4], hex_rgb[4:6]
    return f"&H{alpha}{b}{g}{r}".upper()


def build_ass(spec, timeline, total, outro_start, dest, words=None, gfx_spans=()):
    in_gfx = lambda t: any(a - 0.05 <= t < b for a, b in gfx_spans)
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Brand,Inter Display ExtraBold,28,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,2,0,1,2,0,8,60,60,215,1
Style: Hook,Inter Display Black,76,&H00FFFFFF,&H00FFFFFF,&H00882EFF,&H00882EFF,0,0,0,0,100,100,0,0,3,22,0,8,90,90,300,1
Style: Label,Inter Display Black,54,&H00FFFFFF,&H00FFFFFF,&H00141414,&H00141414,0,0,0,0,100,100,0,0,3,16,0,8,90,90,320,1
Style: Word,Inter Display Black,86,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,8,3,5,70,70,0,1
Style: Cap,Inter Display Black,72,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,7,3,5,80,80,0,1
Style: Outro,Inter Display Black,64,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,0,0,5,80,80,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    ev.append(f"Dialogue: 0,{ass_time(0)},{ass_time(outro_start)},Brand,,0,0,0,,GTA 6 AL DÍA  ·  Imágenes: Rockstar Games")
    first_end = timeline[0][1]
    hook = spec["hook"].replace("\n", "\\N")
    ev.append(f"Dialogue: 1,{ass_time(0)},{ass_time(first_end)},Hook,,0,0,0,,{{\\fad(80,120)}}{hook}")
    if words:
        # Subtítulos palabra a palabra (la que suena en amarillo) + etiqueta con lo esencial de cada frase
        for i, ((st, en), line) in enumerate(zip(timeline, spec["lines"])):
            cap = line.get("caption", "").replace("\n", "\\N")
            if i == 0 or not cap or line.get("gfx"):
                continue
            col = ass_color(line.get("color", "#FFFFFF"))
            l_end = min(en + 0.2, timeline[i + 1][0]) if i + 1 < len(timeline) else en + 0.2   # que no se solape con la etiqueta siguiente
            ev.append(f"Dialogue: 1,{ass_time(st)},{ass_time(l_end)},Label,,0,0,0,,{{\\fad(80,80)\\c{col}}}{cap}")
        chunks = chunk_words(words)
        chunks = [ch for ch in chunks if not in_gfx(ch[0][2])]
        for ci, ch in enumerate(chunks):
            nxt = chunks[ci + 1][0][2] if ci + 1 < len(chunks) else outro_start
            for wi, (li, w, ws, we) in enumerate(ch):
                w_end = ch[wi + 1][2] if wi + 1 < len(ch) else min(nxt, we + 0.6)
                w_end = min([w_end] + [a for a, _ in gfx_spans if ws < a])   # que no pise la tarjeta siguiente
                parts = []
                for k, (_, ww, _, _) in enumerate(ch):
                    t = ww.upper()
                    parts.append(f"{{\\c&H003FD2FF&}}{t}{{\\c&H00FFFFFF&}}" if k == wi else t)
                pop = "{\\fscx92\\fscy92\\t(0,90,\\fscx100\\fscy100)}" if wi == 0 else ""
                ev.append(f"Dialogue: 2,{ass_time(ws)},{ass_time(max(w_end, ws + 0.05))},Word,,0,0,0,,"
                          f"{{\\pos({W//2},{int(H*0.62)})}}{pop}{' '.join(parts)}")
    else:
        for i, ((st, en), line) in enumerate(zip(timeline, spec["lines"])):
            if i == 0 and not line.get("caption"):
                continue
            cap = line.get("caption", "").replace("\n", "\\N")
            if not cap:
                continue
            col = ass_color(line.get("color", "#FFFFFF"))
            pop = "{\\fscx88\\fscy88\\t(0,120,\\fscx100\\fscy100)\\fad(60,80)}"
            ev.append(f"Dialogue: 2,{ass_time(st)},{ass_time(en)},Cap,,0,0,0,,{{\\pos({W//2},{int(H*0.64)})\\c{col}}}{pop}{cap}")
    if spec.get("outro_caption"):
        oc = spec["outro_caption"].replace("\n", "\\N")
        ev.append(f"Dialogue: 2,{ass_time(outro_start + 0.25)},{ass_time(total)},Outro,,0,0,0,,{{\\pos({W//2},{int(H*0.68)})\\fad(150,0)}}{oc}")
    dest.write_text(head + "\n".join(ev) + "\n", encoding="utf-8")


# ---------- montaje ----------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--key-file", required=True)
    ap.add_argument("--work", default="work")
    ap.add_argument("--usage", default=str(HERE / "usage.json"))
    ap.add_argument("--out", default=None)
    ap.add_argument("--seed", type=int, default=None)
    a = ap.parse_args()

    cfg = json.loads((HERE / "config.json").read_text())
    catalog = json.loads((HERE / "catalog.json").read_text())
    spec = json.loads(Path(a.spec).read_text())
    global BATCH_DATE
    if len(spec["id"]) >= 10 and spec["id"][4] == "-" and spec["id"][7] == "-":
        BATCH_DATE = spec["id"][:10]
    usage_path = Path(a.usage)
    usage = json.loads(usage_path.read_text()) if usage_path.exists() else {}
    rng = random.Random(a.seed if a.seed is not None else hash(spec["id"]))

    work = Path(a.work) / spec["id"]
    (work / "clips").mkdir(parents=True, exist_ok=True)
    assets = Path(a.work) / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    src = {name: download(url, assets / f"{name}.mp4") for name, url in cfg["sources"].items()}
    outro = download(cfg["outro_url"], assets / "outro.mp4")
    music = None
    if cfg.get("music_url"):
        try:
            music = download(cfg["music_url"], assets / "music.mp3")
        except Exception as e:                               # sin música si no se puede descargar
            print("sin música:", e)

    # 1) voz: una sola toma para todo el guion
    key = read_key(a.key_file)
    spans = tts_full([l["text"] for l in spec["lines"]], key, spec.get("voice_id", cfg["voice_id"]), cfg["tts_model"],
                     work / "voice.mp3", work / "voice_alignment.json")
    timeline = [(LEAD_IN + st, LEAD_IN + en) for st, en in spans]
    voice_files = [(work / "voice.mp3", LEAD_IN)]
    voice_end = LEAD_IN + probe_duration(work / "voice.mp3") + 0.2

    # 2) planos
    used, plan = set(), []
    for i, ((st, en), line) in enumerate(zip(timeline, spec["lines"])):
        seg_start = 0.0 if i == 0 else st
        seg_end = timeline[i + 1][0] if i + 1 < len(timeline) else voice_end
        plan += pick_shots(catalog, usage, line.get("tags", []), seg_end - seg_start, used, rng, line.get("shots", []))
    clips = []
    last_motion = None
    for k, (s, st, d) in enumerate(plan):
        dest = work / "clips" / f"{k:02d}.mp4"
        motion = rng.choice([m for m in MOTIONS if m != last_motion])
        last_motion = motion
        render_shot(src[s["src"]], s["crop"], st, d, dest, motion)
        clips.append(dest)
    use_outro = spec.get("outro", False)      # por defecto SIN cierre: final en bucle (YouTube 02/12: 87 % visto sin cierre vs 66–72 % con él)
    if use_outro:
        outro_norm = work / "clips" / "zz_outro.mp4"
        run(["ffmpeg", "-y", "-i", str(outro), "-vf", f"scale={W}:{H},setsar=1,fps={FPS}", "-an",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", str(outro_norm)])
        clips.append(outro_norm)
    else:
        spec["outro_caption"] = ""
    (work / "concat.txt").write_text("".join(f"file '{c.resolve()}'\n" for c in clips))
    base = work / "base.mp4"
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(work / "concat.txt"), "-c", "copy", str(base)])
    total = probe_duration(base)
    outro_start = total - probe_duration(outro_norm) if use_outro else total

    # 2b) tarjetas animadas (mapa, pasos, recompensa, versus, lista, alerta): "gfx" en la frase
    gfx_items = []
    for i, ((st, en), line) in enumerate(zip(timeline, spec["lines"])):
        if not line.get("gfx") or i == 0:          # nunca en la frase gancho
            continue
        g_end = timeline[i + 1][0] if i + 1 < len(timeline) else min(voice_end, total)
        gfx_items.append((st, g_end, line["gfx"]))
    gfx_files = []
    if gfx_items:
        from playwright.sync_api import sync_playwright
        from gfx_render import render_gfx
        with sync_playwright() as pw:
            browser = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
            for k, (g_st, g_en, g) in enumerate(gfx_items):
                dest = work / f"gfx_{k}.mov"
                render_gfx(g, round(g_en - g_st, 3), dest, browser)
                gfx_files.append((g_st, g_en, dest))
            browser.close()
    gfx_spans = [(a_, b_) for a_, b_, _ in gfx_files]

    # 3) subtítulos
    ass = work / "subs.ass"
    words = None
    if spec.get("word_captions", True):
        al = json.loads((work / "voice_alignment.json").read_text())
        words = word_times([l["text"] for l in spec["lines"]], al, LEAD_IN)
    build_ass(spec, timeline, total, outro_start, ass, words, gfx_spans)

    # 4) audio: voz + música con ducking
    inputs, filt = [], []
    for j, (mp3, st) in enumerate(voice_files):
        inputs += ["-i", str(mp3)]
        filt.append(f"[{j}:a]aresample=44100,adelay={int(st*1000)}|{int(st*1000)},volume=1.5[v{j}]")
    n = len(voice_files)
    filt.append("".join(f"[v{j}]" for j in range(n)) + f"amix=inputs={n}:normalize=0,apad=whole_dur={total:.2f}[voice]")
    if music:
        inputs += ["-stream_loop", "-1", "-i", str(music)]
        m = n
        filt.append(f"[{m}:a]aresample=44100,atrim=0:{total:.2f},volume=0.55,"
                    f"afade=t=out:st={max(0, total-1.2):.2f}:d=1.2[mus]")
        filt.append("[voice]asplit=2[vk][vmix]")
        filt.append("[mus][vk]sidechaincompress=threshold=0.03:ratio=9:attack=15:release=350[duck]")
        filt.append("[vmix][duck]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9[aout]")
    else:
        filt.append("[voice]loudnorm=I=-14:TP=-1.5:LRA=9[aout]")
    audio = work / "audio.m4a"
    run(["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filt), "-map", "[aout]",
         "-t", f"{total:.2f}", "-c:a", "aac", "-b:a", "192k", str(audio)])

    # 5) final
    out = Path(a.out) if a.out else work / f"{spec['id']}.mp4"
    subs = f"ass={ass.as_posix()}:fontsdir={FONTS.as_posix()}"
    inputs = ["-i", str(base), "-i", str(audio)]
    if gfx_files:
        en_expr = "+".join(f"between(t,{a_:.2f},{b_:.2f})" for a_, b_, _ in gfx_files)
        chain = [f"[0:v]gblur=sigma=22:enable='{en_expr}',eq=brightness=-0.10:saturation=0.85:enable='{en_expr}'[v0]"]
        for k, (a_, b_, f) in enumerate(gfx_files):
            inputs += ["-itsoffset", f"{a_:.3f}", "-i", str(f)]
            chain.append(f"[v{k}][{k + 2}:v]overlay=0:0:eof_action=pass:enable='between(t,{a_:.2f},{b_:.2f})'[v{k + 1}]")
        chain.append(f"[v{len(gfx_files)}]{subs}[vout]")
        vf = ["-filter_complex", ";".join(chain), "-map", "[vout]"]
    else:
        vf = ["-vf", subs, "-map", "0:v"]
    run(["ffmpeg", "-y", *inputs, *vf, "-map", "1:a",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
         "-c:a", "copy", "-movflags", "+faststart", "-t", f"{total:.2f}", str(out)])

    # 6) uso de planos para variar en días siguientes
    today = BATCH_DATE or date.today().isoformat()
    for s, _, _ in plan:
        usage[s["id"]] = today
    usage_path.write_text(json.dumps(usage, indent=1))
    report = {"id": spec["id"], "out": str(out), "duration": round(total, 2),
              "voice_chars": sum(len(l["text"]) for l in spec["lines"]),
              "shots": [(s["id"], st, d) for s, st, d in plan],
              "timeline": [[round(x, 2), round(y, 2)] for x, y in timeline]}
    (work / "report.json").write_text(json.dumps(report, indent=1))
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
