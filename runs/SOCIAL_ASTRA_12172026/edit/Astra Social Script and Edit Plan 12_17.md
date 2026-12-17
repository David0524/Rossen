# Astra social video: script and edit plan

Vertical 9:16 · **exactly 60.00 seconds** · Jeff holding the phone, selfie style · rough cut v3, 12/17/2026

Files in `edit/out/`:
- `astra_rough_cut_CAPTIONED.mp4`: the edit with captions burned in.
- `astra_rough_cut_CLEAN.mp4`: the same edit with no captions.
- `captions.srt` / `captions.ass`: caption files to import and re-time to Jeff's take.

The still of Jeff is a **placeholder** for his selfie video (full frame, or the bottom half on split screens).

## Structure
- **Passcodes:** Jeff sets it up, cues the clip ("Watch."), narrates the hand tracking, and calls the green reveal on the beat ("And THERE it is… First guess."). Then the button and the tip, on camera: "Just from watching a hand. So in public? Use FACE ID." The tracking shot runs straight into the reveal as one continuous shot.
- **Covered webcam:** opens on a hard cut to Jeff with the objection line: "Think covering your WEBCAM keeps you safe? Watch this."
- **Stress reader:** opens on a hard cut to Jeff with the escalation line: "But this next one's scarier. It reads YOU." Then the real sound and the slow-motion replay, and the button: "Did you catch that? It's reading his face and voice for STRESS." On air we call it a stress reader, not a lie detector, so the viewer is someone being watched for fear and doubt, never someone suspected of lying.
- **Close:** the scam payoff, the tip, and the share request.
- **Transitions:** quick 0.2-second dissolves between clips and Jeff inside each example, and hard cuts between Jeff lines. No whoosh, wipes or tags.

## The script

1. Do NOT unlock your phone on camera until you see this.
2. This is ChatGPT's new model. It watches AND listens.
3. Testers hid the screen and filmed people unlocking phones.
4. Watch. It tracks the hand... every single tap...
5. And THERE it is. It cracked the code. First guess.
6. Just from watching a hand. So in public? Use FACE ID.
7. Think covering your WEBCAM keeps you safe? Watch this.
8. He taped paper over his camera. It STILL figured out what he was watching. From the GLOW.
9. But this next one's scarier. It reads YOU.
10. *(NAT SOUND, Senate hearing: KENNEDY "You make a lot of money, do you?" ALTMAN "I make— no. I paid enough for health insurance. I have no equity in OpenAI." Then the tool's slow-motion replay of "I make… no" with its SELF-CORRECTION flag.)*
11. Did you catch that? It's reading his face and voice for STRESS.
12. Now picture a SCAMMER reading YOU like that on a video call.
13. If a caller pushes the second you hesitate? HANG UP.
14. Send this to someone who FaceTimes every day.

**Notes for Jeff:**
- **"First guess"** is true of the clip shown (video 1 of DesignArena's 5-video test). Other videos took more guesses, and one missed. Don't say it always gets it on the first try.
- **The webcam test** is one person's post, not repeated by anyone else.
- **Altman:** The tool is reading his stress, and it flagged him **correcting himself**. Don't call it a lie detector or say it caught him lying. The developer markets it that way, but nobody has shown it detects lies, and calling a real person a liar is a legal risk.
- **Why stress matters:** A scammer doesn't care whether you're lying. He wants to see when you're scared or starting to doubt him, so he knows when to push.
- **The scammer line** is a "picture this." No scammer has been reported using it yet.

## Edit plan (as cut)

| Time | Layout | Picture (source, in point) | Jeff says | Into next |
|---|---|---|---|---|
| 0:00.00 | JEFF | Jeff | Do NOT unlock your phone on camera until you see this. | cut |
| 0:04.00 | JEFF | Jeff | This is ChatGPT's new model. It watches AND listens. | 0.2s dissolve |
| 0:07.33 | SPLIT | Passcode test 10.6s | Testers hid the screen and filmed people unlocking phones. | 0.2s dissolve |
| 0:10.67 | CLIP | Passcode test 0.0s | Watch. It tracks the hand... every single tap... | cut |
| 0:14.60 | CLIP | Passcode test 3.9s | And THERE it is. It cracked the code. First guess. | 0.2s dissolve |
| 0:18.27 | JEFF | Jeff | Just from watching a hand. So in public? Use FACE ID. | hard cut (new example) |
| 0:22.53 | JEFF | Jeff | Think covering your WEBCAM keeps you safe? Watch this. | 0.2s dissolve |
| 0:25.87 | SPLIT | Camera cover 2.5s | He taped paper over his camera. It STILL figured out what he was watching. From the GLOW. | hard cut (new example) |
| 0:32.47 | JEFF | Jeff | But this next one's scarier. It reads YOU. | 0.2s dissolve |
| 0:35.67 | CLIP | Lie detector 4.4s | *(NAT sound)* | cut |
| 0:43.47 | CLIP | Lie detector 12.2s | Did you catch that? It's reading his face and voice for STRESS. | 0.2s dissolve |
| 0:48.10 | SPLIT | Lie detector 21.5s | Now picture a SCAMMER reading YOU like that on a video call. | 0.2s dissolve |
| 0:52.73 | JEFF | Jeff | If a caller pushes the second you hesitate? HANG UP. | cut |
| 0:56.40 | JEFF | Jeff | Send this to someone who FaceTimes every day. |  |

**For the editor:** Shoot Jeff, lay in his take, and slide the cuts to it. The green reveal at about 0:15 should land on "THERE it is." Clip audio is muted everywhere except the Altman section. For clearance: get permission or a fair-use call on all three creators' clips, and note the camera-cover clip includes Rick Astley's music video unblurred. To rebuild the cut, run `python3 edit/build_edit.py`, then `python3 edit/make_doc.py`.
