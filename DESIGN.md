# Design — One Word for Monday (u-jackxyz72)

## The word

> Eos

3 characters. Eos is the Greek goddess of the dawn — a name first, a
description never. Dawn is the first light of the first day; the word
carries the Monday-morning start without naming the day, joking about it,
or describing a mood.

## Why this word

This brief is a naming brief, judged in this order:

1. **One word as a new name for Monday.** "Eos" is a single token, 3
   characters, inside the 1–20 gate. No spaces, no punctuation.
2. **Reads as a name, not a description, mood, or joke.** Eos is only
   ever a name. "Dawn" and "Aurora" double as common nouns (the time of
   day, the phenomenon); "Startday"/"Launchday" are descriptions;
   "Mondaze"/"Dreadline" are jokes that need explaining. Eos needs no
   explanation: it is a name the way Monday is a name.
3. **Easy to say, memorable after hearing once.** Two syllables, EE-oss,
   3 letters. The shortest serious candidate in the tournament, and the
   tie-break favours fewer bytes.
4. **Fits the first day of a working week, brisk rather than gloomy.**
   Dawn is brisk first light, the week switching on — not dread, mourning,
   slog, or grind (all gloomy lanes, and all taken).
5. **Slides into ordinary sentences.** "See you on Eos." "Eos morning."
   "Next Eos." "I hate Eos." Every slot Monday fits, Eos fits.

It does not reuse or near-copy any researched winner's word or any word
in this competition's 529-title live field (see WINNER-RESEARCH.md).

## Candidates (16, all in empty lanes)

| # | Candidate | Lane | Why it was considered |
|---|---|---|---|
| 1 | Eos | dawn goddess (Greek) | a name, pure and short; dawn = first light |
| 2 | Genesis | beginning, proper-name word | the week begins; used as a name |
| 3 | Montag | Monday in German | a weekday name by function |
| 4 | Uno | "one" / first, deadpan minimal | the first day, nothing more |
| 5 | Primero | "first" in Spanish | first, name-like |
| 6 | Onset | the beginning, plain noun | the week sets in |
| 7 | Prelude | opening piece | the week opens |
| 8 | Jumpstart | the week's jump-start | brisk, energetic |
| 9 | Astra | star-name | short, name-like |
| 10 | Lumen | light, brand-like name | first light |
| 11 | Helios | sun god | bright, a name |
| 12 | Ostara | dawn goddess (Germanic) | a name, spring dawn |
| 13 | Ushas | dawn goddess (Vedic) | a name, dawn |
| 14 | Blastoff | launch energy | brisk, punchy |
| 15 | Getgo | "from the get-go" | the very start |
| 16 | Greenlight | the week gets the green light | brisk, positive |

Banned lanes were never drafted: every word in this comp's live field
(Startday, Dawn, Aurora, Mondaze, Kickoff, Launchday, Firstday, Primeday,
Moonday, Dawnday, Daybreak, Nova, Newday, Lunday, Munday, Primday, Dayone,
Reboot, Sunrise, Morrow, and 120 more) and every resolved winner's word
("groupproject", "crambazzled", "FreeTrial", "offbyonekenobi", "Noted").

## Tournament

Eight finalists, round robin (28 games), judged pairwise with THIS
brief's criteria in strict order. Results:

| Word | Wins | Losses |
|---|---|---|
| Eos (chosen) | 7 | 0 |
| Genesis | 6 | 1 |
| Montag | 5 | 2 |
| Uno | 4 | 3 |
| Onset | 3 | 4 |
| Prelude | 2 | 5 |
| Jumpstart | 1 | 6 |
| Primero | 0 | 7 |

Deciding games:

- **Eos 7–0.** Beat Genesis on criterion 2 (Eos is only a name; Genesis
  is also a common noun, "the genesis of…"), beat Montag on 3 (3 letters
  vs 6, and no foreign-word cleverness cost), beat Uno on 2 (Uno reads
  as a number/card game, not a name), beat Onset, Prelude and Jumpstart
  on 2 (all three are common nouns/verbs, not names).
- **Genesis 6–1.** Lost only to Eos; its proper-name use (band, car)
  beats every noun/verb/adjective, but it stays a common noun too.
- **Montag 5–2.** A real weekday name, but German-only: loses to Eos
  and Genesis on say-it-once memorability for an English-speaking judge.
- **Uno 4–3.** Deadpan minimal, 3 letters — but a number, not a name.
- **Onset 3–4, Prelude 2–5.** Plain English nouns meaning "beginning";
  they describe Monday instead of naming it.
- **Jumpstart 1–6, Primero 0–7.** A verb, and a foreign adjective;
  neither reads as a name on a calendar.

Against the live field's most-used words, Eos wins on criterion 2:
"Startday", "Launchday", "Firstday" are descriptions, "Kickoff" a sports
term, "Dawn"/"Aurora" names that double as common nouns — Eos is purely
a name, and at 3 bytes it also wins any exact tie.

## Determinism

The word is a string constant in `main.py`. The program writes it verbatim
to `/output/entry.txt` with no trailing newline, no randomness, no time,
no network, and no input. Two local runs produce byte-identical output
(see BUILD-REPORT.md for the sha256).
