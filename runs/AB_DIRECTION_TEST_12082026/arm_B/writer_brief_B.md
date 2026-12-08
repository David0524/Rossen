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

6. The director's beat sheet: `/home/user/Rossen/runs/AB_DIRECTION_TEST_12082026/arm_B/beat_sheet.md`. Read it last, after the voice prep.

Do not open anything else in `/home/user/Rossen/runs/AB_DIRECTION_TEST_12082026/` beyond the packet, `clips/` and `arm_B/beat_sheet.md`, and don't open other runs' drafts.

## Your job: phrase the beat sheet

The director has already made the creative decisions. The beat sheet has one row per teleprompter line, giving each line's function, the fact it carries, its feeling and energy, its rough length, its bold target and its constraints. Your job is the wording, in Jeff's voice:

- Write exactly one line per row, in the sheet's order. Don't add, drop, merge, split or reorder rows.
- Each line carries only its row's content. Hit the feeling, the length range and the bold target, and break none of the row's "Must not" constraints.
- Rows marked fixed or CUE are copied as specified (the house's standard strings from SKILL.md where the row says so).
- Put each JEFF note on the line its row names, as a `{{JEFF PLEASE NOTE: …}}` span.
- If you think a row is wrong (a fact, an order, a feeling that won't play, a constraint that conflicts with the skill), don't change it: phrase it as written, and flag it in your reply with the row number and why.
- The sheet has no sample wording on purpose. The words are yours, and they should sound like Jeff, not like the sheet.

## Then

- Save as `/home/user/Rossen/runs/AB_DIRECTION_TEST_12082026/arm_B/draft_v1.md`.
- Run `python3 SKILL_DIR/scripts/check_bible.py <draft> --day wednesday --stories 1 --stage final` and clear every ERROR. The length warning for a one-story band is expected for a test this short: note it, don't pad.
- Don't write a source log, don't build the .docx and don't run the review loop.
- Reply with any rows you flagged, the checker's error and warning counts and the warnings, your tease word count, total spoken words, and anything you couldn't confirm.
