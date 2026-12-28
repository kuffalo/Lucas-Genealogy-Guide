# 10. Audit the tree

The checker finds files that contradict each other. An audit asks whether the files are right. Run one after a large batch of finds, before you share anything, and when you think you have finished.

## Who does it

Use a fresh agent, on the strongest model you have. It hasn't argued for any of these links, so it has nothing to defend. It changes nothing. It writes a report, and the curator checks that too.

## What it does, in order

1. **Picks the links that matter most.** `python3 check.py --weak` for the Likely ones, then the Confirmed links near the bottom of the tree, since everything above rests on them.
2. **Opens the image before our notes on it.** It reads the entry, then compares. The other way round, it reads our mistake back to us.
3. **Asks the two questions.** Does the record name both generations? Are they our people?
4. **Tries to break the link.** Is there a second person of the same name? Did a child of that name die young?
5. **Checks the labels both ways.** Some links are stronger than we said.
6. **Looks for half-made corrections:** a date changed in one file and left in another.
7. **Runs the sums across the whole tree:** ages at marriage and at each birth, gaps between children, one record used for two people.
8. **Says what it didn't open.** An audit of forty links out of two hundred is useful, as long as it says forty.

## What to do with the result

Check each finding at the image before you act on it. Lower a label straight away if the doubt holds. Raising one goes through [your approval](07-verify-and-file.md#big-claims-wait-for-you), like any other.

"No change" is a good result. If you tell the agent it must find something, it will.

## Audit the evidence too

Two other passes are worth running now and then:

- **Blind readings in batches.** Send the images behind your most important links to a blind reader, a dozen at a time. See [Read records](05-read-records.md#the-blind-second-reading).
- **Old "nothing" results.** List the searches that were never tested or never finished, and those that used a value you have since corrected.

There is a prompt for this in [prompts.md](../prompts.md#audit-the-tree).

Next: [Finish and share](11-finish-and-share.md)
