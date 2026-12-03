#!/usr/bin/env python3
"""check_bible.py — mechanical compliance check for a Rossen Reports bible draft.

Usage:
    python3 scripts/check_bible.py draft.md                # Wednesday (default)
    python3 scripts/check_bible.py draft.md --day friday
    python3 scripts/check_bible.py draft.md --json
    python3 scripts/check_bible.py draft.md --stories 2 --stage final

--stories N  confirmed story count (default 2: A + small B). Length, clip and
             tease bands scale with it.
--stage      draft (XXX markers, blank OUT:) or final (numbered markers,
             transcribed outcue on OUT:).

Checks the numeric and structural contract stated in SKILL.md and
measurements.md. ERRORs are pipeline-breaking or hard-contract violations and
must be fixed. WARNs are calibration drift — read each one and decide.

Thresholds derive from the aired corpus; see measurements.md for provenance.
Exit codes: 0 = no errors, 1 = errors present, 2 = could not read the file.
"""

import argparse
import json
import re
import statistics
import sys

# ---------------------------------------------------------------- thresholds
T = {
    # David, Oct 2026: "condense the longer lines... a reference for Jeff, not
    # a script." Upper band pulled below the aired 11.6 mean on purpose.
    "bullet_mean": (8.0, 12.5),
    "pct_le5w_max": 20.0,                # corpus 8-14%
    "pct_gt20w_max": 5.0,
    "long_line_words": 16,               # WARN on any spoken line over this
    "note_words_max": 45,                # a JEFF PLEASE NOTE is read in a minute
    "data_run": 3,                       # figure lines in a row with nothing on screen
    "onscreen_window": 3,                # lines from a clip/graphic cue that count as "on screen"
    "excl_rate": (0.08, 0.20),           # aired documents 0.114-0.150
    "runway_min": 6,                     # 6-10 dash lines above a marker
    "runway_exceptions": 1,              # aired lead story has one short runway
    "first_person": (1, 40),             # producer 11/29: Jeff's POV throughout; warn only on a runaway count
    "open_decisions": (2, 3),
    # Wednesday bands are per story and scale with --stories. Derived from the
    # four-story per-block rows in measurements.md; provisional until aired
    # A + B bibles are measured. Clips follow the house ~2 outside clips/segment.
    "wed_story": {"a_words": (600, 850), "later_words": (230, 520),
                  "tease_base": (50, 100), "tease_per": (60, 80),
                  "clips_per": 2},
    "fri": {"clips": (0, 4), "words": (600, 1100), "tease_words": (120, 300)},
    # call-in F2: no measured corpus yet, so bands are disabled
    "callin": {"clips": (0, 99), "words": (0, 99999), "tease_words": (0, 9999)},
}

BANNED = [
    "FOLKS", "CONSUMERS", "HOWEVER", "REPORTEDLY",
    "UTILIZE", "INDIVIDUALS", "FURTHERMORE", "MOREOVER", "IN CONCLUSION",
    "THE BOTTOM LINE", "HERE'S THE THING", "PURCHASE", "THE TELL",
    # producer kit (Sept 2026): words Jeff doesn't say, per the voice profile
    "OUTRAGEOUS", "TOTALLY AMAZING", "INCREDIBLE DISCOUNTS", "FUNCTIONALLY",
    "DISCREPANCIES", "FLUCTUATIONS", "ADDITIONALLY", "UNACCEPTABLE",
    "WE WILL DEMONSTRATE", "JUST WATCH", "TAKE A LOOK", "HAVE A LOOK",
]

# Softer: he rarely says these; usually a "you" or "right now" fix. WARN only.
SOFT = ["CUSTOMERS", "SHOPPERS", "LISTENERS", "RECENTLY", "CURRENTLY"]

# Legal words: off-voice, but sometimes required (arrested-not-convicted, a
# source that says "alleged"). WARN, never ERROR — the legal note wins.
LEGAL = ["ALLEGED", "ALLEGEDLY"]

HEADER_VERBS = (r"IS|ARE|WAS|WERE|BE|BEEN|GOT|GET|GETS|DID|DO|DOES|HAS|HAVE|HAD|"
    r"WILL|WOULD|CAN|COULD|WANT|WANTS|SAYS|SAY|SAID|TOOK|TAKE|TAKES|TAKING|MADE|"
    r"MAKE|MAKES|WATCH|WAIT|THINK|LOOK|SEE|SAW|COME|COMES|CAME|COMING|HAPPEN|"
    r"HAPPENS|HAPPENED|HAPPENING|STEAL|STEALS|STOLE|STEALING|DRAIN|DRAINS|FOUND|"
    r"FIND|FINDS|PAY|PAYS|PAID|KNOW|KNOWS|KNEW|BOUGHT|BUY|BUYING|LOST|LOSE|LOSES|"
    r"LOSING|CUT|CUTS|CUTTING|DOING|WORK|WORKS|WORKED|GIVE|GIVES|GAVE|PUT|PUTS|GO|"
    r"GOES|GOING|WENT|TRY|TRIES|TRYING|TELL|TELLS|TOLD|KEEP|KEEPS|MOVE|MOVES|"
    r"START|STARTS|STARTED|SHOW|SHOWS|SHOWED|HIT|HITS|NEED|NEEDS|BELIEVE|HEAR|"
    r"LISTEN|SPOT|PROTECT|CALL|CALLS|CALLED|SEND|SENDS|SENT|SELL|SELLS|SOLD|"
    r"TARGET|TARGETS|EXPLODING|HUG|HUGS|GRAB|GRABS|SPY|SPYING|TRACK|TRACKING|"
    r"BECOME|BECOMES|LEFT|LEAVE|USE|USES|USING|TRICK|TRICKS|SCAM|SCAMS|SCAMMED|"
    r"IT'S|HE'S|SHE'S|THEY'RE|YOU'RE|WE'RE|HERE'S|THAT'S|WHAT'S|THERE'S|WHO'S|"
    r"ISN'T|AREN'T|DON'T|DOESN'T|WON'T|CAN'T")

ESCALATORS = ["BUT", "EVEN", "NOW", "WORSE", "THINK THAT", "SHOCKING", "MOST",
              "NEXT", "WAIT", "GUESS", "NEVER", "EXPLODING", "FINALLY"]

CLIP_STRICT = {
    "draft": re.compile(r"^\(\(\(PLAY CLIP XXX (HORIZONTAL|VERTICAL)( BROLL)?\)\)\)$"),
    "final": re.compile(r"^\(\(\(PLAY CLIP (\d+) (HORIZONTAL|VERTICAL)( BROLL)?\)\)\)$"),
}
SOURCE_LINE = re.compile(r"^\(\(\(\[[^\]]+\]\(https?://")
URLISH = re.compile(r"https?://|www\.|\b\d{1,2}:\d{2}\b|CLIP CONTEXT", re.I)
CLIP_LOOSE = re.compile(r"\(+\s*PLAY CLIP")
CUE_ANY = re.compile(r"\(\(+[^)]")
PROTECTION_HEADER = "HERE'S HOW TO PROTECT YOURSELF"


# ---------------------------------------------------------------- takeaways
# Ryan (Oct 8 2026): viewers get a takeaway after each case, not only at the end.
# Producer, 12/3/2026: the closing protection list and the tease promise are
# dropped; every case ends on SO WHAT DO YOU DO? and one DON'T/NEVER rule.
PROMISE_LINE = re.compile(r"\b(STICK AROUND FOR THE|I PROMISED|PLUS THE ONE (MOVE|"
                          r"THING|RULE|STEP))\b")
# 12/16: never say Canada on air
CANADA_RE = re.compile(
    r"\b(CANADA|CANADIANS?|ONTARIO|QUEBEC|BRITISH COLUMBIA|B\.C\.|ALBERTA|MANITOBA|"
    r"SASKATCHEWAN|NOVA SCOTIA|NEW BRUNSWICK|NEWFOUNDLAND|PRINCE EDWARD ISLAND|"
    r"TORONTO|VANCOUVER|MONTREAL|CALGARY|OTTAWA|EDMONTON|WINNIPEG|HALIFAX|ROGERS|"
    r"TELUS|BELL CANADA|FIDO|KOODO|FREEDOM MOBILE|SASKTEL|VIDEOTRON)\b")
# 12/16 (optional, when convenient): a transcript paragraph under a FINAL clip
CLIP_COPY_RE = re.compile(r"^\**\s*CLIP COPY\s*[–—-]", re.I)
NUMWORDS = {"1": "ONE", "2": "TWO", "3": "THREE", "4": "FOUR", "5": "FIVE",
            "6": "SIX", "7": "SEVEN", "8": "EIGHT", "9": "NINE", "10": "TEN"}
# a takeaway the viewer can use: a labeled tell, a red flag, or the list itself
TAKEAWAY_RE = re.compile(r"RED FLAG|\bTHE TELL\b|HERE'?S HOW TO PROTECT|SO WHAT DO YOU DO|"
                         r"^-?\s*NUMBER ONE\b|"
                         # 10/28: most takeaways are plain rules, not labeled
                         r"^-?\s*(WHEN YOUR|BELIEVE|DON'?T|NEVER|STOP|CALL|CHECK|CLOSE|"
                         r"HANG UP|ALREADY (CHARGED|PAID)|THEN,? STOP)\b")
US_STATES = (r"ALABAMA|ALASKA|ARIZONA|ARKANSAS|CALIFORNIA|COLORADO|CONNECTICUT|"
             r"DELAWARE|FLORIDA|GEORGIA|HAWAII|IDAHO|ILLINOIS|INDIANA|IOWA|KANSAS|"
             r"KENTUCKY|LOUISIANA|MAINE|MARYLAND|MASSACHUSETTS|MICHIGAN|MINNESOTA|"
             r"MISSISSIPPI|MISSOURI|MONTANA|NEBRASKA|NEVADA|NEW HAMPSHIRE|NEW JERSEY|"
             r"NEW MEXICO|NEW YORK|NORTH CAROLINA|NORTH DAKOTA|OHIO|OKLAHOMA|OREGON|"
             r"PENNSYLVANIA|RHODE ISLAND|SOUTH CAROLINA|SOUTH DAKOTA|TENNESSEE|TEXAS|"
             r"UTAH|VERMONT|VIRGINIA|WASHINGTON|WEST VIRGINIA|WISCONSIN|WYOMING")
# 10/28: Jeff's own reporting history, the sponsor bridge and promise payoffs
# are exempt from the first-person cap
FP_EXEMPT = re.compile(r"\bI(?:'VE)? (BEEN WARNING|WARNED|REPORTED|TOLD YOU|COVERED)\b|"
                       r"I'VE DEDICATED MY LIFE|I'M THRILLED ABOUT TODAY'S SPONSOR|"
                       r"\bI PROMISED\b")


def norm_phrase(s):
    s = re.sub(r"\*+", "", s).upper().replace("\u2019", "'")
    s = re.sub(r"\b(\d+)\b", lambda m: NUMWORDS.get(m.group(1), m.group(1)), s)
    s = re.sub(r"[^A-Z0-9' ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def takeaway_gaps(body_lines, clip_re, limit=3):
    """Runs of `limit`+ sound clips with no takeaway line between them.
    Expert cue lines do not count: the red flag is Jeff's, not the guest's."""
    gaps, run, start = [], 0, None
    for i, l in enumerate(body_lines):
        s = re.sub(r"\*+", "", l).replace("\u2019", "'").strip().upper()
        if clip_re.search(s):
            if "BROLL" in s:
                continue
            if run == 0:
                start = i
            run += 1
            if run == limit:
                gaps.append(start)
        elif (not s.startswith(("(", "OUT:")) and not s.rstrip("!").endswith("?")
              and TAKEAWAY_RE.search(s)):
            run = 0
    return gaps


NOTE_RE = re.compile(r"\{\{\s*(.*?)\s*\}\}")
PAGE_BREAK_RE = re.compile(r"^\s*\[\[\s*PAGE BREAK\s*\]\]\s*$", re.I)


def strip_md(s):
    """Plain spoken text: no bold markers, no JEFF PLEASE NOTE spans, and a
    [[PAGE BREAK]] line reads as empty."""
    if PAGE_BREAK_RE.match(s):
        return ""
    s = NOTE_RE.sub("", s)
    return re.sub(r"\*+", "", s).replace("\u2019", "'").strip()


FIGURE_RE = re.compile(r"\$\s?\d|\d+(,\d{3})*(\.\d+)?\s?(%|PERCENT\b)|\b\d[\d,.]*\s*"
                       r"(THOUSAND|MILLION|BILLION|DOLLARS?)\b|\b\d{2,}[\d,]*\b")
ONSCREEN_CUE = re.compile(r"PLAY CLIP|GRAPHIC|FULLSCREEN|SCREENSHOT|SCREEN SHARE|"
                          r"SHOW IMAGE|TAKE .*(IMAGE|PHOTO|SCREEN)")
STOP = set("A AN THE AND OR BUT TO OF IN ON AT FOR IS ARE WAS IT THIS THAT YOU YOUR "
           "WITH FROM BY AS BE IT'S THEY THEIR HE SHE HIS HER WE OUR ARE NOW JUST "
           "SO IF THEN THERE HERE'S WHAT WHO".split())
NAME_STOP = set("THANK THANKS AND YOU FOR SO THAT'S GREAT".split())


def content_words(s):
    return {w for w in re.findall(r"[A-Z0-9']+", strip_md(s).upper())
            if w not in STOP and len(w) > 2}


def words(s):
    return len(re.findall(r"[A-Za-z0-9$%'.\-]+", s))


class Report:
    def __init__(self):
        self.errors = []
        self.warns = []
        self.stats = {}

    def err(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warns.append(msg)


def check(path, day="wednesday", stories=2, stage="draft"):
    r = Report()
    try:
        with open(path, encoding="utf-8") as fh:
            raw = fh.read()
    except OSError as exc:
        print(f"could not read {path}: {exc}", file=sys.stderr)
        sys.exit(2)

    lines = [l.rstrip() for l in raw.split("\n")]
    # CLIP COPY is reference for the editor, not copy: check where it sits,
    # then blank it so no spoken-copy check reads it (line numbers kept)
    clip_copy = 0
    for i, l in enumerate(lines):
        if CLIP_COPY_RE.match(l.strip()):
            clip_copy += 1
            prev = [x for x in lines[:i] if strip_md(x)]
            if not prev or not SOURCE_LINE.match(strip_md(prev[-1])):
                r.warn(f"line {i+1}: CLIP COPY belongs directly under its clip's "
                       f"red source line (12/16).")
            lines[i] = ""
    raw = "\n".join(lines)
    if day == "callin":
        band = T["callin"]
    elif day.startswith("w"):
        w = T["wed_story"]
        n = max(1, stories)
        band = {
            "clips": (max(1, n - 1), w["clips_per"] * n + 2),
            "words": (w["a_words"][0] + w["later_words"][0] * (n - 1),
                      w["a_words"][1] + w["later_words"][1] * (n - 1)),
            "tease_words": (w["tease_base"][0] + w["tease_per"][0] * n,
                            w["tease_base"][1] + w["tease_per"][1] * n),
        }
    else:
        band = T["fri"]
    r.stats["stage"] = stage
    r.stats["stories"] = stories
    r.stats["clip_copy"] = clip_copy

    # ---------------------------------------------------- tease boundary
    boundary = None
    for i, l in enumerate(lines):
        u = strip_md(l).upper().lstrip("- ")
        if u.startswith("HIT LIKE AND SUBSCRIBE") or u.startswith("JOIN THE CHAT"):
            boundary = i
            break
    if boundary is None:
        r.err("no tease boundary: needs HIT LIKE AND SUBSCRIBE / JOIN THE CHAT "
              "to close the tease block. The pipeline drops everything above it, "
              "so without it the whole tease is parsed as body.")
        boundary = 0
    tease, body = lines[:boundary], lines[boundary:]
    r.stats["tease_boundary_line"] = boundary

    # ---------------------------------------------------- clip markers
    clips = []
    for i, l in enumerate(lines):
        s = strip_md(l)
        if CLIP_LOOSE.search(s.upper()):
            clips.append(i)
            if not CLIP_STRICT[stage].match(s.upper()):
                form = ("(((PLAY CLIP XXX HORIZONTAL)))" if stage == "draft"
                        else "(((PLAY CLIP 1 HORIZONTAL))), numbered")
                r.err(f"line {i+1}: malformed {stage.upper()} clip marker {s!r} — "
                      f"must be exactly {form}, three parens each side, "
                      f"orientation present, optional ' BROLL' before the close.")
    r.stats["clip_beats"] = len(clips)
    if stage == "final":
        nums = []
        for i in clips:
            m = CLIP_STRICT["final"].match(strip_md(lines[i]).upper())
            if m:
                nums.append(int(m.group(1)))
        if nums and nums != list(range(1, len(nums) + 1)):
            r.err(f"FINAL clip numbers run {nums}; must be 1..{len(nums)} in "
                  f"document order, no gaps or repeats.")

    for i in clips:
        nxt = [x for x in lines[i + 1:i + 6] if strip_md(x)][:2]
        is_broll = "BROLL" in strip_md(lines[i]).upper()
        if not nxt or not strip_md(nxt[0]).upper().startswith("OUT:"):
            r.err(f"line {i+1}: clip marker has no OUT: line beneath it.")
            continue
        filled = strip_md(nxt[0]).upper().replace(" ", "") != "OUT:"
        # FINAL carries one red source line under OUT: (producer, 10/14):
        # ((([Outlet](URL) · in - out (OUTCUE) · BUTT · ...)))
        src = (strip_md(nxt[1]) if len(nxt) > 1
               and SOURCE_LINE.match(strip_md(nxt[1])) else None)
        if stage == "draft" and filled:
            r.err(f"line {i+1}: OUT: line is filled ({strip_md(nxt[0])!r}) in a "
                  f"DRAFT. Leave it blank, or check with --stage final.")
        if stage == "final" and not filled and not is_broll:
            if src and not re.search(r"\b\d{1,2}:\d{2}\b", src):
                r.warn(f"line {i+1}: blank OUT: on a MANUAL clip (link, no "
                       f"timecodes). Fill it once someone pulls the clip.")
            else:
                r.err(f"line {i+1}: FINAL clip has a blank OUT:. Carry the "
                      f"transcribed outcue from the outline.")
        if stage == "final" and not src:
            r.warn(f"line {i+1}: FINAL clip has no red source line under OUT:. "
                   f"Copy the outline's Videos row: ((([Outlet](URL) · in - out "
                   f"(OUTCUE))))")
        if len(nxt) > 1 and URLISH.search(strip_md(nxt[1])) and not (
                stage == "final" and src):
            r.err(f"line {i+1}: URL, timecode or clip-context text under the "
                  f"marker ({strip_md(nxt[1])[:60]!r}). In a DRAFT it belongs in "
                  f"the source log; in a FINAL only the one red source line "
                  f"goes here.")

    for l in tease:
        if CLIP_LOOSE.search(strip_md(l).upper()):
            r.err(f"PLAY CLIP marker inside the tease block: {strip_md(l)!r}. "
                  f"Produces an unresolvable duplicate beat.")
    for i, l in enumerate(lines):
        if re.search(r"TEASE\s*(//|-)\s*(SPONSOR|CHAPTER)", strip_md(l).upper()):
            for j in range(i + 1, min(i + 8, len(lines))):
                if CLIP_LOOSE.search(strip_md(lines[j]).upper()):
                    r.err(f"line {j+1}: PLAY CLIP marker inside a sponsor "
                          f"tease block.")

    lo, hi = band["clips"]
    if not lo <= len(clips) <= hi:
        r.warn(f"{len(clips)} clip beats; {day} bands at {lo}-{hi}. If the "
               f"supplied material genuinely does not carry more, flag the "
               f"deficit as a producer cue rather than inventing footage.")

    # ---------------------------------------------------- runways
    runways = []
    for i in clips:
        n, j = 0, i - 1
        while j >= 0:
            s = strip_md(lines[j])
            if not s:
                j -= 1
                continue
            if re.match(r"^-\s*\S", s):
                n += 1
                j -= 1
            elif s.upper() == s and not CUE_ANY.search(s):
                n += 1          # a bare all-caps line counts toward the runway
                break
            else:
                break
        runways.append(n)
    r.stats["runway_depths"] = runways
    short = [(clips[k] + 1, n) for k, n in enumerate(runways) if n < T["runway_min"]]
    if len(short) > T["runway_exceptions"]:
        for ln, n in short:
            r.err(f"line {ln}: runway is {n} lines, needs {T['runway_min']}-10. "
                  f"The setup names the person and plants the question the "
                  f"clip answers.")
    elif short:
        r.warn(f"line {short[0][0]}: short runway ({short[0][1]} lines). One is "
               f"within aired tolerance; a second is not.")

    # ---------------------------------------------------- lead-in repetition
    leadins = []
    for i in clips:
        prev = [strip_md(x) for x in lines[:i] if strip_md(x)]
        if prev:
            leadins.append(re.sub(r"^-\s*", "", prev[-1]).upper().rstrip(".!? "))
    counts = {}
    for l in leadins:
        counts[l] = counts.get(l, 0) + 1
    for phrase, n in counts.items():
        if n > 2:
            r.err(f"lead-in {phrase!r} used {n} times; cap is 2. An "
                  f"interchangeable setup does no work.")
        elif n == 2 and "WHAT WE KNOW RIGHT NOW" not in phrase:
            r.warn(f"lead-in {phrase!r} used twice — check both earn it.")

    # ---------------------------------------------------- bullets / syntax
    bullets = [re.sub(r"^-\s*", "", strip_md(l)) for l in body
               if re.match(r"^-\s*\S", strip_md(l)) and not CUE_ANY.search(strip_md(l))]
    wc = [words(b) for b in bullets]
    r.stats["body_bullets"] = len(bullets)
    if wc:
        mean = round(statistics.mean(wc), 1)
        r.stats["bullet_mean_words"] = mean
        r.stats["bullet_median_words"] = statistics.median(wc)
        pct5 = round(100 * sum(1 for w in wc if w <= 5) / len(wc), 1)
        pct20 = round(100 * sum(1 for w in wc if w > 20) / len(wc), 1)
        r.stats["pct_bullets_le5w"] = pct5
        r.stats["pct_bullets_gt20w"] = pct20
        blo, bhi = T["bullet_mean"]
        if mean < blo:
            r.err(f"bullet mean {mean} words, corpus is 11.6 (band {blo}-{bhi}). "
                  f"Over-fragmenting — reads punchy, delivers nothing.")
        elif mean > bhi:
            r.err(f"bullet mean {mean} words, corpus is 11.6 (band {blo}-{bhi}). "
                  f"Lines are being written to be read, not said.")
        if pct5 > T["pct_le5w_max"]:
            r.warn(f"{pct5}% of bullets are 5 words or shorter; corpus 8-14%.")
        if pct20 > T["pct_gt20w_max"]:
            r.warn(f"{pct20}% of bullets run over 20 words. Look for appositive "
                   f"inventories — split them, one idea per line.")

    spoken = [strip_md(l) for l in body if strip_md(l)
              and not CUE_ANY.search(strip_md(l))
              and not strip_md(l).upper().startswith("OUT:")]
    sw = sum(words(s) for s in spoken)
    tw = sum(words(strip_md(l)) for l in tease)
    r.stats["body_spoken_words"] = sw
    r.stats["tease_words"] = tw
    lo, hi = band["words"]
    if not lo <= sw <= hi:
        r.warn(f"{sw} spoken body words; {day} bands at {lo}-{hi}.")
    lo, hi = band["tease_words"]
    if tw and not lo <= tw <= hi:
        r.warn(f"tease block is {tw} words; bands at {lo}-{hi}.")

    # ---------------------------------------------------- prosody
    excl = sum(1 for s in spoken if "!" in s)
    rate = round(excl / max(len(spoken), 1), 3)
    r.stats["excl_line_rate"] = rate
    elo, ehi = T["excl_rate"]
    if rate < elo:
        r.err(f"exclamation-line rate {rate}; aired documents run {elo}-{ehi}. "
              f"The draft is flat — it gives Jeff no direction about where to "
              f"push. Mark intensity, do not add words.")
    elif rate > ehi:
        r.warn(f"exclamation-line rate {rate} is above the aired range "
               f"({elo}-{ehi}) — everything shouting is the same as nothing.")

    r.stats["triple_q"] = len(re.findall(r"\?\?\?", raw))
    if r.stats["triple_q"] == 0 and clips:
        r.warn("no ??? anywhere. Aired documents carry 0-2, usually on the "
               "question that hands off to a clip. Optional, but check whether "
               "a handoff wants one.")
    bold = len(re.findall(r"\*\*[^*\n]{2,70}\*\*", raw))
    r.stats["inline_bold_runs"] = bold
    if clips and bold < 3 * max(1, len(clips) // 4):
        r.warn(f"only {bold} bold runs. Aired stories mark several words per "
               f"story to hit.")

    # ---------------------------------------------------- register
    U = raw.upper()
    legal = {w: len(re.findall(r"\b" + re.escape(w) + r"\b", U))
             for w in LEGAL if re.search(r"\b" + re.escape(w) + r"\b", U)}
    for w, n in legal.items():
        r.warn(f"{w!r} x{n}: off-voice, but keep it where a legal note requires "
               f"it (arrested, not convicted; a source that says alleged). "
               f"Otherwise hedge by attribution: POLICE SAY.")
    hits = {w: len(re.findall(r"\b" + re.escape(w) + r"\b", U))
            for w in BANNED if re.search(r"\b" + re.escape(w) + r"\b", U)}
    r.stats["banned_words"] = hits
    for w, n in hits.items():
        r.err(f"banned register: {w!r} x{n}. He essentially never says it; "
              f"see the negative-space table in measurements.md.")
    soft = {w: len(re.findall(r"\b" + re.escape(w) + r"\b", U))
            for w in SOFT if re.search(r"\b" + re.escape(w) + r"\b", U)}
    for w, n in soft.items():
        r.warn(f"{w!r} x{n}: Jeff says 'you' / 'viewers' / 'right now'. Check "
               f"each use.")

    # ---------------------------------------------------- clip in / clip out
    # Producer kit: every clip goes in on a cue plus a verdict and comes out
    # on a one-line button. BUTT between segments of one source is exempt.
    CUE = re.compile(r"\b(WATCH THIS|CHECK THIS OUT|ROLL CLIP|WATCH CLIP|LISTEN|"
                     r"HERE YOU CAN SEE|WATCH WHAT|WATCH HIM|WATCH HER|"
                     r"HERE'S HOW IT HAPPENED|THIS IS (CRAZY|NUTS|SICK|INSANE|WILD))")
    no_cue, no_button = [], []
    for i in clips:
        above = [strip_md(x) for x in lines[max(0, i - 3):i] if strip_md(x)]
        if not any(CUE.search(x.upper()) for x in above):
            no_cue.append(i + 1)
        nxt_raw = ""
        for x in lines[i + 1:i + 8]:
            t = strip_md(x)
            if not t or t.upper().startswith("OUT:"):
                continue
            nxt_raw = x.strip()
            break
        nxt = strip_md(nxt_raw).upper()
        is_header = nxt_raw.startswith("**") and nxt == nxt.upper() and not nxt.startswith("-")
        if nxt.startswith("BUTT"):
            continue
        if not nxt or CLIP_LOOSE.search(nxt) or (is_header and not nxt.startswith("-")):
            no_button.append(i + 1)
    if no_cue:
        r.warn(f"{len(no_cue)} clip(s) with no cue + verdict in the last lines of "
               f"the runway ('WATCH THIS. THIS IS CRAZY.'), lines {no_cue[:6]}.")
    if no_button:
        r.warn(f"{len(no_button)} clip(s) not followed by a one-line button "
               f"(clip-to-clip or clip-to-header), lines {no_button[:6]}.")

    # ---------------------------------------------------- headers
    heads = []
    for l in body:
        if l.strip().startswith("**") and not CUE_ANY.search(l):
            s = strip_md(l)
            if (s and s.upper() == s and not s.startswith("-")
                    and not s.upper().startswith("OUT:") and words(s) <= 16):
                heads.append(s)
    mid = [h for h in heads if PROTECTION_HEADER not in h.upper()
           and "ALWAYS LOOKING FOR WAYS" not in h.upper()]
    r.stats["mid_story_headers"] = mid
    flat = [h for h in mid
            if not (h.endswith("!") or h.endswith("?")
                    or any(h.upper().startswith(e) or f" {e}" in h.upper()
                           for e in ESCALATORS))]
    if mid and len(flat) > len(mid) // 2:
        r.warn(f"{len(flat)} of {len(mid)} mid-story headers carry no "
               f"escalation marker — check they are sayable turns and not "
               f"article subheads: {flat[:3]}")
    state_led = [h for h in mid if re.match(
        r"^(AND |BUT |NOW )?IN (" + US_STATES + r")\b", h.upper())]
    if state_led:
        r.warn(f"{len(state_led)} header(s) open on a state: {state_led[:2]}. "
               f"A header is a warning or a scope escalation (10/28: 'THIS IS "
               f"HAPPENING NOT ONLY IN STORES BUT ALSO SPAS'); the place goes in "
               f"the first line under it.")
    for h in mid:
        if not re.search(r"(?<![A-Z'])(" + HEADER_VERBS + r")(?![A-Z'])", h.upper()):
            r.warn(f"header {h!r} has no verb — a noun phrase is almost always "
                   f"a label. Rewrite it as a line Jeff can say.")

    # ---------------------------------------------------- graphics
    g = len(re.findall(r"CREATE FULL SCREEN GRAPHIC", U))
    fs = len(re.findall(r"TAKE FULLSCREEN", U))
    r.stats["fullscreen_graphics"] = g
    r.stats["take_fullscreen"] = fs
    if g > 2:
        r.warn(f"{g} graphic cards. Threat stories run 0-1; only a list-shaped "
               f"story (what-to-buy, price limits, a click path) earns 3-4, and "
               f"the aired precedent for that is 06/22 story 4. Confirm this is "
               f"that case.")

    # ---------------------------------------------------- first person
    fp = [s for s in spoken
          if re.search(r"(^|[^A-Z])I('M|'VE|'D|'LL)?([^A-Z]|$)", s)
          and not re.search(r'"', s)
          and not FP_EXEMPT.search(s.upper().replace("\u2019", "'"))]
    r.stats["first_person_lines"] = fp
    lo, hi = T["first_person"]
    if len(fp) > hi:
        r.warn(f"{len(fp)} first-person lines; cap is {hi} (Jeff's own reporting "
               f"history, the sponsor bridge and 'I PROMISED' payoffs don't count). "
               f"Check none is editorial opinion, and that nothing about Jeff's "
               f"life, habits or accounts was invented.")

    # ---------------------------------------------------- open decisions
    od = len([l for l in lines
              if re.match(r"^\**\(\(\((DECIDE|JEFF|PRODUCER)", strip_md(l).upper())])
    r.stats["open_decisions"] = od
    lo, hi = T["open_decisions"]
    if od < lo:
        r.warn(f"{od} open decisions; carry {lo}-{hi}. A draft that answers "
               f"every question quietly makes calls that belong to Jeff or the "
               f"producer.")

    # ---------------------------------------------------- producer cuts (10/14)
    # Learned from the 10/14 bible as the producer sent it. WARN only: the
    # producer makes the rare exception.
    OUTLETS = re.compile(
        r"\b(CBS|NBC|ABC|FOX|CNN|MSNBC|PBS|NPR|INSIDE EDITION|GOOD MORNING "
        r"AMERICA|TODAY SHOW|DATELINE|20/20|60 MINUTES|NEW YORK POST|NY POST|"
        r"USA TODAY|WASHINGTON POST|NEW YORK TIMES|WALL STREET JOURNAL|"
        r"ASSOCIATED PRESS|REUTERS|INVESTIGATETV|ABC\d+|[KW][A-Z]{2,3} NEWS|[KW][A-Z]{3} ?\d+|"
        r"[KW][A-Z]{2,3}'S (REPORTING|STORY|INVESTIGATION))\b")
    # Jeff (11/11 notes): "no need for 'CBS shows this'". Outlets stay out of
    # every spoken line, clip lead-ins included (replaces the 10/21 lead-in
    # rule). The red source line credits the outlet; the edit credits it on screen.
    outlet_hits, lead_ins = [], []
    for i, l in enumerate(body):
        s_ = strip_md(l)
        if (not s_ or CUE_ANY.search(s_) or s_.upper().startswith(("(", "OUT:"))
                or not OUTLETS.search(s_.upper())):
            continue
        nxt = [strip_md(x) for x in body[i + 1:i + 8] if strip_md(x)][:3]
        (lead_ins if any(CLIP_LOOSE.search(x.upper()) for x in nxt)
         else outlet_hits).append(s_)
    r.stats["outlet_mentions"] = len(outlet_hits)
    r.stats["outlet_lead_ins"] = len(lead_ins)
    if outlet_hits or lead_ins:
        r.warn(f"{len(outlet_hits) + len(lead_ins)} spoken line(s) name a news "
               f"outlet: {(lead_ins + outlet_hits)[:3]}. Jeff (11/11): no 'CBS "
               f"shows this'. Lead into the clip on the moment ('WATCH THIS.'); "
               f"elsewhere say 'REPORTERS' or attribute to the police, court or "
               f"agency. The red source line and the on-screen credit name the outlet.")
    fam = [s for s in spoken if re.search(
        r"\b(YOUR (AGING |ELDERLY )?PARENTS?|YOUR MOM AND DAD|A PARENT WITH|"
        r"YOUR GRANDPARENTS?)\b", s.upper())]
    if fam:
        r.warn(f"{len(fam)} line(s) address the viewer as someone's grown child "
               f"({fam[:2]}). The audience is 55+: say 'YOUR FAMILY' or 'LOVED "
               f"ONES'.")
    if any(re.match(r"^-?\s*WELCOME TO ROSSEN REPORTS", strip_md(l).upper())
           for l in tease):
        r.warn("the slate is written in. Jeff says it himself: open the "
               "document on the command hook.")
    t_heads = {strip_md(l).upper().rstrip("!. ") for l in tease
               if l.strip().startswith("**") and strip_md(l)
               and not set(strip_md(l)) <= set("—-")}
    reused = [h for h in heads if h.upper().rstrip("!. ") in t_heads]
    if reused:
        r.warn(f"body header repeats the tease headline: {reused[:2]}. Open "
               f"each story on a new line that puts the viewer in the moment.")

    # ---------------------------------------------------- Ryan's retention rules (10/9)
    # references/examples/ryan-notes-2026-10-09.md. WARN only.
    EXCLUDE = re.compile(
        r"(YOU'RE NOT LOSING|DOESN'T APPLY TO YOU|DOES NOT APPLY TO YOU|"
        r"YOU'RE (FINE|SAFE|IN THE CLEAR|OFF THE HOOK)\b|NOTHING TO WORRY ABOUT|"
        r"YOU CAN RELAX|IF YOU HAVE ONE\b.*LISTEN UP|THIS ISN'T ABOUT YOU|"
        r"YOU'RE NOT AFFECTED)")
    excl = [s for s in spoken if EXCLUDE.search(s.upper())]
    if excl:
        r.warn(f"{len(excl)} line(s) may hand viewers a reason to leave "
               f"({excl[:2]}). Keep the fact, flip the conclusion: say why they "
               f"should stay (Ryan note 2).")
    LABEL = re.compile(
        r"^-?\s*(SCAM NUMBER (ONE|TWO|THREE|FOUR|FIVE|\d)\b|HERE ARE THE "
        r"(TWO|THREE|FOUR|FIVE|\d+) |.*\bSCARIEST (ONE |SCAM )?OF (THEM )?ALL)")
    labels = [s for s in spoken if LABEL.search(s.upper())]
    if labels:
        r.warn(f"{len(labels)} segment opener(s) read as labels ({labels[:2]}). "
               f"Open on the hook: the moment the viewer meets it and why it's "
               f"worse than the last one (Ryan note 4).")
    for i, l in enumerate(lines):
        if "QR" in l.upper() and l.strip().startswith(("(", "**(")):
            before = " ".join(strip_md(x).upper() for x in lines[max(0, i - 8):i])
            if not re.search(r"\b(OURS|OUR CODE|WE PUT|WE'RE PUTTING|THIS ONE IS "
                             r"OURS|YOU'RE WATCHING US)\b", before):
                r.warn(f"QR cue at line {i + 1} has no trust line before it. "
                       f"After telling viewers not to trust codes, say this one "
                       f"is ours and they watched us put it up (Ryan note 9).")
            break
    GENERIC = re.compile(r"\b(STICK AROUND|STAY WITH US|DON'T GO ANYWHERE|"
                         r"MUCH MORE|COMING UP|STAY TUNED)\b")
    for i, l in enumerate(lines):
        if "BUT FIRST, A QUICK WORD" in strip_md(l).upper():
            prev = [strip_md(x) for x in lines[max(0, i - 8):i]
                    if strip_md(x) and not strip_md(x).startswith("(")][-3:]
            txt = " ".join(prev).upper()
            if not prev or GENERIC.search(txt) or words(txt) < 8:
                r.warn(f"the tease before the sponsor at line {i + 1} doesn't "
                       f"name what's ahead. Name two or three specific payoffs "
                       f"(Ryan note 7): {prev[-1:] }")
    # an action line is a command: the verb opens a sentence
    ACTION = re.compile(r"(^-?\s*|[.!?…]\s+)(CALL|REPORT|HANG UP|CHECK|LOOK (AT|FOR|UP)|"
                        r"DON'T|NEVER|OPEN|ASK|FREEZE|DISPUTE|TYPE|SKIP|DELETE|"
                        r"BLOCK|SIGN UP|WATCH THE|SNAP|READ|NUMBER (ONE|TWO|THREE))\b")
    for i, l in enumerate(lines):
        if "BUT FIRST, A QUICK WORD" not in strip_md(l).upper():
            continue
        j = max((k for k in range(i) if strip_md(lines[k]).upper().startswith("OUT:")),
                default=None)
        if j is None:
            continue
        TEASE_LINE = re.compile(r"(\?$|RIGHT AFTER THIS|WHEN WE COME BACK|"
                                r"^-?\s*NEXT\b|COMING UP|AFTER THE BREAK|JOINS ME)")
        seg = [strip_md(x) for x in lines[j + 1:i]
               if strip_md(x) and not CUE_ANY.search(strip_md(x))
               and not TEASE_LINE.search(strip_md(x).upper().rstrip("!. "))]
        if seg and not any(ACTION.search(x.upper()) for x in seg):
            r.warn(f"the segment before the sponsor at line {i + 1} ends with no "
                   f"'what to do' line after its last clip. Resolve it before the "
                   f"bridge: the red flag plus one action (Ryan note 6).")
    end_i = next((i for i, l in enumerate(lines)
                  if strip_md(l).upper().lstrip("- ").startswith("END OF SHOW")),
                 len(lines))
    # Friday: the close ends the content half, before the deals handoff
    tail = " ".join(strip_md(x).upper() for x in
                    (body if day.startswith("f") else lines[max(0, end_i - 14):end_i]))
    if not re.search(r"\b(SEND THIS|SHARE THIS|SEE YOU NEXT TIME)\b", tail):
        r.warn("no written close before END OF SHOW. Three short beats: send "
               "this to someone it protects, the next video, see you next time "
               "(Ryan note 11).")
    if day.startswith("f"):
        early = [strip_md(x).upper() for x in body[:max(40, len(body) // 3)]]
        if not any("ON SCREEN" in x and "?" in x for x in early):
            r.warn("no on-screen chat question after JOIN THE CHAT. Add one "
                   "specific question as a red cue (Ryan note 11).")

    # ---------------------------------------------------- no closing list, no promise (12/16)
    if PROTECTION_HEADER.replace("'", "") in U.replace("'", ""):
        r.warn("a HERE'S HOW TO PROTECT YOURSELF list. The producer dropped the "
               "closing protection list on 12/16: each case's rule (SO WHAT DO YOU "
               "DO? + one DON'T or NEVER) is the advice.")
    prom = [strip_md(l)[:50] for l in lines if PROMISE_LINE.search(strip_md(l).upper())]
    if prom:
        r.warn(f"promise or payoff line(s) {prom[:2]}. The tease promise and its "
               f"payoff were dropped on 12/16: end the tease on YOU'RE GOING TO "
               f"MEET… and the biggest number.")

    # ---------------------------------------------------- takeaways per case
    gaps = takeaway_gaps(body, CLIP_LOOSE)
    r.stats["takeaway_gaps"] = len(gaps)
    for g in gaps:
        r.warn(f"line {boundary + g + 1}: three sound clips run with no takeaway "
               f"between them. Each victim case ends with a one-line tell "
               f"(-HERE'S YOUR RED FLAG: ...) before the next case starts.")

    # ---------------------------------------------------- aphorism candidates
    aph = []
    for s in spoken:
        if s.startswith("-") or s.startswith("**"):
            body_txt = re.sub(r"^-\s*", "", s)
        else:
            body_txt = s
        # ellipses are breath marks, not sentence ends — collapse them first
        flat_txt = re.sub(r"\.\.\.+|\u2026", " ", body_txt)
        sents = [x for x in re.split(r"(?<=[.!?])\s+", flat_txt.strip()) if x]
        bt = body_txt.upper()
        # cue + verdict, numbered tips, repeated killer numbers and
        # on-screen callouts are house patterns, not built aphorisms
        if (re.match(r"^(WATCH THIS|CHECK THIS OUT|ROLL CLIP|NUMBER (ONE|TWO|THREE|FOUR|FIVE|SIX|SEVEN))", bt)
                or "THERE IT IS ON THE SCREEN" in bt or "BIG DEAL" in bt):
            continue
        if len(sents) >= 2 and words(body_txt) <= 16 and all(words(x) <= 8 for x in sents):
            aph.append(body_txt)
    r.stats["aphorism_candidates"] = aph
    if aph:
        r.warn(f"{len(aph)} possible constructed aphorism(s) — read each one. "
               f"Would it still do its job if Jeff said it a different way? "
               f"If no, cut it: {aph[:3]}")

    # ======================================================= Oct 2026 notes
    # ---------------------------------------------------- long lines
    long_lines = [x for x in spoken
                  if words(re.sub(r"^-\s*", "", x)) > T["long_line_words"]
                  and not re.match(r"^(JEFF|[A-Z]+):", x)]
    r.stats["long_lines"] = len(long_lines)
    if long_lines:
        r.warn(f"{len(long_lines)} spoken line(s) over {T['long_line_words']} "
               f"words. The bible is a reference, not a script — split or cut: "
               f"{[l[:60] for l in long_lines[:4]]}")

    # ---------------------------------------------------- data with nothing on screen
    cue_idx = [i for i, l in enumerate(lines) if ONSCREEN_CUE.search(strip_md(l).upper())
               and CUE_ANY.search(strip_md(l))]
    def onscreen(i):
        return any(abs(i - c) <= T["onscreen_window"] for c in cue_idx)
    run, dense = 0, []
    for i in range(boundary, len(lines)):
        t = strip_md(lines[i])
        if not t:
            continue
        if CUE_ANY.search(t) or t.upper().startswith("OUT:"):
            run = 0
            continue
        figs = len(FIGURE_RE.findall(t.upper()))
        is_numbered_tip = bool(re.match(r"^-?\s*NUMBER (ONE|TWO|THREE|FOUR|FIVE)", t.upper()))
        if figs and not onscreen(i) and not is_numbered_tip:
            run += 1
            if figs >= 2 or run == T["data_run"]:
                dense.append(i + 1)
        else:
            run = 0
    r.stats["data_dense_lines"] = len(dense)
    if dense:
        r.warn(f"stat-heavy copy with nothing on screen at lines {dense[:6]}. Keep "
               f"the one number that matters; move the rest to a graphic or a "
               f"JEFF PLEASE NOTE comment.")

    # ---------------------------------------------------- story opens on its title
    for i, l in enumerate(lines[boundary:], start=boundary):
        if not l.strip().startswith("**") or CUE_ANY.search(l):
            continue
        h = strip_md(l)
        if not h or h.startswith("-") or h.upper() != h or words(h) > 16:
            continue
        if PROTECTION_HEADER in h.upper():
            continue
        hw = content_words(h)
        if len(hw) < 2:
            continue
        nxt = [strip_md(x) for x in lines[i + 1:i + 8] if strip_md(x)
               and not CUE_ANY.search(strip_md(x))][:2]
        for n in nxt:
            nw = content_words(n)
            if nw and len(hw & nw) / len(hw) >= 0.6:
                r.warn(f"line {i+1}: the story opens by restating its header "
                       f"({h[:40]!r} -> {n[:40]!r}). Lead with a hook, not a "
                       f"rewrite of the title.")
                break

    # ---------------------------------------------------- tease gives the story away
    payoffs = [strip_md(l) for l in body
               if PROTECTION_HEADER.replace("'", "") not in
               strip_md(l).upper().replace("'", "")
               and TAKEAWAY_RE.search(strip_md(l).upper())
               or re.match(r"^-?\s*NUMBER (ONE|TWO|THREE|FOUR|FIVE|SIX)\b",
                           strip_md(l).upper())]
    spoilers = []
    for l in tease:
        tw_ = content_words(l)
        if len(tw_) < 3:
            continue
        for pl in payoffs:
            pw = content_words(pl)
            if pw and len(tw_ & pw) / len(tw_) >= 0.6:
                spoilers.append(strip_md(l)[:60])
                break
    r.stats["tease_spoilers"] = len(spoilers)
    if spoilers:
        r.warn(f"the tease states a red flag or protection step the body pays "
               f"off — tease the question, not the answer: {spoilers[:3]}")

    # ---------------------------------------------------- page breaks between cases
    missing_pb = []
    pending = None
    for i, l in enumerate(lines[boundary:], start=boundary):
        t = strip_md(l).upper()
        if PAGE_BREAK_RE.match(l):
            pending = None
            continue
        if not t:
            continue
        if "RED FLAG" in t and not t.startswith("("):
            pending = i
        elif CLIP_LOOSE.search(t) and "BROLL" not in t and pending is not None:
            missing_pb.append(pending + 1)
            pending = None
    r.stats["page_breaks"] = sum(1 for l in lines if PAGE_BREAK_RE.match(l))
    if missing_pb:
        r.warn(f"no [[PAGE BREAK]] between cases after the red flag(s) at lines "
               f"{missing_pb[:6]}. Every story and every case (A1, A2...) starts "
               f"on a new page.")

    # ---------------------------------------------------- guest leaves by full name
    for i, l in enumerate(lines):
        m = re.search(r"\(+\s*([A-Z][A-Z'\-]+)(\s+[A-Z][A-Z'\-]+)*\s+EXITS\s*\)+",
                      strip_md(l).upper())
        if not m:
            continue
        prev = next((strip_md(x).upper() for x in reversed(lines[:i])
                     if strip_md(x) and not CUE_ANY.search(strip_md(x))), "")
        first_name = m.group(1)
        mm = re.search(r"\b" + re.escape(first_name) + r"\s+([A-Z][A-Z'\-]+)", prev)
        if not mm or mm.group(1) in NAME_STOP:
            r.warn(f"line {i+1}: {first_name} exits without a full name in the "
                   f"line before. Write the full name in the send-off "
                   f"(-{first_name} LASTNAME, THANK YOU.) in case Jeff blanks.")

    # ---------------------------------------------------- JEFF PLEASE NOTE comments
    notes = NOTE_RE.findall(raw)
    r.stats["jeff_notes"] = len(notes)
    for n in notes:
        if not n.upper().startswith("JEFF PLEASE NOTE"):
            r.err(f"comment {n[:40]!r} must open with 'JEFF PLEASE NOTE:'.")
        if words(n) > T["note_words_max"]:
            r.warn(f"JEFF PLEASE NOTE runs {words(n)} words; he reads it minutes "
                   f"before air — one or two sentences: {n[:50]!r}")
    for i, l in enumerate(lines):
        if NOTE_RE.search(l) and not strip_md(l):
            r.err(f"line {i+1}: a JEFF PLEASE NOTE on a line of its own. Anchor "
                  f"it to the line it guards.")
    if day == "wednesday" and len(notes) > 6:
        r.warn(f"{len(notes)} JEFF PLEASE NOTEs. The team kept 2 of 12 on 12/16: "
               f"a handful per show, only where an ad-lib could misstate a fact "
               f"on that line.")

    # ---------------------------------------------------- 10/28 producer edits
    U_sp = [x.upper().replace("\u2019", "'") for x in spoken]
    rf = [x for x in U_sp if "RED FLAG" in x and not x.startswith("(")]
    r.stats["red_flag_lines"] = len(rf)
    if len(rf) > max(stories, 1):
        r.warn(f"'RED FLAG' said {len(rf)} times for {stories} stories. Keep the "
               f"label for the line that matters most, about once a story; state "
               f"the other takeaways as plain rules (10/28).")
    seg, counts = 0, {}
    for l in body:
        t = strip_md(l).upper()
        if (PROTECTION_HEADER in t.replace("\u2019", "'") or PAGE_BREAK_RE.match(l)
                or re.match(r"^(—[-—]{3,}|_{4,}|-{6,})", t)):
            seg += 1
        elif CLIP_LOOSE.search(t) and "BROLL" not in t:
            counts[seg] = counts.get(seg, 0) + 1
    heavy = {k: v for k, v in counts.items() if v >= 4}
    if heavy:
        r.warn(f"{max(heavy.values())} outside sound clips in one story. Matt's "
               f"standard is about two a segment; 10/28 went from five to three "
               f"plus Jeff's own video. Cut the investigation to what the viewer "
               f"needs.")
    hedge = [x for x in U_sp if re.search(
        r"NOT TO USE (HER|HIS|THEIR) NAME|A COUPLE OF YEARS AGO", x)]
    if hedge:
        r.warn(f"protective line(s) in black copy: {hedge[:2]}. Attribution "
               f"carries the legal weight; move the hedge to a JEFF note (10/28).")
    if any(re.search(r"\b(SENT US|OUR VIEWERS?)\b", x) for x in U_sp) and \
            "INFO@ROSSENMEDIA.COM" not in " ".join(U_sp):
        r.warn("a viewer segment with no tip-line close. End it on thanks by "
               "first name plus 'VIEWERS CAN SHARE TIPS WITH US AT "
               "INFO@ROSSENMEDIA.COM' (10/28).")
    aged = [strip_md(x) for x in tease if re.search(r"\b\d+-YEAR-OLD\b",
                                                   strip_md(x).upper())]
    if aged:
        r.warn(f"the tease gives the person's age: {aged[:1]}. Keep the tease "
               f"person generic ('A WOMAN'); age and job are body details (10/28).")

    # ---------------------------------------------------- Jeff's notes, 11/04
    jeff_1104(r, lines, boundary, body, clips, day)
    jeff_1111(r, lines, boundary, clips)
    edits_1216(r, lines, boundary, body, tease, clips, day)

    return r


# Jeff (11/04 F2 notes, relayed Oct 30 2026): one-off subjects are THIS WOMAN,
# not SHERRI; headlines read like a newspaper (subject first, impact on you);
# a real result before the stats; no tutorial before the story earns it; the
# re-entry line out of a clip rebuilds energy instead of dating or hedging.
NAME_STOP = set("""THIS THAT THESE THOSE SHE HE THEY IT WHO WHAT WHEN WHERE WHY HOW
EVERY EVERYONE EVERYBODY ONE SOMEONE SOMEBODY NOBODY ANYONE POLICE REPORTERS
INSPECTORS DETECTIVES INVESTIGATORS OFFICIALS EXPERTS JEFF YOU WE I THERE HERE
STATES BANKS SCAMMERS CROOKS THIEVES WORKERS EMPLOYEES MEMBERS PEOPLE MOST SOME
MANY FAMILY FAMILIES NOW THEN BUT AND SO LATER TODAY CUSTOMERS SHOPPERS VIEWERS
AMAZON WALMART TARGET COSTCO KROGER CHASE APPLE GOOGLE FACEBOOK MEDICARE
TEMU PAYPAL ZELLE VENMO NETFLIX LET LETS FBI FTC IRS CBS ABC NBC FOX""".split())
NAME_VERBS = (r"IS|WAS|SAYS|SAID|SEARCHED|BUYS|BOUGHT|SHOPS|SHOPPED|WORKED|WORKS|"
              r"LOST|PAID|PAYS|GOT|HAD|HAS|LIVED|LIVES|THOUGHT|CALLED|FOUND|SENT|"
              r"NOTICED|CHECKED|OPENED|ANSWERED|CLICKED|WENT|TOLD|TRIED|WANTED|"
              r"KEPT|GETS|SPENT|JUST|NEVER|ALMOST|NEARLY")
NAME_RE = re.compile(r"^-?\s*(?:(?:AND|BUT|SO|NOW|THEN)\s+)?(?:IN [A-Z ]+,\s*)?"
                     r"([A-Z]{3,})(?:\s+AND\s+([A-Z]{3,}))?(?:'S\b|\s+(?:" + NAME_VERBS +
                     r")\b)")
PROCESS_VERBS = re.compile(r"\b(ANNOUNCED|ANNOUNCES|ANNOUNCING|FILED|FILES|"
                           r"ARE SUING|IS SUING|SUED|LAUNCHED|LAUNCHES|UNVEILED|"
                           r"RELEASED|ISSUED|REPORTED)\b")
VIEWER_RE = re.compile(r"\b(YOU|YOUR|YOU'RE|YOU'VE|YOURS|YOURSELF)\b")
PERSON_RE = re.compile(r"\b(WOMAN|MAN|COUPLE|SHE|HE|HER|HIS|HUSBAND|WIFE|MOM|DAD|"
                       r"GRANDMOTHER|FAMILY|VETERAN|SHOPPER|NEIGHBOR)\b")
WALK_CUE = re.compile(r"NARRATES OVER|LIVE DEMO|WALKTHROUGH|SCREEN SHARE|SCREEN RECORDING")
STEP_RE = re.compile(r"^-?\s*(?:THEN |FINALLY |NEXT,? )?(CLICK|TYPE|ENTER|TAP|SELECT|"
                     r"GO TO|OPEN|SCROLL|CHOOSE|PICK)\b")
FLAT_REENTRY = re.compile(r"\b(THIS|THAT|IT) (WAS|HAPPENED) (BACK )?IN (19|20)\d\d\b|"
                          r"^-?\s*(SHE|HE|THEY) SAYS? THAT'?S WHAT|"
                          r"^-?\s*(THIS|THAT) WAS (LAST|BACK)\b")


def edits_1216(r, lines, boundary, body, tease, clips, day="wednesday"):
    """The producer's 12/16 rulings (12/3/2026): every case ends on SO WHAT DO
    YOU DO? + one rule; no recaps; no generic reactions after a clip; no Canada
    on air; totals that add up; the F2 sponsor setup; the close with an END
    SCREEN cue."""
    def up(l):
        return strip_md(l).upper()

    def is_spoken(l):
        s = strip_md(l)
        return bool(s) and not CUE_ANY.search(s) and not s.upper().startswith("OUT:")

    # every case (a page-break or separator segment with a sound clip) ends on
    # a takeaway after its last clip
    SEP = re.compile(r"^(—[-—]{3,}|_{4,}|-{6,})")
    segs, cur = [], []
    for i in range(boundary, len(lines)):
        l = lines[i]
        if PAGE_BREAK_RE.match(l) or SEP.match(strip_md(l)):
            segs.append(cur)
            cur = []
        else:
            cur.append(i)
    segs.append(cur)
    so_what = sum(1 for l in lines if "SO WHAT DO YOU DO" in up(l))
    r.stats["so_what_do_you_do"] = so_what
    missing = []
    for seg in segs:
        sound = [i for i in seg if CLIP_LOOSE.search(up(lines[i]))
                 and "BROLL" not in up(lines[i])]
        if not sound:
            continue
        after = [up(lines[i]) for i in seg if i > sound[-1] and is_spoken(lines[i])]
        if not any("SO WHAT DO YOU DO" in x or TAKEAWAY_RE.search(x) for x in after):
            missing.append(sound[0] + 1)
    if missing:
        r.warn(f"case(s) with no takeaway after the last clip (clips at lines "
               f"{missing[:6]}). End every case on -SO WHAT DO YOU DO? and one "
               f"rule worded as a DON'T or NEVER (12/16).")

    # no recap openers
    RECAP = re.compile(r"^-?\s*(REMEMBER THAT\b|SAME SCAM\b|YOU JUST HEARD\b)")
    recaps = [(i + 1, strip_md(lines[i])[:50]) for i in range(boundary, len(lines))
              if is_spoken(lines[i]) and RECAP.search(up(lines[i]))]
    if recaps:
        r.warn(f"recap opener(s) {recaps[:3]}. The 12/16 and AI sob stories edits "
               f"cut REMEMBER THAT… / SAME SCAM… / YOU JUST HEARD…: open the next "
               f"case on a fresh reason to stay (an escalation, or AND BY THE WAY…).")

    # generic reactions right after a clip
    GENERIC_REACT = re.compile(r"\b(I HATE THIS( ONE)?|THAT'S WHAT GETS ME|THIS MAKES "
                               r"ME (SO )?ANGRY|I CAN'T STAND THIS)\b")
    generic = []
    for c in clips:
        seen = 0
        for j in range(c + 1, min(len(lines), c + 12)):
            if not is_spoken(lines[j]):
                continue
            seen += 1
            if GENERIC_REACT.search(up(lines[j])):
                generic.append((j + 1, strip_md(lines[j])[:50]))
            if seen >= 3:
                break
    if generic:
        r.warn(f"generic reaction(s) after a clip {generic[:3]}. React to the "
               f"specific fact the clip showed; put Jeff's feeling before the next "
               f"story as an escalation (THIS ONE MAY BE EVEN SCARIER) (12/16).")

    # no Canada on air
    can = [(i + 1, m.group(0)) for i, l in enumerate(lines) if is_spoken(l)
           for m in [CANADA_RE.search(up(l))] if m]
    r.stats["canada_mentions"] = len(can)
    if can:
        r.warn(f"Canada in black copy {can[:4]}. Never say Canada on air (12/16): "
               f"no country, province, city or Canadian carrier (HER PHONE COMPANY, "
               f"not ROGERS). A CAD figure gets a JEFF note with the US conversion.")

    # a show-wide total
    TOTAL = re.compile(r"\b(IN THESE STORIES|ALL TOGETHER|ALTOGETHER|COMBINED|IN "
                       r"TOTAL|ADDS? UP TO|ADDED UP)\b")
    totals = [(i + 1, strip_md(l)[:60]) for i, l in enumerate(lines)
              if is_spoken(l) and TOTAL.search(up(l)) and FIGURE_RE.search(up(l))]
    if totals:
        r.warn(f"a total {totals[:2]}: add only figures that air, in US dollars "
               f"(convert CAD, never add it silently), never money returned, and "
               f"show the sum line by line in the source log. The 12/16 $33,000 "
               f"didn't hold.")

    # the F2 sponsor setup
    if day == "wednesday":
        if any("BUT FIRST, A QUICK WORD" in up(l) for l in lines):
            r.warn("BUT FIRST, A QUICK WORD FROM OUR SPONSOR on an F2. Since 12/16 "
                   "the F2 setup is a header quoting the victim, the data-breach "
                   "logic, -NOW THERE'S A WAY TO CHECK YOUR RISK LEVEL… AND IT'S "
                   "FREE. CHECK THIS OUT!, then the sponsor cues. No 'next' lines.")
        omni = [i + 1 for i, l in enumerate(lines) if is_spoken(l) and "OMNIWATCH" in up(l)]
        if omni:
            r.warn(f"OmniWatch named in black copy (lines {omni[:3]}). On F2 the "
                   f"copy doesn't name it; the spot does the selling (12/16).")

    # the close
    if not day.startswith("f") and day != "callin":
        end_i = next((i for i, l in enumerate(lines)
                      if up(l).lstrip("- ").startswith("END OF SHOW")), len(lines))
        tail = " ".join(up(x) for x in lines[max(0, end_i - 25):end_i])
        if "END SCREEN" not in tail:
            r.warn("no (((END SCREEN: …))) cue in the close. 12/16 order: guard-up "
                   "line, total, DON'T LET IT HAPPEN TO YOU…, share line, CHECK OUT "
                   "OUR LATEST INVESTIGATION… + topic, IT'S RIGHT HERE ON YOUR "
                   "SCREEN., END SCREEN cue, SEE YOU NEXT TIME.")
    if any(re.search(r"NEXT VIDEO.*NAME IT", up(l)) for l in lines):
        r.warn("an empty 'NEXT VIDEO? NAME IT' cue. Default to the most recent F2 "
               "investigation with a PRODUCER - CONFIRM NEXT VIDEO cue (12/16).")
    if any(re.search(r"DIP IT OR (LEAVE|KEEP) IT", up(l)) for l in lines):
        r.warn("a 'dip it or leave it' question. A spoken address gets "
               "(((EDIT - DIP AUDIO m:ss-m:ss: ADDRESS))) by default (12/16).")


def jeff_1104(r, lines, boundary, body, clips, day="wednesday"):
    up = lambda x: strip_md(x).upper().replace("\u2019", "'")
    spoken = [(i, up(l)) for i, l in enumerate(lines) if i >= boundary
              and strip_md(l).startswith("-") and not CUE_ANY.search(strip_md(l))]
    headers = [(i, up(l)) for i, l in enumerate(lines)
               if l.strip().startswith("**") and not CUE_ANY.search(l)
               and up(l) and up(l) == strip_md(l).upper() and not up(l).startswith("-")
               and not up(l).startswith("OUT:") and words(up(l)) <= 22]
    head_words = set(w for _, h in headers for w in re.findall(r"[A-Z]+", h))

    # 1. one-off first names
    found = {}
    for i, t in spoken:
        m = NAME_RE.match(t)
        if not m:
            continue
        for nm in (m.group(1), m.group(2)):
            if nm and nm not in NAME_STOP and nm not in head_words \
                    and not nm.endswith("PD") and not re.fullmatch(US_STATES, nm):
                found.setdefault(nm, i + 1)
    names = []
    if day == "callin":  # callers are the show; they keep the cleared name
        found = {}
    for nm, first in found.items():
        hits = [i for i, t in spoken if re.search(r"\b" + nm + r"\b", t)]
        # developed = mentioned on both sides of at least one clip
        developed = any(c for c in clips if min(hits) < c < max(hits)) and len(hits) >= 3
        if not developed:
            names.append(f"{nm} (line {first})")
    r.stats["one_off_names"] = len(names)
    if names:
        r.warn(f"{len(names)} one-off subject(s) named in copy: {names[:6]}. "
               f"Jeff (11/04): 'THIS WOMAN', not 'SHERRI', unless the story "
               f"develops them across beats. Booked guests, the accused and "
               f"thanked viewers keep names. Check any false hits (a brand).")

    # 2. newspaper headlines: subject first, impact on the viewer
    proc = [h for _, h in headers if PROCESS_VERBS.search(h)
            and PROTECTION_HEADER not in h]
    if proc:
        r.warn(f"header(s) lead with a process verb: {proc[:3]}. Jeff (11/04): "
               f"write it like a newspaper, subject first, verdict verb, impact "
               f"on you — 'DOLLAR GENERAL JUST GOT BUSTED FOR OVERCHARGING YOU', "
               f"not 'NOW THE FTC AND 20 STATES ARE SUING'.")
    body_heads = [h for i, h in headers if i > boundary and PROTECTION_HEADER not in h]
    no_you = [h for h in body_heads if not VIEWER_RE.search(h)]
    if body_heads and len(no_you) > len(body_heads) // 2:
        r.warn(f"{len(no_you)} of {len(body_heads)} body headers never reach the "
               f"viewer (no YOU/YOUR): {no_you[:3]}. Jeff (11/04): make the impact "
               f"on the viewer clear in the headline.")

    # 3. a real result before the stats (first story)
    first = next((i for i, _ in headers if i > boundary), None)
    if first is not None:
        opening = [t for i, t in spoken if i > first][:4]
        figs = sum(1 for t in opening if FIGURE_RE.search(t))
        people = sum(1 for t in opening if PERSON_RE.search(t))
        if figs >= 2 and people == 0:
            r.warn(f"the A story opens on {figs} stat lines with no person "
                   f"(line {first + 1}). Jeff (11/04): show a real result early "
                   f"— lead with the strongest success or loss, then the scale.")

    # 4. tutorial before the story has earned it (per segment between sponsors)
    seg_bounds = [boundary] + [i for i, l in enumerate(lines) if i > boundary
                               and re.search(r"SPONSOR|OMNIWATCH SPOT", up(l))
                               and CUE_ANY.search(strip_md(l))] + [len(lines)]
    for a, b in zip(seg_bounds, seg_bounds[1:]):
        sound = [c for c in clips if a < c < b and "BROLL" not in up(lines[c])]
        walk = None
        for i in range(a, b):
            t = up(lines[i])
            if WALK_CUE.search(t):
                walk = i
                break
            if STEP_RE.match(t):
                run = [j for j in range(i, min(b, i + 14)) if STEP_RE.match(up(lines[j]))]
                if len(run) >= 3:
                    walk = i
                    break
        if walk is not None and len(sound) >= 3:
            before = sum(1 for c in sound if c < walk)
            if before * 2 < len(sound):
                r.warn(f"line {walk + 1}: the walkthrough runs after {before} of "
                       f"{len(sound)} sound clips in its story. Jeff (11/04): build "
                       f"to the payoff — promise the method early, deliver it after "
                       f"the success story, the stakes and the complications.")

    # 5. flat re-entry out of a clip
    flat = []
    for c in clips:
        for j in range(c + 1, min(len(lines), c + 6)):
            t = up(lines[j])
            if not t or t.startswith("OUT:") or SOURCE_LINE.match(strip_md(lines[j])) \
                    or t.startswith("BUTT"):
                continue
            if FLAT_REENTRY.search(t):
                flat.append(f"line {j + 1}: {strip_md(lines[j])[:50]!r}")
            break
    if flat:
        r.warn(f"{len(flat)} re-entry line(s) after a clip let the air out: "
               f"{flat[:3]}. Jeff (11/04): react, then give a fresh reason to keep "
               f"watching; dates and attributions go in a JEFF note or the setup.")


# Jeff (feedback on the 11/11 F2, relayed Nov 9 2026): grab people harder at
# the top; keep it evergreen (no holidays, no seasons, nothing that dates the
# video); in the tease, show the viewer who they'll see ("YOU'RE GOING TO SEE
# THIS FAMILY…"), not "THIS FAMILY"; amp up between videos, every bridge moves
# the story forward ("AND NOW IT'S SPREADING"); no outlet names (above).
MONTHS = (r"JANUARY|FEBRUARY|MARCH|APRIL|MAY|JUNE|JULY|AUGUST|SEPTEMBER|OCTOBER|"
          r"NOVEMBER|DECEMBER")
DATED_RE = re.compile(
    r"\b(HOLIDAYS?|HOLIDAY SEASON|THANKSGIVING|CHRISTMAS|HANUKKAH|NEW YEAR'?S|"
    r"BLACK FRIDAY|CYBER MONDAY|EASTER|FOURTH OF JULY|LABOR DAY|MEMORIAL DAY|"
    r"HALLOWEEN|VALENTINE'?S|SPRING BREAK|BACK[- ]TO[- ]SCHOOL|TAX SEASON|"
    r"(THIS|LAST|NEXT|EARLIER THIS|LATER THIS) (FALL|AUTUMN|WINTER|SPRING|SUMMER|"
    r"SEASON|WEEK|WEEKEND|MONTH|YEAR|" + MONTHS + r")|"
    r"(IN|THIS|LAST) (" + MONTHS + r")\b(?! \d)|THIS TIME OF YEAR)\b")
TEASE_THIS_RE = re.compile(r"^-?\s*(AND |BUT |THEN |PLUS )?(THIS|THESE) (FAMILY|WOMAN|"
                           r"MAN|COUPLE|GRANDMOTHER|GRANDFATHER|MOM|DAD|VETERAN|"
                           r"NEIGHBOR|HOMEOWNER|SHOPPER|DRIVER|BOY|GIRL|TEEN|PEOPLE|"
                           r"FAMILIES|NEIGHBORS|WOMEN|MEN)\b")
AMP_RE = re.compile(r"\b(NOW|BUT|EVEN|WORSE|WORST|SPREADING|SPREAD|NOT JUST|NOT ONLY|"
                    r"BIGGER|CLOSER|NEXT|GETS|GETTING|AGAIN|ANOTHER|NEW|ALREADY|"
                    r"EVERYWHERE|ACROSS THE COUNTRY|NATIONWIDE|WAIT|MORE|FASTER|"
                    r"HERE'S THE PROBLEM|HERE'S THE KICKER|IT'S NOT|THEN)\b")


def jeff_1111(r, lines, boundary, clips):
    up = lambda x: strip_md(x).upper().replace("\u2019", "'")
    spoken = [(i, up(l)) for i, l in enumerate(lines)
              if up(l) and not CUE_ANY.search(strip_md(l))
              and not up(l).startswith(("(", "OUT:"))
              and not SOURCE_LINE.match(strip_md(l))]

    # evergreen: nothing that dates the video
    dated = [f"line {i + 1}: {m.group(0)}" for i, t in spoken
             for m in [DATED_RE.search(t)] if m]
    r.stats["dated_lines"] = len(dated)
    if dated:
        r.warn(f"{len(dated)} line(s) date the video: {dated[:4]}. Jeff (11/11): "
               f"keep it evergreen — no holidays, seasons or 'this week'. Old cases "
               f"aren't dated in copy; the date goes in a JEFF note, or say the "
               f"year ('IN 2024') if leaving it out would mislead.")

    # the tease shows the viewer who they'll see
    tease_this = [f"line {i + 1}: {t[:50]}" for i, t in spoken
                  if i < boundary and TEASE_THIS_RE.match(t)]
    if tease_this:
        r.warn(f"tease introduces someone as 'THIS …': {tease_this[:3]}. Jeff "
               f"(11/11): in the tease, 'YOU'RE GOING TO SEE THIS FAMILY…' / "
               f"'YOU'LL MEET A WOMAN WHO…'. 'THIS WOMAN' is for the body, "
               f"over the video.")

    # amp up between videos: each run of copy from one clip to the next moves
    # the story forward with an escalator
    flat = []
    for a, b in zip(clips, clips[1:]):
        seg = [t for i, t in spoken if a < i < b]
        if seg and not any(AMP_RE.search(t) for t in seg):
            flat.append(f"lines {a + 1}-{b + 1}")
    r.stats["flat_bridges"] = len(flat)
    if flat:
        r.warn(f"{len(flat)} stretch(es) between clips with no escalator: "
               f"{flat[:4]}. Jeff (11/11): keep amping up between videos — each "
               f"bridge moves the story forward ('AND NOW IT'S SPREADING', 'BUT "
               f"IT GETS WORSE', 'IT'S NOT JUST ONE HOUSE').")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--day", default="wednesday",
                    choices=["wednesday", "friday", "callin"])
    ap.add_argument("--stories", type=int, default=2,
                    help="confirmed story count (Wednesday bands scale with it)")
    ap.add_argument("--stage", default="draft", choices=["draft", "final"])
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    r = check(a.path, a.day, a.stories, a.stage)

    if a.json:
        print(json.dumps({"errors": r.errors, "warnings": r.warns,
                          "stats": r.stats}, indent=1, ensure_ascii=False))
    else:
        print(f"\n{a.path}  ({a.day})")
        print("=" * 68)
        for k, v in r.stats.items():
            if k not in ("mid_story_headers", "first_person_lines",
                         "aphorism_candidates", "banned_words"):
                print(f"  {k:24} {v}")
        print()
        if r.errors:
            print(f"ERRORS ({len(r.errors)}) — must fix:")
            for e in r.errors:
                print(f"  x {e}")
            print()
        if r.warns:
            print(f"WARNINGS ({len(r.warns)}) — read and decide:")
            for w in r.warns:
                print(f"  ! {w}")
            print()
        if not r.errors and not r.warns:
            print("clean.\n")
        elif not r.errors:
            print("no errors.\n")

    sys.exit(1 if r.errors else 0)


if __name__ == "__main__":
    main()
