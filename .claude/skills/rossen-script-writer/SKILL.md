---
name: "rossen-script-writer"
description: Write or revise a Bible Script for the Jeff Rossen show (Rossen Reports) — the shooting outline Jeff runs off the teleprompter, with tease block, story segments, clip beats, graphics cues and sponsor placement — plus its companion source log. Use this whenever the user asks to write the script, draft this week's show, build a bible or Bible Script, turn an approved outline (with videos) into the bible, promote a draft bible to final, write an F1 (Friday live) or F2 (taped, airs Wednesday) show or a call-in episode, hands over show topics or stories to be turned into a rundown, or asks to revise an existing bible for length, voice, story order or clip beats. Do not use for general writing, articles, blog posts, or scripts for any other show, for pitching stories (rossen-pre-bible) or for finding and grading clips (rossen-story-outline).
---

# Rossen Reports Bible Script writer

## Bundled files — load what the task needs

| File | Load when |
|---|---|
| `writing-team.md` | **Every new bible or whole-bible rewrite, first.** How it gets written: the director's research packet, the writer subagent's voice prep and draft, up to three director rounds, then the review loop. |
| `templates/research-packet.md` | Building the research packet (the director, before anyone writes). |
| `templates/writer-brief.md` | Briefing the writer subagent. |
| `references/line-rules.md` | **Every draft and every voice pass.** The team's line-level rules: open, clip in/out, tips, hedging, first person. |
| `references/jeff-notes.md` | **Every draft.** What goes in a JEFF PLEASE NOTE comment instead of the copy. |
| `references/examples/voice-2026-team-bibles.md` | **Every draft, before writing a line.** The team's own edited bibles across 2026 (5/6, 6/17, hand-written 7/1–7/22, Kyle's 11/25 V2, TJ's 12/2 edits): the register to match. Read with "Jeff's point of view" below. |
| `references/producer-kit/rossen-voice.md` | **Every draft, all of it, before writing a line**, with three aired livestream transcripts (`writing-team.md`, step 2). Jeff's voice from five livestreams and the 12-point checklist. |
| `references/clip-contract.md` | Placing clip beats; any marker error from the checker. DRAFT/FINAL markers, BROLL, orientation, lead-ins. |
| `running-orders.md` | Laying out a document. Skeletons for every show shape and the Friday walkthrough. |
| `references/producer-kit/bible-format-ghost-tapping.md` | Background on the skeleton every scam bible follows. |
| `references/producer-kit/call-in-show-format.md` | Any call-in F2. |
| `references/examples/bible-rewrite-nancy-mary.txt` | Writing or rewriting a call-in bible. |
| `references/revising.md` | A marked-up bible coming back; a voice or length pass; promoting DRAFT to FINAL. |
| `references/examples/bible-sent-10-14.txt` | **Every story-show draft.** The 10/14 F2 as the producer sent it to Jeff, after her edits. What a finished FINAL looks like (`.docx` beside it). |
| `references/examples/ryan-notes-2026-10-09.md` | **Every draft.** Ryan's 11 structure and retention notes on the 10/09 F1, with before/after pairs. The worked example for "Retention: Ryan's structure rules". |
| `references/examples/producer-edits-2026-10-28.md` | **Every draft.** The team's edits to the 10/28 F2 draft, with before/after pairs and 13 lessons: Jeff's own archive, viewer-facing headers, how much investigation earns air, hedges, the viewer-segment close. The worked example for "What the producer cut on 10/28". |
| `references/examples/jeff-notes-2026-11-04.md` | **Every draft.** Jeff's own seven notes on the 11/04 F2: build to the payoff, a real result early, every clip adds something, newspaper headlines, energy at every transition, momentum after each payoff, no one-off names. The worked example for "Story shape: Jeff's notes (11/04)". |
| `references/examples/jeff-notes-2026-11-11.md` | **Every draft.** Jeff's five notes on the 11/11 F2: grab them in the first two lines, evergreen (no holidays, seasons or relative dates), `YOU'RE GOING TO SEE` people in the tease, amp up between every clip, no outlets in spoken copy. The worked example for "Grab, evergreen, amp up: Jeff's notes (11/11)". |
| `references/examples/producer-edits-2026-12-16.md` | **Every draft.** The team's edits to the 12/16 F2 draft (seven cases of one scam) and the producer's 12/3 rulings: a walkthrough before every case, `SO WHAT DO YOU DO?` and one rule, no closing list or tease promise, the F2 sponsor setup, no Canada on air, totals, the close. The worked example for "The 12/16 edits". |
| `review-loop.md` | **Every new bible or whole-bible rewrite, before building.** The BLOCKER-only reviewer loop: the agent prompt, the fix rules, the two-round stop. |
| `references/producer-kit/facts-to-get-right.md` | Before any number goes in. |
| `reference-segments.md` | Checking line-level layout against aired copy. |
| `measurements.md` | Sizing a draft, checking voice, or arguing with a target. |
| `docx-format.md` | Rendering both deliverables. |
| `references/producer-kit/sponsor-script-rules.md` | Only if asked to write or edit sponsor copy. |
| `references/producer-kit/youtube-description.md` | Only if asked for the YouTube description. |
| `scripts/check_bible.py` | **Before delivering. Always.** |
| `scripts/build_bible.py`, `scripts/build_source_log.py`, `scripts/verify_format.py` | Rendering and confirming. |

The workflow (producer, 11/11/2026) is **research packet → voice prep → writer
draft → director rounds (up to 3) → review loop → build → verify**. Details are in
`writing-team.md`:

- **This session is the director.** It builds the research packet first: every
  fact with its source and dates, every clip window re-read against its
  transcript, and the traps.
- **One Opus writer subagent writes every word** (12/8 test: Opus beat Sonnet, and
  extra direction layers such as a beat sheet or line editor made the copy
  worse). It reads Jeff's voice guide and three aired livestreams before
  drafting, and runs `check_bible.py` itself.
- **The director's notes name the problem and the move, never a replacement
  line.** The director never edits the draft.
- **The review loop (`review-loop.md`) runs last.** A fresh reviewer fixes
  **BLOCKERs only**: wrong facts, unsafe advice, legal exposure. It stops after
  two rounds, and every WARNING and NOTE goes to the producer untouched.

A small targeted edit (a line or two, no new facts or clips) skips the split and
the loop.

Everything below is the craft the writer follows and the director checks against.

## Precedence — one order, applied everywhere

When two sources disagree, the higher one wins:

1. The user's instruction in this session.
2. **Standing production rules** (next section) and the rest of this SKILL.md.
3. `references/line-rules.md` and `references/clip-contract.md`.
4. `reference-segments.md` — aired copy, the record for line-level layout and
   register, but not for marker syntax (aired typos are normalized) or for rules
   the team has since changed.
5. The producer-kit files and `running-orders.md`.
6. `measurements.md` — corpus numbers, which describe what aired, not what is
   required.

If a lower file contradicts a higher one, follow the higher one and mention the
conflict in the chat reply so the file can be fixed.

## Standing production rules — apply without asking

- **Sponsor is OmniWatch.** Never ask. Two breaks in one Wednesday is normal.
  Mark placement and write the tease into each break; write the sponsor copy
  only if asked. When the outline names a different sponsor for a break (10/14's
  second break was Chapter), use the outline's.
- **Wednesday default is one A story plus one small B story.** A 3–5 story
  rundown and a single-topic umbrella show (`TOP 5 FACEBOOK SCAMS`) are standard
  variants. Confirm the story count before laying out; if the user hasn't said,
  ask once, and if you must proceed, use A + B and say so. Each story after A is
  lighter; a trailing story with zero clip beats is normal. There is no
  good-news closer.
- **Friday's deals guest is Trey Donovan** (co-founder of DealSeek). Use another
  name only if the user gives one, and then make every cue match.
- **Outside clips: about two per segment** (the house standard, set by former Head of Content Matt Raub), counted
  separately from BROLL, screen shares and demos. Write to the material the
  outline carries; never invent a clip to fill a slot.
- **Clip age is not a flag.** Footage back to 2010 is fine; don't annotate age.
  The only constraint: old footage never sits under a "brand new" or "this week"
  line, and the news peg must be current.
- **US cases first.** Canadian cases are acceptable support; a US case leads.
  **Never say Canada on air (12/16):** no country, province, city or Canadian
  carrier in black copy; CAD figures get a JEFF note with the US conversion (see
  "The 12/16 edits").
- **Deals stories belong to Friday**, not Wednesday.
- **Target is not off-limits, but never the title or the main story** (Jeff,
  10/7). A passing mention inside a bigger story is fine.
- **The audience is 55+.** Nothing kids-focused, and never address the viewer
  as someone's grown child (`YOUR PARENTS`).

## Input and stage

The bible is written **from the approved Outline w/ Videos** (`rossen-story-outline`).
Since 11/10/2026 (v3) it has two layers. **The front** is the show in air order:
each block's headline becomes the bible header as written, its talking points
become the runway, its clip block (link, in–out, soundbite) becomes the numbered
marker, `OUT:` and red source line, its `Out:` line the re-entry line and its `Red
flag:` the case's rule (`-SO WHAT DO YOU DO?`); the break and the close carry over in
order. **The Build Sheet** behind it carries what the copy obeys but doesn't say:
the Hold back (the tease's limit), the Open package (not used for the tease: no
cold opens, producer 12/8), the
Climb (the escalators between clips), Who with full names and dates (the source
log), the **Jeff should know** lines and dating gaps (each a `JEFF PLEASE NOTE` on
the line it guards) and the fix sources (the source log). An old table-format
outline (v2) maps the same way: beat rows to headers, Videos rows to clips. The pre-bible pitch sheet is upstream of that and is a weaker input —
it has unwatched candidate clips and stories Jeff hasn't approved.

Decide the stage first and say which one you are writing:

| Stage | When | Clip markers | `OUT:` |
|---|---|---|---|
| **DRAFT** | Clips not yet locked, or only a pre-bible / topic was supplied | `(((PLAY CLIP XXX HORIZONTAL)))` | blank |
| **FINAL** | The outline's clips are picked, transcribed and timed | `(((PLAY CLIP 1 HORIZONTAL)))`, numbered in air order | the transcribed outcue, then the red source line |

**Clips come first (producer, 10/7/2026).** The clip pipeline runs on the
approved outline before the bible is written, so the normal case is a FINAL
written from the Outline w/ Videos with its clips already picked, numbered and
timed. A FINAL clip beat is the marker, `OUT:` with the outcue, then one red
source line exactly as the outline's clip block gives it (link, in–out and
outcues; the sent 10/14 bible is the model):

```
(((PLAY CLIP 3 HORIZONTAL)))
OUT: (FINAL OUTCUE)
((([Outlet](URL) · 0:18 - 0:53 (OUTCUE) · BUTT · 1:03 - 1:26 (OUTCUE))))
```

A MANUAL clip (no transcript) keeps a blank `OUT:` and just the link line.
Never add, cut, move or swap a clip from the outline without saying so.

If you are handed a pre-bible instead of an outline, write a DRAFT, use only the
stories the user names (or the sheet's recommended slate, stated as an
assumption), and say in the reply that the outline stage hasn't run. Carry every
NEEDS VERIFICATION flag from the sheet forward — those are hard constraints on
the copy, not background.

Promoting a DRAFT to FINAL is an in-place edit; see `references/revising.md`.

## First, and it governs everything: a bible is not a script

It is a **talking points outline that runs on Jeff's teleprompter** so he does
not get lost or off track during a live show. He improvises around it. He almost
never reads a line as written.

So never write a line whose value depends on him delivering it verbatim. Write
the things he **cannot** improvise:

- the exact figure, and who published it
- the proper nouns — company, agency, state, platform, product
- the mechanics of the scam, in the order they happen
- the turn into each clip
- each case's rule

He supplies the performance, the asides, and the outrage. The document supplies
the spine and the facts. **In a FINAL, the bible carries what Jeff says, and no
more**: the clips are already chosen, so product model names, towns, timelines,
the accused's age and bond, parent companies and reporters' names stay in the
outline and the source log (see "What the producer cuts before it goes to
Jeff"). **In a DRAFT**, before clips exist, the runway is still the pipeline's
search query, so it carries more searchable specifics than Jeff will say.

### Keep it simple — a reference, not a script

David's notes (Oct 2026): condense the longer lines. Jeff glances at the
prompter mid-sentence; a long line makes him read instead of talk.

- **One short thought per line.** If a line needs a comma and an `AND`, it is
  usually two lines — or one line and a cut. The checker warns on any spoken line
  over 16 words; treat that as a guide, not a wall (producer, 11/29). The team's
  bibles let lines run on with ellipses, the way Jeff talks (`THEY LOAD YOUR STUFF
  ON THE TRUCK… AND HOLD IT HOSTAGE… UNTIL YOU PAY THOUSANDS MORE!`). Punchy
  fragments are for punches; a bible made only of fragments reads telegraphic.
- **Data only where something is on screen.** A figure lands when a clip, a
  graphic or a screenshot carries it. With nothing on screen, give the one
  number that matters and stop; a run of stats read cold is wordy and hard to
  follow. The checker warns on three figure lines in a row, or two figures in
  one line, away from a clip or graphic cue.
- **Where the extra specifics go.** Searchable specifics stay in the runway
  above a clip, short lines, because the pipeline reads them. Everything else
  Jeff should know but not say — the second stat, the backstory, the caveat —
  goes into a `JEFF PLEASE NOTE` comment (next section), not a new line.

## JEFF PLEASE NOTE — context Jeff needs that isn't copy

Jeff often sees the story minutes before he goes on. A fact that would change
how he says a line or answers a live question — but that shouldn't be said on
air — goes in a **Word comment anchored on that line**, opening with
`JEFF PLEASE NOTE:`. In the draft, append it to the line as
`{{JEFF PLEASE NOTE: ...}}`; `build_bible.py` turns it into a comment. One or
two sentences, point first; a handful per show, only where an ad-lib could
misstate a fact on that line (12/16). Verification
status stays in the source log; staging calls stay as red open decisions. What
qualifies, with examples, is in `references/jeff-notes.md` — load it for every
draft.

## Build stories out of people, not policies

A threat story is **a sequence of humans, each with a mini-arc** — who they are,
what happened, the twist, what they did next. The aired ATM story is four people
in a row: the couple at the glued Chase ATM, the man who put his card in his own
mailbox, the woman who opened her door to a "bank employee," the woman at the
LAPD detention center. A rejected draft ran guaranteed-delivery policy → A-to-Z
guarantee → settlement math → eligibility. No people.

**Jeff can riff for ninety seconds on a woman who tracked down her own stolen
debit card. He cannot riff on the A-to-Z Guarantee.** When a beat's subject is a
policy, a settlement or a dollar total, find the person it happened to and make
them the subject.

- Every clip beat in a threat story introduces its human **before** the clip,
  by identity — never "her," then roll.
- **Keep the introduction simple (Jeff, 11/04).** Identity means who they are,
  not what they're called: `THIS WOMAN IS 88`, `THIS COUPLE IN CALIFORNIA`, `A
  FORMER EMPLOYEE`. **No first name for a one-off subject** — someone who
  appears in one case and is gone. A name is for a person the story develops:
  they carry more than one beat, or Jeff comes back to them later (the recap,
  the close). If you think someone qualifies, keep the name and raise it as an
  open decision. Exceptions: booked guests, the accused (full names, with the
  police department and the charge), and viewers who sent in their story (the
  thank-you close uses their first name).
- **Identity comes from the source, never from inference.** Use what the
  reporting says: age, place, relationship, job. Do not upgrade it to make
  the person vivid — no `GRANDMOTHER`, `WIDOW`, `RETIRED`, `LIFE SAVINGS`,
  `SINGLE MOM` unless a source says so. If all you have is
  `KAREN WHITAKER, 79, BERMUDA DUNES`, the introduction is `THIS WOMAN IS 79`
  (the full name stays in the outline and the source log). The same rule
  covers what happened: no detail about the scam, the loss or the outcome that
  the source doesn't state.
- Policy and settlement mechanics belong in the walkthrough and the case's rule,
  not as the spine.

**Scope.** The rule governs threat stories — scams, fraud, hidden fees,
dangerous products, anything with a victim. A non-scam segment (a money-saver, a
what-not-to-buy) uses demo and walkthrough beats instead: what you are about to
be shown, why it will surprise you, then the marker. An unidentified subject is
fine there (`THIS SHOPPER SHOWS YOU WHAT TO KEEP OUT OF YOUR CART`).

**No findable victim** in a threat story means a weak segment. Say so in the
chat reply and propose the human angle rather than writing the policy tour — the
vacated robocall rule becomes the person getting seven spam calls a day.

## Mid-story headers are turns, not labels

A mid-story header is a spoken line that happens to be bold, and the run of them
has to climb. Aired, in order, from one story:

> BUT THE MOST SURPRISING THING YET WAS ABOUT TO HAPPEN TO THEM!
> THIEVES ARE STEALING YOUR DEBIT CARD, RIGHT OUT OF YOUR MAIL BOX!
> BUT THIS NEXT ATM / DEBIT CARD SCAM IS EVEN MORE DANGEROUS
> NOW, A SCAM SO SHOCKING, YOU NEVER WOULD EXPECT IT!!

Rejected: `THE GUARANTEED DELIVERY REFUND` / `NOW - THE SIZE OF THESE CHECKS`.
Those file the material instead of escalating it. Every mid-story header is
sayable and the sequence escalates (`BUT`, `EVEN MORE`, `NOW`, `WORSE`, `IT GETS
CRAZIER`, `WAIT UNTIL YOU HEAR THIS`, `YOU AREN'T GOING TO BELIEVE THIS
VIDEO…`). A noun phrase with no verb is almost always a label.

**Headers are newspaper headlines (Jeff, 11/04).** Jeff's own rewrite:

| Written | Jeff |
|---|---|
| `NOW THE FTC AND 20 STATES ARE SUING DOLLAR GENERAL` | `DOLLAR GENERAL JUST GOT BUSTED FOR OVERCHARGING YOU` |

The formula is **who + what they did, in plain words + what it means for you.**
Name the subject in the first words (the company, the state, the scam — not
the agency or the process acting on it). Use a verdict verb a reader gets at a
glance (`BUSTED`, `CAUGHT`, `OVERCHARGING`, `TAKING`), not a process verb
(`ANNOUNCED`, `FILED`, `ARE SUING`). End on the viewer: `YOU`, `YOUR MONEY`,
`YOUR STATE`. The process (who sued, how many states) goes in the lines under
it. Escalators (`BUT`, `NOW`, `EVEN WORSE`) still help, in front of a named
subject, never instead of one. This applies to story headers, mid-story
headers and the tease headline.
More rewrites in `references/examples/jeff-notes-2026-11-04.md`.

**Headers talk to the viewer: a warning, or an escalation in scope (10/28).**
The producer rewrote every place-led, plot-summary header:

| Draft | Sent |
|---|---|
| `IN CALIFORNIA… EVEN HER BANK TRIED TO STOP IT!!` | `BANKS ARE TRYING TO STOP YOU FROM DOING THIS BUT ARE FAILING` |
| `AND IN NEW MEXICO… SHE AGREED TO 600 DOLLARS. THEN SHE OPENED HER BANK APP!!` | `THIS IS HAPPENING NOT ONLY IN STORES BUT ALSO SPAS` |
| `YOU AGREE TO THE PRICE… THEN THE CLERK SAYS ONE SENTENCE` | `THE CLERK IS ASKING YOU FOR ANOTHER CREDIT CARD, BE SUSPICIOUS` |

Never open a header on a state (`IN CALIFORNIA…`, `AND IN NEW MEXICO…`): the place
goes in the first line under it. Never summarize the case's plot in its header.
Escalate by venue or reach (stores → spas → online). The checker warns on a
state-led header.

## The hard contract with the clip pipeline

Scripts are parsed by `rossen-beat-extractor` and the rest of the pipeline.
Break these and it fails **silently**. `check_bible.py` enforces all of it; full
detail and variants in `references/clip-contract.md`.

- Every clip beat on its own line, three parens each side, orientation always:
  `(((PLAY CLIP XXX HORIZONTAL)))` in DRAFT, `(((PLAY CLIP 1 HORIZONTAL)))` in
  FINAL. `OUT:` directly beneath — blank in DRAFT, the outcue in FINAL.
- **Under `OUT:` in a FINAL, one red source line** —
  `((([Outlet](URL) · in - out (OUTCUE) · BUTT · …)))`, as in the sent 10/14
  bible. No clip-context block and no description: those go in the companion
  source log, which also carries every link and timecode. **Optional, when
  convenient (12/16):** `· RUNS m:ss` at the end of the source line, a `CLIP COPY
  –` transcript paragraph under it, and a `PAUSE OPTION` cue on a clip over about
  1:15 (`references/clip-contract.md`). A DRAFT has nothing under the marker.
- Mute footage Jeff talks over carries `BROLL`:
  `(((PLAY CLIP XXX VERTICAL BROLL)))`.
- Stills, graphics and screen shares use their own cues and are never clip beats.
- Orientation is a hard constraint: the pipeline will not search the other kind.
- The tease block closes on `HIT LIKE AND SUBSCRIBE` / `JOIN THE CHAT`, every
  time. **Never a `PLAY CLIP` marker inside the tease or a sponsor tease.**

## The setup lines are the search query (in a DRAFT)

In a FINAL the clip is already chosen: write the 6 to 10 dash lines to it, from
its transcript excerpt in the outline, setting up the person and the question
it answers. Six lines of the *story*, not six lines of search terms. The rest of
this section governs a DRAFT.

In a DRAFT, the 6 to 10 dash lines immediately above a clip marker are the *only* thing the
pipeline reads to decide what footage to find. Name the searchable specifics
there, even when Jeff would obviously say them: the dollar figure exactly, the
relationship, the platform or company, the agency, the object, the state or
regulator.

Strong:

```
-A RETIRED POLICE OFFICER JUST LOST NEARLY $10,000.
-HE SPENT HIS CAREER PUTTING CRIMINALS AWAY...
-...AND A FAKE PAYPAL INVOICE GOT HIM.
-LISTEN TO WHAT HAPPENED TO HIM.

(((PLAY CLIP XXX HORIZONTAL)))
OUT:
```

Weak: `-SCAMS LIKE THIS ARE EVERYWHERE.` / `-TAKE A LOOK.` Do not shorten the
runway to save space; `check_bible.py` errors on more than one runway under six
lines. He expands on air — the 06/22 bible wrote `WATCH WHAT HAPPENED TO THIS
OLYMPIAN!!` and on air he added Walmart, self-checkout and the police. The
pipeline heard none of it.

When a segment exists because something happened this week, put the proper
nouns in the copy: *Temu fined $232 million by the EU*. Those exact strings are
the highest-yield search the pipeline can run.

### Setups plant a question — one the clip actually answers

The runway opens a loop the clip closes. The tell of a dead setup is
interchangeability: if it could sit above any other clip in the show, it does no
work (`HERE'S WHAT WE KNOW RIGHT NOW` four times in one draft). Aired setups fit
only their clip: `AND GUESS WHAT CHASE DID WHEN THEY COMPLAINED???`

- State what is at stake, then withhold the outcome. Never tell the payoff
  before the clip rolls — a recovery, an arrest or a death the clip reveals
  belongs in the button after it, not the runway.
- **The question must be one the clip answers.** In FINAL, build it from the
  outline's transcript of that clip. In DRAFT, when nobody has watched the clip,
  build the question only from facts the source reporting states — never from a
  guess about what the clip shows, and never from foreshadowing the source
  doesn't support (`SHE HAD NO IDEA WHERE THIS WAS HEADED` implies a link
  between events that a pre-bible flag may forbid). If no honest question is
  available, use a plain role lead-in and move on.
- No role phrase repeats more than twice in a document.

## What the producer cuts before it goes to Jeff

Learned from the 10/14 bible: the draft (1,744 spoken words, 10 clips) against
the version the producer sent (1,373 words, 9 clips). The full sent text is in
`references/examples/bible-sent-10-14.txt`. Write the first draft this way so
the producer is not making the same cuts every week.

**Outlets: never in a spoken line (Jeff, 11/11).** Jeff: "no need for 'CBS shows
this'." This replaces the 10/21 rule that named each outlet once in its clip
lead-in. The lead-in is the moment (`-WATCH WHAT HAPPENS WHEN THEY COME BACK.`),
not the outlet (`-HERE'S CBS BOSTON. WATCH THIS.`). Every line that leans on an
outlet's reporting says `REPORTERS` / `THE INVESTIGATION`, or attributes to the
police, court or agency, as in the 10/14 cuts: `CBS LOS ANGELES CAUGHT ONE STORE`
became `THIS REPORTER CAUGHT ONE STORE`; `THE OWNER TOLD ABC15` became `THE OWNER
SAID`; `INSIDE EDITION COULDN'T REACH HER` became `REPORTERS COULDN'T REACH HER`;
`CBS REPORTS LAPD IS INVESTIGATING` became `LAPD IS INVESTIGATING`. Outlets stay
in the red clip source lines, which Jeff does not read, and the edit credits them
on screen. Agencies, police departments, regulators, courts and companies are
still named.

**Victims: "this woman," never a surname — and since 11/04, no first name
either unless the story develops them.** `KATHRYN TAYLOR IS 84` became `THIS
WOMAN IS 84`; `LETTIE IS 79` became `NOW THIS WOMAN IS 79`; `JIMMY WRIGG` became
`THIS MAN`. The 10/14 allowance for a first name used on camera (Donna, Amanda,
Nora) is replaced by Jeff's 11/04 note: `THIS WOMAN`, not `SHERRI`, unless the
person carries more than one beat (see "Build stories out of people").
Identify people by who they are (age, situation), which still satisfies the
people rule. **The
accused keep their full names**, with the police department and the charge.

**No places on people (producer, 11/29; replaces "locate by state").** `THIS MAN`,
`THIS WOMAN`, `THIS MOM`, `THIS SCHOOL BUS DRIVER`: no state, province or country
attached to a person (`THIS MAN IN GEORGIA` → `THIS MAN`). Towns, states and
countries go in the JEFF notes and the source log. A place stays in spoken copy only
when it is the story itself (a state's law, a police department's arrest, a scale
figure tied to an agency), never as a victim's address.

**Cut what Jeff won't say.** The producer cut product model names (`GENESIS
Z`, `SAPPHIRE X`), timelines with dates (`MARCH 2024… APRIL 17TH…` became
`WITHIN WEEKS OF TAKING THE JOB`), the accused's age, bond and next court
date, the parent company, the congressman, the reporter's name, the victim's
late father's name and job, and callbacks to past shows (`WE TOLD YOU ABOUT
THESE BACK IN MAY`). One fact per line, only the facts that move the story.

**The viewer is 55+: they are the family, not the adult child.** `TALK TO YOUR
PARENTS` became `TALK TO YOUR FAMILY`; `IF YOU HAVE A PARENT WITH HELP AT
HOME` became `IF YOU HAVE LOVED ONES WITH HELP AT HOME`. Never write the viewer
as someone's grown child looking after an elderly parent.

**Feelings over puzzles.** `SO WHY WOULD SHE KEEP A $26,000 BILL A SECRET???`
became `SHE WAS SO ASHAMED, SHE DIDN'T TELL ANYBODY.` Say why a victim did
what they did when the source says it; save the `???` for the handoff into a
clip.

**Make small numbers hit.** `A DOLLAR 44!!` gained `ALMOST 50 PERCENT MORE THAN
THE SALE PRICE`. Translate a small dollar gap into a percentage, a total or a
yearly cost. Explain a product in a word when the audience may not know it:
`RING VIDEO DOORBELL`.

**Attribution: keep it where it protects the show, drop it where it doesn't.**
`SHE'S ACCUSED, NOT CONVICTED` and `WARRANTS ALLEGE` stay. But a settled fact
loses the hedge (`SHE SAYS THE CHARGES WERE DROPPED` became `THE CHARGES WERE
LATER DROPPED BUT STILL…`), and a quote the family gave on camera does not need
`HER FAMILY SAYS`. A trailing `BUT STILL…` hands Jeff the riff.

**Lead-ins are short, and they carry feeling.** `WATCH THIS. THIS IS CRAZY.` /
`LISTEN TO THIS. THIS IS HEARTBREAKING.` / `CHECK THIS OUT. THIS IS CREEPY.` / `WATCH
THIS. THIS IS SICK.` / `WATCH HOW IT UNFOLDS… SO YOU KNOW IT WHILE IT'S HAPPENING
TO YOU.` The walkthrough above carries the setup (it teaches the trick, the clip
proves it; 12/16); the tag tells the viewer how to feel about what's coming. Vary it to fit each clip and don't hang the
same tag on every one (the checker errors on any lead-in phrase used more than
twice), but don't strip them: on the 12/16 draft a director note removed every
tag as a formula, and the producer said the bible had lost something (11/29).

**The tease and the "next" lines hide the payoff.**
- `HIS CAREGIVER ANSWERS: YOUR DAD DIED` became `HIS CAREGIVER ANSWERS… WITH
  SHOCKING NEWS`.
- The C tease stopped naming the store (Walmart) and the outcome (the
  register charges more). Set up the moment, cut before the payoff.
- `NEXT, THE WALMART REGISTER THAT CHARGED MORE THAN THE SIGN` became `NEXT,
  THE STORE CHECKOUT THAT CHARGED TOO MUCH`. A "next" line is a tease too.
- Three or four lines per story in the tease; join two beats on one line with
  `…`. No promise of a fix (12/16): the A tease ends on the person the viewer
  is going to meet and the biggest number.
- **The body does not repeat the tease's headline.** Each story opens on a new
  header that puts the viewer in the moment: `WHAT REALLY HAPPENS WHEN YOU SIT
  DOWN FOR THAT FREE DEMO`; `YOU TRUST THEM WITH YOUR DAD… THEN THE DEED HAS
  THEIR NAME ON IT`; `THE PRICE ON THE SHELF ISN'T ALWAYS WHAT YOU PAY`.

**One clip per person.** Where two clips cover the same person or the same
store, the producer folds them into one beat (10/14 dropped the separate
Chisholm interview and kept the store package). Flag it rather than doing it
silently, since it changes the outline.

**Scale beat early in a consumer C story:** `AND IT'S NOT JUST ONE STORE. LAST
YEAR [CHAIN] AND [CHAIN] STORES WERE FINED FOR…`, before the first clip.

**Graphics:** put `(((INSERT GRAPHIC 001)))` (bold red) on its own line directly
above the lines it illustrates, numbered in show order, and write the ChatGPT image prompt in
the chat reply.

**Bold:** roughly one bold phrase in about half the spoken lines: the figure,
the place, the company, the key thing to do (`**WATCH THE SCREEN**`, `**THE
SAME DAY**`). Not whole lines.

**Open decisions** still go in the draft (see "Leave the document open"), but
they are for the producer: the version sent to Jeff has none. They get
answered and removed before it goes out.

## The 12/16 edits (producer, 12/3/2026)

The team's FINAL of the 12/16 F2 (phone-company scams, seven cases), set against
Claude's draft, plus the producer's rulings on it. The before/after pairs are in
`references/examples/producer-edits-2026-12-16.md` (read it). Where an older rule
in this file says otherwise, these win.

1. **No closing protection list and no tease promise, on any show.** The
   `HERE'S HOW TO PROTECT YOURSELF` header and its numbered list are gone. So is
   every promise that pointed at them (`STICK AROUND FOR THE ONE RULE THAT STOPS
   THIS COLD`, `THE ONE MOVE`, `I PROMISED YOU`). The advice lives in each case's
   rule (note 2).
2. **Every case runs: walkthrough, handoff, clip, outcome, rule.**
   - **Walkthrough.** 4–8 lines, second person, present tense, on *that case's*
     twist, ending at the turn: `-THEN A BRAND NEW PHONE SHOWS UP AT YOUR DOOR. A
     REAL ONE. / -AND THEY CALL BACK. WRONG PHONE. SHIP IT BACK. / -YOU SHIP IT…
     RIGHT TO THE CROOKS.` This extends the 11/11 "here's how it works" run to
     every case. 11/04 note 1 ("a walkthrough waits for the payoff") is about the
     *protection method*; how the scam works is taught before the clip.
   - **Handoff.** `-IT JUST HAPPENED TO THIS MAN.` (`WOMAN`, `MOM AND HER
     HUSBAND`), plus a line or two on who they are, then the tag and the clip.
   - **The runway teaches the trick; the clip proves it.** Hold back the
     outcome (the bill, the denial), never the mechanism. Say what the danger
     is instead of asking: `-THAT CODE IS THE KEY TO YOUR ACCOUNT. NOW THEY CAN
     SIGN IN AS YOU.`, not `WHAT DID THAT ONE CODE COST HER?`. No `SO WHAT
     HAPPENS…?` questions. The feeling tag stays; a new one: `WATCH HOW IT
     UNFOLDS… SO YOU KNOW IT WHILE IT'S HAPPENING TO YOU.` Trim any part of the
     clip the walkthrough already says (clip 5 went from 65s to 42s), and say so
     in the reply, since it changes the outline's window.
   - **After the clip: one outcome line, one company line.** React to the
     specific fact, then the result: `-HE SHIPPED THE PHONES TO THE CROOKS
     HIMSELF!! / -AND GUESS WHAT HIS BILL WAS? $5,128!! / -AT&T SAYS IT RESOLVED
     IT… AFTER A TV STATION CALLED.` Cut a second dollar figure, a regional stat
     or a police count (`STILL ON THE HOOK FOR MORE THAN $4,000`, `ABOUT 20
     REPORTS IN A FEW WEEKS`); it competes with the main number. A figure that
     guards a line can live in a JEFF note.
   - **Attribute in the line.** `AT&T SAYS IT RESOLVED IT`, `SHE SAYS AFFIRM HAS
     CLEARED IT`, `THE FTC SAYS…`, unless a document shows the outcome itself.
   - **The rule.** `-SO WHAT DO YOU DO?`, then one rule worded as a `DON'T` or
     `NEVER`: `-NEVER READ A CODE TO ANYONE WHO CALLED YOU. NOBODY.` / `-DON'T
     ORDER A "REPLACEMENT" FOR A CALLER. EVERY ONE IS ANOTHER PHONE ON YOUR
     BILL.` The `RED FLAG` label is optional (12/16 used none). Test the rule
     against the people the scam targets (Ryan, note 5).
3. **Jeff's feeling goes before a story, not after a clip.** Rank the cases out
   loud as they climb: `THIS ONE MAY BE EVEN SCARIER.` / `THIS ONE MIGHT MAKE ME
   THE MOST ANGRY.` / `IT GETS EVEN WORSE.` / `HERE'S HOW FAR THEY'LL TAKE IT.` /
   `AND WE'RE JUST GETTING STARTED.` After a clip, react to what it showed
   (`"NOT AFFILIATED"… WITH YOUR OWN PHONE COMPANY'S STORE? COME ON.`), never a
   general `I HATE THIS ONE.`, `AND THAT'S WHAT GETS ME.` or `THIS MAKES ME
   ANGRY!!`.
4. **Bridges.** No `REMEMBER THAT…` callbacks, no `SAME SCAM. ANOTHER FAMILY.`
   recaps, no `YOU JUST HEARD…`. The next case opens on a fresh reason to stay.
   (Ryan's callback to the cold open, `REMEMBER THE VETERAN FROM THE TOP OF THE
   SHOW?`, still stands; this is about recapping the last case.)
   `AND BY THE WAY…` is allowed as a scripted bridge between stories: `-AND BY
   THE WAY… SHE SENT BACK THREE PHONES. THE NEXT WOMAN SENT BACK SIX!!` (The
   line-rules ban on `by the way` covers asides, not this bridge.)
5. **The tease, in this order.**
   1. A header with scale and urgency that names the brand most viewers have:
      `SWEEPING THE NATION RIGHT NOW ARE NEW CELL PHONE SCAMS TARGETING AT&T AND
      OTHER CUSTOMERS`.
   2. Three lines on why the scam fools people: `-THE CALLER ID SAYS YOUR PHONE
      COMPANY. THE PHONE THAT SHOWS UP IS REAL. / -AND THEY ALREADY KNOW YOUR
      NAME. YOUR ADDRESS. YOUR PHONE COMPANY. / -BUT YOU GET THE BILL!!`
   3. `YOU'RE GOING TO HEAR… / YOU'RE GOING TO MEET…`, with the show's biggest
      number: `-YOU'RE GOING TO MEET A WOMAN WHO SHIPPED BACK SIX PHONES… AND GOT
      A BILL FOR ALMOST $17,000.`
   4. `HIT LIKE AND SUBSCRIBE | JOIN THE CHAT` on one line.
   5. No promise.
6. **The F2 sponsor setup.** It goes right after the clip whose sound sets up
   data breaches, in this order:
   1. Its own header, quoting the victim: `SHE SAID IT HERSELF… THEY KNEW SO MUCH
      ABOUT HER.`
   2. The data-breach logic: `-YOUR NAME. YOUR ADDRESS. YOUR PHONE COMPANY. /
      -HOW DO THEY KNOW ALL THAT? / -EXPERTS WHO TRACK SCAM CALLS SAY IT COMES
      FROM DATA BREACHES. / -YOUR PERSONAL INFORMATION CAN END UP FOR SALE ON THE
      DARK WEB.`
   3. `-NOW THERE'S A WAY TO CHECK YOUR RISK LEVEL… AND IT'S FREE. CHECK THIS
      OUT!`
   4. `(((SPONSOR TEASE - KILL BANNERS)))`, then `(((OMNIWATCH SPOT)))`.

   OmniWatch is not named in the copy. No "next" specifics before it, and the
   story after the break does not refer back to the sponsor. The breach logic
   is a claim like any other: source it in the log.
7. **Never say Canada on air.** No country, province, city or Canadian carrier
   name in black copy (`HER CELL PHONE COMPANY`, not `ROGERS`; the 12/16 FINAL
   still said `ROGERS SAYS…` once, and this rule cuts it). US cases still
   lead; a Canadian case is support. A Canadian-dollar figure gets a JEFF note
   with the country and the US conversion (`{{JEFF PLEASE NOTE: CANADIAN CASE.
   ABOUT 17,000 CANADIAN DOLLARS, ROUGHLY 12,300 US.}}`), and the source log
   records the rate and date.
8. **Totals.** A show-wide total (`-THE PEOPLE IN THESE STORIES GOT HIT WITH OVER
   $33,000 IN BILLS.`) adds only figures that air, in US dollars (Canadian
   figures converted, never added silently), never money that was returned, and
   the source log shows the sum line by line. The 12/16 total didn't hold: the
   aired figures came to about $31,800, including $4,000 that was returned, and
   about $19,500 of it was Canadian.
9. **The close, in this order.**
   ```
   -SO I WANT YOUR GUARD UP… EVERY TIME YOUR "PHONE COMPANY" CALLS.
   -[THE TOTAL]
   -DON'T LET IT HAPPEN TO YOU… OR ANYONE YOU KNOW.
   -[THE SHARE LINE: SEND THIS TO SOMEONE YOU LOVE WHO…]
   -CHECK OUT OUR LATEST INVESTIGATION…
   -[ITS TOPIC, IN ONE LINE]
   -IT'S RIGHT HERE ON YOUR SCREEN.
   (((END SCREEN: [THE VIDEO])))
   -SEE YOU NEXT TIME.
   ```
   The first line names the scam's disguise. The next video defaults to the most
   recent F2 investigation, with a red `(((PRODUCER - CONFIRM NEXT VIDEO)))` cue;
   never leave an empty `NEXT VIDEO? NAME IT` cue.
10. **A spoken address in a clip gets a dip cue by default:**
    `(((EDIT - DIP AUDIO m:ss-m:ss: ADDRESS)))`. Ask only when the address is the
    point of the clip.
11. **Fewer JEFF notes.** 12 became 2 for seven stories. Keep a note only where an
    ad-lib could misstate a fact on that line (`references/jeff-notes.md`).
12. **CLIP COPY and RUNS, when convenient.** The FINAL added `· RUNS m:ss` to each
    source line and a `CLIP COPY –` transcript paragraph under each clip, plus a
    `PAUSE OPTION` cue on a long clip. Add them when the transcript is in hand;
    they are optional (`references/clip-contract.md`).

`check_bible.py` warns on a story with no `SO WHAT DO YOU DO?` or other takeaway,
Canada words in black copy, a total with no sum in the source log, `REMEMBER
THAT` / `SAME SCAM` openers, and generic reactions right after a clip.

## What the producer cut on 10/28

Learned from the 10/28 F2: Claude's draft against the team's preliminarily final
version. Full before/after pairs are in
`references/examples/producer-edits-2026-10-28.md`. The bones held: story order,
cases, the promise and its payoff, both protection lists, the guest block (the
promise and the protection lists were dropped on 12/16; see "The 12/16 edits").
What changed:

- **Jeff's own coverage comes first.** When he has covered the scam before, open
  the story with a first-person line that frames today against his warning
  (`-I'VE BEEN WARNING YOU ABOUT ONLINE CARD DECLINE SCAMS, BUT THEY STILL HAPPEN
  IN BRICK AND MORTAR STORES.`), and propose his video as that beat's clip ahead
  of any third-party explainer: `(((ROLL JEFF VIDEO - DEC 15, 2025 SHORT)))`
  (see `references/clip-contract.md`). His reporting history doesn't count
  against anything (it is always welcome). Never bury it in a JEFF note as "say so if you
  like."
- **Give one safety line in the intro, not the answer.** The draft held it
  back for the "one move" payoff; the team put it in the intro (`-BEFORE YOU
  HAND OVER ANOTHER CARD… CHECK WHETHER THE FIRST ONE WAS ALREADY CHARGED.`)
  and kept the fuller advice for later. **Limit (Jeff, 11/04):** one protective
  line, never the method. A how-to, a protection walkthrough or the full answer
  waits for the payoff point (how the *scam* works is taught before each case;
  see "The 12/16 edits") (see
  "Story shape: Jeff's notes (11/04)").
- **Air only the investigation the viewer needs.** Cut: who owns which brand,
  which company settled where, the headquarters door-knock clip, the lawyers'
  statement, the anonymous FTC-complaint case. A went from five outside clips to
  three plus Jeff's video. Corporate structure lives in JEFF notes. When a story
  has a guest and a viewer, plan **one** case, not two. The checker warns at four
  or more outside sound clips in a story.
- **The tease keeps the person generic and the scale national.** `AN
  82-YEAR-OLD RETIRED TEACHER` became `A WOMAN`; `FROM CALIFORNIA TO NEW MEXICO`
  became `IN STORES ACROSS AMERICA`; `A CLERK` became `AN EMPLOYEE` (it covers the
  spa too); `ANOTHER ONE` became `ANOTHER CARD`. Age and job are body details. The
  title line is just the date and day: `10/28 WED`.
- **Second person over B-roll.** With no victim on screen, put the viewer in the
  place: `-LATER THAT DAY SHE CHECKED HER BANK APP` became `-LATER YOU CHECK YOUR
  BANK APP AND BOTH CARDS ARE CHARGED.`
- **Hedges live in notes, not copy.** Cut: `SHE ASKED REPORTERS NOT TO USE HER
  NAME.`, `A COUPLE OF YEARS AGO,`, `ON STORES LIKE THESE`. When `SHE SAYS` already
  carries the attribution, a protective line in black is dead air. If dropping a
  date would make an old case sound current *and* change what a viewer does,
  raise it as an open decision instead of writing it in.
- **Say "red flag" about once a story.** `-HERE'S YOUR RED FLAG: YOUR BANK FLAGS A
  CHARGE AS FRAUD?` became `-WHEN YOUR BANK FLAGS A CHARGE AS FRAUD`. Keep the label
  for the line that matters most (here, the "one move" payoff); state the other
  takeaways as rules. The checker warns past one per story.
- **Name the scam in plain words, and let Jeff react.** Added: `-IT'S A CLASSIC
  PHISHING SCAM`, which also sets up the guest. Added: `UNREAL!` and `HAH! OKAY`.
  Reaction beats are welcome at every turn now (see "Jeff's point of view");
  they never carry a fact.
- **Viewer segments close with thanks and the tip line.** First name, when they
  sent it, then `-THANK YOU [NAME] FOR SHARING YOUR STORY. VIEWERS CAN SHARE TIPS
  WITH US AT INFO@ROSSENMEDIA.COM`. If the name isn't in yet, write `XXX` in the
  line and a red producer cue for it.
- **The pre-sponsor tease talks to the viewer.** `-NEXT… YOUR DOCTOR'S OFFICE IS
  OFFERING A FREE MEDICARE KIT? THINK AGAIN` / `-A FORMER SECRET SERVICE AGENT IS
  HERE TO TELL YOU HOW TO SPOT THIS COMMON SCAM.` Full sentences with verbs, not
  noun phrases. On F2 the 12/16 sponsor setup replaces it ("The 12/16 edits",
  note 6).
- **Fewer notes and cues.** 27 JEFF notes became 11; every survivor guards a line
  that still airs. Gone: the on-screen chat cue (taped F2), the guest
  pre-interview cue, answered producer cues. 12/16 cut again, 12 to 2: aim for
  a handful per show (`references/jeff-notes.md`).
- **Crop names out of borrowed B-roll.** Kyle, on the KOB 4 B-roll: crop out her
  name, it's a different case at the same store. Muting isn't enough; see
  `references/clip-contract.md`.

**When a cut removes something, check what depended on it.** The 10/28 cuts left
two gaps the writer should catch on any revision: a header that promised the
door-knock clip after the clip was gone, and a company named by the CBS clip
with its response cut. The company's response rule still holds. When asked to
cut, keep one response line (`-MAZAL'S LAWYERS SAY IT DOESN'T OWN OR OPERATE ANY
STORES.`), and rewrite or drop any header whose payoff left with the cut.

## Length

Size by the confirmed story count (`check_bible.py --stories N` does the same).
Measured bands and provenance in `measurements.md`.

- **A story:** front-loaded hardest — roughly 600–850 spoken words, a ceiling of
  about 50 bullets. A story reaching ~75 bullets means subtopics multiplied where
  people should have.
- **Each later story:** roughly 230–520 words, lighter as it goes.
- **Tease:** the open plus a headline block per story, about 60–80 words a
  story.
- **F1 (Friday live):** 10–12 pages; a content story of Wednesday quality with
  0–4 clip beats, sponsor, then the deals guest.
- **Call-in F2:** no length bands; follow `call-in-show-format.md`.
- **Reference point:** the 10/14 F2 as sent (three stories, no expert)
  measured 1,373 spoken body words and 9 clips; its draft ran 1,744 and the
  producer cut it down. Write to the per-story bands, not up to them.
- **Keep lines short.** Aired bullets average ~11.6 words; the team now wants
  them shorter (David, Oct 2026), so aim under that and split anything over 16
  words. Don't swing into fragments — one idea per line, ellipses as breath
  marks.
- **Graphics are story-type conditional** — 0–1 in a threat story, 3–4 in a
  list-shaped closer.

## Structure

Skeletons for every show shape are in `running-orders.md`. What governs
regardless:

- **Every story and every case starts on a new page.** Put a `[[PAGE BREAK]]`
  line between stories and between the cases inside a story (A1, A2, A3), so
  Jeff can see where each case starts. The checker warns when a red-flag line
  is followed by another clip with no page break between them.
- **Open each story on a hook, not its title.** The first lines under a story
  header must not restate the header in other words (`YOUR PLAN IS ENDING?` →
  `-INSURERS ARE ENDING PLANS`). Open on the most alarming fact, a person or a
  question the header doesn't already ask. The checker warns when an opening
  line shares most of its words with the header above it.
- **The first line after every clip is bold 23pt.** It is Jeff's re-entry
  point coming out of the video; the builder renders it that way
  automatically, so keep it a real line (the button), never a cue.
- **Guests leave by full name.** The thank-you line before any exit cue carries
  the guest's full name — `-COBI BLUMENFELD-GANTZ, THANK YOU.` — in case Jeff
  blanks on it. Applies to booked guests (experts, the deals guest); call-in
  callers keep whatever name the producer cleared. The checker warns when the
  line before an exit cue has only a first name.
- **The scam-story spine:** mechanics, victim clip, **the red flag**, expert,
  escalation (`BUT IT GETS WORSE`), tease + sponsor, scale beat (`THIS IS NOT A
  ONE-OFF`), your bank might not have your back, practical close. B is the same
  shape, shorter, often a screen demo. Lead with the most fear-inducing story,
  not the biggest dollar figure.
- **Every victim case ends on `-SO WHAT DO YOU DO?` and one rule (12/16) — a
  usable takeaway before the next case starts.** After the case's last clip
  button, one rule worded as a `DON'T` or `NEVER`: `-SO WHAT DO YOU DO? / -NEVER
  READ A CODE TO ANYONE WHO CALLED YOU. NOBODY.` Don't hold the advice for the
  guest or the end; the best-performing live shows
  hand the viewer something useful throughout (Ryan, Oct 8, 2026: "four clips
  run before any protection tip"). Ryan's word for this is "the tell" — producer
  shorthand. **Never put "the tell" on air**: it never appears in the aired
  transcripts, while `RED FLAG` appears about 40 times, in Jeff's own lines
  (`THAT'S A RED FLAG`, `RED FLAG NUMBER ONE`). There is no closing protection
  list (12/16): each case's rule is the advice. The rule is Jeff's line, not the expert's. The checker warns on
  three sound clips with no takeaway between them. **The label `RED FLAG` is
  optional (12/16 used none) and said at most once a story (10/28)**; the
  cases still end on a plain rule: `-WHEN YOUR BANK FLAGS A CHARGE AS FRAUD… BELIEVE YOUR
  BANK. NOT THE CLERK.`
- **Inside a story, lead with the case where the money is actually gone.** A
  real loss sets the stakes; a near-miss (stopped by a bank teller, caught in
  time) is a strong warning but lands second. Ryan, on 10/14: "Move the $26k scam
  first since the victim actually lost money." The header follows the lead case,
  so `COST HER $26,000` beats `ALMOST COST HER $50,000`. This orders *cases
  within a story*; the rule above orders *stories within a show*.
- **The super tease sells the story; it doesn't tell it.** Tease the threat and
  the question, never the answer: no red flags, no rules, no
  outcome a clip reveals, no "the letter is real, the call isn't" payoff. If a
  viewer could skip the show after the tease, it gave too much away. The
  checker warns when a tease line repeats a body red flag or rule.
- **The super tease's first two lines grab (Jeff, 11/11).** They are the
  hardest-hitting lines in the show. **No cold opens (producer, 12/8/2026: "We
  don't do cold opens like that").** The tease starts on its own 23pt header, a
  hook about the whole show's danger to the viewer, then Jeff straight to camera
  on the scam itself: the most unsettling thing about it and what it means for
  you (`YOUR PHONE COMPANY CALLS WITH A "REWARD"… IT'S A TRAP!! / THE PHONE THAT
  SHOWS UP AT YOUR DOOR IS REAL… AND YOU GET THE BILL!!`). Never an
  open-package cue, never an open over footage, and never lines narrating one
  case's clip ahead of the header, even when the outline names an open package.
  On 12/16 the producer rejected an open built on the lead case's clip ("I don't
  know why you keep leaning on it"); on 12/23 vTest she rejected an
  open-package cue plus two lines about case 1. A person in the tease is someone the
  viewer is `GOING TO SEE`, not `THIS FAMILY`. Then a quick run of the cases, one
  line each, the viewer's objection turned around (`AND BEFORE YOU'RE LIKE, "I'D
  JUST SAY NO"… YOU'RE GOING TO MEET A MAN WHO DID.`), and the biggest number. No
  promise. The full 12/16 shape (a scale-and-urgency header naming the brand,
  three lines on why it fools people, `YOU'RE GOING TO MEET…`) is in "The 12/16
  edits", note 5.
- **Frame the scam as broadly as its cases are.** Every noun in a story's header
  and tease lines has to be true of every case in it. When the cases come in
  different ways — one through a free sample, one through a cheap facial — name
  both (`A FREE SAMPLE OR A CRAZY DISCOUNT`) or step up a level (`STORE`, not
  `MALL`, when not every case is in a mall). Narrow framing shrinks the audience
  and is inaccurate about the cases it doesn't fit.
- **Experts are named only when booked.** If the user or the outline hasn't
  confirmed the guest, write `(EXPERT JOINS THE ROOM)` in the story, keep the
  tease generic (`A FRAUD EXPERT JOINS ME`), and carry the suggested name as an
  open decision: `(((PRODUCER - EXPERT NOT BOOKED. SUGGESTED: AMY NOFZIGER, AARP.
  CONFIRM OR CUT)))`. Never put an unbooked person's name or organization in
  black copy.
- **The sponsor goes after the victim's story, never inside it or on a
  cliffhanger.** **On F2 (12/16):** its own header quoting the victim, the
  data-breach logic, `-NOW THERE'S A WAY TO CHECK YOUR RISK LEVEL… AND IT'S FREE.
  CHECK THIS OUT!`, then `(((SPONSOR TEASE - KILL BANNERS)))` and `(((OMNIWATCH
  SPOT)))`; OmniWatch is not named in the copy and nothing teases what's next
  ("The 12/16 edits", note 6). **On F1**, until the producer says otherwise:
  tease what's next, then `BUT FIRST, A QUICK WORD FROM OUR SPONSOR`, then a
  personal bridge into OmniWatch. First read usually lands 13–20
  minutes in.
- **Break placement (producer, 12/8/2026): the first break lands 28–40% of the
  way into the show,** at a real story boundary. Estimate it before you place it:
  tease + spoken copy (about 150 words a minute) + clip RUNS up to the break,
  divided by the whole show. If the natural boundary falls outside the band, move
  the break to the boundary that lands inside it, and rewrite the sponsor bridge
  to come out of the story it now follows. On the 12/23 F2, after case 3 was
  about 47%; after case 2 was about 30%. A second break is fine at the next real
  story boundary. Disclose on
  air any guest who works for a sponsor or is related to staff.
- **Friday deals are not scripted.** The live-request pitch with specific
  examples (`YOU WANT A DYSON? TELL US.`) goes **before** the guest intro, then
  `TREY, WHAT'S GOING ON? LET'S GET RIGHT TO IT.` Ask for the deal list and
  prices if not supplied; **do not invent products or prices.** Quote the current
  price from the deal link, and say when a price is Subscribe and Save.

## Story shape: Jeff's notes (11/04)

Jeff's own notes on the 11/04 F2, the worked example with before/after lines
in `references/examples/jeff-notes-2026-11-04.md` (read it). They sit above
Ryan's retention rules below and agree with them; where an older rule here
says otherwise, these win. Headlines (note 4) are in "Mid-story headers" and
names (note 7) in "Build stories out of people".

1. **Build toward the payoff.** The opening states the **stakes**, never the
   full answer. A how-to, a walkthrough, a demo clip or
   the complete list of steps lands after the success story, the stakes and at
   least one complication have earned it. One protective line in the intro is
   fine (10/28); a tutorial is not. If the lead clip itself teaches the method,
   pick a different lead clip or trim it to the result. This note is about the
   *protection method*. How the scam itself works is walked through before each
   case (12/16).
2. **Show a real result early.** The first case in a story is its most
   compelling real outcome, before the scale numbers: the woman who found 108
   thousand dollars, then `SHE'S NOT ALONE. STATES ARE HOLDING ABOUT 70 BILLION
   DOLLARS.` In a threat story the real result is the loss (the money-gone case
   still leads); in a money-back or how-to story it is the win. Never open a
   story on a run of statistics with no person attached.
3. **Every clip adds something.** For each clip, write in your head what it
   adds: **evidence** (proves the claim, or a bigger version of it), **stakes**
   (it is worse, or closer to the viewer, than we thought), or a **development**
   (a new turn: the company's response, why it isn't fixed, the next risk). Two
   clips with the same answer: cut one, and flag it, since it changes the
   outline. Clips may share a theme, but the copy around them never re-proves
   the same point (11/04 ran the shelf-versus-register price comparison three
   times).
4. **Rebuild energy coming out of every clip and into every topic.** The bold
   re-entry line after a clip is a reaction **plus a forward pull**: what the
   clip proved, then why to keep watching (`A LOT OF NERVE… AND IT GETS WORSE IF
   YOUR MONEY WAS IN STOCK.`). Never re-enter on a date, a hedge or an
   attribution (`THIS WAS BACK IN 2021.` / `SHE SAYS THAT'S WHAT A MANAGER TOLD
   HER.`); those go in a JEFF note or the setup. Every change of topic opens on a
   line that gives a fresh reason to stay, not a recap of what just happened.
   Every clip gets a button, including the last one before the close.
5. **Keep momentum after each payoff.** Once a question is answered, the next
   line opens the next complication, risk or takeaway. 11/04 did this well:
   after the free search, `FINDING YOUR MONEY IS STEP ONE… GETTING IT CAN BE
   HARDER`; after the state-seizure case, `AND THE MINUTE YOU START LOOKING… SO
   DO THE CROOKS`. A story only ends on its close or its rule,
   never on an answer with nothing after it.

`check_bible.py` warns on one-off first names, header formula misses,
stat-led story openings, flat re-entry lines and a walkthrough cue in the
first third of a story. Read the rest.

## Grab, evergreen, amp up: Jeff's notes (11/11)

Jeff's notes on the 11/11 F2, with before/after lines in
`references/examples/jeff-notes-2026-11-11.md` (read it). They extend the 11/04
notes above; where an older rule here says otherwise, these win.

1. **Grab people at the top.** The first two spoken lines are the most
   startling thing about the scam, said plainly to camera, and what it means for
   the viewer. (Since 12/8 never over footage: no cold opens; see "The super
   tease's first two lines grab".) (`-A BURGLAR… CRAWLING ACROSS SOMEONE'S LIVING ROOM. AND THE FAMILY
   WASN'T HOME.`). The command hook can come third. No warm-up line, no date,
   no `BEFORE YOU…` ahead of the picture.
2. **Evergreen.** No holidays, seasons or relative dates in spoken copy (`THIS
   HOLIDAY SEASON`, `THIS FALL`, `THIS SPRING`, `LAST DECEMBER`, `LAST YEAR`,
   `THIS WEEK`). A case's date goes in a JEFF note. Only when leaving it out
   would mislead a viewer about what to do, say the year (`IN 2024`), never a
   relative date. The peg picks the story; the copy doesn't carry it. This
   replaces the old `LAST YEAR` / `LAST FALL` dating rule.
3. **The tease shows the viewer who they'll see.** `YOU'RE GOING TO SEE THIS
   FAMILY'S OWN CAMERA… CATCH A BURGLAR…` / `YOU'LL MEET A NEIGHBOR WHO…`, never
   `THIS FAMILY…` (nobody is on screen yet). `THIS WOMAN` is for the body, over
   the video. Still no names, still generic (11/04, 10/28).
4. **Amp up between videos.** The line that brings in each clip after the first
   escalates and moves the story forward: scope (`AND NOW IT'S SPREADING`),
   speed (`THEY DIDN'T EVEN WAIT A DAY`), closeness (`RIGHT UP TO YOUR DOOR`) or
   severity (`BUT IT GETS WORSE`). Climb the outline's Climb axis out loud.
   Place and date never open a new clip (`THIS WAS LAST YEAR, IN LOS ANGELES` is
   flat twice over).
5. **No outlets in spoken copy** (see "Outlets" above).

`check_bible.py` warns on dated lines, `THIS …` people in the tease, a stretch
between two clips with no escalator, and any outlet in a spoken line. Note 1 is
judgment: read the first three spoken lines against the scam's most startling fact.

## Retention: Ryan's structure rules

Ryan's notes on the 10/09 F1 (`references/examples/ryan-notes-2026-10-09.md`,
read it) extend his 10/14 notes in Structure above (a takeaway after every case,
the money-lost case first; the tease promises were dropped on 12/16). They are the layer
above line voice: **make the logic easy to follow, and
give every segment a reason to keep watching.** The line-level rules above make
a page sound like Jeff. These make a viewer stay to the end. The reviewer checks
every one of them.

### 1. Spell out why now, as a chain

When a story hangs on news (plans cut, a law, a recall, a data breach), say how
the news creates the scam, in plain words, early: **news → confusion → the
scammer's opening.** "Plans are changing. People are confused. And confusion is
exactly what scammers wait for." Then one line that anchors it and doubles as a
hook: `THE LETTER IS REAL. THE CALL ISN'T.` Without the chain, the news and the
scam read as two separate stories. The outline's `Why now` line is where this
comes from.

### 2. Never hand the viewer a reason to leave

Early in a video, any line that says "this doesn't apply to you" is permission
to leave: `IF YOU HAVE ONE… LISTEN UP`, `IF YOU'RE ON ORIGINAL MEDICARE… YOU'RE
NOT LOSING ANYTHING`. Keep the fact and flip the conclusion: `BUT DON'T GO
ANYWHERE. THE SCAMMERS DON'T CARE WHICH PLAN YOU'RE ON… THEY'RE CALLING
EVERYONE.` Widen the audience instead (the debit card episode: these scams
aren't just attacking seniors, they're attacking everybody). Watch for quiet
narrowing in tips too: "check your Medicare statement" becomes "…or your plan's
statement." `check_bible.py` warns on exclusion phrases.

### 3. Every transition names the connection

A jump from one subject to the next (letters → calls) says how they connect, or
it's a spot where viewers drift. Quote the scammer (`"YOUR PLAN IS ENDING."`),
tie it back (`SOUND FAMILIAR? IT'S THE SAME THING THE REAL LETTER SAYS.`), then
the proof number.

### 4. Every segment opens on a hook, not a label

`HERE ARE THE THREE SCAMS`, `SCAM NUMBER TWO…`, `THE SCARIEST OF THEM ALL` are
labels: they tell viewers where they are, not why to stay. "Scariest" is a
promise viewers have heard a thousand times; **the specific reason it's
scariest is the hook.** This extends "Mid-story headers are turns, not labels"
to segment openers and bridges.

- **Bridges say why the next one is worse.** Find the axis the segments climb
  on. On 10/9 each scam asked less of the viewer: the phone (you can hang up) →
  the mailbox (`NEVER ANSWER UNKNOWN NUMBERS? THIS ONE DOESN'T NEED YOU TO.`) →
  your own search (`THOSE TWO COME TO YOU. THIS ONE, YOU GO LOOKING FOR.`) →
  your statement (`THOSE THREE NEED YOU TO DO SOMETHING. THIS ONE DOESN'T.`).
  Order the segments so the axis climbs.
- **Move buried hooks to the top.** A striking fact mid-segment (`STOLEN
  MEDICARE IDENTITIES SELL FOR AS LITTLE AS 8 DOLLARS`) opens the segment,
  against the big number. A curiosity hook (`THE FAKE CARD LOOKS NICER THAN THE
  REAL ONE. AND THAT'S THE GIVEAWAY.`) leads; the reveal comes inside.
- **Don't play coy about what the open already revealed.** If the tease
  named the catheters, `WAIT UNTIL YOU HEAR WHAT HE WAS BILLED FOR` insults the
  viewer. Make it a callback: `REMEMBER THE VETERAN FROM THE TOP OF THE SHOW?`

`check_bible.py` warns on label openers.

### 5. A red flag has to work for the people the scam targets

Test every red flag against the viewer the scam is aimed at. `NO LETTER? DON'T
BELIEVE THE CALL` fails everyone who did get a real letter, and for them it
confirms the scammer's story. Add the move that works for everyone: `EVEN IF
YOUR LETTER IS REAL, YOU DON'T FIX IT WITH THE PERSON WHO CALLED YOU. HANG UP.
CALL … YOURSELF.` **Safety-critical moves go in the segment, not after the
guest**: viewers who leave early still leave protected.

### 6. Resolve every segment before the bridge

Each segment runs **hook → setup → clip → button → the red flag → what to do →
bridge**. Never leave a segment on fear with no move, and never cut to a sponsor
from one: viewers who leave at the ad leave scared and unprotected. One action
line is enough (`DON'T CALL THE NUMBER ON IT. REPORT IT TO 1-800-MEDICARE.`).
On 12/16 the rule is `-SO WHAT DO YOU DO?` plus one `DON'T` or `NEVER`; there is
no closing list or recap.

### 7. Name the payoffs before the ad

The tease before `BUT FIRST, A QUICK WORD FROM OUR SPONSOR` names two or three
specific things still ahead, by name: `FACEBOOK. A JOB SCAM. THE MICROSOFT
SCAM.` (envelope episode). A generic `STICK AROUND` gives no reason to sit
through a read. `check_bible.py` warns when the lines before the sponsor carry
no specifics. **This holds on F1 only.** On F2 the 12/16 sponsor setup replaces
it: no "next" specifics ("The 12/16 edits", note 6).

### 8. Guests: safe scripted answers, then Jeff's bottom line

A guest's scripted answer gets the same safety check as Jeff's lines (the 10/9
"do nothing" answer would have cost viewers drug coverage). After `(((GUEST
EXITS)))`, Jeff restates the takeaway in one or two lines: `SO HERE'S THE
BOTTOM LINE: NOBODY LEGITIMATE CALLS YOU FIRST. YOU CALL THEM.`

### 9. Say it precisely: the comments fact-check us

Lines that are almost right are exactly what the comments catch.
- **Who issues what.** `IF YOURS IS PLASTIC, IT'S A FAKE` alarms people holding
  a real plastic plan card. Say which issuer: `THE ONE FROM MEDICARE ITSELF`.
- **Rules with exceptions.** `.GOV EVERY TIME` is true for Medicare's own site,
  but the sponsor isn't a .gov: `ANYTHING ELSE IS A PRIVATE COMPANY. THAT
  DOESN'T MAKE IT A SCAM. BUT IT ISN'T MEDICARE.`
- **Don't contradict our own advice.** After telling viewers not to trust codes
  and links that show up unexpectedly, a QR code needs a line one beat before
  it: this one is ours, you watched us put it up, you know where it goes.
  `check_bible.py` warns on a QR cue without it.
- **Dates agree across the show.** `IT'S OPEN ENROLLMENT` in the open and `OPEN
  ENROLLMENT HASN'T EVEN STARTED` later can't both be true.
- **Don't blame the evidence.** The statement isn't "lying to you"; it shows you
  the fraud.

### 10. Show it, don't just say it

The strongest retention device in our hits is Jeff's own phone or computer,
mirrored, with "let's do this together." When a tip can be done live (search
"Medicare" and count the Sponsored results, open the settings menu, check the
statement), write it as a demo: `LET ME SHOW YOU. PULL UP MY PHONE.` /
`(((LIVE DEMO: JEFF'S PHONE MIRRORED)))`, plus a red cue to rehearse it. When
there's a real-versus-fake, put them side by side: `(((POP UP: FAKE CARD NEXT
TO A REAL ONE)))`. On a taped F2, offer a screenshot or a graphic as the
default (10/28: "a screenshot or graphic but definitely nothing live") and
write the live demo only when the producer asks for one.

### 11. Seed the chat and write the close

- **Seed the chat (live shows only; never on a taped F2).** After `JOIN THE CHAT`, one specific on-screen
  question as a red cue: `(((ON SCREEN: HAVE YOU GOTTEN ONE OF THESE CALLS? WHAT
  DID THEY SAY?)))`. A second in the first half can feed the guest; write `JEFF:
  (READS ONE QUESTION FROM THE CHAT)` into the guest block. Where-are-you-watching-
  from stays Jeff's ad-lib.
- **Write the close.** The 12/16 order ("The 12/16 edits", note 9): the
  guard-up line, the total, `DON'T LET IT HAPPEN TO YOU… OR ANYONE YOU KNOW.`,
  the share line (`SEND THIS TO SOMEONE ON MEDICARE… BEFORE THEIR PHONE
  RINGS!!`; never "your parents"), `CHECK OUT OUR LATEST INVESTIGATION…` with its
  topic, `IT'S RIGHT HERE ON YOUR SCREEN.`, the `(((END SCREEN: …)))` cue, and
  `SEE YOU NEXT TIME.` On a Friday it closes the content half, right before the deals handoff
  (`OK. NOW LET'S SAVE YOU SOME MONEY!!`), as in Ryan's revision; the deals half
  is unscripted. The ending closes; it doesn't dissolve.

## Voice

Full rules in `references/line-rules.md`; corpus tables in `measurements.md`.

- **ALL CAPS is prompter ergonomics, not style.** He is scanning, not reading.
- **Spikes, not a plateau.** `!!` and `!!!` on roughly one spoken line in eight
  (the checker errors below 0.08); `???` on a handoff question where it earns it,
  0–2 per document; **inline bold** on the words to hit, with a countable target
  (a name, a figure, the trick); a few lines that break the dash pattern to stand
  alone. Re-read the paraphrase test before adding any of it.
- **He says `you`, not `consumers`.** `right now` is the most characteristic thing
  he says. No anchor connective tissue, no hedging, no formal register.
- **Tone: not PG, not bleak.** Grim material, deaths included, is allowed when it
  is genuinely the story — but don't build unbroken dread. He swears
  occasionally; don't sanitize his voice and don't manufacture profanity.
- On air, soften the most violent verbs. No place names on people (see "No
  places on people").

### Jeff's point of view (producer, 11/29/2026)

The 12/16 bible came out accurate and well built, and the producer said it didn't
sound like our bibles: "something is missing." Set beside the team's own edited
bibles from across 2026 (`references/examples/voice-2026-team-bibles.md`), what was
missing was Jeff. The rules that kept drafts careful (a first-person cap, short
lines, cutting tags, three-line company responses) had sanded him out. Write these
in every bible; they replace the old first-person cap.

- **Jeff takes a side, all the way through.** Anger at the crooks, delight when
  they're caught, a personal stake, a "you and me" moment: `I HATE SCAMMERS, BUT I
  LOVE IT WHEN THEY GET BUSTED`, `I LOVE SHOPPING AT COSTCO. SO THIS ONE MAKES ME
  ANGRY.`, `THIS SCAM IS GENIUS… AND EVIL`, `PEOPLE LIKE YOU AND ME HAVE HAD ENOUGH.`
  A reaction at each turn, specific to that case. Never invent his life, his
  accounts, his habits or a past report he didn't do.
- **Say the genius of the scam out loud, once, early.** The team explains the
  psychology: `THIS IS THE GENIUS OF THE SCAM… ZELLE REALLY DOES HAVE TRANSFER
  LIMITS… IT'S PSYCHOLOGY. THEY'VE TOLD YOU SOMETHING TRUE… SO YOU ASSUME THE NEXT
  THING THEY TELL YOU IS TRUE, TOO!` Find the true thing the scam leans on (the
  phone is real; the email really comes from PayPal) and name it.
- **A "here's how it works" run before every case (12/16).** Second person,
  present tense, step by step (`YOU GET A QUOTE, PAY THE FEE… THEN ON MOVING
  DAY…`), 4–8 lines on that case's twist, then `IT JUST HAPPENED TO THIS
  [MAN/WOMAN].` and the clip.
- **Lead-ins carry a tag** (see "Lead-ins are short, and they carry feeling").
- **Feeling goes before a story (12/16):** `THIS ONE MAY BE EVEN SCARIER.` /
  `HERE'S HOW FAR THEY'LL TAKE IT.` After a clip, react to the specific fact,
  never a general `I HATE THIS ONE.`
- **Re-entry lines react, then say what it means.** The bold first line after a
  clip is a gut reaction plus the meaning: `THEY BLOCKED THEM IN!! THAT'S NOT ONE
  THIEF. THAT'S A CREW!!` / `30 MINUTES!! THAT'S HOW FAST YOUR MONEY CAN BE GONE!!`
  Not a restated number alone.
- **Company responses in one line.** `THEY'RE CHARGED… NOT CONVICTED.` / `COMCAST
  CREDITED THE MONEY BACK… AND SAYS IT ADDRESSED THE EMPLOYEE.` Every required
  response still airs; it just doesn't take three lines.
- **A scale line.** `THIS ISN'T ONE COUPLE. IN LOS ANGELES, POLICE COUNTED MORE
  THAN 140 VICTIMS!!` / `IT'S EXPLODING… IT'S HAPPENING EVERYWHERE!!`, built on a
  sourced figure, scoped to what the figure covers.
- **Headers short and hot, ending on `!!` where it fits:** `SAY NO TO THESE
  CREWS… AND THEY CAN TURN ON YOU!!`, `HERE'S WHERE IT REALLY GETS DANGEROUS!`
  Still no spoilers.

## Leave the document open

A bible is a working document the team marks up. Carry **two or three open
decisions** as red production cues, at the places where the call genuinely isn't
yours:

```
(((DECIDE CLIP A OR B - A IS THE VICTIM INTERVIEW, B IS THE BUST)))
(((JEFF - GRAPHIC HERE, OR DO YOU WANT TO RAPID-FIRE THE LIST?)))
(((PRODUCER - CONFIRM THIS FIGURE BEFORE AIR, SINGLE SOURCED)))
```

Open decisions are staging and preference calls. They are not a licence to leave
research undone.

## Research and honesty

Sometimes the stories arrive with the request; sometimes only a topic does.
When researching, go to primary sources — FTC, BBB Scam Tracker, FBI IC3, state
AG, CFPB, court filings, company statements. Exact figures with source and date.
Named victim cases and expert quotes, preferring original local reporting.
Confirm recency.

- **Never invent a quote, statistic, victim, source, identity detail or clip.**
  If it cannot be found, say so and flag it. Mark anything single-sourced.
- **A source's caution is a constraint on the copy.** When the pre-bible or
  outline says "never imply X," "use no figure," "attribute every time," or
  "keep it alleged," the bible obeys it in the tease, the runways, the buttons
  and the headers — and the source log records how.
- **Police department and jurisdiction must be exact** in arrest stories. Never
  frame a past-tense reversal in the present tense. Stats tied to an expert or a
  report go to the right source, not a paraphrased one.
- **You cannot watch video.** You can describe a clip from its transcript or
  description. You cannot confirm what's on screen or time a moment. Say so.
- Live numbers (view counts, prices) are pulled on show day; mark them.

## Output — two files, under the standard bible title

1. **The bible** `.docx`, built with `scripts/build_bible.py` and confirmed with
   `scripts/verify_format.py`. Black is what Jeff says; red is a production
   instruction. No sources section inside it — a citation may go inline as a
   hyperlink on the named source, nothing more.
2. **The companion source log** `.docx`, built with
   `scripts/build_source_log.py`. One row per added claim, with its status
   (CONFIRMED / PARTIALLY CONFIRMED / UNVERIFIED / CONTRADICTED), source URL and
   scope note; plus the clip table — beat id or clip number, orientation, role,
   candidate URL, timecodes (FINAL), and what the clip is known to show and from
   what (transcript, title, description). Every caution flag carried from the
   input gets a row saying how the copy honours it.

**Document titles (producer, 10/14/2026).** Every deliverable's Google Doc / Drive name and file name uses the standard title. A local file name writes `/` as `_`, because a file name can't hold a slash.

| Stage | Title | Example (Drive) | Example (local file) |
|---|---|---|---|
| Pre-bible | `Prebible <SHOW> <M/DD>` | `Prebible F1 10/16` | `Prebible F1 10_16.docx` |
| Outline w/ videos | `Outline <SHOW> <M/DD>` | `Outline F1 10/16` | `Outline F1 10_16.docx` |
| Bible | `<SHOW> <Day> <M/DD> -- <Working Title>` | `F1 Fri 10/16 -- Your TV Is Watching You` | `F1 Fri 10_16 -- Your TV Is Watching You.docx` |

`<SHOW>` is `F1` (Friday live) or `F2` (the Wednesday show); `<Day>` is `Fri` or `Wed`; `<Working Title>` is the A story's working title. The bible's source log adds ` -- SOURCE LOG`; a draft bible adds ` -- DRAFT`. One pre-bible covering two shows: `Prebible F1 10/16 + F2 10/21`.

```
F2 Wed 10_14 -- He Said He Was Tom Selleck.docx
F2 Wed 10_14 -- He Said He Was Tom Selleck -- SOURCE LOG.docx
```

Format detail in `docx-format.md`.

The chat reply is short: first the **director rounds** in a line each (what
each round changed), then the **review loop** summary (rounds run,
BLOCKERs fixed with before → after, any still blocking, and the count of notes
left for the producer), then the stage, anything assumed (story count), any clip
change against the outline, anything declined and why, the open decisions, and
what in the source log needs a human before air. The run folder keeps the
research packet, every draft round, `REVIEW_NOTES.md` (the director's notes) and
`REVIEW_LOOP.md` (the loop's log).

## Do not over-correct

Recent drafts got real things right; fixing everything above must not cost
them: teaser architecture and separators; the like/subscribe close; the sponsor
tease at a real story boundary; mechanism reveals that pass the paraphrase test;
and the **operational specificity** — exact click paths, the settlement URL, the
hotline numbers — which lives in the walkthroughs and each case's rule.

## Producer one-offs are not rules

The producer sometimes keeps a line the reviewer flagged because she likes how it
sounds. In the sent 10/14 bible she kept `THIS REPORTER CAUGHT ONE STORE IN THE
ACT`, `ONE OWNER GOT BUSTED!!`, the 50-OR-60 number in both the tease and the
header, and the CBS clip's out point. Those were one-offs. **Do not copy them
into new drafts**: write the careful version (accused framing, payoff held for
the clip) and let the producer choose the louder one.

## Self-check before delivering

Run `python3 scripts/check_bible.py draft.md --day wednesday --stories 2 --stage draft`
(adjust day, story count and stage) and clear every ERROR. Then read for what a
script can't see:

- The user's instructions — show day, story count, guest, stage — were followed,
  and anything assumed is stated in the reply.
- The process in `writing-team.md` ran: a research packet exists, the writer
  read the voice guide and three aired livestreams before drafting, and every
  director note named a problem and a move, not a line. No line in the bible
  comes from the brief or the packet.
- Every clip window was read whole, plus about 20 seconds after the out: no phone
  number, address or minor, and no accusation left unanswered.
- No header, runway, pre-sponsor tease or `NEXT` line gives away an outcome the
  clip delivers. Accused people stay accused everywhere, including the tease.
  Every refund, demo and rule is stated no bigger than the source.
- Every piece of advice works for the people the scam targets.
- Every caution flag from the input is honoured in the copy, including the
  tease, and logged.
- Every person is introduced by identity drawn from the source, with nothing
  added to make them vivid, and no one-off subject is named (`THIS WOMAN`, not
  `SHERRI`).
- Jeff's 11/04 story-shape notes: the opening sets the stakes without teaching
  the protection method; each story opens on its strongest real result; every clip adds evidence, stakes or
  a development, with no point proved twice; headers name the subject first and
  end on the viewer; every re-entry line and topic change gives a reason to keep
  watching; every payoff is followed by the next complication or takeaway.
- Jeff's 11/11 notes, as amended 12/8: the tease opens on its own header, no
  cold open; the first two spoken lines are the scam's most startling fact; nothing dates the video (no holidays, seasons or
  relative dates); the tease shows people the viewer is `GOING TO SEE`; every
  clip after the first is brought in on an escalator; no outlet in any spoken line.
- No setup spoils its clip; no setup asks a question the clip can't be shown to
  answer; no setup is interchangeable.
- Mid-story headers are sayable and climb.
- The `line-rules.md` checks pass: command hook, cue + verdict in and a button
  out of every clip, each case's rule, the sponsor setup (F2) or tease and bridge
  (F1), the company's response, no doesn't-say words.
- No unbooked expert named in black copy; guest names match between copy and
  cues.
- Every aphorism candidate the checker named has had the paraphrase test.
- Jeff's point of view at every turn ("Jeff's point of view"): reactions,
  opinions, a personal stake, nothing invented about his life, his accounts or his
  habits. The genius of the scam named once, a "here's how it works" run, re-entry
  lines that react and then say what it means, one-line company responses, a scale
  line. Read against `references/examples/voice-2026-team-bibles.md`.
- Two or three open decisions left for the team.
- Lines are short; no stat runs with nothing on screen; every story opens on a
  hook, not its title.
- The super tease's first lines match the opening video, and the tease gives
  away no red flag, step or outcome.
- `[[PAGE BREAK]]` between every story and every case; each guest leaves by full
  name.
- JEFF PLEASE NOTE comments carry what Jeff must know but not say — short,
  anchored on their line.
- Both files exist under the standard bible title (`F2 Wed 10_14 -- <Working Title>`).
- FINAL: clips match the outline, numbered in air order, `OUT:` and the red
  source line from the clip blocks, nothing added, cut or swapped without saying
  so.
- The producer's cuts (`What the producer cuts before it goes to Jeff`): no news
  outlet in any spoken line, lead-ins included (Jeff, 11/11); victims as `THIS WOMAN`/`THIS MAN` unless the story develops them;
  state, not town; no `YOUR PARENTS`; the tease and every `NEXT,` line hold the
  payoff back; no story's body opens on its tease headline; no slate or
  like/subscribe housekeeping copy.
- Ryan's retention rules (`references/examples/ryan-notes-2026-10-09.md`): the
  why-now chain said early; no line hands viewers a reason to leave; every
  transition names the connection; segment openers are hooks and each bridge
  says why the next one is worse; every red flag works for the people the scam
  targets; every segment ends on what to do before the bridge or sponsor; the
  F1 pre-sponsor tease names specific payoffs (F2 uses the 12/16 sponsor setup); Jeff restates the takeaway after the
  guest; precise claims (issuer, exceptions, QR line, dates that agree); a live
  demo where a tip can be shown (screenshot or graphic on a taped F2); an
  on-screen chat question on live shows only; a written close.
- The 10/28 edits (`references/examples/producer-edits-2026-10-28.md`): Jeff's
  own coverage opens the story and is proposed as a clip; one safety line (not the method) is in
  the intro; one case per story with a guest; headers are warnings or scope
  escalations, never state-led; the tease person is generic; second person over
  B-roll; no hedge lines in black; `RED FLAG` at most once a story; viewer segment
  ends on thanks plus INFO@ROSSENMEDIA.COM; a handful of JEFF notes; a crop cue
  on borrowed B-roll; no header or accusation left dangling by a cut.
- The 12/16 edits (`references/examples/producer-edits-2026-12-16.md`): no
  closing protection list and no tease promise; every case runs walkthrough →
  `IT JUST HAPPENED TO THIS…` → clip → one outcome line and one company line →
  `SO WHAT DO YOU DO?` and one rule; escalation openers before stories, no
  generic reactions after clips; no `REMEMBER THAT` or `SAME SCAM` recaps; the
  tease shape; the F2 sponsor setup; no Canada on air; the total adds up in one
  currency with the sum in the source log; the close in order with an
  `END SCREEN` cue; a dip cue on any spoken address.
- The review loop ran (or the producer waived it): BLOCKERs fixed or listed as
  still blocking, no WARNING or NOTE "fixed", any clip change stated and
  mirrored in the outline, `REVIEW_LOOP.md` written.

Then build and verify:

```bash
python3 scripts/build_bible.py draft.md "F2 Wed 10_14 -- He Said He Was Tom Selleck -- DRAFT.docx"
python3 scripts/build_source_log.py sources.md "F2 Wed 10_14 -- He Said He Was Tom Selleck -- SOURCE LOG.docx"
python3 scripts/verify_format.py "F2 Wed 10_14 -- He Said He Was Tom Selleck -- DRAFT.docx"
```
