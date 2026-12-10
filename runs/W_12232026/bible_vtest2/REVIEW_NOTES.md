# Pre-air review: draft_v2.md (F2 Wed 12/23, Caught on Camera Credit Card Scams V3)

Reviewer: fresh pass, rossen-bible-final-reviewer standards. Scope: BLOCKERs only, then a short WARNING/NOTE list.
`check_bible.py --stage final`: no errors. Its warnings are the known ones (7 clips, 996 words, 86-word tease, aphorisms), plus line 54's short runway, which is a NOTE.

**Verdict: READY WITH FIXES (1 BLOCKER).** You also need to correct one JEFF note at Houston. It doesn't change what airs, but the note tells Jeff something false.

---

## BLOCKER

### B1. Case 5, header after clip 6: `**$20,000** IN UNDER 30 MINUTES!! WITH A CARD HE WATCHED GET CUT IN HALF!!`
- **Why:** Jeff states the time as fact, but it is only the man's own claim from clip 6 ("a little over $20,000 in less than 30 minutes"). FOX 26's own web story on the same case, from the same outlet, gives a different time: "Within an hour and half, $20,000 had been taken from Scott's account using ATM's at two HEB's and a Kroger" (published Jul 1, 2025). A same-scope source contradicts a figure Jeff says in his own voice, so this is CONTRADICTED under the skill.
- **Fix direction:** Attribute it to him, or drop the time. For example: `HE SAYS **$20,000** WAS GONE IN UNDER 30 MINUTES!!`, or `**$20,000** GONE… WITH A CARD HE WATCHED GET CUT IN HALF!!`. Leave the clip's own "in less than 30 minutes" as it is: it's his words. Update the F25 row in sources.md to say "his account; FOX 26 web says within 1.5 hours".
- **Source:** https://www.fox26houston.com/news/wells-fargo-bank-scheme-another-victim-comes-forward-has-video-one-alleged-fraudsters. I read it through a fetch summarizer, so a human should confirm the sentence on the page before air.

---

## Houston open question: settled

**Is the doorbell-camera man a named victim in FOX 26's charge story? Yes. High confidence.**

- g5_NEjBuIlk is titled "Wells Fargo scheme: Another victim comes forward" (YouTube oEmbed). It matches the FOX 26 web article at `/news/wells-fargo-bank-scheme-another-victim-comes-forward-has-video-one-alleged-fraudsters` (Jul 1, 2025). That article names the victim as **Scott Merovitch** and gives the details that match: a 37-year customer, the call on May 16, the doorbell (Ring) video of the woman cutting his card in half, and $20,000. The approved outline already names him (outline.md A8).
- The charge story is "Woman accused of posing as Wells Fargo employee to scam 2 Houston customers out of thousands" (FOX 26, Feb 27, 2026; the web twin of 6l5tMMJzKb8, "Fake bank worker scam suspect charged"). It says:
  - "Last summer, Sharon Schoolcraft and Scott Merovitch told us two very similar stories…"
  - "Merovitch reported losing roughly $20,669…"
  - **"Police say Merovitch and Schoolcraft were able to identify her as the woman who came to their homes."**
- **One caveat:** the article doesn't quote charging documents. It doesn't say in so many words that the Harris County counts cover Merovitch's case. It does say police say he identified her as the woman at his door.

**What should change**

1. **The JEFF note before clip 7.** It currently reads: `{{JEFF PLEASE NOTE: Charged Feb 2026 in Harris County, with similar allegations in Brazoria County. Nothing ties her by name to this man's doorstep: never say she's the woman at his door.}}`. That's now false. Replace it with something like: `{{JEFF PLEASE NOTE: Charged Feb 2026 in Harris County, similar allegations in Brazoria County. FOX 26's charge story names this man as one of her two alleged victims, and police say he identified her as the woman who came to his home. She's charged, not convicted: tie her to his door only as "police say," never "she's the woman who robbed him."}}`
2. **The spoken copy is safe as written.** "Police later charged a woman in this scheme", "he wasn't the only one" and "both victims" are all accurate; "both victims" is him and the second victim. If the producer wants it, a stronger option is: `-POLICE SAY HE PICKED HER OUT… AS THE WOMAN AT HIS DOOR.` That's the producer's call, not a required fix.
3. **Matching notes in other files.** Update sources.md (the Case 5 / F26 row: "never the woman at his door") and the F26 "Limits" note in ../bible_vtest/research_packet.md so the next pass doesn't reintroduce the old guard.

---

## Checks that passed (no blocker)

- **Item 1, facts and framing.** Every number in Jeff's copy traces to sources.md or the packets, apart from B1:
  - 73 transactions;
  - about 11 bucks, said as "researchers say";
  - $3,180 recovered;
  - more than 100 victims in one county;
  - $20,000 itself, which is fine; only the 30 minutes is the problem.

  The charged people carry "police say" / "deputies say" / "charged". The TikTok man's claims all carry "he says" or are his own words in clip 3. His "didn't even do a fraud check" stays in his clip only.
- **Item 2, the rules.** All five are correct, different from each other, and work before the first dollar leaves:
  - reader check (FBI);
  - no debit at the pump; pay inside, or credit and tap (FBI / FTC);
  - never hand your card over at the door (AARP);
  - hang up when "your bank" says it's sending someone (CBS 8 / IC3 / AARP);
  - never let anyone "destroy" your card, and call the number on the back yourself (IC3).

  None of them repeats a scammer's script. Each one counters what the scammer said in that case.
- **Item 3, rideshare drivers.** The drivers are framed as innocent three times: the header, "has no idea", and "no innocent driver" at case 5. Clip 5's sound says "entirely unwitting". No app brand names in black copy or in the clip copy ("ride share service" is generic).
- **Item 4, Houston.** The copy never says the charged woman was at his door. It goes further than it has to, as settled above.
- **Item 5, gas-pump line.** `IT COPIES YOUR CARD… AND A COPIED CARD CAN BE USED FAR FROM THAT PUMP` is fairly supported as a general mechanism, not an overclaim. The FTC gas-pump alert says skimmers "grab data off a credit or debit card's magnetic stripe" and "Criminals sell the stolen data or use it to buy things online". Skimmed data being used to make counterfeit cards is standard FBI/IC3 language. The line is general. His three-states claim stays attributed after the clip ("that's what he says he woke up to"), so the copy never says a pump skimmer hit him. sources.md cites only the FBI for this row; add the FTC quote (W6). The FBI page returned 403 from this container, so I couldn't re-read its exact wording this pass.
- **Item 6, mechanics.** All five cases have a header and a runway. Clips 1–7 each have a cue with orientation (clip 3 VERTICAL), `OUT:`, a red source line with timecodes and RUNS, and a CLIP COPY line ([PENDING] where expected). Page breaks fall between the cases and around the break. Two red producer cues. The checker reports no errors.

---

## WARNINGS / NOTES (one line each)

1. WARNING: Case 4 runway, `SO WHO SENT THEM?`, is the kind of "so who/so how" runway question the producer banned (vTest packet, note 1). State it instead.
2. WARNING: Case 5 walkthrough, `SOMEONE'S COMING TO DESTROY YOUR CARD, THEY SAY`. F25 only says she arrived with a matching code and cut the card. Confirm the caller said "destroy" when clip 6 copy is pulled, or generalize.
3. WARNING: Case 1 runway states what the Lowe's men did (`ONE OF THEM BLOCKS THE VIEW`) with no attribution, and one of them is charged. Add "deputies say" once.
4. WARNING: Clip 7, 1:24–1:47, has the victim saying "she was the person who was stealing". Confirm the charged woman's name and mugshot are off screen in that window, or blur them as clip 4 does.
5. WARNING: Check clip 5's b-roll for rideshare app logos on screen. The no-brand rule covers pictures too.
6. NOTE: sources.md's gas-pump "far from that pump" row should cite the FTC alert ("sell the stolen data or use it to buy things online"), not just the FBI.
7. NOTE: The RUNS figures don't match the in/out sums for clip 1 (0:52 vs 0:50), clip 4 (1:05 vs 1:02), clip 6 (1:14 vs 1:12) and clip 7 (0:59 vs 0:55). Re-check them when the transcripts are pulled.
8. NOTE: The post-clip headers on clips 6 and 7 ($20,000; "cut right around the chip") can't be checked against the pending CLIP COPY. Re-verify both when it lands.

## Sources consulted
- https://www.fox26houston.com/news/woman-accused-posing-wells-fargo-employee-scam-2-houston-customers-out-thousands
- https://www.fox26houston.com/news/wells-fargo-bank-scheme-another-victim-comes-forward-has-video-one-alleged-fraudsters
- YouTube oEmbed titles for g5_NEjBuIlk and 6l5tMMJzKb8
- https://consumer.ftc.gov/consumer-alerts/2018/08/watch-out-card-skimming-gas-pump
- https://www.fbi.gov/how-we-can-help-you/scams-and-safety/common-frauds-and-scams/skimming (403 from here; not re-read)
- ../outline.md (A8: Scott Merovitch)
