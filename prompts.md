# Prompts to copy

Change the parts in square brackets. They assume the files from [starter/](starter/) are in place.

## First session

```text
Read CLAUDE.md and follow it for the whole project. Then read intake.md, and living.md if there is one, and look at every file in evidence/ and private/.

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
Read CLAUDE.md, HANDOFF.md, intake.md, living.md if there is one, tree.md, leads.md and search-log.md. Tell me in a few lines where we stopped. Then work on the top open lead.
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

Write report.md in [folder] as you go. Edit nothing else.
Final message: the answer first, then a table of finds, what each proves and does not prove, what you read and how closely, and what is left.
```

## Second reading of an entry

Use an agent that has not seen the first reading.

```text
Read the entry at [position on the page] in [image]. Copy it exactly in the original language, then translate it. Mark every uncertain letter with [?] and give alternatives. Do not guess to fill gaps. I have not told you whose record this is, so that your reading is independent.
```

## Verify a report

```text
Check the report at [path] as if you expected it to be wrong. For each find that would change the tree, open the image, read the entry yourself, and compare. Check the page, year, ages and arithmetic. Look for a second person of the same name. Tell me which finds hold up, which do not, and which you could not check. Then file only what holds up.
```

## Try to break a link

```text
Take the link between no. [n] and no. [2n or 2n+1]. Try to prove it wrong. List the records that would break it, look for them, and report what you found and how closely you read it. Only then say whether the label should change.
```

## Audit the tree

```text
Go through tree.md, hypotheses.md and sources.md. Find links labelled too strongly for their evidence, links that could be upgraded, sources that repeat another source, dates that do not fit, and empty searches that were never tested. Change nothing. Give me a list ranked by how much of the tree depends on each.
```

## Re-read what we have

```text
Go through every image in evidence/ as if it had just arrived. List names, places, dates, witnesses, addresses and margin notes that are not yet in our files. Give the source number and where on the page each one is.
```

## Draft a letter to an archive

```text
Draft a letter to [archive] asking for [record]. Name one record per point, with exact references. Ask what it costs before any work is done. Include no details of living people except my own contact details, which I will add myself. Save it as a draft. Do not send it.
```

## End of session

```text
Update every file, run python3 check.py, and rewrite HANDOFF.md so that a new session with no memory of this one could carry on. Then tell me what was newly confirmed, what changed or was disproved, and the best three next leads.
```
