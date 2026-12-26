# 2. Organise your research

Good records make good research. If you can find a fact in thirty seconds, you will check it. If you cannot, you will guess. This guide sets out a simple structure that works on paper and on a computer.

## The folder layout

Make one main folder. Give it a plain name, such as `family-research`. Inside it, create these files and folders:

```
family-research/
  intake.md          what you know about yourself and your starting point
  tree.md            one row per direct ancestor
  people/            one file per ancestor, from people/_template.md
  leads.md           open questions and the next search for each
  search-log.md      every search, including those with no result
  sources.md         a numbered list of every record you hold or have seen
  origins.md         sources that only repeat another source
  doubts.md          what would prove each uncertain link wrong
  sponsors.md        godparents and witnesses named in records
  namesakes.md       people with the same name who were ruled out
  HANDOFF.md         the note for your next working session
  evidence/          images and scans of records, photos and papers
```

You do not need every file on the first day. Start with `intake.md`, `tree.md`, `search-log.md` and `evidence/`. Add the others as you need them.

## Ancestor numbering

Give every direct ancestor a number. The starting person is number 1. For any person n:

- the father is number 2n
- the mother is number 2n+1

This rule lets you find anyone's parents without a list. It also keeps the tree tidy when you add generations.

Invented example:

| No. | Person (invented) | Born | Father is | Mother is |
|---|---|---|---|---|
| 1 | Aiko Placeholder | 1978 | 2 | 3 |
| 2 | Kenji Placeholder | 1950 | 4 | 5 |
| 3 | Ana Sample | 1952 | 6 | 7 |
| 4 | Hiro Placeholder | 1921 | 8 | 9 |
| 5 | Hana Placeholder | 1924 | 10 | 11 |

Check the ages. Kenji was born in 1950, so he was 28 when Aiko was born in 1978. Hiro was born in 1921, so he was 29 when Kenji was born. Every parent in the table must be older than the child.

## What each file is for

- **intake.md**: the facts you started with. Update it when you learn something new.
- **tree.md**: a quick view of who is who, with a short note on how each link is supported.
- **people/**: one page per ancestor with more than a few facts.
- **leads.md**: each open question, with the search that might answer it.
- **search-log.md**: a record of every search. Check it before you search again.
- **sources.md**: a list of records, with a source number for each (see below).
- **origins.md**: records that copy or repeat another record.
- **doubts.md**: for each link you believe, the fact that would prove it wrong.
- **sponsors.md**: the names of godparents and witnesses, which can point to relatives.
- **namesakes.md**: people with the same name you have ruled out.
- **HANDOFF.md**: what you did last time and what to do next.

## File names

Name every image in `evidence/` the same way:

`YEAR_surname-given_record-type_place.ext`

Examples (invented): `1889_sample-mateo_baptism_exampleton.jpg` and `undated_placeholder-rosa_photo_studio.jpg`.

- Use lower case, with hyphens instead of spaces.
- Use `undated` when the year is unknown.
- Keep the extension of the original file.
- Write the source reference in the person's file, not only in the name.

## Source numbers

Give every record its own number, such as `S-001`, `S-002`. Use the number everywhere you cite that record. Then you can say "see S-014" instead of copying the full description each time.

## Templates

Copy these blocks into your files. Fill in the blanks as you go.

### tree.md

```markdown
# Direct ancestors

| No. | Name | Born (date, place) | Died (date, place) | Link to child | Label |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
```

### people/_template.md (copy it once per ancestor)

```markdown
# No. [number]: [full name at birth]

## Facts
| Fact | Detail | Label | Source |
|---|---|---|---|
| Birth | | | |
| Baptism | | | |
| Marriage | | | |
| Death and burial | | | |
| Occupation | | | |

## Link to child
Which record names both generations? Give the source number.

## Conflicts and doubts

## Background (kept separate from the facts above)

## Evidence files
```

### search-log.md

```markdown
| Date | Place searched | Record type | Search terms and filters | How closely read | Result | Lead no. |
|---|---|---|---|---|---|---|
| | | | | Full / Listed / Part / Skimmed / Index / Blocked | | |
```

### leads.md

```markdown
| No. | Question | Where to look | Priority | Status |
|---|---|---|---|---|
| | | | High / Medium / Low | Open / Closed |
```

### sources.md

```markdown
| Source no. | Description | Archive or holder | Reference | Original or copy | Image in evidence/ |
|---|---|---|---|---|---|
| S-001 | | | | | |
```

### origins.md

```markdown
| Source no. | Repeats which source | Kind (copy, index, compiled, same teller) | Note |
|---|---|---|---|
| | | | |
```

### doubts.md

```markdown
| Link (persons) | Label | What would prove it wrong | Looked for it? (Yes / Partly / No) | Result |
|---|---|---|---|---|
| | | | | |
```

### sponsors.md

```markdown
| Record (source no.) | Event | Date | Person named | Relation to the child, if stated | Note |
|---|---|---|---|---|---|
| | | | | | |
```

### namesakes.md

```markdown
| Name | Born, place | Why it is not our person | Ruled out or probably not |
|---|---|---|---|
| | | | |
```

### HANDOFF.md

```markdown
# Handoff

Date:

## Confirmed this session
-

## Changed or disproved
-

## Best three next leads
1.
2.
3.

## The next session starts with
(the first lead to work on)
```

Next: [03-weigh-the-evidence.md](03-weigh-the-evidence.md) explains how to label what you find.
