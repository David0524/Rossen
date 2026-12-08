# Results: A/B/C direction test (grandparent "bail money" courier scam)

Run 12/8/2026. An experiment, not a show. Read `blind/X.md`, `Y.md`, `Z.md` (or the `AB X/Y/Z.docx`) and `blind/JUDGE_REPORT.md` before `KEY.md` if you want to read blind.

## Setup

- **Subject:** grandparent "bail money" courier scam. Two cases, both with an arrest and a news-site clip transcribed with Whisper (lengths checked with ffprobe):
  - Seaford, Long Island (CBS New York, 2022): Jean, 73, hands the "bondsman" an envelope of paper towels.
  - Oklahoma City (FOX 25, Dec 4, 2026): a 74-year-old woman loses $25,000, a ride-share driver is sent to "pick up documents", and police run a counterfeit-cash sting.
- **One research packet** (`research_packet.md`) for all arms: facts with sources and limits, clips with windows and outcues, traps.
- **Arm A** (current method): a Sonnet writer, the standard brief (`arm_A/writer_brief_A.md`), then 2 director rounds of problem-plus-move notes.
- **Arm B** (beat-sheet method): a Sonnet writer, the same brief plus a 2,439-word line-by-line beat sheet (`arm_B/beat_sheet.md`, revised as `_v2` and `_v3`). Its job was to phrase rows, not add, drop or reorder them, and to flag disagreements. Then 2 rounds.
- **Arm C** (added mid-test; the request was relayed from the parent session and attributed to the producer): an **Opus** writer, arm A's brief verbatim (only the save path differs), then 2 rounds.
- No writer saw another's work. The judge was a fresh Opus agent that read only X/Y/Z, `rossen-voice.md` and the packet.

## Metrics

| | **A**: current method, Sonnet | **B**: beat sheet, Sonnet | **C**: current method, Opus |
|---|---|---|---|
| Blind label | X | Z | Y |
| **Judge score (35)** | **27** (3rd) | **28** (2nd) | **32** (1st) |
| Judge section wins (tease / case 1 / case 2 / close) | tease, close | — | case 1, case 2 |
| check_bible.py v1 (`--stories 1 --stage final`) | 0 err / 6 warn | 0 err / 7 warn (1 ERROR self-cleared) | 0 err / 5 warn |
| check_bible.py final (v3) | 0 / 5 | 0 / 5 | 0 / 5 |
| Director rounds | 2 | 2 | 2 |
| Director notes, round 1 + round 2 | 8 + 3 = **11** | 5 + 3 = 8 phrasing notes **plus 9 beat-sheet row fixes** = **17** | 7 + 2 = **9** |
| Writer tokens, first draft (harness) | 192,015 (Sonnet) | 211,039 (Sonnet) | 230,699 (**Opus**) |
| Writer tokens, at end (harness) | 206,990 | 231,710 | 251,748 |
| Writer time, first draft | 120 s | 212 s | 257 s |
| Writer time, rounds (as reported) | ~233 s cumulative | +51 s, +106 s | ~381 s cumulative |
| Director prep beyond the packet | brief only | brief + 2,439-word sheet, re-cut twice | brief only |
| My misses against the five notes, v1 | 4 (tease, generic feeling, escalation recap + factual slip, wrong-target rule) | 1 writer-caused (a DON'T read as a 2nd rule, which the sheet asked for) + 0 others | 4 (tease, two DON'Ts, generic feeling, recap opener) |
| My misses against the five notes, final | 0 | 0 | 0 |
| Other v1 misses (facts, register) | 3 | 3 writer-caused + **6 director-caused** (sheet) | 4–5 |
| Creative decisions the writer made on its own | essentially all: headers, which detail per line and its order, feelings, reactions, rules, escalation angle, tease concept, close | ~2 small content calls; it flagged 10 rows (6 were real sheet errors) | essentially all (same as A) |

Token figures are what the harness reported at each stop. They include the large shared reading list (skill + voice + transcripts, about 190k), so the writing itself is a small part. The harness wasn't consistent about cumulative vs. per-round counts, so the first-draft row is the clean comparison. Opus tokens cost several times what Sonnet tokens do, so arm C costs the most to write despite similar counts.

## What happened

1. **The beat sheet moved the errors from the writer to the director, and it didn't remove them.**
   - Arm B's writer followed the sheet faithfully, and the sheet carried nine mistakes I wrote into it:
     - an age in the tease;
     - a first name for a one-off subject;
     - two places on people;
     - a claim the packet doesn't support ("the lawyer sends the bondsman");
     - a guardrail line that read as a second rule;
     - a cue that split the clip runway;
     - a duplicate row;
     - "they called back for more" planted in five rows.
   - Arm A's writer, working from the same skill, avoided the first six on its own. The Sonnet writer caught all six as rule conflicts and flagged them. Because the sheet's constraint was "phrase as written", it shipped them in v1 anyway.
   - The method did deliver what it promised on structure: B's v1 had no recap opener, no runway question and no factual slip in the escalation. Those are the 12/23-type misses. It still had wording problems the sheet can't prevent: a garbled line, "I'm furious" twice and a stiff tease line. A's and C's v1 both had them.
2. **The 12/23 misses showed up again in the current method.**
   - A v1 had a confusing tease line said twice, an opener that recapped case 1, and a factual slip ("they don't even show up at your door").
   - C v1 had a recap opener, no tease header and a non-sequitur objection.
   - Problem-plus-move notes fixed all of them in one or two rounds, so the current method's misses cost notes, not quality.
3. **The judge's remaining complaints about A and B trace to direction, not writing.**
   - Their case 2 rule (only after the first loss): I specified it in B's sheet and suggested it in A's round 1 note.
   - A's "she called police first": my note.
   - B's "by the third call she'd gone to police": my sheet row; it's sourced to News 9, but not to the clip.
   - C got no such move from me, wrote its own rule, and the judge rated that rule the safest.
   - Heavier direction made the Opus director's own blind spots everyone's.
4. **Opus writing alone won on voice and escalation.**
   - It set up a ladder in case 1 that pays off in case 2.
   - It has the shortest lines (9.6 words), and its reactions name the clip details.
   - Its remaining misses: a tease header that reads ambiguously, and one line about the charged man that lacks "police say".
5. **Shared flaw (the brief's, not any writer's).** All three tease `YOU'RE GOING TO MEET` the Oklahoma City woman, who never appears on camera. Arm C flagged it; the packet should have.

## Recommendation

**Don't adopt the full line-by-line beat sheet (B) as the default.**
- It cost the most director effort: a 2,400-word sheet re-cut twice, and 17 notes, the most of any arm.
- Its quality gain over A was marginal (28 vs 27, within noise for one judge).
- It concentrates creative risk in the director: every sheet error goes straight to air unless the writer flags it, and the writer is told not to fix it.
- It did reliably prevent the structural 12/23 misses (recap openers, repeated lines, runway questions).

What the test points to instead, in order of evidence:

1. **Keep the writer free on wording and line selection, but lock a short "decisions" block in the brief.** These are the few choices where the 12/23 misses lived:
   - the tease concept, in one sentence;
   - each case's escalation reason, which must be new and never a recap;
   - each case's rule and what it protects against, tested on a first-time panicked target;
   - which clip detail each re-entry reacts to;
   - the bridge's job.

   That's about 10 lines, not 60 rows. It gets B's structural wins without B's error surface.
2. **Consider an Opus writer for the bible** (arm C) when the budget allows: best blind score, fewest notes, best voice. The cost is several times Sonnet's per token.
3. **Whatever the method, add to the director's checklist:**
   - "MEET" requires the person on camera;
   - a rule must work before the first loss;
   - every police account of a charged man keeps "police say".

Whether to change the skill is the producer's call. No skill files were edited.

## Files

- `research_packet.md`, `clips/`
- `arm_A/`: brief, drafts v1–v3, REVIEW_NOTES
- `arm_B/`: brief, beat sheets v1–v3, drafts v1–v3, REVIEW_NOTES
- `arm_C/`: brief, drafts v1–v3, REVIEW_NOTES
- `blind/`: X/Y/Z markdown and `AB X/Y/Z.docx`, the judge brief and `JUDGE_REPORT.md`
- `KEY.md`, `metrics_log.md`

---

## Arm D (added after the X/Y/Z round): decisions block + Opus writer + Sonnet line editor

The request was relayed from the parent session and attributed to the producer:
- Arm A's brief, plus a 12-point decisions block. It locked the tease concept, each case's escalation reason, the feelings at three points, the re-entry detail, the rule, and the jobs of the bridge and close, with no wording.
- A fresh Opus writer.
- A cold Sonnet line editor (flags only, no rewrites).
- Then director rounds.
- The packet copy added trap T9 ("meet" needs someone on camera).

Judged blind against C as P/Q (`blind_D/`, key in `KEY_D.md`) by a fresh Opus judge on the same 35-point scorecard.

| | **C** (Opus, current method) | **D** (decisions + Opus + line editor) |
|---|---|---|
| Blind label | P | Q |
| **Judge score (35)** | **31** | **25** |
| Sections won | tease, case 1, case 2 | close (narrowly) |
| Clean/disciplined, reactions/escalation, emotion | C wins all three | Q has the single best line ("HAH! FAKE CASH… FOR A FAKE EMERGENCY.") |
| Checker, final | 0 err / 5 warn | 0 err / 5 warn |
| Line-editor flags | — | 27 (about 20 fixed in full or part; 7 rejected with reasons, e.g. it flagged the required SO WHAT DO YOU DO? as a repeat) |
| Director notes | 7 + 2 = 9 | 5 (one round; no round 2 needed) |
| Opus writer tokens, v1 / end | 230,699 / 251,748 | 227,449 / 261,753 |
| Opus writer time, v1 | 257 s | 223 s (plus a rate-limit stop mid-revision) |
| Sonnet editor | — | 99,999 tokens, 93 s |
| Writer pushback on director decisions | — | 2 (both right: the tease's "at your door" isn't true of case 2; the skill vs. the packet on a case-date JEFF note) |

### Verdict

**No. The combination didn't beat C, and it lost on all three strengths it was meant to combine.** The C score repeated across two independent judges (32, then 31), so C's lead looks real. D's misses mostly trace back to the added layers, not the writer:

- **Feelings:** the locked "unease → delight" for case 1 produced "CHILLS" and then "I LOVE THIS ONE" on the same case.
- **Rule blocks:** the locked rule plus action lines ran long (two rule lines in case 1, four in case 2).
- **Tease:**
  - The editor's "no tease header" flag led to "THE FBI IS WARNING YOU", which is never paid off.
  - Its repeat flags pushed lines apart, and the tease grew to seven lines.
- **The broken case 2 bridge** ("BEFORE YOU'RE LIKE… / BUT…") came from my round 1 note asking to turn the objection, not cut it.
- **Strictness:** the editor's checklist (one idea per line, no repeat anywhere) is stricter than the house register, so it fragmented lines Jeff would say as one.

### Updated recommendation

**The best method in this test is the simplest:**
- the standard brief;
- a fresh Opus writer;
- two short rounds of problem-plus-move notes.

**Every extra direction layer cost quality:**
- the beat sheet (B);
- the decisions block (D);
- the line editor (D).

Each added layer let my own blind spots, or an over-strict checklist, into the copy. Keep the findings as director checklist items, not as pre-writing constraints:
- "meet" needs someone on camera;
- every rule must work before the first loss;
- "police say" on every account of a charged person;
- no recap openers.

Two judges and one story is a small sample, so treat this as a strong lean, not proof. No skill files were edited.
