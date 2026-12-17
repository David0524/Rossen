#!/usr/bin/env python3
"""Build the vertical rough cut for the Astra social video.

Jeff's on-camera parts are placeholders: a still of Jeff (assets/jeff_placeholder.jpg).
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
WPS = 180 / 60.0          # producer call 12/17: 180 wpm
PAD = 0.35                # breath after each line
FONT_BLACK = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
FONT_BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
BLUE = (30, 87, 197)

# ---------------------------------------------------------------- the edit
# layout: JEFF (full placeholder) | CLIP (full clip) | SPLIT (clip top, Jeff bottom)
# CAPS words in text are highlighted yellow in the captions.
SEGMENTS = [
    # hold = extra seconds with no talking, so the picture can land.
    # --- Example 1: passcodes. Setup, cue, narrate the clip, call the result, tip.
    dict(id=1, layout="JEFF",
         text="Do NOT unlock your phone on camera until you see this."),
    dict(id=2, layout="JEFF",
         text="This is ChatGPT's new model. It watches AND listens."),
    dict(id=3, layout="SPLIT", clip="pw", src_in=10.6,
         text="Testers hid the screen and filmed people unlocking phones."),
    dict(id=4, layout="CLIP", clip="pw", src_in=0.0, hold=0.9,
         text="Watch. It tracks the hand... every single tap..."),
    dict(id=5, layout="CLIP", clip="pw", src_in=3.9, src_max=5.0,
         text="And THERE it is. It cracked the code. First guess."),
    dict(id=6, layout="JEFF", hold=0.25,
         text="Just from watching a hand. So in public? Use FACE ID."),
    # --- Example 2: covered webcam.
    dict(id=7, layout="JEFF",
         text="Think covering your WEBCAM keeps you safe? Watch this."),
    dict(id=8, layout="SPLIT", clip="cam", src_in=2.5, hold=0.6,
         text="He taped paper over his camera. It STILL figured out what he was watching. From the GLOW."),
    # --- Example 3: the stress reader (a developer built it as a "lie detector"; we call it what it measures).
    dict(id=9, layout="JEFF", hold=0.2,
         text="But this next one's scarier. It reads YOU."),
    dict(id=10, layout="CLIP", clip="lie", src_in=4.4, nat=7.8,
         nat_captions=[(0.0, 1.35, "KENNEDY", "YOU MAKE A LOT OF MONEY, DO YOU?"),
                       (1.4, 2.4, "ALTMAN", "I MAKE— NO."),
                       (2.4, 3.8, "ALTMAN", "I PAID ENOUGH FOR HEALTH INSURANCE."),
                       (3.8, 5.3, "ALTMAN", "I HAVE NO EQUITY IN OPENAI."),
                       (5.7, 7.8, "SLOW-MO REPLAY", "I MAKE…  NO.")],
         text=""),
    dict(id=11, layout="CLIP", clip="lie", src_in=12.2, hold=0.3,
         text="Did you catch that? It's reading his face and voice for STRESS."),
    dict(id=12, layout="SPLIT", clip="lie", src_in=21.5, hold=0.3,
         text="Now picture a SCAMMER reading YOU like that on a video call."),
    # --- Close.
    dict(id=13, layout="JEFF",
         text="If a caller pushes the second you hesitate? HANG UP."),
    dict(id=14, layout="JEFF", hold=0.2,
         text="Send this to someone you love."),
]

TARGET = 60.0   # exact running time; the last segment's hold absorbs the difference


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
    if "_dur" in seg:
        return seg["_dur"]
    if seg.get("nat"):
        return seg["nat"]
    return words(seg["text"]) / WPS + PAD + seg.get("hold", 0)


def fix_durations():
    """Frame-align every segment and make the total exactly TARGET seconds."""
    frames = [round(duration(s) * FPS) for s in SEGMENTS]
    short = round(TARGET * FPS) - sum(frames)
    last = SEGMENTS[-1]
    speech = round((words(last["text"]) / WPS + PAD) * FPS)
    if frames[-1] + short < speech:
        raise SystemExit(f"script runs {sum(frames)/FPS:.2f}s: cut words to fit {TARGET}s")
    frames[-1] += short
    SEGMENTS[-1]["hold"] = SEGMENTS[-1].get("hold", 0) + short / FPS
    for s, f in zip(SEGMENTS, frames):
        s["_dur"] = f / FPS
    print(f"last segment hold adjusted by {short/FPS:+.2f}s")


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


def jeff_still(w, h, path, focus_y=0.47):
    """Jeff placeholder from a selfie still; crops toward his face (focus_y = face
    centre as a fraction of the photo's height)."""
    im = Image.open(os.path.join(HERE, "assets", "jeff_placeholder.jpg")).convert("RGB")
    sc = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
    left = (im.width - w) // 2
    top = min(max(round(im.height * focus_y - h / 2), 0), im.height - h)
    im.crop((left, top, left + w, top + h)).save(path)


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
    if c == "lie" and not seg.get("nat"):
        # Jeff is talking: blur the clip's own hearing subtitles so they don't
        # compete with his captions (producer call 12/17).
        base += (",split[sm][sb];[sb]crop=890:82:24:503,boxblur=luma_radius=30:luma_power=6:chroma_radius=18:chroma_power=6[sbl];"
                 "[sm][sbl]overlay=24:503")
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
    base = duration(seg)
    dur = base + seg.get("_extra", 0)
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
                   f"afade=t=out:st={base-0.15}:d=0.15,loudnorm=I=-16:TP=-1.5[a]")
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


SOFT = {"until", "a", "an", "the", "into", "on", "my", "your", "of", "to", "in", "for", "who", "and", "it", "his", "what", "you", "like"}
# Never split these pairs across two captions.
KEEP = {("video", "call"), ("face", "id"), ("hang", "up"), ("first", "guess"), ("the", "code"), ("figured", "out")}


PUNCT = re.compile(r"[.,?!…:]$|—$")


def _splits(n):
    """All ways to cut n words into consecutive non-empty runs."""
    if n == 0:
        yield []
        return
    for k in range(1, n + 1):
        for rest in _splits(n - k):
            yield [k] + rest


def _best_lines(words):
    """Fewest one-line captions for one sentence, then: no lone words, no weak
    word at a line end, no split KEEP pair, most even widths."""
    norm = [re.sub(r"[^\w]", "", t).lower() for t in words]
    best = None
    for cut in _splits(len(words)):
        lines, i, ok, pen = [], 0, True, 0
        for k in cut:
            ln = words[i:i + k]
            if len(ln) > 4 or (len(ln) > 1 and cap_width(ln) > MAX_CAP_W):
                ok = False; break
            j = i + k
            if j < len(words) and (norm[j - 1], norm[j]) in KEEP:
                pen += 10
            if j < len(words) and words[j - 1].lower() in SOFT:
                pen += 2
            if k == 1 and len(words) > 1:
                pen += 5
            lines.append(ln); i = j
        if not ok:
            continue
        score = (len(lines), pen, max(cap_width(l) for l in lines))
        if best is None or score < best[0]:
            best = (score, lines)
    return best[1]


def chunks(text):
    """TikTok-style captions: one line each at full size (never wraps), broken at
    sentence/phrase punctuation, balanced by measured width. A one-word phrase
    joins a neighbour when the pair still fits on one line."""
    toks, sents, cur = text.split(), [], []
    for t in toks:
        cur.append(t)
        if PUNCT.search(t):
            sents.append(cur); cur = []
    if cur:
        sents.append(cur)
    out = []
    for snt in sents:
        out += _best_lines(snt)
    changed = True
    while changed:
        changed = False
        for k, c in enumerate(out):
            if len(c) != 1 or len(out) == 1:
                continue
            opts = []
            if k > 0 and cap_width(out[k - 1] + c) <= MAX_CAP_W:
                opts.append((cap_width(out[k - 1] + c), k - 1))
            if k + 1 < len(out) and cap_width(c + out[k + 1]) <= MAX_CAP_W:
                opts.append((cap_width(c + out[k + 1]), k + 1))
            if opts:
                j = min(opts)[1]
                out[j] = out[j] + c if j < k else c + out[j]
                del out[k]; changed = True; break
    return out


CAP_FONT = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf", 92)
LIBASS_SCALE = 0.90   # libass draws an ASS size-92 font ~90% as wide as PIL size 92 (measured on a frame)
MAX_CAP_W = 940       # px; frame is 1080 with 60px margins and a 7px outline


NAT_MAX_W = 880   # px; a little narrower than Jeff captions, the clip frame is busier
NAT_FONT = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf", 70)


def nat_lines(line):
    """Hearing captions: one line if it fits, else two balanced lines (auto-wrap is off)."""
    w = lambda ws: NAT_FONT.getlength(" ".join(ws)) * LIBASS_SCALE
    ws = line.split()
    if w(ws) <= NAT_MAX_W:
        return [line]
    # Prefer breaking after punctuation when both halves fit; else most even split.
    k = min(range(1, len(ws)), key=lambda k: (max(w(ws[:k]), w(ws[k:])) > NAT_MAX_W,
                                              not PUNCT.search(ws[k - 1]),
                                              max(w(ws[:k]), w(ws[k:]))))
    return [" ".join(ws[:k]), " ".join(ws[k:])]


def cap_width(c):
    return CAP_FONT.getlength(" ".join(c).upper()) * LIBASS_SCALE


def fit(c):
    if cap_width(c) <= MAX_CAP_W or len(c) < 2:
        return [c]
    norm = [re.sub(r"[^\w]", "", t).lower() for t in c]
    best = None
    for k in range(1, len(c)):
        if (norm[k - 1], norm[k]) in KEEP:
            continue
        lone = (k == 1) + (len(c) - k == 1)          # avoid one-word captions
        score = (lone, max(cap_width(c[:k]), cap_width(c[k:])))
        if best is None or score < best[0]:
            best = (score, k)
    k = best[1]
    return fit(c[:k]) + fit(c[k:])


MIN_CAP = 0.6   # seconds a caption stays up, at least


def chunk_times(cs, speak):
    """Durations proportional to length, but never under MIN_CAP."""
    w = [len(" ".join(c)) + 4 for c in cs]
    d = [speak * x / sum(w) for x in w]
    for _ in range(5):
        short = [i for i, x in enumerate(d) if x < MIN_CAP]
        if not short:
            break
        need = sum(MIN_CAP - d[i] for i in short)
        pool = [i for i in range(len(d)) if i not in short]
        give = sum(d[i] - MIN_CAP for i in pool)
        if give <= 0:
            break
        for i in short:
            d[i] = MIN_CAP
        for i in pool:
            d[i] -= need * (d[i] - MIN_CAP) / give
    return d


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
    ass = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 2", "",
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
                ls = nat_lines(line)
                lift = 42 * (len(ls) - 1)          # two lines grow up and down from y
                ass.append(f"Dialogue: 1,{ts_ass(s)},{ts_ass(e)},Who,,0,0,0,,{{\\pos(540,{y-95-lift})}}{who}")
                ass.append(f"Dialogue: 1,{ts_ass(s)},{ts_ass(e)},Nat,,0,0,0,,{{\\pos(540,{y})}}{pop}{'\\N'.join(ls)}")
                n += 1; srt += [str(n), f"{ts_srt(s)} --> {ts_srt(e)}", f"{who}: {line}", ""]
            continue
        cs = chunks(seg["text"])
        speak = dur - PAD - seg.get("hold", 0)
        ds = chunk_times(cs, speak)
        ds[-1] += PAD          # last caption stays up through the breath
        t = start
        for c, d in zip(cs, ds):
            ass.append(f"Dialogue: 0,{ts_ass(t)},{ts_ass(t + d)},Cap,,0,0,0,,{{\\pos(540,{y})}}{pop}{ass_words(c)}")
            n += 1; srt += [str(n), f"{ts_srt(t)} --> {ts_srt(t + d)}", " ".join(c).upper(), ""]
            t += d
    return "\n".join(ass) + "\n", "\n".join(srt)


# Example boundaries: a hard cut to Jeff (his setup line opens the next example).
BOUNDARIES = {(6, 7), (8, 9)}
DISSOLVE = 0.2


def transition(a, b):
    """(kind, seconds) for the cut from segment a to segment b."""
    if (a["id"], b["id"]) in BOUNDARIES or (a["layout"] == "JEFF" and b["layout"] == "JEFF"):
        return "cut", 0.0
    if (a.get("clip") and a.get("clip") == b.get("clip") and a["layout"] == b["layout"]
            and abs(a["src_in"] + duration(a) - b["src_in"]) < 0.15):
        return "cut", 0.0   # same shot continuing: no dissolve
    return "dissolve", DISSOLVE


def assemble(timeline, out):
    n = len(timeline)
    ins, fc = [], []
    for i in range(1, n + 1):
        ins += ["-i", os.path.join(TMP, f"seg{i:02d}.mp4")]
    for i in range(n):
        fc.append(f"[{i}:v]fps={FPS},setsar=1,settb=1/15360,setpts=PTS-STARTPTS[v{i}]")
    prev = "[v0]"
    for k in range(1, n):
        seg_a, start_b = timeline[k - 1][0], timeline[k][1]
        kind, dur = transition(seg_a, timeline[k][0])
        tag = f"[x{k}]"
        if kind == "cut":
            fc.append(f"{prev}[v{k}]concat=n=2:v=1:a=0,settb=1/15360{tag}")
        else:
            fc.append(f"{prev}[v{k}]xfade=transition=fade:duration={dur:.4f}:offset={start_b:.4f}{tag}")
        prev = tag
    fc.append(f"{prev}format=yuv420p[v]")
    for i, (seg, _, d) in enumerate(timeline):
        fc.append(f"[{i}:a]atrim=0:{d:.4f},asetpts=PTS-STARTPTS[a{i}]")
    fc.append("".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1[a]")
    run(["ffmpeg", "-y", *ins, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
         "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", "-t", str(TARGET), out])


def main():
    os.makedirs(TMP, exist_ok=True)
    jeff_still(W, H, os.path.join(OUT, "jeff_full.png"))
    jeff_still(W, H // 2, os.path.join(OUT, "jeff_half.png"), focus_y=0.40)
    fix_durations()
    for a, b in zip(SEGMENTS, SEGMENTS[1:]):
        a["_extra"] = transition(a, b)[1]
    timeline, t = [], 0.0
    for i, seg in enumerate(SEGMENTS, 1):
        render(seg, i)
        d = duration(seg)
        timeline.append((seg, t, d)); t += d
        print(f"seg {seg['id']:2d} {seg['layout']:5s} {d:5.2f}s  ends {t:5.2f}")
    clean = os.path.join(OUT, "astra_rough_cut_CLEAN.mp4")
    assemble(timeline, clean)
    ass, srt = captions(timeline)
    open(os.path.join(OUT, "captions.ass"), "w").write(ass)
    open(os.path.join(OUT, "captions.srt"), "w").write(srt)
    run(["ffmpeg", "-y", "-i", clean, "-vf", f"ass={os.path.join(OUT, 'captions.ass')}",
         "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
         "-c:a", "copy", "-t", str(TARGET), os.path.join(OUT, "astra_rough_cut_CAPTIONED.mp4")])
    json.dump([dict(id=s["id"], layout=s["layout"], clip=s.get("clip"), src_in=s.get("src_in"),
                    start=round(a, 2), dur=d, text=s["text"]) for s, a, d in timeline],
              open(os.path.join(OUT, "timeline.json"), "w"), indent=1)
    shutil.rmtree(TMP)
    print(f"total {t:.2f}s")


if __name__ == "__main__":
    main()
