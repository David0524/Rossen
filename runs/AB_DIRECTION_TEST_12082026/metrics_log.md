# Metrics log (director's running notes)

Agent usage figures are cumulative per writer agent (the harness reports totals at each stop).

| Event | Arm | Writer tokens (cum.) | Tool uses (cum.) | Time (cum.) | Checker |
|---|---|---|---|---|---|
| v1 | A | 192,015 | 12 | 120 s | 0 err / 6 warn |
| v2 (round 1, 8 notes) | A | 201,119 | 16 | 201 s | 0 / 6 |
| v3 (round 2, 3 notes) | A | 206,990 | 18 | 233 s | 0 / 5 |
| v1 | B | 211,039 | 16 | 212 s | 0 / 7 (one ERROR, banned "reportedly", self-cleared) |

Arm B round 1: 6 beat-sheet rows corrected (director errors: T5 age in tease, 1.5 unsourced "lawyer sends", 1.6 first name + place, 2.9 place, 1.R3 "first" + DON'T making a 2nd rule, 1.6c cue splitting the runway) + 5 phrasing notes. The writer caught all six sheet errors itself and flagged them.
| v2 (round 1: 6 sheet rows + 5 phrasing notes) | B | 226,123 | 2 | 51 s | 0 / 5 |

Note: the harness's per-stop usage line isn't consistent about cumulative vs. per-run (A's figures rose across rounds; B's round 1 reported 2 tool uses / 51 s). Report raw figures and treat the first-draft figures as the comparable ones.

Arm B round 2: 3 sheet changes (2.6 duplicate row cut; 2.10 re-aimed because "came back for more" was planted in five rows; X4 "parents") + 3 phrasing notes.
| v3 (round 2: 3 sheet changes + 3 phrasing notes) | B | 231,710 | 4 | 106 s | 0 / 5 |

Arm C added mid-test (request relayed from the parent session, attributed to the producer): fresh Opus writer, arm A's brief verbatim (only the save path differs), same packet, no beat sheet, up to 2 rounds.
| v1 | C (Opus) | 230,699 | 21 | 257 s | 0 / 5 (fixed 3 warnings itself) |

Arm C round 1: 7 notes.
| v2 (round 1, 7 notes) | C (Opus) | 245,582 | 24 | 349 s | 0 / 5 |

Arm C round 2: 2 notes.
| v3 (round 2, 2 notes) | C (Opus) | 251,748 | 26 | 381 s | 0 / 5 |

## Arm D (decisions block + Opus writer + Sonnet line editor)
| Event | Agent | Tokens | Tool uses | Time | Checker |
|---|---|---|---|---|---|
| v1 | Opus writer | 227,449 | 23 | 223 s | 0 / 5 |
Writer pushed back on 2 decisions (tease "at your door" not supported for case 2; skill vs packet on case-date JEFF note). Both fair.
| editor pass on v1 | Sonnet line editor | 99,999 | 4 | 93 s | 27 flags |
| v2 (editor fixes: 20 fixed/partly, 7 rejected w/ reasons; some partial) | Opus writer | 253,339 | 4 | 110 s | 0 / 5 |
Director round 1: 5 notes.
| v3 (director round 1, 5 notes; no round 2 needed) | Opus writer | 261,753 | 7 | 162 s | 0 / 5 |
