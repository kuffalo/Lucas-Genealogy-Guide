# 3. Evidence rules

These rules matter more than anything else here. The short version is in [starter/CLAUDE.md](../starter/CLAUDE.md), so the agent sees it every session. This page gives the reasons.

## Three labels

- **Confirmed:** a record says so, and the curator has seen the record or an image of it.
- **Likely:** good evidence, but indirect or incomplete. The agent must say what is missing.
- **Hypothesis:** a reasoned guess. The agent must say what would prove or disprove it.

Without fixed labels an agent slides into "probably", "appears to be" and "is believed to", and after a few edits those turn into facts.

A label covers **one step**. If the link from a man to his father is Confirmed, but the link below it is only Likely, the father is well proved as that man's father and still only likely to be your ancestor. Say so when you report it.

## What moves a label

| From | To | What it takes |
|---|---|---|
| Hypothesis | Likely | A source that points to it, and a row in `doubts.md` |
| Likely | Confirmed | A record that names both generations, seen by the curator, with details that fit no one else. If it is the only record, a blind second reading too |
| Any | Lower | A doubt that can't be answered. This needs no permission |

A long search that finds nothing against a link doesn't confirm it. Nor does the number of trees that agree.

## What relatives know

A story handed down is a Hypothesis until a record supports it. What a relative saw or lived through is evidence: they visited the grave, or grew up in the house. Label that **Confirmed (family)**, and give it a source number with the kind Told. If the person is living, describe them by relationship, not by name.

Memory is strong on who belonged to whom and weak on dates.

## A parent-child link needs two answers

1. Does a record name both the parent and the child?
2. Are they **your** people?

A marriage entry that says "Mateo, son of Luis Sample" answers the first question. The second needs something that ties this Mateo to yours: his age, his wife, his village, his children. If another Mateo Sample could fit just as well, the link isn't Confirmed.

## Kinds of source

| Kind | Meaning | Can it confirm? |
|---|---|---|
| Original | Written at the time, or an image of it | Yes |
| Copy | Written later from the original, such as a certificate | Often, but the original is better |
| Index | Names pulled out of records | No. It points to the record |
| Compiled | A family book, chart or online tree | No, however many agree |
| Told | What a relative knows first hand | Yes, as Confirmed (family) |

An agent treats clean text as more reliable than a blurred page. In genealogy it's usually the other way round.

## Count copies once

A baptism entry, an extract from it, an index of the book and three online trees are one source. So are two forms filled in by the same person. List the repeats in `origins.md`.

"Several records" means at least two entries that were made separately.

## Try to break it first

For each Likely link, write in `doubts.md` what record would prove it wrong, then go and look for that. Ask an agent to support a link and it will find support. Ask it to break the link and you learn something either way.

Example (invented): you think Rosa Example, born about 1895, is the daughter of Carlos. It would break if Carlos and his wife had a daughter Rosa who died as a baby, or if another Carlos lived in the same village. Search the burials and the other families before you search for more support.

Write down what you find against the link as well as for it. A `doubts.md` that only holds good news hasn't been used.

## Same name, different person

Check age, place, spouse, children and occupation, then look for a second person of that name nearby. Small places reused the same few names. Put everyone you rule out in `namesakes.md`, or a later session will find them again and get excited again.

## When records disagree

Keep both versions. Say which is more reliable and why. A date written that week usually beats one remembered forty years later. A record also disagrees with itself sometimes, and that is worth writing down too.

## When a value is corrected

A wrong birth year does damage beyond its own cell. It decided which years were searched, and which people were turned away because their age didn't fit. When you correct a name, date or place:

1. Search all the files for the old value.
2. For each search that used it, decide whether the result still holds or must be run again.
3. Look for anyone who was ruled in or out because of it.
4. Log what you decided.

## Don't build on a guess

Don't search for the parents of someone whose own link is only a Hypothesis. If you want to keep possible older generations, put them in `hypotheses.md`, never in the tree, and say which weak step they all rest on.

## "Unknown" is a result

Tell the agent this in so many words. Agents try to fill gaps, and an empty cell looks to them like unfinished work.

Next: [Plan searches](04-plan-searches.md)
