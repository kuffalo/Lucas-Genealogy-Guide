# 7. Verify and file

A report is a claim. This is where it becomes evidence, or doesn't.

## Verify

For every find that would change the tree, the curator:

1. **Opens the image**, not the report's description of it.
2. **Reads the entry itself** before looking at the agent's reading, then compares.
3. **Checks the reference:** right book, page, year and entry number.
4. **Does the arithmetic:** ages, gaps between children, dates after a death.
5. **Looks for a clash** with the tree, `namesakes.md` and `doubts.md`.
6. **Asks what it doesn't prove.**

Then it chooses the label. The search agent's own label is only a suggestion.

If there are too many finds to check them all, check the ones that carry links, and say in the report which weren't checked.

## File

Do it in this order, so that a session cut off halfway leaves the least mess:

1. Save the image in `evidence/`.
2. Add the source to `sources.md`, and to `origins.md` if it repeats another.
3. Add the search to `search-log.md`, with how closely it was read.
4. Update `tree.md` or `hypotheses.md`, and the person's page.
5. Add or remove the row in `doubts.md`.
6. Add godparents and witnesses to `sponsors.md`.
7. Add anyone ruled out to `namesakes.md`.
8. Update `leads.md`: close what is answered, add what is new.
9. Run `python3 check.py`.

## The checker

The starter's `check.py` reads the tables and stops when they contradict each other. For example:

- a number that is used twice, or is in both the tree and the hypotheses
- a parent whose child isn't in the tree
- a Confirmed link with no original or copy that someone has seen
- "several records" resting on copies of one record
- a Likely link with no source, or with nothing in `doubts.md`
- a guess that rests on another guess
- an empty index search with no test
- a person who may still be living described in a file that Git keeps
- a source number that doesn't exist, or an evidence file that isn't there
- a parent who was too young, or someone who died before they were born

It can't tell whether a reading is right. It does catch the slips that build up when an agent edits fifteen tables over many weeks. When a new kind of slip gets through, have the agent add a check for it.

Try it on the [example family](../example/): `python3 starter/check.py example`.

If you also build a chart, map or web page from the files, generate it with a script and run the checker first. Never edit the generated page by hand.

## Report to the person

The report should be short, in plain words, with the answer first:

- what is now proved, and by what
- what changed or turned out wrong
- what was searched and not found
- what is stuck, and what the person can do about it
- the best three next leads

Mistakes go in the report too. "I had this wrong last week" is worth more than a tidy summary.

Next: [Break brick walls](08-break-brick-walls.md)
