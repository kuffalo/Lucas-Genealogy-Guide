#!/usr/bin/env python3
"""Checks that the research files agree with each other. Changes nothing.

    python3 check.py              check everything
    python3 check.py --sponsors   also list godparent surnames that come back
    python3 check.py --weak       also rank the Likely links by how many people rest on them
    python3 check.py --claims     also list the big claims made since the last commit
    python3 check.py FOLDER       check the files in another folder

Errors must be fixed. Warnings are worth a look.
"""
import re
import subprocess
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

FOLDERS = [a for a in sys.argv[1:] if not a.startswith("-")]
HERE = Path(FOLDERS[0] if FOLDERS else __file__).resolve()
if not FOLDERS:
    HERE = HERE.parent
READ_WORDS = {"Full", "Listed", "Part", "Skimmed", "Index", "Blocked"}
KINDS = {"Original", "Copy", "Index", "Compiled", "Told"}
SEEN = {"Yes", "Blind", "No"}
LIVING_YEARS = 110              # born later than this many years ago, no death: may be living
errors, warnings = [], []


def split_row(line):
    cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip())[1:]]
    if cells and not cells[-1]:
        cells.pop()                 # what follows the closing bar
    return cells


def rows(name, width):
    """Table rows in a file as (line number, cells), without the heading row."""
    path = HERE / name
    if not path.exists():
        errors.append(f"{name}: file is missing")
        return []
    found, in_table = [], False
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip().startswith("|"):
            in_table = False
            continue
        cells = split_row(line)
        if not in_table:            # the first row of a table is its heading
            in_table = True
            continue
        if all(re.fullmatch(r":?-+:?", c) for c in cells):
            continue
        if len(cells) != width:
            errors.append(f"{name}:{number}: {len(cells)} columns, expected {width}")
            continue
        if any(cells):
            found.append((number, cells))
    return found


def year(text):
    match = re.search(r"\b(1[0-9]{3}|20[0-9]{2})\b", text)
    return int(match.group()) if match else None


def source_numbers(text):
    return re.findall(r"\bS\d+\b", text)


def load_people(name):
    people = {}
    for line, cells in rows(name, 7):
        if not cells[0].isdigit() or int(cells[0]) < 1:
            errors.append(f"{name}:{line}: '{cells[0]}' is not an ancestor number")
            continue
        number = int(cells[0])
        if number in people:
            errors.append(f"{name}:{line}: no. {number} is used twice")
        people[number] = dict(where=f"{name}:{line}", name=cells[1], born=cells[2],
                              died=cells[4], link=cells[5], sources=source_numbers(cells[6]),
                              details=any(cells[2:5]) or bool(cells[6]))
    return people


def check_sources():
    sources, listed = {}, set()
    for line, cells in rows("sources.md", 7):
        number = cells[0]
        if not re.fullmatch(r"S\d+", number):
            errors.append(f"sources.md:{line}: '{number}' is not a source number")
            continue
        if number in sources:
            errors.append(f"sources.md:{line}: {number} is used twice")
        if cells[4] not in KINDS:
            errors.append(f"sources.md:{line}: Kind must be one of {', '.join(sorted(KINDS))}")
        if cells[5] not in SEEN:
            errors.append(f"sources.md:{line}: Seen must be Yes, Blind or No")
        sources[number] = dict(kind=cells[4], seen=cells[5] in ("Yes", "Blind"), blind=cells[5] == "Blind")
        for file in re.findall(r"`([^`]+)`", cells[6]):
            listed.add(file)
            if not (HERE / "evidence" / file).is_file():
                errors.append(f"sources.md:{line}: evidence/{file} is not there")
    text = (HERE / "sources.md").read_text(encoding="utf-8") if (HERE / "sources.md").exists() else ""
    free = re.search(r"Next free number: S(\d+)", text)
    highest = max((int(s[1:]) for s in sources), default=0)
    if free and int(free.group(1)) != highest + 1:
        errors.append(f"sources.md: next free number should be S{highest + 1}")
    folder = HERE / "evidence"
    for path in sorted(folder.rglob("*")) if folder.exists() else []:
        name = path.relative_to(folder).as_posix()
        if path.is_file() and not path.name.startswith(".") and name != "README.md" and name not in listed:
            warnings.append(f"evidence/{name} is not listed in sources.md")
    return sources


def check_people(tree, guesses, sources, repeats, doubted):
    for number in sorted(tree.keys() & guesses.keys()):
        errors.append(f"no. {number} is in both tree.md and hypotheses.md")
    everyone = {**guesses, **tree}
    for number, person in sorted(everyone.items()):
        where, link = person["where"], person["link"]
        guess = number in guesses and number not in tree
        for source in person["sources"]:
            if source not in sources:
                errors.append(f"{where}: {source} is not in sources.md")
        if number > 1 and number // 2 not in (everyone if guess else tree):
            errors.append(f"{where}: no. {number} has no child, no. {number // 2} is missing")
        if person["name"] == "Living":
            if guess or link != ("Start" if number == 1 else "Living") or person["details"]:
                errors.append(f"{where}: a living person's row holds only the number, 'Living' and the link "
                              f"'{'Start' if number == 1 else 'Living'}'. The rest goes in living.md")
            continue
        if guess and number // 2 in guesses and number // 2 not in tree:
            warnings.append(f"{where}: this guess rests on another guess, no. {number // 2}. Settle that one first")
        if guess:
            if not link.startswith("Hypothesis:"):
                errors.append(f"{where}: the link must start with 'Hypothesis:' and say what would settle it")
        elif number == 1:
            if link != "Start":
                errors.append(f"{where}: the link for no. 1 must be 'Start'")
        elif link in ("Confirmed", "Confirmed (several records)"):
            known = [s for s in dict.fromkeys(person["sources"]) if s in sources]
            solid = [s for s in known if sources[s]["kind"] in ("Original", "Copy") and sources[s]["seen"]]
            apart = [s for s in solid if s not in repeats]
            if not solid:
                errors.append(f"{where}: Confirmed, but no original or copy that has been seen")
            elif "several" in link and len(apart) < 2:
                errors.append(f"{where}: 'several records', but fewer than two that were made separately")
            elif "several" not in link and not any(sources[s]["blind"] for s in solid):
                warnings.append(f"{where}: Confirmed, but no record behind it has had a blind second reading")
        elif link == "Confirmed (family)":
            if not any(sources[s]["kind"] == "Told" for s in person["sources"] if s in sources):
                errors.append(f"{where}: Confirmed (family), but no source of the kind Told")
        elif re.match(r"Likely: \S", link):
            if not person["sources"]:
                errors.append(f"{where}: Likely, but no source number")
            if number not in doubted:
                errors.append(f"{where}: Likely, but doubts.md has no row for no. {number}")
        else:
            errors.append(f"{where}: the link must be Confirmed, Confirmed (several records), Confirmed (family) or 'Likely: what is missing'")
        born, died = year(person["born"]), year(person["died"])
        if born and not person["died"] and born > date.today().year - LIVING_YEARS:
            errors.append(f"{where}: born {born} and no death, so may be living. Move the details to living.md, "
                          "or write 'yes, date unknown' under Died")
        if born and died and died < born:
            errors.append(f"{where}: died {died}, before being born in {born}")
        child = everyone.get(number // 2) if number > 1 else None
        child_born = year(child["born"]) if child else None
        if born and child_born:
            age, oldest = child_born - born, 50 if number % 2 else 75
            if age < 15 or age > oldest:
                (errors if age <= 0 else warnings).append(f"{where}: aged about {age} when no. {number // 2} was born")
        if died and child_born and child_born > died + (0 if number % 2 else 1):
            errors.append(f"{where}: died {died}, but no. {number // 2} was born in {child_born}")
    for number in sorted(doubted):
        if number not in tree or not tree[number]["link"].startswith("Likely"):
            warnings.append(f"doubts.md: no. {number} is no longer a Likely link, so its row can go")


def check_log():
    for line, cells in rows("search-log.md", 6):
        result, how = cells[4], cells[5]
        if how not in READ_WORDS:
            errors.append(f"search-log.md:{line}: Read must be one of {', '.join(sorted(READ_WORDS))}")
        if how != "Index":
            continue
        plain = result.replace("*", "")
        if not re.match(r"(Found|Nothing)\b", plain):
            errors.append(f"search-log.md:{line}: the Result of an Index row must start with 'Found' or 'Nothing'")
        elif plain.startswith("Nothing") and not re.search(r"Test: (found \w|failed\b)", plain):
            errors.append(f"search-log.md:{line}: empty index search. Add 'Test: found X' or 'Test: failed'")


def check_private():
    """Living people's details must be in places that Git ignores."""
    path = HERE / ".gitignore"
    ignored = path.read_text(encoding="utf-8").split() if path.exists() else []
    for name in ("living.md", "private/"):
        if (HERE / name).exists() and name not in ignored:
            errors.append(f"{name} is here, but .gitignore does not list it, so Git would keep it")


def show_sponsors():
    seen = defaultdict(list)
    for _, cells in rows("sponsors.md", 6):
        surnames = {n.split()[-1] for n in cells[4].split(";") if n.strip()}
        for surname in surnames:
            seen[surname].append(f"{cells[0]} {cells[1]} ({cells[2]})")
    for surname, events in sorted(seen.items(), key=lambda item: -len(item[1])):
        if len(events) > 1:
            print(f"{surname}: {len(events)} times: " + "; ".join(events))


def show_weak(tree, guesses, doubted):
    """The first weak step on each way up from no. 1, with the number of people who rest on it."""
    def firm(number):
        while number > 1:
            if number not in tree or tree[number]["link"].startswith("Likely"):
                return False
            number //= 2
        return True

    def behind(number):
        return sum(1 for other in tree.keys() | guesses.keys() if other > number
                   and other >> (other.bit_length() - number.bit_length()) == number)

    first = [n for n in tree if tree[n]["link"].startswith("Likely") and firm(n // 2)]
    for number in sorted(first, key=lambda n: (-behind(n), n)):
        print(f"WEAK:    no. {number} {tree[number]['name']}: {behind(number)} rest on it. "
              f"Tried to break it: {doubted.get(number, 'no row')}")


def show_claims(tree):
    """Changes since the last commit that the user should approve first."""
    def before(name):
        run = subprocess.run(["git", "show", f"HEAD:./{name}"], cwd=HERE, capture_output=True, text=True)
        if run.returncode:
            sys.exit(f"--claims needs a last commit that holds {name}: {run.stderr.strip()}")
        return [split_row(line) for line in run.stdout.splitlines() if line.strip().startswith("|")]

    old = {int(c[0]): c for c in before("tree.md") if len(c) == 7 and c[0].isdigit()}
    for number in sorted(tree.keys() | old.keys()):
        now, then = tree.get(number), old.get(number)
        if not then:
            print(f"CLAIM:   new in the tree: no. {number} {now['name']}")
        elif not now:
            print(f"CLAIM:   taken out: no. {number} {then[1]}")
        else:
            if now["name"] != then[1]:
                print(f"CLAIM:   renamed: no. {number} {then[1]} is now {now['name']}")
            if now["link"].startswith("Confirmed") and not then[5].startswith("Confirmed"):
                print(f"CLAIM:   raised to Confirmed: no. {number} {now['name']}")
    known = {(c[0], c[1]) for c in before("namesakes.md") if len(c) == 6 and c[4] == "Ruled out"}
    for _, cells in rows("namesakes.md", 6):
        if cells[4] == "Ruled out" and (cells[0], cells[1]) not in known:
            print(f"CLAIM:   ruled out: {cells[1]}, as no. {cells[0]}")


def main():
    sources = check_sources()
    repeats = set()
    for line, cells in rows("origins.md", 4):
        repeats.update(source_numbers(cells[0]))
        for source in source_numbers(cells[0] + " " + cells[2]):
            if source not in sources:
                errors.append(f"origins.md:{line}: {source} is not in sources.md")
    doubted = {}
    for line, cells in rows("doubts.md", 5):
        if re.fullmatch(r"\d+(, ?\d+)*", cells[0]):
            doubted.update((int(n), cells[3]) for n in cells[0].split(","))
        else:
            errors.append(f"doubts.md:{line}: No. must hold only ancestor numbers, such as 4 or 4, 5")
        if cells[3] not in ("Yes", "Partly", "No"):
            errors.append(f"doubts.md:{line}: Looked for must be Yes, Partly or No")
    tree, guesses = load_people("tree.md"), load_people("hypotheses.md")
    check_people(tree, guesses, sources, repeats, doubted)
    check_log()
    check_private()
    if "--sponsors" in sys.argv:
        show_sponsors()
    if "--weak" in sys.argv:
        show_weak(tree, guesses, doubted)
    if "--claims" in sys.argv:
        show_claims(tree)
    for text in warnings:
        print("look at:", text)
    for text in errors:
        print("ERROR:  ", text)
    print(f"{len(tree)} ancestors, {len(guesses)} hypotheses, {len(sources)} sources: "
          f"{len(errors)} errors, {len(warnings)} to look at")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
