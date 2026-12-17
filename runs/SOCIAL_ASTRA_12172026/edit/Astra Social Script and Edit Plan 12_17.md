# Astra social video: script and edit plan

Vertical 9:16 · **exactly 60.00 seconds** · Jeff holding the phone, selfie style · rough cut v2, 12/17/2026

Files in `edit/out/`:
- `astra_rough_cut_CAPTIONED.mp4`: the edit with captions burned in.
- `astra_rough_cut_CLEAN.mp4`: the same edit with no captions.
- `captions.srt` / `captions.ass`: caption files to import and re-time to Jeff's take.

Every blue dot screen with the Rossen logo is a **placeholder for Jeff**.

## Producer calls (12/17)
- **Pace:** Jeff reads at about 180 words a minute.
- **Length:** the cut runs exactly 60 seconds.
- **4/5 card:** cut.
- **Rick Astley panel:** shown, not blurred.
- **No counting or teasers:** no "number three" lines.
- **"ChatGPT's new model,"** not "OpenAI's new Astra."
- **Altman audio:** plays longer, through the slow-motion replay.
- **Transitions:** smooth, with each example clearly set off by a bridge line. No whoosh, no wipe, no topic tags.

## How the three examples connect
Each example opens on a **hard cut to full-frame Jeff** with a bridge line that names what's coming. A short held beat closes the example before it. Inside each example, the moves between clips and Jeff are quick 0.2-second dissolves.
1. **Passcodes:** opens cold on the command hook.
2. **Covered webcam:** "Think covering your WEBCAM keeps you safe? Watch this." (Jeff's habit of heading off an objection.)
3. **Lie detector:** "But this next one's scarier. It reads YOU." (His escalation move, and it tells viewers what they're about to watch before the real sound plays.) The post-clip button: "Did you catch that?"

## The script

1. Do NOT unlock your phone on camera until you see this.
2. It guessed passcodes... without SEEING the screen.
3. This is ChatGPT's new model. It watches AND listens.
4. Testers hid the screen. Watch this.
5. In public? Use FACE ID.
6. Think covering your WEBCAM keeps you safe? Watch this.
7. He taped paper over his camera. It STILL figured out what he was watching. From the GLOW.
8. But this next one's scarier. It reads YOU.
9. *(NAT SOUND, Senate hearing: KENNEDY "You make a lot of money, do you?" ALTMAN "I make— no. I paid enough for health insurance. I have no equity in OpenAI." Then the tool's slow-motion replay of "I make… no" with its SELF-CORRECTION flag.)*
10. Did you catch that? A developer built a LIE DETECTOR with it. Every pause. Every change in your voice.
11. Now picture a SCAMMER using that on a video call, watching for the second you doubt them.
12. So never type a password on camera. And if a caller pushes when you hesitate? HANG UP.
13. Send this to someone who FaceTimes every day.

**Notes for Jeff:**
- **Altman:** The tool flagged him **correcting himself**. Don't say it caught him lying. Nobody has shown it can detect lies, and calling a real person a liar is a legal risk.
- **The passcode test** is one tester's small test (5 videos, DesignArena).
- **The webcam test** is one person's post, not repeated by anyone else.
- **The scammer line** is a "picture this." No scammer has been reported using it yet.

## Edit plan (as cut)

| Time | Layout | Picture (source, in point) | Jeff says | Into next |
|---|---|---|---|---|
| 0:00.00 | SPLIT | Passcode test 1.6s | Do NOT unlock your phone on camera until you see this. | 0.2s dissolve |
| 0:04.33 | SPLIT | Passcode test 10.6s | It guessed passcodes... without SEEING the screen. | 0.2s dissolve |
| 0:07.00 | JEFF | Jeff | This is ChatGPT's new model. It watches AND listens. | 0.2s dissolve |
| 0:10.33 | CLIP | Passcode test 22.6s | Testers hid the screen. Watch this. | 0.2s dissolve |
| 0:13.60 | JEFF | Jeff | In public? Use FACE ID. | hard cut (new example) |
| 0:15.87 | JEFF | Jeff | Think covering your WEBCAM keeps you safe? Watch this. | 0.2s dissolve |
| 0:19.20 | SPLIT | Camera cover 2.5s | He taped paper over his camera. It STILL figured out what he was watching. From the GLOW. | hard cut (new example) |
| 0:26.00 | JEFF | Jeff | But this next one's scarier. It reads YOU. | 0.2s dissolve |
| 0:29.20 | CLIP | Lie detector 4.4s | *(NAT sound)* | 0.2s dissolve |
| 0:37.00 | CLIP | Lie detector 12.2s | Did you catch that? A developer built a LIE DETECTOR with it. Every pause. Every change in your voice. | 0.2s dissolve |
| 0:43.97 | SPLIT | Lie detector 21.5s | Now picture a SCAMMER using that on a video call, watching for the second you doubt them. | 0.2s dissolve |
| 0:50.30 | JEFF | Jeff | So never type a password on camera. And if a caller pushes when you hesitate? HANG UP. | cut |
| 0:56.30 | JEFF | Jeff | Send this to someone who FaceTimes every day. |  |

**For the editor:** Shoot Jeff, lay in his take, and slide the cuts to it. Clip audio is muted everywhere except the Altman section. For clearance: get permission or a fair-use call on all three creators' clips, and note the camera-cover clip includes Rick Astley's music video unblurred. To rebuild the cut, run `python3 edit/build_edit.py`.
