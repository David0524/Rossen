# F2 Wed 12/23 -- Caught on Camera Credit Card Scams -- FINAL REVIEW

**What was reviewed:** the uploaded `F2_Wed_12-23_--_Caught_on_Camera_Credit_Card_Scams_1.docx`. It is a producer-edited revision of the 12/7 FINAL (branch `gifted-keller`, `runs/W_12232026/bible/`). So it was read as a revision: every change against the 12/7 file was checked for what it introduces (dimension 14).

**What the edit changed:** a new title line and tease. The case 4 verification cue, the clip 3 ICE cue, the clip 6 address-dip cue, the close-total fallback cue and the next-video cue are all gone. The chip demo and every "NOT CONVICTED" line are cut. The break moved from after case 5 to after case 3, and $11 became $10. There are about a dozen line rewrites.

**Stage:** FINAL. The clip manifest is locked: 8 numbered cues, each with an `OUT:` line and a red source line. `mechanical_pass.py --stage final` found 0 BLOCKERs. `check_bible.py --stage final` found no errors. `verify_format.py` found one format defect, on the title line.

**Source list supplied:** yes. I used the 12/7 run's research packet, source log and outline first, and re-searched everything the edit touched. YouTube is bot-walled from here (one probe, refused), so no clip was watched or re-transcribed. Clip facts rest on the writer's word-timed transcripts and the outlets' own pages.

**Fact-check coverage:** 49 claims plus 8 clip-source rows in the log. 25 were searched against primary or outlet pages this pass. 24 rest on the writer's clip transcripts or the 12/7 log (YouTube is walled here). Those are labeled PARTIALLY CONFIRMED or, for the case 4 items and the alerts rule, UNVERIFIED. None was skipped silently.

**Skill version:** this review used the account copy of the reviewer skill, which includes the 12/3 rulings. The repo copy on this branch is older: it still expects the closing protection list and raised a false BLOCKER for it.

## VERDICT: NOT READY (2 BLOCKERs, one decision clears both)

Both BLOCKERs trace to case 4 (Burger King). It was unverified in the 12/7 FINAL, and the edit removed the cue that said so. Verify case 4 or cut it, and the bible is READY WITH FIXES. The rest is one-line edits.

## Fastest path to READY

**Needs a decision (the BLOCKERs):**
1. **B1/B2: case 4.** Confirm the quote, the 496, the plea and the sentence against the court stream and the docket before Friday's taping. Also confirm the county: the stream is Judge John P. O'Donnell's channel, while the packet calls the docket Lake County. If you can't confirm them, cut case 4 and change the close to `-IN JUST ONE OF THESE CASES, POLICE FOUND 132 COPIED CARDS!!`.

**One-line edits:**
2. **W2:** `A STRANGER KNOCKS ON YOUR FOR YOUR DEBIT CARD!!` → `A STRANGER KNOCKS ON YOUR DOOR FOR YOUR DEBIT CARD!!`
3. **W12:** `-FOURTUNATELY SHE WAS CAUGHT BY POLICE.` → `-POLICE SAY HE PICKED HER OUT. SHE'S CHARGED.`
4. **W13:** case 6 JEFF note → `JEFF PLEASE NOTE: Police say this man (Scott Merovitch) identified the charged woman as the one at his door. She's charged in Harris County, not convicted. May 2025, reported July 2025; don't present it as new.`
5. **W3:** case 1 JEFF note: drop `The caller used Chase's name; Chase didn't call her, so don't imply it.` WPBF names no bank for this case.
6. **W1:** title line: `THESE NEW CARD SCAMS ARE TARGETING YOU RIGHT NOW… AND THEY WERE ALL CAUGHT ON CAMERA!!` → `THESE CARD SCAMS ARE TARGETING YOU RIGHT NOW… AND WE CAUGHT THEM ON CAMERA!!`
7. **W5:** `-THIS CREW WATCHES PEOPLE TYPE THEIR PIN…` → `-POLICE SAY THIS CREW WATCHES PEOPLE TYPE THEIR PIN…`
8. **W6:** `-THEN WHILE YOU'RE RETURNING TO YOUR CAR, A "NICE" MAN STEPS UP…` → `-THEN YOU WALK OUT. A "NICE" MAN STEPS UP…`. Also `…TELLS YOU TO KEEP IT SAFE.` → `…TELLS YOU TO PUT IT IN YOUR WALLET.`
9. **W7:** in both case 2 headers, replace `"YOU DROPPED THIS"` / `"HERE, YOU DROPPED THIS"` with `"YOU DROPPED A 20"`.
10. **W4:** `HER RENT MONEY WAS HIDDEN ON THE WOMAN DEPUTIES ARRESTED!!` → `DEPUTIES SAY HER RENT MONEY WAS HIDDEN ON THE WOMAN THEY ARRESTED!!`
11. **W8:** put `-SO WHAT DO YOU DO?` back above `-NEVER USE A READER THAT WOBBLES…`.
12. **W9:** `I LOVE SEEING THESE GUYS PLAY DUMB WHEN THEY'RE BUSTED!!! THE SKIMMER WAS STILL ON THE READER!!` → `"DON'T RUN… FACE THE CAR." AND THE SKIMMER WAS STILL ON THE READER!!`
13. **W14, W15:** cut `-IN UNDER 30 MINUTES.` and `-THESE ARE PROFESSIONALS WHO MOVE FAST!!!` (the clip says the time itself).
14. **W16:** add page breaks before `A SKIMMER HIDDEN AT SELF-CHECKOUT…` and before `A DRIVE-THRU WORKER CAN COPY YOUR CARD…`.
15. **W10, W11:** confirm that edit has the clip 3 ICE lower third covered and the clip 6 street-name dip. Otherwise, put both red cues back.
16. **NOTEs** at leisure: `IN TACT` → `INTACT`, the title line's format, `OUR LATEST INVESTIGATION`, the price and the sponsor-cue order.

## BLOCKERs

| # | Story / section | Issue | Confidence | Source | Scope |
|---|---|---|---|---|---|
| B1 | Case 4 / Burger King (clip 5 and the copy around it) | The quote `"ROUGHLY OVER A HUNDRED"`, `IT WAS 496!!`, `HE PLEADED GUILTY` and `MORE THAN SEVEN YEARS IN PRISON` all trace only to the v1 writer's notes on a court stream nobody has opened since. The 12/7 FINAL carried a red cue: confirm before taping or cut. The edit deleted that cue, and the copy is unchanged. This pass: web searches found no news, court or prosecutor page for the case. YouTube refused the stream. The stream's channel is **Judge John P. O'Donnell's** (YouTube oEmbed), but the packet logs the docket as **Lake County 26 CR 636**. I couldn't tie that judge's stream to Lake County, so confirm the county and docket too. These are load-bearing facts presented as fact about a named-company location and a real defendant. | UNVERIFIED | — searched (news, DOJ, court); none found | Crimes Apr–May 2022; plea Sep 2, 2026; sentence Nov 23, 2026 (all per v1 notes only) |
| B2 | Close | `-IN JUST TWO OF THESE CASES, INVESTIGATORS FOUND MORE THAN 600 CARD NUMBERS!!` is 496 (B1, unverified) + 132 (CVS, from the clip) = 628. The edit removed the red fallback cue. If B1 isn't confirmed, this total is wrong on air. | UNVERIFIED | 132: WPLG clip 6 (writer's transcript) | Card numbers, two cases; excludes Lowe's 73 transactions and the CVS 143 |

## WARNINGs

| # | Story / section | Issue | Confidence | Source | Scope |
|---|---|---|---|---|---|
| W1 | Title line / tease | `THESE NEW CARD SCAMS… THEY WERE ALL CAUGHT ON CAMERA!!`: the cases run from 2022 to 2026, and three JEFF notes tell Jeff "don't call it new." Two lines later the tease says `THEY'VE BEEN TARGETING PEOPLE LIKE YOU FOR TOO LONG`, which contradicts it (precision, dim. 9). `ALL CAUGHT ON CAMERA` overstates: case 4's footage is a courtroom, not the crime, and case 1's is the chase and arrest, not the doorstep. Drop `NEW` and `ALL`. | | | |
| W2 | Case 1 header | `A STRANGER KNOCKS ON YOUR FOR YOUR DEBIT CARD!!`: a word is missing (`DOOR`). It's the first header of the show, and Jeff reads it cold. | | | |
| W3 | Case 1 JEFF note | The note says "The caller used Chase's name." WPBF's article names no bank for this case. Its Chase reference is a headline about a separate Palm Beach County case. If the name isn't in clip 1's audio, the note plants a wrong bank in Jeff's head. Drop the Chase sentence and keep "Charged, not convicted… recovered, not returned." | UNVERIFIED | — WPBF's article (Aug 19, 2026) was checked and names no bank for this case; the clip audio couldn't be checked | Martin County case |
| W4 | Case 1 post-clip header | `HER RENT MONEY WAS HIDDEN ON THE WOMAN DEPUTIES ARRESTED!!` states the sheriff's claim about an accused woman as fact, in the header. The next line attributes it, but the header is what goes on the prompter as a headline. Carried from the 12/7 loop, still open. | CONFIRMED (as the sheriff's statement) | [WPBF, Aug 19, 2026](https://www.wpbf.com/article/florida-martin-county-fraud-scam-elderly-cash/73475542) | Sheriff: "this was her rent money"; $3,180 "recovered from inside her person in the jail" |
| W5 | Case 2 walkthrough | `-THIS CREW WATCHES PEOPLE TYPE THEIR PIN IN CHECKOUT LINES.`: the edit dropped `POLICE SAY`. It's the detective's description of an accused crew's method, now stated as fact. The case 2 JEFF note itself says it's police's description. | CONFIRMED (as police's description) | [CBS News Miami, Jun 19, 2025](https://www.cbsnews.com/miami/news/man-arrested-good-samaritan-scam-targeting-older-adults-florida/) | Det. Gio Milicchio, Delray Beach PD |
| W6 | Case 2 walkthrough | Walkthrough lines don't match the clip (14.5). `WHILE YOU'RE RETURNING TO YOUR CAR`: the source has him following her out of the Whole Foods, with no car. `TELLS YOU TO KEEP IT SAFE`: he told her to *put it in her wallet*, and that's the instruction that makes her open it. The first line is also 17 words (mechanical pass). | PARTIALLY CONFIRMED | CBS News Miami, same | Jan 2025 incident |
| W7 | Case 2 headers | `A STRANGER SAYS "YOU DROPPED THIS"…` and `…STARTS WITH ONE "HERE, YOU DROPPED THIS"!!` put quote marks on words nobody said. His words were "hey, you dropped a 20," and the walkthrough itself says `"MA'AM, YOU DROPPED A 20."` | CONTRADICTED (as a quote) | CBS News Miami, same | |
| W8 | Case 3 | The case ends without `SO WHAT DO YOU DO?`, which the edit removed. Every other case has it (check_bible counts 5 of 6). 12/16 rule. | | | |
| W9 | Case 3 post-clip 4 header | `I LOVE SEEING THESE GUYS PLAY DUMB WHEN THEY'RE BUSTED!!!`: "play dumb" isn't in clip 4's transcript ("Don't run… Okay. Face the car… deputies do catch up"), so it's a new descriptor with no source (14.3). It's a generic reaction (12/16), "busted" presumes guilt of a charged man, and it's 19 words (mechanical pass). The 12/7 line reacted to the clip's own words. | UNVERIFIED | — writer's clip 4 transcript has no such moment | |
| W10 | Clip 3 | The red cue for FOX 13's lower third ("SKIMMER SUSPECT RELEASED INTO ICE CUSTODY", the whole window) was removed. The packet bars ICE on air. If edit hasn't covered it, the cue goes back. | CONFIRMED (the title says ICE custody) | YouTube title, ZLAonzAJ2tc | |
| W11 | Clip 6 | The dip cue for the spoken street name ("NORTHEAST 185TH STREET", the end of window 1) was removed. Under the 12/16 rule, a spoken address with no `EDIT - DIP AUDIO` cue is a WARNING. It's a street with no house number, likely the CVS, so this is the producer's call, but make it on purpose. | PARTIALLY CONFIRMED | outline outcue; time not re-checked | |
| W12 | Case 6 | `-FOURTUNATELY SHE WAS CAUGHT BY POLICE.` states guilt. She's charged, not convicted, and the edit cut both "accused, not convicted" lines. The source supports an attributed version: police say this man identified her as the woman at his door. | CONFIRMED (charge and ID, as police say) | [FOX 26, Feb 27, 2026](https://www.fox26houston.com/news/woman-accused-posing-wells-fargo-employee-scam-2-houston-customers-out-thousands) | Harris County charges; similar allegations in Brazoria County |
| W13 | Case 6 JEFF note | **The note is now wrong.** "Nothing ties the charged woman to the woman at this man's door; never say she's the one." FOX 26 (Jul 1, 2025) names the doorbell victim as Scott Merovitch. FOX 26 (Feb 27, 2026) reports that Merovitch lost about $20,669, that "Police say Merovitch and Schoolcraft were able to identify her as the woman who came to their homes," and that Wells Fargo returned their money. Jeff would read a note that contradicts the copy right next to it. Rewrite the note (fastest path #4). | CONTRADICTED | [FOX 26, Jul 1, 2025](https://www.fox26houston.com/news/wells-fargo-bank-scheme-another-victim-comes-forward-has-video-one-alleged-fraudsters); FOX 26, Feb 27, 2026 | Police's identification; not a conviction |
| W14 | Case 6 post-clip 7 | `-IN UNDER 30 MINUTES.`: clip 7's outcue says "in less than 30 minutes," but FOX 26's own article on the same victim says "within an hour and a half." The same outlet gives two versions. Let the clip carry its claim and cut the black-copy line. That also clears the mechanical stat-heavy flag on this header. | PARTIALLY CONFIRMED | FOX 26, Jul 1, 2025 vs clip 7 outcue | ATMs and stores within a couple of miles of his home, May 16, 2025 |
| W15 | Case 6 post-clip 7 | `-THESE ARE PROFESSIONALS WHO MOVE FAST!!!` is a new descriptor, added in the edit, with no source (14.3). Cut it, or say `THEY MOVE FAST.` | | | |
| W16 | Layout | Two page breaks are missing between cases: after `-SAY THANKS… AND KEEP WALKING.` (case 2 → case 3), and after `(((OMNIWATCH SPOT)))` (break → case 4). The other cases have them. | | | |

## NOTEs

| # | Story / section | Issue | Confidence | Source | Scope |
|---|---|---|---|---|---|
| N1 | All clips | No clip was watched. YouTube refused one probe from this container. Clip facts come from the writer's word-timed transcripts and the outlets' pages. The titles and channels of all 8 links were confirmed with YouTube oEmbed. | | | |
| N2 | Break | `ABOUT 10 BUCKS` (the edit changed it from 11). NordVPN's Oct 2025 release gives a US average of $11.51. NordVPN's research page, per search, says typically "around $10 to $12" (the page itself returned 403 here). "About 10" is defensible at the bottom of that range. "About 11" matches the cited average. Your call. | PARTIALLY CONFIRMED | NordVPN press release (writer's log; 403 this pass) | Dark-web listings metadata, May 2025, US cards |
| N3 | Break | `(((SPONSOR TEASE - KILL BANNERS)))` now sits before `SO YOUR NUMBER COULD BE OUT THERE…` and `…CHECK THIS OUT!`. The 12/16 order puts it after them. Confirm the banner timing is intended. | | | |
| N4 | Case 6 | The chip demo was cut, so the trick is now told, not shown (dim. 9, note 10). That's your call. `POLICE SAY THEY CUT AROUND THE CHIP` has a vague "THEY". | | | |
| N5 | Copy errors | `IN TACT` → `INTACT`; `FOURTUNATELY` (rewritten by W12); `IT SHOULD BE SAFE RIGHT?` → `SAFE, RIGHT?`; `FRONT DOOR?!!!` | | | |
| N6 | Title line format | The title line is Heading 2, 18pt, single-spaced (verify_format p2). House headers are 23pt bold at 1.15. | | | |
| N7 | Case 3 | `-DEPUTIES SAY HE'S BELIEVED TO BE PART OF A NATIONWIDE CRIMINAL ENTERPRISE.` repeats clip 4's outcue word for word right after it (12/16: one outcome line). Safe to cut. | | | |
| N8 | Close | `CHECK OUT OUR LATEST INVESTIGATION…`: the end screen is the 9/2 tap-to-pay video (title and channel confirmed), so by 12/23 it's likely not the latest. The confirm-next-video cue was removed. Say `CHECK OUT OUR INVESTIGATION…`, or name a newer video. | CONFIRMED (video exists) | YouTube oEmbed, jmUfTCWWDVM | |
| N9 | Rules | Three rules have no issuing body's page: alerts/lock/call the number on the back, watch that it's run once, and don't open your wallet. Carried from 12/7. | | | |
| N10 | Accused status | Delray (Jan 2025), Lowe's, CVS and Martin County charges weren't re-checked for later outcomes. The JEFF notes say "charged, not convicted." | | | |
| N11 | Old cases | `IT JUST HAPPENED` is used on Delray (Jan 2025) and Houston (May 2025). This is the house handoff, and the dates live in JEFF notes. Carried. | | | |
| N12 | Shape | 8 clips against the Wednesday band of 1–6 (the outline locked them). Clip 4 has a 2-line runway, which is intentional. | | | |
| N13 | Mechanical stat-heavy, line 49 | `-DEPUTIES SAY THEY RECOVERED THE EXACT $3,180.` was flagged. It's one number, right after the clip that says it, so I'd keep it. | | | |
