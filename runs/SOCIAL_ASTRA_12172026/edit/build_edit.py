#!/usr/bin/env python3
"""Build the vertical rough cut for the Astra social video.

Jeff's on-camera parts are placeholders: a blue dot screen with the Rossen logo.
Run with no arguments. Output goes to ./out/.
Timing assumes Jeff reads at about 190 words a minute (the measured pace in
rossen-voice.md). The editor re-times everything to his real take.
"""
import json, os, re, subprocess, shutil
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "..", "clips")
OUT = os.path.join(HERE, "out")
TMP = os.path.join(OUT, "segments")
W, H, FPS = 1080, 1920, 30
WPS = 160 / 60.0          # slower than live (190): social viewers read captions too
PAD = 0.45                # breath after each line
FONT_BLACK = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
FONT_BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
BLUE = (30, 87, 197)

# ---------------------------------------------------------------- the edit
# layout: JEFF (full placeholder) | CLIP (full clip) | SPLIT (clip top, Jeff bottom)
# CAPS words in text are highlighted yellow in the captions.
SEGMENTS = [
    # hold = extra seconds with no talking, so the picture can land.
    dict(id=1, layout="SPLIT", clip="pw", src_in=1.6, src_max=5.2, hold=0.3,
         text="Do NOT unlock your phone on camera until you see this."),
    dict(id=2, layout="SPLIT", clip="pw", src_in=10.6,
         text="This AI guessed passcodes... without SEEING the screen."),
    dict(id=3, layout="JEFF",
         text="It's OpenAI's new Astra. It watches AND listens. Number three scared me."),
    dict(id=4, layout="CLIP", clip="pw", src_in=22.6, src_max=27.4, hold=1.2,
         text="Number one. Testers hid the phone screen. Watch this."),
    dict(id=5, layout="CLIP", clip="pw", src_in=27.5, hold=0.4,
         text="It cracked 4 out of 5. 4 OUT OF 5."),
    dict(id=6, layout="JEFF",
         text="In public? Use FACE ID."),
    dict(id=7, layout="JEFF",
         text="Number two. You cover your WEBCAM? Watch this."),
    dict(id=8, layout="SPLIT", clip="cam", src_in=2.5, hold=0.8,
         text="He taped paper over his camera. It STILL figured out what was on his screen. From the GLOW."),
    dict(id=9, layout="JEFF", hold=0.2,
         text="Number three. This one's CREEPY."),
    dict(id=10, layout="CLIP", clip="lie", src_in=4.4, nat=3.8,
         nat_captions=[(0.0, 1.35, "KENNEDY", "YOU MAKE A LOT OF MONEY, DO YOU?"),
                       (1.4, 2.4, "ALTMAN", "I MAKE— NO."),
                       (2.4, 3.8, "ALTMAN", "I PAID ENOUGH FOR HEALTH INSURANCE.")],
         text=""),
    dict(id=11, layout="CLIP", clip="lie", src_in=10.0, hold=0.4,
         text="A developer turned it into a LIE DETECTOR. It flags every pause. Every change in your voice."),
    dict(id=12, layout="SPLIT", clip="lie", src_in=23.0, hold=0.3,
         text="Now picture a SCAMMER using that on a video call."),
    dict(id=13, layout="JEFF",
         text="Never type a password on camera. And if someone pushes when you hesitate? HANG UP."),
    dict(id=14, layout="JEFF", hold=0.2,
         text="Send this to someone who FaceTimes every day."),
]


CLIPFILES = {"pw": "password_designarena.mp4", "cam": "camera_cover.mp4",
             "lie": "lie_detector_altman.mp4"}
CREDITS = {"pw": "VIDEO: @Intelligence_ai / DesignArena", "cam": "VIDEO: @trackoor",
           "lie": "VIDEO: @HoodieFade_"}


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(" ".join(cmd)); print(r.stderr[-3000:]); raise SystemExit(1)


def words(t):
    return len(re.findall(r"[\w'’]+", t))


def duration(seg):
    if seg.get("nat"):
        return seg["nat"]
    return round(words(seg["text"]) / WPS + PAD + seg.get("hold", 0), 2)


# ---------------------------------------------------------- placeholders
def placeholder(w, h, path, logo_w, label):
    bg = Image.open(os.path.join(HERE, "assets", "blue_dots.jpg")).convert("RGB")
    s = max(w / bg.width, h / bg.height)
    bg = bg.resize((round(bg.width * s), round(bg.height * s)), Image.LANCZOS)
    l, t = (bg.width - w) // 2, (bg.height - h) // 2
    bg = bg.crop((l, t, l + w, t + h))
    logo = Image.open(os.path.join(HERE, "assets", "rossen_logo.png")).convert("RGBA")
    logo = logo.crop(logo.getbbox())
    lh = round(logo.height * logo_w / logo.width)
    logo = logo.resize((logo_w, lh), Image.LANCZOS)
    y = (h - lh) // 2 - 40
    bg.paste(logo, ((w - logo_w) // 2, y), logo)
    d = ImageDraw.Draw(bg)
    f = ImageFont.truetype(FONT_BOLD, 34)
    tw = d.textlength(label, font=f)
    x0, y0 = (w - tw) / 2, y + lh + 40
    d.rounded_rectangle((x0 - 22, y0 - 12, x0 + tw + 22, y0 + 48), 12, fill=BLUE)
    d.text((x0, y0), label, font=f, fill="white")
    bg.save(path)


# ------------------------------------------------------------- video parts
def clip_input(seg, dur):
    src = os.path.join(CLIPS, CLIPFILES[seg["clip"]])
    if seg.get("freeze"):
        return ["-ss", str(seg["src_in"]), "-t", "0.2", "-i", src], f"tpad=stop_mode=clone:stop_duration={dur},"
    avail = seg.get("src_max", 999) - seg["src_in"]
    if avail < dur:
        return (["-ss", str(seg["src_in"]), "-t", str(avail), "-i", src],
                f"tpad=stop_mode=clone:stop_duration={dur - avail + 0.5},")
    return ["-ss", str(seg["src_in"]), "-i", src], "tpad=stop_mode=clone:stop_duration=2,"


def clip_chain(seg, boxw, boxh, pre):
    """Filter chain turning input 0 into a boxw x boxh panel labelled [panel]."""
    c = seg["clip"]
    base = f"[0:v]{pre}fps={FPS},setpts=PTS-STARTPTS"
    if c == "cam":
        # Blur the 'Original' panel: it shows a copyrighted music video.
        base += (",split[cm][cb];[cb]crop=912:570:880:0,boxblur=40:5[bl];"
                 "[cm][bl]overlay=880:0")
    if c == "lie" and seg["layout"] == "CLIP":
        # Full screen: stack the program panel over the face cam + voice meter.
        return (base + ",split[la][lb];"
                "[la]crop=890:490:24:100,scale=1080:-2[pa];"
                "[lb]crop=990:490:920:100,scale=1080:-2[pb];"
                f"[pa][pb]vstack,scale={boxw}:{boxh}:force_original_aspect_ratio=decrease,"
                f"pad={boxw}:{boxh}:(ow-iw)/2:(oh-ih)/2:color=0x110d1e[panel]")
    if c == "lie":
        base += ",crop=890:490:24:100"
    return (base + ",split[f][g];"
            f"[g]scale={boxw}:{boxh}:force_original_aspect_ratio=increase,crop={boxw}:{boxh},"
            "boxblur=25:3,eq=brightness=-0.18[bg];"
            f"[f]scale={boxw}:{boxh}:force_original_aspect_ratio=decrease[fg];"
            "[bg][fg]overlay=(W-w)/2:(H-h)/2[panel]")


def credit(seg, y):
    t = CREDITS[seg["clip"]].replace(":", r"\:").replace("/", r"\/")
    return (f"drawtext=fontfile={FONT_BOLD}:text='{t}':fontsize=26:fontcolor=white@0.85:"
            f"box=1:boxcolor=black@0.45:boxborderw=8:x=w-tw-24:y={y}")


def render(seg, i):
    dur = duration(seg)
    out = os.path.join(TMP, f"seg{i:02d}.mp4")
    silent = ["-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=48000:cl=stereo"]
    vopts = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
             "-r", str(FPS), "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-t", str(dur)]
    if seg["layout"] == "JEFF":
        run(["ffmpeg", "-y", "-loop", "1", "-i", os.path.join(OUT, "jeff_full.png"), *silent,
             "-vf", f"fps={FPS},format=yuv420p", "-map", "0:v", "-map", "1:a", *vopts, out])
        return dur
    inp, pre = clip_input(seg, dur)
    if seg["layout"] == "CLIP":
        if seg["clip"] == "lie":
            chain = clip_chain(seg, W, 1240, pre)
            fc = (chain + f";[0:v]trim=0:0.1,setpts=PTS-STARTPTS,scale={W}:{H},"
                  f"drawbox=c=0x110d1e:t=fill,fps={FPS},tpad=stop_mode=clone:stop_duration={dur+1}[bgc];"
                  f"[bgc][panel]overlay=0:230,{credit(seg, 1490)}[v]")
        else:
            chain = clip_chain(seg, W, H, pre).replace("[panel]", "[full]")
            # Full-bleed blur fill, then the clip at full width above center.
            crop = "crop=1520:1080:200:0," if seg["clip"] == "pw" else ""
            fc = (f"[0:v]{pre}fps={FPS},setpts=PTS-STARTPTS,{crop}split[f][g];"
                  f"[g]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                  "boxblur=30:3,eq=brightness=-0.2[bg];"
                  f"[f]scale={W}:-2[fg];[bg][fg]overlay=0:(H-h)/2-160,{credit(seg, 1340)}[v]")
        maps = ["-map", "[v]"]
        if seg.get("nat"):
            fc += (f";[0:a]atrim=0:{dur},asetpts=PTS-STARTPTS,afade=t=in:d=0.08,"
                   f"afade=t=out:st={dur-0.15}:d=0.15,loudnorm=I=-16:TP=-1.5[a]")
            maps += ["-map", "[a]"]
            run(["ffmpeg", "-y", *inp, "-filter_complex", fc, *maps, *vopts, out])
        else:
            run(["ffmpeg", "-y", *inp, *silent, "-filter_complex", fc, *maps, "-map", "1:a",
                 *vopts, out])
        return dur
    # SPLIT: clip on top half, Jeff placeholder on bottom half.
    chain = clip_chain(seg, W, H // 2, pre)
    fc = (chain + f";[1:v]fps={FPS},format=yuv420p[jb];[panel][jb]vstack,"
          f"drawbox=x=0:y={H//2-3}:w={W}:h=6:color=0xFFD200:t=fill,{credit(seg, 24)}[v]")
    run(["ffmpeg", "-y", *inp, "-loop", "1", "-i", os.path.join(OUT, "jeff_half.png"), *silent,
         "-filter_complex", fc, "-map", "[v]", "-map", "2:a", *vopts, out])
    return dur


# ---------------------------------------------------------------- captions
def ts_ass(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def ts_srt(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)):03d}"


SOFT = {"a", "an", "the", "into", "on", "my", "your", "of", "to", "in", "for", "who", "and", "it", "his", "what", "you"}


def chunks(text):
    """TikTok-style chunks: 1-3 words, breaking at punctuation."""
    toks = text.split()
    out, cur = [], []
    for tok in toks:
        cur.append(tok)
        punct = re.search(r"[.,?!…:]$|—$", tok)
        weak = tok.lower() in SOFT
        if punct or (len(cur) >= 3 and not weak) or len(cur) == 4:
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return out


def ass_words(chunk):
    parts = []
    for tok in chunk:
        core = re.sub(r"[^\w'’]", "", tok)
        hot = len(core) > 1 and core.isupper() and not core.isdigit() or core in ("4", "5")
        t = tok.upper().replace("\"", "“")
        parts.append(r"{\c&H00D2FF&}" + t + r"{\c&HFFFFFF&}" if hot else t)
    return " ".join(parts)


CAPTION_Y = {"JEFF": 1340, "SPLIT": 960, "CLIP": 1640}


def captions(timeline):
    ass = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "",
           "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
           "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, "
           "Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
           "Style: Cap,Inter Black,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,7,3,5,60,60,0,1",
           "Style: Nat,Inter Black,70,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,6,3,5,60,60,0,1",
           "Style: Who,Inter Black,40,&H0000D2FF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,4,2,5,60,60,0,1",
           "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    srt, n = [], 0
    pop = r"{\fscx80\fscy80\t(0,90,\fscx100\fscy100)}"
    for seg, start, dur in timeline:
        y = CAPTION_Y[seg["layout"]]
        if seg.get("nat"):
            for a, b, who, line in seg["nat_captions"]:
                s, e = start + a, start + b
                ass.append(f"Dialogue: 1,{ts_ass(s)},{ts_ass(e)},Who,,0,0,0,,{{\\pos(540,{y-95})}}{who}")
                ass.append(f"Dialogue: 1,{ts_ass(s)},{ts_ass(e)},Nat,,0,0,0,,{{\\pos(540,{y})}}{pop}{line}")
                n += 1; srt += [str(n), f"{ts_srt(s)} --> {ts_srt(e)}", f"{who}: {line}", ""]
            continue
        cs = chunks(seg["text"])
        speak = dur - PAD - seg.get("hold", 0)
        total = sum(len(" ".join(c)) for c in cs)
        t = start
        for c in cs:
            d = speak * len(" ".join(c)) / total
            ass.append(f"Dialogue: 0,{ts_ass(t)},{ts_ass(t + d)},Cap,,0,0,0,,{{\\pos(540,{y})}}{pop}{ass_words(c)}")
            n += 1; srt += [str(n), f"{ts_srt(t)} --> {ts_srt(t + d)}", " ".join(c).upper(), ""]
            t += d
    return "\n".join(ass) + "\n", "\n".join(srt)


def main():
    os.makedirs(TMP, exist_ok=True)
    placeholder(W, H, os.path.join(OUT, "jeff_full.png"), 640, "JEFF ON CAMERA (SELFIE)")
    placeholder(W, H // 2, os.path.join(OUT, "jeff_half.png"), 430, "JEFF ON CAMERA")
    timeline, t = [], 0.0
    for i, seg in enumerate(SEGMENTS, 1):
        d = render(seg, i)
        timeline.append((seg, t, d)); t += d
        print(f"seg {seg['id']:2d} {seg['layout']:5s} {d:5.2f}s  ends {t:5.2f}")
    with open(os.path.join(TMP, "list.txt"), "w") as f:
        for i in range(1, len(SEGMENTS) + 1):
            f.write(f"file 'seg{i:02d}.mp4'\n")
    clean = os.path.join(OUT, "astra_rough_cut_CLEAN.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(TMP, "list.txt"),
         "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", clean])
    ass, srt = captions(timeline)
    open(os.path.join(OUT, "captions.ass"), "w").write(ass)
    open(os.path.join(OUT, "captions.srt"), "w").write(srt)
    run(["ffmpeg", "-y", "-i", clean, "-vf", f"ass={os.path.join(OUT, 'captions.ass')}",
         "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
         "-c:a", "copy", os.path.join(OUT, "astra_rough_cut_CAPTIONED.mp4")])
    json.dump([dict(id=s["id"], layout=s["layout"], clip=s.get("clip"), src_in=s.get("src_in"),
                    start=round(a, 2), dur=d, text=s["text"]) for s, a, d in timeline],
              open(os.path.join(OUT, "timeline.json"), "w"), indent=1)
    shutil.rmtree(TMP)
    print(f"total {t:.2f}s")


if __name__ == "__main__":
    main()
