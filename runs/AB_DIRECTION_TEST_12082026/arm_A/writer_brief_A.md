You are writing the teleprompter bible for Rossen Reports (host Jeff Rossen, a consumer-protection show for a 55+ audience): a test segment, not an airing show, written to F2 (Wednesday) house rules. One story, the grandparent "bail money" courier scam, with two cases in a locked order. No guest. No sponsor break. Stage: FINAL. About 350–550 spoken words in total. Every word of the bible is yours. I'm the director and fact-checker. I'll send notes in rounds, and you'll make every edit yourself.

## Read first, all of it

1. `/home/user/Rossen/CLAUDE.md`.
2. The skill: `/root/.claude/skills/synced/39224737-caf5-4782-aef7-26c8e748369d_63bc9648-3ffb-425f-9044-2ec29f778263/rossen-script-writer/SKILL.md` (call this folder SKILL_DIR), and every file it marks "every draft", plus `references/clip-contract.md`, `running-orders.md` and `docx-format.md`.
3. Voice. First read `SKILL_DIR/references/examples/voice-2026-team-bibles.md` (the team's own edited bibles across 2026: the register to match), then these for how Jeff actually talks, not for rules: `SKILL_DIR/references/producer-kit/rossen-voice.md` (all of it), and the aired livestream transcripts in `/root/.claude/skills/synced/39224737-caf5-4782-aef7-26c8e748369d_63bc9648-3ffb-425f-9044-2ec29f778263/rossen-pre-bible/references/transcripts/`: `Gh1ueu7ovlQ.txt`, `SjaMwcIQXyU.txt` and `xC5US2KqvhM.txt` (a door scam). Notice his reaction-first buttons, the repeated killer number, direct address, the objection he turns around, and short punches.
4. There is no separate outline for this test. The research packet stands in for it: its air order and clip windows are locked.
5. The research packet: `/home/user/Rossen/runs/AB_DIRECTION_TEST_12082026/research_packet.md`. Use only the facts in it. Where it lists a trap, the copy must avoid it. The clip transcripts it cites are in the run's `clips/` folder.

The producer's standing notes for this show, which override older guidance where they differ:
1. Explain how the scam works before the clip. No "so what happens next?" style runway questions.
2. Every case ends with SO WHAT DO YOU DO? plus one DON'T/NEVER rule. No final conclusion list and no "one trick you need to know" tease.
3. Lead into each clip with Jeff's feeling. Right after the clip, react to a specific detail it showed.
4. The open is a very quick tease that sells why it matters, then straight into the first story. No rundown of the whole show.
5. Stakes escalate case by case, and the framing says so out loud.
Her register from her own edits: more Jeff opinion and energy, shorter lines; "charged", not "not convicted"; few producer cues; `HIT LIKE AND SUBSCRIBE` and `JOIN THE CHAT` as two lines.

Do not open anything else in `/home/user/Rossen/runs/AB_DIRECTION_TEST_12082026/` beyond the packet and `clips/`, and don't open other runs' drafts.

## Write the whole bible, in this order

The title line from the packet; a quick super tease (the scam itself straight to camera, why it fools people, `YOU'RE GOING TO MEET` with the biggest number, no promise, no rundown of the cases, `HIT LIKE AND SUBSCRIBE` / `JOIN THE CHAT`); case 1 (its header, walkthrough, `IT JUST HAPPENED TO…` handoff only where the packet allows it, the feeling, clip 1, the re-entry reaction, one outcome line, `SO WHAT DO YOU DO?` plus one rule); a `[[PAGE BREAK]]`; case 2 the same way, opened with an escalation line that says out loud why it's worse; the written close in the 12/16 order (no total unless the packet supports one); `END OF SHOW`. JEFF PLEASE NOTE comments only where the skill calls for them, and two or three red open decisions from the packet.

## Then

- Save as `/home/user/Rossen/runs/AB_DIRECTION_TEST_12082026/arm_A/draft_v1.md`.
- Run `python3 SKILL_DIR/scripts/check_bible.py <draft> --day wednesday --stories 1 --stage final` and clear every ERROR. The length warning for a one-story band is expected for a test this short: note it, don't pad.
- Don't write a source log, don't build the .docx and don't run the review loop.
- Reply with the checker's error and warning counts and the warnings, your tease word count, total spoken words, and anything you couldn't confirm.
