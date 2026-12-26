# 3. Evidence rules

These rules matter more than anything else here. The short version is in [starter/CLAUDE.md](../starter/CLAUDE.md), so the agent sees it every session. This page gives the reasons.

## Three labels

- **Confirmed:** a record says so, and the curator has seen the record or an image of it.
- **Likely:** good evidence, but indirect or incomplete. The agent must say what is missing.
- **Hypothesis:** a reasoned guess. The agent must say what would prove or disprove it.

Without fixed labels an agent slides into "probably", "appears to be" and "is believed to", and after a few edits those turn into facts.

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

An agent treats clean text as more reliable than a blurred page. In genealogy it's usually the other way round.

## Count copies once

A baptism entry, an extract from it, an index of the book and three online trees are one source. So are two forms filled in by the same person. List the repeats in `origins.md`.

"Several records" means at least two entries that were made separately.

## Try to break it first

For each Likely link, write in `doubts.md` what record would prove it wrong, then go and look for that. Ask an agent to support a link and it will find support. Ask it to break the link and you learn something either way.

Example (invented): you think Rosa Example, born about 1895, is the daughter of Carlos. It would break if Carlos and his wife had a daughter Rosa who died as a baby, or if another Carlos lived in the same village. Search the burials and the other families before you search for more support.

## Same name, different person

Check age, place, spouse, children and occupation, then look for a second person of that name nearby. Small places reused the same few names. Put everyone you rule out in `namesakes.md`, or a later session will find them again and get excited again.

## When records disagree

Keep both versions. Say which is more reliable and why. A date written that week usually beats one remembered forty years later. A record also disagrees with itself sometimes, and that is worth writing down too.

## Don't build on a guess

Don't search for the parents of someone whose own link is only a Hypothesis. If you want to keep possible older generations, put them in `hypotheses.md`, never in the tree, and say which weak step they all rest on.

## "Unknown" is a result

Tell the agent this in so many words. Agents try to fill gaps, and an empty cell looks to them like unfinished work.

Next: [Plan searches](04-plan-searches.md)
