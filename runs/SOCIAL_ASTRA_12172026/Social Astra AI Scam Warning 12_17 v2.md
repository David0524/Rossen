# Social Video v2: "AI Can Steal Your Keys Just by Watching"

Rossen Reports · 60-second social · tech-focused · v2, 12/17/2026

---

## The honest framing (keep this line in mind for every claim)

Researchers have already demonstrated every trick below, each with a **custom system built for that one job**, usually by a lab team and often under controlled conditions. What's new with GPT-6.3 Astra (Dec. 11) is that one general AI now takes in **sound and motion together, directly** (tone, background noise, small movements, how sound syncs with action) and costs about **20 times less** to run on long video than before. The threat: things that took a lab now come closer to taking an app.

**Not verified:** Nobody outside OpenAI has publicly tested Astra on any of these. So the copy says "AI can" / "researchers have shown," never "Astra can copy your key."

---

## The 60-second script (about 150 words)

**[ON CAMERA — HOOK, 0:00–0:05]**

Your house key. Your PIN. Your password.

AI can now steal them just by watching and listening.

**[GFX: "GPT-6.3 Astra · sees AND hears video" · 0:05–0:13]**

OpenAI's newest model doesn't just look at video.

It hears it too: sound and motion, together.

**[GFX list builds one line at a time · 0:13–0:40]**

That's the kind of AI researchers have used to:

Copy a house key from a photo taken 195 feet away.

Guess an ATM PIN even when the person's hand is covering it.

Figure out a password from the sound of typing, right over a Zoom call.

Read lips on silent video.

Even read your screen in the reflection of your glasses.

**[ON CAMERA, 0:40–0:46]**

That used to take a lab full of experts.

Now that power is going mainstream.

**[ON CAMERA — PROTECT, 0:46–0:58]** *(GFX checklist)*

So keep your keys out of photos.

Block the keypad with your whole body, not just your hand.

And mute yourself before you type on a video call.

**[CLOSE, 0:58–1:00]**

Send this to someone who needs it.

---

## The examples, ranked for a 55+ viewer

Each entry gives: what the research showed · the everyday moment it threatens · the fix.

### Top tier: on screen in the script

**1. Copying your key from a glimpse**
- **Research:** UC San Diego's "Sneakey" (ACM CCS 2008) measured a key's cuts from a photo taken at almost any angle and cut a working copy from a shot taken **195 feet away** with a telephoto lens. A low-resolution image was enough. ([Digital Trends](https://www.digitaltrends.com/home/researchers-dupe-keys-using-photos/), [The Register](https://www.theregister.co.uk/2008/10/31/optical_key_duplication/))
- **Everyday moment:** Keys on the restaurant table. The realtor's "We closed!" photo holding the new house keys. Keys on the hook in the background of a family video.
- **Fix:** Keep keys out of sight and out of posts. Get a re-key if a clear photo of your key is online.

**2. Your PIN through a covered hand**
- **Research:** "Hand Me Your PIN!" (Univ. of Padua / TU Delft, USENIX Security 2022). AI watched video of people typing at an ATM with the other hand covering the keypad and guessed **30% of 5-digit PINs within 3 tries**. Humans watching the same footage got about 8%. A follow-up on store card terminals reached **over 50% within 3 tries on 4-digit PINs**. The researchers found partial covering "rather inefficient" unless the whole keypad is shielded. ([USENIX](https://www.usenix.org/conference/usenixsecurity22/presentation/cardaioli), [arXiv](https://www.arxiv.org/pdf/2110.08113))
- **Everyday moment:** Grocery checkout, gas pump, ATM. Any camera, or anyone's phone, that can see your hand move.
- **Fix:** Block the whole keypad with your body. Better still, tap to pay, which skips the PIN.

**3. Your password from the sound of typing**
- **Research:** In a 2023 UK study (Durham, Surrey, Royal Holloway), AI identified keystrokes from sound with **95% accuracy** using a phone mic nearby and **93% over Zoom**. Caveats: the AI was trained on that specific keyboard, and touch typing cut accuracy to 40–64%. ([Dark Reading](https://www.darkreading.com/cyberattacks-data-breaches/ai-model-can-replicate-password-listening-to-keystrokes), [Tom's Guide](https://www.tomsguide.com/news/the-sound-your-keystrokes-make-is-enough-for-ai-to-steal-them-how-to-stay-safe))
- **Everyday moment:** Logging into the bank while on FaceTime with the grandkids. A "tech support" video call where they ask you to log in.
- **Fix:** Mute before you type. Use a password manager, which types for you, so there are no keystrokes to hear.

**4. Reading your lips on silent video**
- **Research:** The best lip-reading AI now gets roughly **80%+ of words right** on standard test video (word error rates around 17–20% on the LRS3 benchmark). Accuracy drops on messier real-world footage (about 40% error on a harder "in the wild" set). ([arXiv: VALLR](https://arxiv.org/html/2503.21408v1), [arXiv 2507.18863](https://arxiv.org/html/2507.18863))
- **Everyday moment:** You read your card number or answer security questions out loud on the phone in a lobby, a waiting room, or near a doorbell camera or someone filming. No audio needed.
- **Fix:** Never say card numbers, Social Security numbers or security answers out loud in public, even quietly.

**5. Your screen, reflected in your glasses**
- **Research:** "Private Eye" (Univ. of Michigan and others, 2022). Researchers rebuilt on-screen text from the reflection in a video caller's **eyeglasses**. A plain 720p webcam was enough to read text about 10 mm tall, with over 75% accuracy in the lab. The authors warn that 4K cameras will make this work on most website headlines. ([arXiv](https://arxiv.org/abs/2205.03971), [SecurityWeek](https://www.securityweek.com/eyeglass-reflections-can-leak-information-during-video-calls/amp/))
- **Everyday moment:** A video call with "tech support," "the bank," or a new online "friend" while your account page is open.
- **Fix:** Close sensitive windows before any video call. Turn screen brightness down. Never let a stranger walk you through your accounts on video.

### Second tier: strong backups or a part-2 video

**6. Your PIN from the beeps**
- **Research:** "Your PIN Sounds Good!" (ESORICS 2020). The timing between keypad feedback beeps was measured with 98% accuracy. Combined with other clues, that let researchers guess **44% to 89% of PINs within 5 tries**. A separate study ("We Can Hear Your PIN Drop") profiled the click of each ATM key. ([arXiv](https://arxiv.org/pdf/1905.08742))
- **Everyday moment:** The beeps of the home alarm panel or keypad door lock in a video you post. A scammer on speakerphone while you punch in a code.
- **Fix:** Mute keypad tones where you can. Don't film or post near the alarm panel.

**7. Your phone PIN without seeing your screen**
- **Research:** An IEEE study (2019) watched only the **typing hand** plus part of the phone and recovered **over 70% of password characters**. A separate study read tablet typing from video of the **back of the tablet** alone. ([IEEE SPS](https://signalprocessingsociety.org/index.php/publications-resources/ieee-transactions-information-forensics-and-security/2019/12/stealing-passwords-observing-hands-movement), [NDSS 2016](https://www.eecis.udel.edu/~ruizhang/paper/sun-NDSS16.pdf))
- **Everyday moment:** Unlocking your phone in a recorded video, on a bus, or at the casino.
- **Fix:** Use Face ID or a fingerprint in public. Use a longer passcode.

**8. Sound from a silent video**
- **Research:** MIT's "visual microphone" (2014) recovered speech from the vibrations of a **bag of chips** filmed through soundproof glass from 15 feet away, using high-speed video. In "Side Eye" (2023), a phone camera's own tiny shake revealed spoken digits with 80% accuracy, even when the camera was pointed at the ceiling. Big caveat: ordinary compressed video mostly destroys the MIT signal, and Side Eye stopped working at about 3 meters. ([MIT News](https://news.mit.edu/2014/algorithm-recovers-speech-from-vibrations-0804), [arXiv: Side Eye](https://arxiv.org/abs/2301.10056))
- **Use:** Mind-blowing for the hook, but too much of a stretch to present as an everyday risk. Good for a "wow" B-roll beat only.

**9. When and where your video was recorded, from the hum**
- **Research:** The electrical grid's hum drifts in a pattern that gets captured in recordings, and in the flicker of lights on video. Forensic labs match it against grid logs to estimate **when** a recording was made and roughly **where**. Pinpointing a location is still mostly research. ([SWGDE](https://www.swgde.org/documents/published-complete-listing/09-a-001-swgde-electric-network-frequency-discussion-paper/))
- **Hypothetical extension:** An AI that hears background sound could combine the hum, church bells, a train horn and the view out the window to place your "we're on vacation!" video, or the empty house behind it.
- **Use:** A strong "your video gives away more than you think" beat. Be careful not to overstate it.

**10. Your pulse, on a video call**
- **Research:** Remote photoplethysmography (rPPG) reads **heart rate from tiny skin-color changes** on ordinary webcam video. Accuracy depends on lighting and movement. ([PMC review](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11362249/))
- **Hypothetical:** A scammer on a video call could have AI flag when your pulse jumps (you're nervous, about to hang up) and push harder at exactly that moment. Astra's ear for **tone of voice** points the same way.
- **Use:** Creepy and memorable. Label it clearly as hypothetical.

**11. Predicting roulette (your example)**
- **Research:** Small & Tse (*Chaos*, 2012) predicted roulette outcomes from the ball's and wheel's speed, with an expected **+18% return** against −2.7% for random bets. The sample was small and never replicated. A camera over the wheel found biases, but casinos wouldn't allow that setup. ([arXiv](https://www.arxiv.org/abs/1204.6412), [AIP](https://www.aip.org/inside-science/physics-knowledge-can-tilt-the-odds-of-roulette))
- **The 55+ harm is the reverse:** Expect "AI that beats the casino" apps and courses. That's a scam built on the hype.
- **Use:** Fun, but it's a cheating-the-casino story, not a protect-yourself one. Lowest priority.

---

## Sources

- Digital Trends (Sneakey): https://www.digitaltrends.com/home/researchers-dupe-keys-using-photos/
- The Register (Sneakey): https://www.theregister.co.uk/2008/10/31/optical_key_duplication/
- USENIX, Hand Me Your PIN: https://www.usenix.org/conference/usenixsecurity22/presentation/cardaioli
- arXiv, Hand Me Your PIN: https://www.arxiv.org/pdf/2110.08113
- Dark Reading (keystroke audio): https://www.darkreading.com/cyberattacks-data-breaches/ai-model-can-replicate-password-listening-to-keystrokes
- Tom's Guide (keystroke audio): https://www.tomsguide.com/news/the-sound-your-keystrokes-make-is-enough-for-ai-to-steal-them-how-to-stay-safe
- arXiv, VALLR lip reading: https://arxiv.org/html/2503.21408v1
- arXiv, lip reading 2507.18863: https://arxiv.org/html/2507.18863
- arXiv, Private Eye: https://arxiv.org/abs/2205.03971
- SecurityWeek (Private Eye): https://www.securityweek.com/eyeglass-reflections-can-leak-information-during-video-calls/amp/
- arXiv, Your PIN Sounds Good: https://arxiv.org/pdf/1905.08742
- IEEE SPS (hand-motion passwords): https://signalprocessingsociety.org/index.php/publications-resources/ieee-transactions-information-forensics-and-security/2019/12/stealing-passwords-observing-hands-movement
- NDSS 2016, VISIBLE: https://www.eecis.udel.edu/~ruizhang/paper/sun-NDSS16.pdf
- MIT News, visual microphone: https://news.mit.edu/2014/algorithm-recovers-speech-from-vibrations-0804
- arXiv, Side Eye: https://arxiv.org/abs/2301.10056
- SWGDE, ENF: https://www.swgde.org/documents/published-complete-listing/09-a-001-swgde-electric-network-frequency-discussion-paper/
- PMC, rPPG in the wild: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11362249/
- arXiv, roulette: https://www.arxiv.org/abs/1204.6412
- AIP Inside Science, roulette: https://www.aip.org/inside-science/physics-knowledge-can-tilt-the-odds-of-roulette
- Astra capabilities (Unite.AI): https://www.unite.ai/openai-launches-gpt-6-3-astra-with-native-audio-and-video-perception/
