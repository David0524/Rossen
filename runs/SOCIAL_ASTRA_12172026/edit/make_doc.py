#!/usr/bin/env python3
"""Regenerate the script and edit plan doc from out/timeline.json."""
import json, os, subprocess
import importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("b", os.path.join(HERE, "build_edit.py"))
b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
tl = json.load(open(os.path.join(HERE, "out", "timeline.json")))
segs = {s["id"]: s for s in b.SEGMENTS}
names = {"pw": "Passcode test", "cam": "Camera cover", "lie": "Lie detector"}
L = ["# Astra social video: script and edit plan\n",
     "Vertical 9:16 · **exactly 60.00 seconds** · Jeff holding the phone, selfie style · rough cut v3, 12/17/2026\n",
     "Files in `edit/out/`:",
     "- `astra_rough_cut_CAPTIONED.mp4`: the edit with captions burned in.",
     "- `astra_rough_cut_CLEAN.mp4`: the same edit with no captions.",
     "- `captions.srt` / `captions.ass`: caption files to import and re-time to Jeff's take.\n",
     "The still of Jeff is a **placeholder** for his selfie video (full frame, or the bottom half on split screens).\n",
     "## Structure",
     "- **Passcodes:** Jeff sets it up, cues the clip (\"Watch.\"), narrates the hand tracking, and calls the green reveal on the beat (\"And THERE it is… First guess.\"). Then the button and the tip, on camera: \"Just from watching a hand. So in public? Use FACE ID.\" The tracking shot runs straight into the reveal as one continuous shot.",
     "- **Covered webcam:** opens on a hard cut to Jeff with the objection line: \"Think covering your WEBCAM keeps you safe? Watch this.\"",
     "- **Stress reader:** opens on a hard cut to Jeff with the escalation line: \"But this next one's scarier. It reads YOU.\" Then the real sound and the slow-motion replay, and the button: \"Did you catch that? It's reading his face and voice for STRESS.\" On air we call it a stress reader, not a lie detector, so the viewer is someone being watched for fear and doubt, never someone suspected of lying.",
     "- **Close:** the scam payoff, the tip, and the share request.",
     "- **Transitions:** quick 0.2-second dissolves between clips and Jeff inside each example, and hard cuts between Jeff lines. No whoosh, wipes or tags.\n",
     "## The script\n"]
for n, d in enumerate(tl, 1):
    L.append(f"{n}. {d['text']}" if d["text"] else
             f"{n}. *(NAT SOUND, Senate hearing: KENNEDY \"You make a lot of money, do you?\" ALTMAN \"I make— no. I paid enough for health insurance. I have no equity in OpenAI.\" Then the tool's slow-motion replay of \"I make… no\" with its SELF-CORRECTION flag.)*")
L += ["\n**Notes for Jeff:**",
      "- **\"First guess\"** is true of the clip shown (video 1 of DesignArena's 5-video test). Other videos took more guesses, and one missed. Don't say it always gets it on the first try.",
      "- **The webcam test** is one person's post, not repeated by anyone else.",
      "- **Altman:** The tool is reading his stress, and it flagged him **correcting himself**. Don't call it a lie detector or say it caught him lying. The developer markets it that way, but nobody has shown it detects lies, and calling a real person a liar is a legal risk.",
      "- **Why stress matters:** A scammer doesn't care whether you're lying. He wants to see when you're scared or starting to doubt him, so he knows when to push.",
      "- **The scammer line** is a \"picture this.\" No scammer has been reported using it yet.\n",
      "## Edit plan (as cut)\n",
      "| Time | Layout | Picture (source, in point) | Jeff says | Into next |", "|---|---|---|---|---|"]
for i, d in enumerate(tl):
    m, s = divmod(d["start"], 60)
    pic = f"{names[d['clip']]} {d['src_in']:.1f}s" if d["clip"] else "Jeff"
    nxt = ""
    if i + 1 < len(tl):
        kind, _ = b.transition(segs[d["id"]], segs[tl[i + 1]["id"]])
        nxt = "hard cut (new example)" if (d["id"], tl[i + 1]["id"]) in b.BOUNDARIES else ("cut" if kind == "cut" else "0.2s dissolve")
    L.append(f"| {int(m)}:{s:05.2f} | {d['layout']} | {pic} | {d['text'] or '*(NAT sound)*'} | {nxt} |")
L.append("\n**For the editor:** Shoot Jeff, lay in his take, and slide the cuts to it. The green reveal at about 0:15 should land on \"THERE it is.\" Clip audio is muted everywhere except the Altman section. For clearance: get permission or a fair-use call on all three creators' clips, and note the camera-cover clip includes Rick Astley's music video unblurred. To rebuild the cut, run `python3 edit/build_edit.py`, then `python3 edit/make_doc.py`.")
md = os.path.join(HERE, "Astra Social Script and Edit Plan 12_17.md")
open(md, "w").write("\n".join(L) + "\n")
docx = md[:-3] + ".docx"
subprocess.run(["pandoc", md, "-o", docx], check=True)
import docx as D
d = D.Document(docx)
for st in d.styles:
    try: st.font.name = "Arial"
    except Exception: pass
d.save(docx)
