You are writing the teleprompter bible for Rossen Reports (host Jeff Rossen, a consumer-protection show for a 55+ audience): a test segment, not an airing show, written to F2 (Wednesday) house rules. One story, the grandparent "bail money" courier scam, with two cases in a locked order. No guest. No sponsor break. Stage: FINAL. About 350–550 spoken words in total. Every word of the bible is yours. I'm the director and fact-checker. I'll send notes in rounds, and you'll make every edit yourself.

## Read first, all of it

1. `/home/user/Rossen/CLAUDE.md`.
2. The skill: `/root/.claude/skills/synced/39224737-caf5-4782-aef7-26c8e748369d_63bc9648-3ffb-425f-9044-2ec29f778263/rossen-script-writer/SKILL.md` (call this folder SKILL_DIR), and every file it marks "every draft", plus `references/clip-contract.md`, `running-orders.md` and `docx-format.md`.
3. Voice. First read `SKILL_DIR/references/examples/voice-2026-team-bibles.md` (the team's own edited bibles across 2026: the register to match), then these for how Jeff actually talks, not for rules: `SKILL_DIR/references/producer-kit/rossen-voice.md` (all of it), and the aired livestream transcripts in `/root/.claude/skills/synced/39224737-caf5-4782-aef7-26c8e748369d_63bc9648-3ffb-425f-9044-2ec29f778263/rossen-pre-bible/references/transcripts/`: `Gh1ueu7ovlQ.txt`, `SjaMwcIQXyU.txt` and `xC5US2KqvhM.txt` (a door scam). Notice his reaction-first buttons, the repeated killer number, direct address, the objection he turns around, and short punches.
4. There is no separate outline for this test. The research packet stands in for it: its air order and clip windows are locked.
5. The research packet: `/home/user/Rossen/runs/AB_DIRECTION_TEST_12082026/arm_D/research_packet_D.md`. Use only the facts in it. Where it lists a trap, the copy must avoid it. The clip transcripts it cites are in the run's `clips/` folder.

The producer's standing notes for this show, which override older guidance where they differ:
1. Explain how the scam works before the clip. No "so what happens next?" style runway questions.
2. Every case ends with SO WHAT DO YOU DO? plus one DON'T/NEVER rule. No final conclusion list and no "one trick you need to know" tease.
3. Lead into each clip with Jeff's feeling. Right after the clip, react to a specific detail it showed.
4. The open is a very quick tease that sells why it matters, then straight into the first story. No rundown of the whole show.
5. Stakes escalate case by case, and the framing says so out loud.
Her register from her own edits: more Jeff opinion and energy, shorter lines; "charged", not "not convicted"; few producer cues; `HIT LIKE AND SUBSCRIBE` and `JOIN THE CHAT` as two lines.

Do not open anything else in `/home/user/Rossen/runs/AB_DIRECTION_TEST_12082026/` beyond `arm_D/` and `clips/`, and don't open other runs' drafts.

## Write the whole bible, in this order

The title line from the packet; a quick super tease (the scam itself straight to camera, why it fools people, `YOU'RE GOING TO MEET` with the biggest number, no promise, no rundown of the cases, `HIT LIKE AND SUBSCRIBE` / `JOIN THE CHAT`); case 1 (its header, walkthrough, `IT JUST HAPPENED TO…` handoff only where the packet allows it, the feeling, clip 1, the re-entry reaction, one outcome line, `SO WHAT DO YOU DO?` plus one rule); a `[[PAGE BREAK]]`; case 2 the same way, opened with an escalation line that says out loud why it's worse; the written close in the 12/16 order (no total unless the packet supports one); `END OF SHOW`. JEFF PLEASE NOTE comments only where the skill calls for them, and two or three red open decisions from the packet.

## Then

- Save as `/home/user/Rossen/runs/AB_DIRECTION_TEST_12082026/arm_D/draft_v1.md`.
- Run `python3 SKILL_DIR/scripts/check_bible.py <draft> --day wednesday --stories 1 --stage final` and clear every ERROR. The length warning for a one-story band is expected for a test this short: note it, don't pad.
- Don't write a source log, don't build the .docx and don't run the review loop.
- Reply with the checker's error and warning counts and the warnings, your tease word count, total spoken words, and anything you couldn't confirm.

## Locked decisions (the director's; facts and moves only, no wording)

You have full freedom on wording and on which lines you write. These choices are fixed. If one is wrong, push back in your reply with a reason; don't silently change it.

1. **Tease concept:** a family emergency on the phone turns into a stranger at your door for the cash. The person the viewer is going to meet is the 73-year-old grandmother from case 1, who is on camera; introduce her by the call she got, never by what she did with it. In the tease she carries no age, name or place (SKILL.md). The $25,000 rides as a number, attached to no one the viewer will "meet" (T9).
2. **Case 1, escalation:** the baseline. The scam leaves the phone and comes to your front door in person. Set up out loud that it gets worse from here, without previewing case 2.
3. **Case 1, feelings:** going in, unease; into the clip, delight; on re-entry, triumph.
4. **Case 1, re-entry detail:** the envelope stuffed with paper towels (S7).
5. **Case 1, rule:** NEVER hand cash at your door to anyone collecting "bail" for family. It works at the handoff, before any money leaves. Its action line is police: call them before any meeting (S10). The police caveat that she had officers there is a plain warning, not a second DON'T/NEVER, and never "she called police first".
6. **Case 2, escalation:** new and worse because the money is really gone ($25,000), the caller never shows his face (a ride-share driver told it's "documents" does the pickup), and he keeps calling back for more. No recap of case 1.
7. **Case 2, feelings:** going in, outrage; into the clip, disgust (her fear for her own daughter used as the lever); on re-entry, contempt.
8. **Case 2, re-entry detail:** police say he realized the cash was counterfeit and tried to throw it away (O8). Keep "police say".
9. **Case 2, rule:** DON'T hand over or withdraw a dollar for a caller's emergency until you've hung up and reached that family member yourself on a number you already have (G3). It protects the first-time, panicked target before the first payment, not only after a loss.
10. **The bridge's job:** the case 2 escalation line does the bridging. It ranks case 2 above case 1 using case 2's own reason. No callback, no "remember".
11. **The close's job:** the 12/16 order. The guard-up line names the disguise (the "lawyer" calling about family). No total. The share line goes to friends and family who'd pick up that call (no "parents"). Next video: the phone-company scams investigation, with the CONFIRM NEXT VIDEO cue.
12. **Cues and notes:** two red open decisions (CONFIRM NEXT VIDEO; the 2022 Seaford swap, under the case 1 header). At most one JEFF note per case.
