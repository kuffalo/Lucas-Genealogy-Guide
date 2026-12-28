# 5. Read records

Agents can read old handwriting surprisingly well. They can also misread it and sound exactly as sure. This page is about telling the two apart.

## Get a good image

- Zoom in until a line of writing fills the width. A full page shrunk to fit is good for finding an entry and bad for reading it.
- Save the crop you read from, so that you and the curator can see the same thing.
- Capture the column headings, the year at the top of the page and the page number too. An entry without them can't be cited.

## Read in this order

1. **Headings.** What does each column hold? Books change layout partway through.
2. **An easy entry.** Learn how this clerk writes, using names you already know.
3. **The entry you want.** Copy it exactly as written, in the original language.
4. **The translation.** Keep it separate from the copy.
5. **The margins.** Later notes can give a marriage, a death or a correction.
6. **The neighbours.** Read the entries before and after.

## Show the doubt

Mark uncertain letters with `[?]`, and give the alternative: "Sampel [?], could be Sampol". Never let the agent choose silently. The most dangerous sentence in a report is a clean one that hides a guess.

Watch for:

- **Reading what it expects.** An agent told to look for "Sample" will see "Sample". For an important entry, get a [blind second reading](#the-blind-second-reading).
- **Numbers.** 1 and 7, 3 and 8, 4 and 9. Check dates against the entries on either side, since most books run in date order.
- **Ages.** Subtract, and see whether the birth year fits.
- **Surname endings.** Some languages add an ending for women or for grammar.
- **Relationship words.** "Widow of", "son of the late" and "stepson" change everything. Look the word up, don't guess it.

## The blind second reading

An agent that knows the name you hope for is a poor judge of a blurred one. So is the curator. Before a link is Confirmed on one record alone, and before someone is ruled out, a second agent reads the entry without knowing whose it is.

1. Run `python3 blind.py` with a new folder outside the project and the images. It copies them under numbers, in random order, with the reader's rules.
2. Mix in a few images that don't matter, so that the choice gives nothing away.
3. Start a fresh agent. Tell it only the folder, and to follow `BLIND-READING.md`. Ask "What does this entry say?" and nothing else.
4. Compare the readings yourself, using `blind-key.md`.
5. If they agree, write `Blind` under Seen in `sources.md`. If they don't, keep both readings and leave the link at Likely until the difference is settled.

Names leak easily. Look for them in file names, in the rules file the agent loads by itself, in commit titles, and in your own brief. A reading made after a leak still helps, but it isn't blind, so don't count it as one.

## What each record tends to give

| Record | Often names | Be careful |
|---|---|---|
| Baptism | Child, parents, godparents | The baptism date is not the birth date |
| Confirmation | Young person, birth date, often the parents | Often missing from indexes, so read the book |
| Marriage | Couple, ages, often the parents, witnesses | A widow may be under her earlier married name |
| Death or burial | Age, spouse, sometimes parents | The informant may have been guessing |
| Family list or census | Whole household | Ages are rounded, and "son" may mean stepson |
| Land and court | Heirs, sales between relatives | Slow to read, but often names several generations |
| Military | Birth date, home, next of kin | Several men share a name |
| Passenger list | Home, destination, companions | Spelled by a stranger |
| Newspaper notice | Many relatives at once | Names living people too |

## A report on one record

```text
Record:      Baptisms, Exampleton parish, 1889, page 41, no. 17
Image:       image 212, <web address>, crop saved as 1889_...jpg
As written:  Mateo, filius Luis Sample et Carmen
Meaning:     Mateo, son of Luis Sample and Carmen
Doubtful:    day could be 3 or 8 March
Godparents:  Tomas Example, Hana Placeholder
Proves:      a Mateo with these parents was baptised here in 1889
Not proved:  that he is the Mateo who married Rosa in 1912
```

The last two lines are the most useful ones. Always ask for them.

Next: [Brief search agents](06-brief-search-agents.md)
