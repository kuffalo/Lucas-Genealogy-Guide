# 2. Set up the project

Copy the contents of [starter/](../starter/) into an empty folder. Every file has a heading, a short explanation and an empty table.

## What each file is for

| File | Holds |
|---|---|
| `CLAUDE.md` | The standing rules. The agent reads them every session |
| `AGENT-RULES.md` | The rules every search agent reads before it starts |
| `intake.md` | What you know, and what you were only told |
| `living.md` | Names and details of living people. You create it, and Git ignores it |
| `HANDOFF.md` | Where the last session stopped and what comes next |
| `tree.md` | One row per proved or likely ancestor |
| `hypotheses.md` | Possible ancestors, kept out of the tree |
| `people/` | One page per person with more than basic facts |
| `leads.md` | Open questions, best first |
| `search-log.md` | Every search, including those that found nothing |
| `sources.md` | Every record, with a number |
| `origins.md` | Sources that only repeat another source |
| `doubts.md` | What would prove each Likely link wrong |
| `sponsors.md` | Godparents and witnesses |
| `namesakes.md` | People ruled out |
| `evidence/` | Images of records |
| `check.py` | The checker. Needs Python 3 and nothing else |

To see the tables filled in, look at the [example family](../example/).

You can add files later, such as a timeline, a list of places or a list of brothers and sisters. Add one when you have a use for it.

## Numbering

The person you start from is number 1. For person *n*, the father is 2*n* and the mother is 2*n* + 1. So 2 and 3 are the parents of 1, and 12 and 13 are the parents of 6.

This suits an agent well. It can work out from the number alone who is whose child, and so can the checker. It only works for direct ancestors. Keep brothers, sisters and cousins in a separate file without numbers.

## File names

`YEAR_surname-given_record-type_place.ext`, for example `1889_sample-mateo_baptism_exampleton.jpg`. Use `undated` when the year is unknown.

Name the file for what the record **is**, not for what you hope it proves.

## Source numbers

Each record gets the next free number: S1, S2, S3. Cite that number everywhere. Keep the next free number at the top of `sources.md`, so that two sessions don't both use it.

In the source row, write enough for a stranger to find the page again: archive, book, page, entry number, image number and web address. "Found online" is not a reference.

## Git

Version control lets you see what the agent changed and undo it.

- Keep the repository **private**. Family papers hold details that relatives may not want shared.
- Keep living people out of it completely. The tree and intake files say only `Living`. Names and details go in `living.md`, and papers in `private/`. The starter's `.gitignore` leaves out both.
- Check that `.gitignore` was copied with the other files. Its name starts with a dot, so some file windows hide it.
- Tell the agent to commit only when you ask, and to say what is in the commit.
- Commit before any large change to the files.

Next: [Evidence rules](03-evidence-rules.md)
