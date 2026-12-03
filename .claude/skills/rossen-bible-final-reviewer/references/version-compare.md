# Comparing two versions of a bible

Load this whenever the producer sends two versions of a bible (draft and final,
before and after, two rounds) and asks what changed, or to review an edit. It comes
from the producer's corrections on 12/3/2026, on the 12/16 phone-company bibles and
the AI sob stories bibles. Every rule below was broken at least once that day.

## 1. Which one is newer: take the producer's word

Filenames and the dates in titles are not reliable: the newer AI sob stories file was
labeled `12-2`, the older one `12-9`. Use the producer's word. If the producer hasn't
said and it isn't obvious (a `FINAL` against a `_1`), ask before comparing.

## 2. Compare everything, not only the text

Extract and compare all of these:

- **Paragraph text**, in order.
- **Word comments**: the JEFF PLEASE NOTEs, with author and the line each is
  anchored on (`word/comments.xml`; python-docx paragraph text doesn't show them).
- **Tracked changes** (`w:ins` / `w:del`), if any.
- **Bold runs**: inline bold moves, and which lines are 23pt headers.
- **Cues**: every `(((…)))` line, including producer cues answered or deleted.
- **Clip source lines and timecodes**: in and out points, `BUTT` segments, `RUNS`.
- **Anything under a clip** (`CLIP COPY`, `PAUSE OPTION`).
- **Headers and footers**, page breaks.

The first AI sob stories comparison reported "ten lines changed" without opening the
comments. It missed that the JEFF notes made the "Mum" move a factual error.

## 3. Check every claim against the newer file before sending

Search the newer file for every line you call **cut** and every line you call
**unchanged** or **moved**. On 12/3 a line reported as cut (`SEND THIS TO SOMEONE YOU
LOVE…`) was still there.

## 4. The format: a `What changed` table

```
## What changed

| Where | Older | Newer |
|---|---|---|
| Tease header | `IF YOU GET A CALL… HANG UP, ITS A SCAM!!` | `SWEEPING THE NATION RIGHT NOW ARE NEW CELL PHONE SCAMS TARGETING AT&T AND OTHER CUSTOMERS` |
| After clip 2 | `-I HATE THIS ONE.` | `-"NOT AFFILIATED"… WITH YOUR OWN PHONE COMPANY'S STORE? COME ON.` |
| The "Mum" mom | Came after clip 7: … | Moved before clip 7, under `-SO HOW DID THE MONEY DISAPPEAR?` |
| After clip 6 | `-…AND SHE WAS STILL ON THE HOOK FOR MORE THAN $4,000.` | Cut |
| Story 2 runway | Third person: `-THIS MAN IS A SCHOOL BUS DRIVER.` / `-HE GETS A VOICEMAIL…` | A second-person walkthrough comes first (`-HALF OFF YOUR BILL? OKAY… NOW YOU HAVE MY ATTENTION.`). `-THIS MAN…` moves to just before the clip. |
```

- **One row per change.**
- **Where** is a short label by position: `Tease header`, `After clip 6`, `Dad story,
  opening`, `Bridge after the Nugget graphic`, `Clip 2 producer cue`.
- **Quote only the part that changed**, trimmed with `…`. Never paste a whole block.
- **Describe moves, cuts and splits in words**: `Cut`, `Moved before clip 7…`,
  `Split in two:`, `Added`, `(none)` for an empty older cell.
- **A rewritten runway is one row**, summarized in words with its key new lines
  quoted. Don't go line by line through it.
- **A repeated change is one row** (`Every story's rule`: "`-SO WHAT DO YOU DO?`
  added before it, 7 times").
- Comments, timecodes and formatting changes get rows too (`JEFF notes | 12 | 2…`,
  `Clip source lines | Timecodes only | All 7 re-timed by 1 to 4 seconds…`).

After the table, list **the problems the edit introduced** (the revision checks in
dimension 14 of SKILL.md): a runway that no longer matches its clip, a total that
doesn't add up, a walkthrough line that contradicts the clip, a note on a cut line,
safety advice lost. Keep these out of the table.

When the producer asks for "the table" or "the MD in chat", send only the `What
changed` table, not the whole review.

## 5. Don't call it complete too early

Don't say the list is complete until comments, bold and cues have all been compared.
If one of them wasn't checked, say which.
