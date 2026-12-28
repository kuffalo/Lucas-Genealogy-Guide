# 1. How it works

## Who does what

| Role | Job | May not |
|---|---|---|
| **You** | Set the goal, log in, approve, supply family papers | |
| **Curator** (the main agent) | Picks leads, briefs searchers, checks finds, edits the files, reports | File a find it has not checked |
| **Search agents** (helpers) | Answer one question each and write a report | Edit the project files |
| **Blind reader** (a helper told nothing) | Reads an important entry a second time | See the project, or know whose record it is |
| **Checker script** | Tests that the files agree with each other | Judge whether a record is genuine |

The split matters. A search agent that has spent an hour on a question wants its find to be right. The curator comes to it cold, sees the rest of the tree, and can say no.

With only one agent, keep the split in time instead: search first, write the report, then check the report as if someone else had written it.

## The loop

1. **Read** the handover note, the tree, the open leads and the search log.
2. **Choose** one lead. Prefer the weakest link that other people in the tree depend on.
3. **Ask** what record would settle it, and what record would break it.
4. **Search**, starting with what would break it.
5. **Verify** each find against the image. If a link would rest on that one record, get a blind reading.
6. **File** it: evidence, source, tree, doubts, search log.
7. **Run** the checker and fix what it reports.
8. **Ask** you about any big claim, before it is committed.
9. **Report** in plain words: what is proved, what is not, what changed.
10. **Hand over** by updating the note for the next session.

## Why files and not memory

Long sessions get summarised or cut off, and a new session starts with nothing. Whatever is only in the conversation will be lost or, worse, half remembered. So:

- Write to the files as you go, not at the end.
- Search agents write their report file as they work. If one is stopped halfway, its finds survive.
- When the conversation and the files disagree, go back to the record.

## Which lead comes first

Everything above a weak link rests on it. If the link from a grandfather to his father is only Likely, ten more generations behind it are only Likely at best. Work in this order:

1. Likely links near the bottom of the tree. `python3 check.py --weak` ranks them by how many people rest on each.
2. Conflicts between records.
3. Missing parents of people who are already proved.
4. New generations further back.

It is tempting to do these in reverse, because old generations are exciting and online trees offer hundreds of them. An agent will happily add them all. Don't let it.

Every so often, step out of the loop for an [audit](10-audit-the-tree.md). When the leads run out, [close the search](11-finish-and-share.md) properly.

Next: [Set up the project](02-set-up.md)
