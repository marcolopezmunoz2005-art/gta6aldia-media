"""Vídeo largo semanal (formato horizontal 1920x1080) a partir de los Shorts ya publicados.

La voz nueva es solo la intro, una frase corta antes de cada Short y el cierre (~700 caracteres
por vídeo), así cabe en el plan Starter de ElevenLabs junto con los Shorts diarios.

Uso:
  python3 pipeline/longform.py --spec specs/largo/2026-12-07.json --key-file ../gta6aldia-privado/elevenlabs_key.txt

Spec:
{
  "id": "largo_2026-12-07",
  "title": "21 SECRETOS DE GTA 6",          # texto grande de la portada (\n permitido)
  "intro": "Estos son los 21 secretos ...",  # voz de la intro (1-2 frases)
  "items": [ {"video": "videos/2026-12-02_a.mp4", "label": "El coche que conduce solo",
              "say": "Número 21. El coche que conduce solo.", "trim_end": 3.05}, ... ],
  (trim_end = 3.05 solo en Shorts hechos antes del 03/12 que llevan el cierre "SÍGUENOS"; si no, 0)
  "outro": "Si te ha servido, suscríbete ...",
  "thumb_text": "opcional, texto de la miniatura (\n permitido); por defecto el título",
  "voice_id": "opcional"
}
Salida: videos/largo/<id>.mp4, <id>_miniatura.jpg y <id>_capitulos.txt (capítulos para la descripción).
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from render import tts_full, read_key, probe_duration, download  # noqa: E402

W, H, FPS = 1920, 1080, 30
FONT = ROOT / "fonts" / "InterDisplay-Black.otf"
FONT_B = ROOT / "fonts" / "InterDisplay-Bold.otf"
YELLOW = "0xFFC83D"
PINK = "0xFF4FA3"
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-maxrate", "1800k", "-bufsize", "3600k",   # < 100 MB para GitHub
       "-pix_fmt", "yuv420p", "-r", str(FPS),
       "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def txt(work, name, s):
    p = work / f"{name}.txt"
    p.write_text(s, encoding="utf-8")
    return str(p).replace(":", r"\:")


def bg_from(video, t, work, name):
    """Fondo 1920x1080: fotograma del Short ampliado, desenfocado y oscurecido."""
    out = work / f"{name}.png"
    run(["ffmpeg", "-y", "-ss", f"{t:.2f}", "-i", str(video), "-frames:v", "1", "-vf",
         f"scale={W}:-2,crop={W}:{H},gblur=sigma=30,eq=brightness=-0.22:saturation=0.9", str(out)])
    return out


def card(bg, voice, a, b, dur, big, small, work, name, music=None, big_size=170, small_size=64):
    """Tarjeta con voz: texto grande (amarillo) + texto pequeño (blanco) sobre fondo desenfocado."""
    out = work / f"{name}.mp4"
    tb = txt(work, name + "_big", big)
    ts = txt(work, name + "_small", small)
    vf = (f"[0:v]scale={W}:{H},format=yuv420p,"
          f"drawbox=x=0:y=ih-14:w=iw:h=14:color={PINK}:t=fill,"
          f"drawtext=fontfile={FONT}:textfile='{tb}':fontcolor={YELLOW}:fontsize={big_size}:"
          f"x=(w-text_w)/2:y=(h-text_h)/2-70:borderw=6:bordercolor=black@0.85:line_spacing=10:"
          f"alpha='min(1,t/0.25)',"
          f"drawtext=fontfile={FONT_B}:textfile='{ts}':fontcolor=white:fontsize={small_size}:"
          f"x=(w-text_w)/2:y=(h/2)+110:borderw=4:bordercolor=black@0.8:alpha='min(1,max(0,(t-0.15)/0.25))'[v]")
    inputs = ["-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.2f}", "-i", str(bg),
              "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", str(voice)]
    af = f"[1:a]aresample=48000,apad,atrim=0:{dur:.2f},loudnorm=I=-14:TP=-1.5:LRA=9"
    if music:
        inputs += ["-stream_loop", "-1", "-i", str(music)]
        af += f"[vo];[2:a]aresample=48000,volume=0.07,atrim=0:{dur:.2f}[mu];[vo][mu]amix=inputs=2:normalize=0[a]"
    else:
        af += "[a]"
    run(["ffmpeg", "-y", *inputs, "-filter_complex", vf + ";" + af, "-map", "[v]", "-map", "[a]",
         "-t", f"{dur:.2f}", *ENC, str(out)])
    return out


def framed_short(video, n, label, work, name, trim_end=0.0):
    """El Short vertical centrado, fondo desenfocado de sí mismo, número y título a los lados.
    trim_end: segundos a quitar del final (3.05 en los Shorts antiguos con cierre "SÍGUENOS")."""
    out = work / f"{name}.mp4"
    dur = probe_duration(video) - trim_end
    tl = txt(work, name + "_lab", label)
    fc = (f"[0:v]split=2[a][b];"
          f"[a]scale={W}:-2,crop={W}:{H},gblur=sigma=30,eq=brightness=-0.25:saturation=0.85[bg];"
          f"[b]scale=-2:{H}[fg];[bg][fg]overlay=(W-w)/2:0,format=yuv420p,"
          f"drawtext=fontfile={FONT}:text='#{n}':fontcolor={YELLOW}:fontsize=200:x=(w/2-304-text_w)/2:"
          f"y=(h-text_h)/2-60:borderw=6:bordercolor=black@0.85,"
          f"drawtext=fontfile={FONT_B}:text='GTA 6 AL DÍA':fontcolor=white@0.9:fontsize=40:"
          f"x=(w/2-304-text_w)/2:y=(h/2)+90,"
          f"drawtext=fontfile={FONT_B}:textfile='{tl}':fontcolor=white:fontsize=50:line_spacing=12:"
          f"x=w/2+304+(w/2-304-text_w)/2:y=(h-text_h)/2:borderw=3:bordercolor=black@0.8[v];"
          f"[0:a]aresample=48000,aformat=channel_layouts=stereo[a]")
    fc = fc.replace("aformat=channel_layouts=stereo[a]", f"aformat=channel_layouts=stereo,afade=t=out:st={dur - 0.25:.2f}:d=0.25[a]")
    run(["ffmpeg", "-y", "-i", str(video), "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", f"{dur:.2f}",
         *ENC, str(out)])
    return out


def wrap(s, width=18):
    words, lines, cur = s.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > width and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    return "\n".join(lines)


def mmss(t):
    t = int(t)
    return f"{t // 60}:{t % 60:02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--key-file", required=True)
    ap.add_argument("--work", default="work_largo")
    a = ap.parse_args()

    cfg = json.loads((HERE / "config.json").read_text())
    spec = json.loads(Path(a.spec).read_text())
    work = Path(a.work) / spec["id"]
    work.mkdir(parents=True, exist_ok=True)
    music = None
    if cfg.get("music_url"):
        try:
            music = download(cfg["music_url"], work / "music.mp3")
        except Exception as e:
            print("sin música:", e)

    lines = [spec["intro"]] + [it["say"] for it in spec["items"]] + [spec["outro"]]
    chars = sum(len(l) for l in lines)
    print(f"voz nueva: {chars} caracteres")
    key = read_key(a.key_file)
    spans = tts_full(lines, key, spec.get("voice_id", cfg["voice_id"]), cfg["tts_model"],
                     work / "voice.mp3", work / "voice_alignment.json")
    voice = work / "voice.mp3"
    vlen = probe_duration(voice)

    def cut(i):  # tramo de voz de la frase i con un pequeño margen
        s, e = spans[i]
        nxt = spans[i + 1][0] if i + 1 < len(spans) else vlen
        return max(0, s - 0.05), min(nxt, e + 0.25)

    items = spec["items"]
    total_n = len(items)
    segs, chapters, t = [], [], 0.0

    s0, e0 = cut(0)
    bg = bg_from(ROOT / items[0]["video"], 2.0, work, "bg_intro")
    seg = card(bg, voice, s0, e0, (e0 - s0) + 0.6, spec["title"], "GTA 6 AL DÍA · RECOPILATORIO", work,
               "s_intro", music, big_size=130, small_size=52)
    segs.append(seg)
    chapters.append((0, "Intro"))
    t += probe_duration(seg)

    for k, it in enumerate(items):
        n = total_n - k                        # cuenta atrás: #21 ... #1
        video = ROOT / it["video"]
        s, e = cut(k + 1)
        bg = bg_from(video, 3.0, work, f"bg_{k}")
        c = card(bg, voice, s, e, (e - s) + 0.35, f"#{n}", wrap(it["label"], 32), work, f"c_{k}", music)
        f = framed_short(video, n, wrap(it["label"]), work, f"f_{k}", it.get("trim_end", 0.0))
        chapters.append((t, f"#{n} {it['label']}"))
        segs += [c, f]
        t += probe_duration(c) + probe_duration(f)

    s, e = cut(len(lines) - 1)
    bg = bg_from(ROOT / items[-1]["video"], 2.0, work, "bg_outro")
    seg = card(bg, voice, s, e, (e - s) + 1.2, "SUSCRÍBETE", "Cada semana, un recopilatorio nuevo", work,
               "s_outro", music, big_size=150)
    segs.append(seg)
    t += probe_duration(seg)

    lst = work / "list.txt"
    lst.write_text("".join(f"file '{p.resolve()}'\n" for p in segs))
    outdir = ROOT / "videos" / "largo"
    outdir.mkdir(parents=True, exist_ok=True)
    out = outdir / f"{spec['id']}.mp4"
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", "-movflags", "+faststart", str(out)])
    (outdir / f"{spec['id']}_capitulos.txt").write_text("\n".join(f"{mmss(c)} {name}" for c, name in chapters) + "\n")
    # miniatura 1280x720: fotograma LIMPIO del tráiler (sin subtítulos), muy luminoso, texto grande a la izquierda.
    # "thumb_from": {"source": "trailer2", "t": 141} (moto de agua, la del 06/12); por defecto ese.
    tf = spec.get("thumb_from", {"source": "trailer2", "t": 141})
    src = download(cfg["sources"][tf["source"]], work / f"{tf['source']}.mp4")
    thumb = outdir / f"{spec['id']}_miniatura.jpg"
    tt = txt(work, "thumb", spec.get("thumb_text", spec["title"]))
    run(["ffmpeg", "-y", "-ss", str(tf["t"]), "-i", str(src), "-frames:v", "1", "-vf",
         "crop=1920:800:0:140,scale=-2:720,crop=1280:720:(iw-1280)*0.85:0,eq=saturation=1.2:contrast=1.05,"
         f"drawtext=fontfile={FONT}:textfile='{tt}':fontcolor={YELLOW}:fontsize=118:x=50:y=(h-text_h)/2-40:"
         f"borderw=9:bordercolor=black:line_spacing=8,drawbox=x=0:y=ih-16:w=iw:h=16:color={PINK}:t=fill",
         "-q:v", "2", str(thumb)])
    print(json.dumps({"out": str(out), "duration": round(probe_duration(out), 1), "voice_chars": chars}))


if __name__ == "__main__":
    main()
