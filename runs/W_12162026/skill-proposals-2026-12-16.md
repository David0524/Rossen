# Skill proposals from the 12/16 and AI sob stories reviews

Sources: everything in the 12/3 chat:
- the 12/16 F2 phone-company bible, draft (`_1`) against the team's FINAL;
- the two AI sob stories bibles (the file labeled 12-2 is the newer one);
- the producer's corrections to how I reported the comparisons.

Each proposal was checked against the **account copy** of the skills
(`/root/.claude/skills/synced/…`), not the repo copy. The account copy is ahead of the repo: it
has Jeff's 11/04 and 11/11 notes, `templates/`, and three more worked examples. Approved edits
have to be made on the account copy's text: three-way merge, then `.skill` packages.

**Nothing below has been applied.** Part A is new rules that don't contradict anything. Part B
is where the 12/16 FINAL breaks a current rule and needs your decision. Parts C to F cover the
tools, the other skills, and how I report comparisons.

---

## A. New rules for rossen-script-writer (no conflict)

### A1. A walkthrough before every case, not just one per story
- **Now (11/11):** "One 'here's how it works' run. Early, second person, step by step."
- **12/16 FINAL:** every one of the seven cases opens with its own 4 to 8 line second-person
  walkthrough of *that case's twist*, ending on the "wrong phone, ship it back" turn. Then
  `-IT JUST HAPPENED TO THIS [MAN/WOMAN].` hands off to the clip. That handoff appears 5 times.
- **Rule:** In a multi-case scam show, each case that adds a new twist gets a short
  walkthrough of that twist, in second person and present tense, before the person is
  introduced. Then the handoff `IT JUST HAPPENED TO THIS [MAN/WOMAN/MOM AND HER HUSBAND].`
- **Clarify against 11/04 note 1** ("a how-to or walkthrough waits for the payoff"): that note
  covers the *protection method*. Walking through how the scam works is the "genius of the
  scam" beat, and it belongs before the clip.

### A2. The runway teaches the trick and the clip proves it
- The draft ended runways on a question: `SO WHAT HAPPENS AFTER HE SHOWS THEM?`, `WHAT DID
  THAT ONE CODE COST HER?`, `SO WHAT DID THEY DO WITH THAT LICENSE?`. The FINAL removed most of
  these and explained the danger instead: `-THAT CODE IS THE KEY TO YOUR ACCOUNT. NOW THEY CAN
  SIGN IN AS YOU.` / `-AND ADD NEW LINES TO YOUR BILL.`
- **Rule:** Hold back the *outcome* (the bill, the denial), never the *mechanism*. The feeling
  tag stays (`THIS WILL MAKE YOU ANGRY`, `THIS IS CREEPY`). A new tag worth keeping: `WATCH HOW
  IT UNFOLDS… SO YOU KNOW IT WHILE IT'S HAPPENING TO YOU.`
- **Corollary:** trim any part of the clip that the walkthrough now repeats. Clip 5 went from
  65s to 42s, clip 4's in point moved from 1:48 to 1:59, and clip 2 lost its opening. This
  follows 11/04 note 3: the copy never re-proves the same point.

### A3. Jeff's feeling goes before the story, not after the clip
- **Added before stories:** `THIS ONE MAY BE EVEN SCARIER.` / `THIS ONE MIGHT MAKE ME THE MOST
  ANGRY.` / `IT GETS EVEN WORSE.` / `HERE'S HOW FAR THEY'LL TAKE IT.` / `AND WE'RE JUST GETTING
  STARTED.`
- **Cut after clips:** `I HATE THIS ONE.` / `AND THAT'S WHAT GETS ME.` / `I HATE THIS.` /
  `THIS MAKES ME ANGRY!!`
- **Rule:** Rank the stories out loud as an escalation (this extends 11/11 note 4, "amp up
  between videos"). After a clip, react to the specific fact (`"NOT AFFILIATED"… WITH YOUR OWN
  PHONE COMPANY'S STORE? COME ON.`), never with a general "I hate this."

### A4. Every case ends on `SO WHAT DO YOU DO?` and one rule
- The FINAL uses it 7 times, once per case. Each rule is worded as a "don't" or "never": `DON'T
  SHIP IT…`, `NEVER READ A CODE TO ANYONE WHO CALLED YOU. NOBODY.`, `HANG UP ON ANY DEAL THAT
  "HAS TO BE DONE HERE."`, `DON'T ORDER A "REPLACEMENT" FOR A CALLER…`
- **Rule:** This is the standard form of Ryan's note 6 takeaway. The `RED FLAG` label wasn't
  used at all.

### A5. After a clip: one outcome line, one company line, nothing else
- **Cut:** `$3.5 BILLION REPORTED LOST`, `STILL WORKING WITH HIM ON THAT BILL`, `STILL ON THE HOOK
  FOR MORE THAN $4,000`, `FORGAVE ABOUT $300`, `ABOUT 20 REPORTS IN A FEW WEEKS`, `IN CANADA,
  THIS SCAM HAS SPREAD COAST TO COAST`, `SHE SAYS IT SOUNDED LIKE A CALL CENTER`.
- **AI sob stories (newer version):** cut `FOR 30,000 MORE`, `ANOTHER 70,000 DOLLARS`,
  `IN MINUTES, IT WAS GONE.`
- **Rule:** A second dollar figure, a regional stat or a police count competes with the main
  number, so cut it. The figure can stay in a JEFF note if it guards a line. This builds on the
  11/11 rule "company responses in one line".

### A6. Attribute outcomes and national stats in the line
- **12/16 FINAL:** `THE FTC SAYS COMPANY IMPOSTERS…`; `AT&T SAYS IT RESOLVED IT` (the draft
  had `AT&T TOOK IT OFF`); `SHE SAYS AFFIRM HAS CLEARED IT` (the draft had `AFFIRM… HAS
  CLEARED IT`).
- **Rule:** Write company outcomes as "[COMPANY] SAYS…" unless a document shows the outcome
  itself. Name who a national stat comes from.

### A7. No "remember that…" callbacks and no "same scam" recaps
- **AI sob stories (newer):** cut `-REMEMBER THAT MOM WHO HANDED A COURIER 15,000 DOLLARS?`,
  `-AND IT'S NOT JUST DADS.`, `-SAME SCAM. ANOTHER FAMILY.`
- **12/16:** cut `-YOU JUST HEARD YOUR INFORMATION MAY BE OUT THERE.` and `-THIS MAN HAD TO GO
  INTO HIS OWN APP.`
- **Rule:** A new story opens on a fresh reason to stay (11/04 note 4), never a recap of the
  last one. `AND BY THE WAY…` became the bridge (but see B5).

### A8. The tease: scale and urgency, why it fools you, then the biggest number
- **Header:** `SWEEPING THE NATION RIGHT NOW ARE NEW CELL PHONE SCAMS TARGETING AT&T AND OTHER
  CUSTOMERS`. It names the brand most viewers have.
- **Next three lines say why it works:** `THE CALLER ID SAYS YOUR PHONE COMPANY. THE PHONE THAT
  SHOWS UP IS REAL.` / `AND THEY ALREADY KNOW YOUR NAME…` / `BUT YOU GET THE BILL!!`
- **Then the specifics:** `YOU'RE GOING TO HEAR… / YOU'RE GOING TO MEET…`, with the show's
  biggest number ($17,000).
- **Social cues:** `HIT LIKE AND SUBSCRIBE | JOIN THE CHAT` on one line.

### A9. Totals and currency
- **12/16 FINAL:** `THE PEOPLE IN THESE STORIES GOT HIT WITH OVER $33,000 IN BILLS.` The figures
  that air add up to about $31,800, one of them is money *returned* ($4,000), and about $19,500
  of it is Canadian dollars. The tease's `ALMOST $17,000` is also CAD, and the FINAL removed
  every "Canada" mention.
- **Rule:** A show-wide total adds only figures that air, in one currency, and the source log
  shows the sum. A Canadian dollar figure either says `CANADIAN` or gets a JEFF note with the US
  conversion, and never goes into a US total without saying so.

### A10. The close: guard-up wrap, total, share line, named next video, end screen
- **FINAL:** `-SO I WANT YOUR GUARD UP…` / the total / `-DON'T LET IT HAPPEN TO YOU…` / the share
  line (unchanged) / `-CHECK OUT OUR LATEST INVESTIGATION…` / the topic / `-IT'S RIGHT HERE ON
  YOUR SCREEN.` / `(((END SCREEN: …)))` / `-SEE YOU NEXT TIME.`
- **The next video was the previous F2** (AI sob stories).
- **Rule:** Fill in the close with the most recent F2 investigation by default, with a red cue
  to confirm it. Don't leave an empty `NEXT VIDEO? NAME IT` cue. Always add the `END SCREEN:`
  cue.

### A11. A spoken address in a clip gets a dip cue by default
- The draft asked `DIP IT OR LEAVE IT?` about an address a crook reads out. The team dipped it
  (`[address muted]`).
- **Rule:** Write `(((EDIT - DIP AUDIO m:ss-m:ss: ADDRESS)))` without asking. Raise it as a
  question only if the address is the point of the clip.

---

## B. Conflicts: the 12/16 FINAL breaks a current rule (needs your decision)

| # | Current rule (account copy) | What the 12/16 FINAL did | Question |
|---|---|---|---|
| B1 | The protection header `HERE'S HOW TO PROTECT YOURSELF` is "fixed"; the list "still runs"; `check_bible.py` warns when it's missing. 10/28: "both protection lists" kept word for word. | Cut the whole list, including the "one rule I promised you." It was replaced by one rule per case (A4) plus a wrap with a total. | Is the closing list now optional for a one-scam, multi-case show? Or dropped everywhere? |
| B2 | line-rules: "Open every tease with a concrete payoff promise… each one gets named in the body." `check_bible.py` errors on an unpaid promise. | Cut `STICK AROUND FOR THE ONE RULE THAT STOPS THIS COLD` and its payoff. | Is the tease promise optional when there's no closing list? |
| B3 | clip-contract: under a FINAL clip, "nothing else" but one red source line: "no transcript… Jeff removed [the clip-context block]." | Added `· RUNS m:ss` to every source line and a `CLIP COPY –` transcript paragraph under each clip (Arial 12pt, italic, #444444). Also added a `PAUSE OPTION` cue on the 1:31 clip. | Is CLIP COPY + RUNS the new standard for every FINAL? (If yes, `build_bible.py` should generate it from the transcript windows.) |
| B4 | jeff-notes.md: "Most stories need one to three." | Went from 12 notes to 2 for seven stories (10/28 went from 27 to 11). The two kept: AT&T's exact statement wording, and the scope of the FTC stat. | Lower the guide to "a handful per show, only where an ad-lib could misstate a fact on that line"? (Details in C3.) |
| B5 | line-rules: "Ad-lib stays out: the `by the way` asides." | `AND BY THE WAY…` is written in as the bridge between stories, 3 times. | Allow `AND BY THE WAY…` as a scripted bridge and keep the ban for asides? |
| B6 | Ryan note 7: the pre-sponsor tease names 2 or 3 specific things still ahead. Sponsor section: `BUT FIRST, A QUICK WORD FROM OUR SPONSOR`, then a personal bridge into OmniWatch. | The setup gets its own header quoting the victim (`SHE SAID IT HERSELF… THEY KNEW SO MUCH ABOUT HER.`), runs the data-breach logic, and ends `-NOW THERE'S A WAY TO CHECK YOUR RISK LEVEL… AND IT'S FREE. CHECK THIS OUT!`. No "next" specifics, and OmniWatch isn't named. | Is this the new sponsor setup on F2? Do the "next" specifics still apply? |
| B7 | "US cases first; Canadian cases are acceptable support." | Two Canadian cases air with every Canada mention removed (and their CAD figures read as plain dollars). | Should Canadian cases say Canada on air? (This ties to A9.) |

---

## C. Tools and format (rossen-script-writer scripts)

**C1. `build_bible.py` / `docx-format.md`** (only if B3 is approved): build `· RUNS m:ss` from
the clip windows, and a `CLIP COPY –` paragraph (12pt, italic, #444444, not bold) from the
cached transcript, with `· BUTT ·` at each cut. Add a `PAUSE OPTION` cue on any clip over about
1:15.

**C2. `check_bible.py`:**
- Warn when a story has no `SO WHAT DO YOU DO?` or equivalent takeaway (A4).
- Make the missing-`PROTECTION_HEADER` warning and the unpaid-promise error depend on B1 and B2.
- Warn when the same dollar sign sits next to Canadian-case words (Rogers, CTV, Global, Ontario,
  B.C.) with no `CANADIAN` (A9).
- Warn on a total ("OVER $X IN BILLS") when the source log has no line showing the sum.
- Warn on `REMEMBER THAT` and `SAME SCAM` openers (A7).
- Warn on generic post-clip reactions with no fact (`I HATE THIS`, `THAT'S WHAT GETS ME`) (A3).
- If B5 is approved, allow `AND BY THE WAY…` as a bridge.

**C3. jeff-notes.md** (with B4). Keep a note only when:
- the copy paraphrases a company statement and Jeff might overstate it (the AT&T "resolved"
  note); or
- a figure was kept off air on purpose because of its scope (the FTC $3.5 billion note).

The 10 deleted notes show what not to write:
- **Case dates and "keep it undated":** cut. The 11/11 evergreen rule already covers this in
  the copy.
- **Unconfirmed names and provinces:** cut. The copy no longer names them.
- **Notes to the producer about writing choices** ("said twice on purpose"): those go in the
  chat reply.
- **Notes about a line that was later cut:** delete them with the line.

---

## D. rossen-bible-final-reviewer: checks that would have caught the edit problems

The newer AI sob stories edit introduced three errors, and the 12/16 FINAL has three more.
Proposed checks for a revised bible:

1. **The runway matches the clip.** Every person introduced between the last button (or
   header) and a `PLAY CLIP` must be in that clip. In the newer AI sob stories bible, the
   Massachusetts "Mum" case (no clip, no money lost) was moved between the Houston dad's setup
   and his clip, under `-SO HOW DID THE MONEY DISAPPEAR?`. That says she lost money, which she
   didn't. A case with no clip goes after a clip's button, never inside another clip's runway.
2. **No repeated hook across a header.** `AND THE BIGGEST LOSS OF ALL…` ran right before the
   header, and `THE BIGGEST LOSS COMES WHEN…` right after it.
3. **New descriptors need a source.** `THEY'RE PROFESSIONALS, AND A FAKE PHOTO FOOLED THEM` is
   an unsourced claim about the Florida couple. This is the existing "identity comes from the
   source" rule, applied to edits.
4. **Recompute every total, and check its currency** (A9: the $33,000 total).
5. **Walkthrough lines must match the clip's facts.** `THEN THEY SEND HER A CASE` undersells
   it: the clip says another iPhone *with* a case, then two older phones. The line also switches
   from "you" to "her" partway through.
6. **JEFF notes against the copy after a cut.** Flag notes on lines that no longer exist. Flag
   notes that now carry the only mention of a figure the copy dropped. That's fine, but say so.
   Example: "the second ask was $30,000" and "$70,000 more" in the AI sob stories notes.
7. **Safety advice lost in an edit.** The 12/16 FINAL cut the only line for viewers already hit
   (`ALREADY SENT A PHONE? CALL YOUR PHONE COMPANY'S FRAUD LINE`). Flag it as a WARNING, not a
   blocker.

---

## E. rossen-pipeline / rossen-story-outline / clip grader: timecodes

The team re-timed **every** clip window by 1 to 4 seconds, almost always earlier: CBS
Philadelphia 0:26→0:23, 1:20→1:16; WSB 0:20→0:19; CTV 0:30→0:29. The draft's windows came from
transcript offsets.

**Rule:** A window taken from auto captions is marked `(transcript TC)` in the Videos row. The
chat reply says it needs checking against the video. When the pipeline can fetch the media, it
spot-checks one cut per clip. (clip-contract says "copy it from the outline; never retime it
here," so the fix belongs upstream.)

---

## F. How I compare versions (a new reference, e.g. `rossen-bible-final-reviewer/references/version-compare.md`)

This comes from the producer's corrections in this chat. I got all of these wrong at least once.

1. **Which is newer:** take the producer's word. Filenames and title dates aren't reliable (the
   newer AI sob stories file was labeled 12-2). Ask if it's unclear.
2. **Compare everything, not just text:** paragraphs, Word comments (JEFF notes, with author and
   anchor), tracked changes, bold runs, cues, timecodes, and headers and footers. I first
   reported the AI sob stories comparison as "ten lines changed" without opening the comments,
   and missed that the JEFF notes made the "Mum" move a factual error.
3. **Check every "cut" and "unchanged" claim** by searching the newer file before sending. I said
   the `SEND THIS TO SOMEONE YOU LOVE` line was cut; it wasn't.
4. **Format the producer wants:** a `What changed` table with `Where | Older | Newer`.
   - One row per change.
   - Label "Where" by position: `After clip 6`, `Dad story, opening`, `Bridge after the Nugget
     graphic`.
   - Quote only the changed part, trimmed with `…`.
   - Describe moves, cuts and rewrites in plain words ("Moved before clip 7…", "Cut").
   - **Don't paste whole blocks**, and don't go line by line through a rewritten runway.
     Summarize it in one row, quoting its key new lines.
   - After the table, list the problems the edit introduced.
5. **Don't call a list complete** until comments, bold and cues have been compared.

---

## Next steps if approved

1. Decide B1 to B7.
2. I three-way merge the approved items into the account copy's text of rossen-script-writer
   (SKILL.md, line-rules.md, jeff-notes.md, clip-contract.md, docx-format.md, check_bible.py,
   build_bible.py), rossen-bible-final-reviewer, and rossen-pipeline / rossen-story-outline.
   Then I send `.skill` packages to upload.
3. I add `references/examples/producer-edits-2026-12-16.md` (the 12/16 review, trimmed), next to
   the 10/28 one.
