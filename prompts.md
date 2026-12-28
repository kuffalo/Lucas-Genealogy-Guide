# Prompts to copy

Change the parts in square brackets. They assume the files from [starter/](starter/) are in place.

## First session

```text
Read CLAUDE.md and follow it for the whole project. Then read standing-orders.md, intake.md, and living.md if there is one, and look at every file in evidence/ and private/.

Do not search anything yet. First:
1. Number the people we can already name and fill in tree.md, using only what the papers show. For living people write only "Living" there, and keep the rest in living.md.
2. Give each paper in evidence/ a source number in sources.md. List papers in private/ in living.md instead.
3. Put anything I was only told in hypotheses.md or leads.md, not in the tree.
4. List the five best leads in leads.md, weakest important link first.
5. Run python3 check.py and fix what it finds.

Then tell me in plain words what is proved, what is not, and which lead you would start with.
```

## Every later session

```text
Read CLAUDE.md, HANDOFF.md, standing-orders.md, intake.md, living.md if there is one, tree.md, leads.md and search-log.md. Tell me in a few lines where we stopped. Then work on the top open lead.
```

## Brief for a search agent

The curator fills this in and sends it.

```text
Read [path]/AGENT-RULES.md first and follow it.

QUESTION: [one sentence]

WHAT WE KNOW:
- [fact] (Confirmed, S[number])
- [fact] (Likely: [what is missing])

WOULD SETTLE IT: [record]
WOULD BREAK IT: [record]. Look for this first.

WHERE TO LOOK, IN ORDER:
1. [book or film, years, what to read]
2. [next]

ALREADY DONE: [searches from search-log.md, and how closely each was read]
NOT OUR PEOPLE: [namesakes, with dates]
SPELLINGS: [from spellings.md]
STOP: [after which pages or how many searches]

Write report.md in [folder] as you go. Edit nothing else.
Final message: the answer first, then a table of finds, what each proves and does not prove, what counts against the find, what you read and how closely, what you skipped and why, and what is left.
```

## Blind second reading

First run `python3 blind.py [new folder outside the project] [images]`. Then start a fresh agent, and tell it nothing else.

```text
Read BLIND-READING.md in [folder] and follow it. Open nothing outside that folder. For each image: what does this entry say? Write your answers in readings.md there.
```

## Verify a report

```text
Check the report at [path] as if you expected it to be wrong. For each find that would change the tree, open the image, read the entry yourself, and compare. Check the page, year, ages and arithmetic. Look for a second person of the same name. Tell me which finds hold up, which do not, and which you could not check. Then file only what holds up.
```

## Try to break a link

```text
Take the link between no. [n] and no. [2n or 2n+1]. Try to prove it wrong. List the records that would break it, look for them, and report what you found and how closely you read it. Only then say whether the label should change.
```

## Follow a correction

```text
We have corrected [old value] to [new value] for no. [n]. Search every file for the old value. For each search in search-log.md that used it, say whether the result still holds or must be run again. Look for anyone who was ruled in or out because of it. Log what you decide, and tell me what has to be redone.
```

## Present a big claim

```text
Run python3 check.py --claims. For each claim, write me one short page: what the record says, with the image; what speaks against it; what the blind reader read; what rests on it. Do not commit it until I say yes.
```

## Audit the tree

Use a fresh agent on your strongest model. See [Audit the tree](guide/10-audit-the-tree.md).

```text
Audit this tree as if you expected it to be wrong. Change nothing. Start with python3 check.py --weak, then take the Confirmed links from the bottom up. For each link, open the image before you read our notes on it. Does the record name both generations, and are they our people? Try to break it: look for a second person of the same name, and for a child who died young.

Then look for labels that are too strong or too weak, sources that repeat another, dates that do not fit, one record used for two people, corrections made in one file and not in another, and empty searches that were never tested.

List what you found, ranked by how many people rest on each. Say what you did not open. "No change" is a good answer.
```

## Are we done?

```text
Be realistic. Which open leads could still move a label, and which are loose ends? For each link that is still Likely, say what record would settle it, where that record is, and whether we can reach it from here. If the online search is finished, say so.
```

## Re-read what we have

```text
Go through every image in evidence/ as if it had just arrived. List names, places, dates, witnesses, addresses and margin notes that are not yet in our files. Give the source number and where on the page each one is.
```

## Draft a letter to an archive

```text
Draft a letter to [archive] asking for [record]. Name one record per point, with exact references. Say what we have already searched. Ask what it costs before any work is done, and ask them to tell us, if there is no result, whether the book is missing, unreadable, or has no such entry. Include no details of living people except my own contact details, which I will add myself. Save it as a draft. Do not send it.
```

## End of session

```text
Update every file, run python3 check.py, and rewrite HANDOFF.md so that a new session with no memory of this one could carry on. Then tell me what was newly confirmed, what changed or was disproved, and the best three next leads.
```
