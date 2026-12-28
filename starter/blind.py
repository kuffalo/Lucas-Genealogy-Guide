#!/usr/bin/env python3
"""Copies record images under neutral names, so that a second reader cannot see whose they are.

    python3 blind.py NEW_FOLDER evidence/first.jpg evidence/second.jpg ...

NEW_FOLDER must be outside this project. The images are shuffled and numbered, and BLIND-READING.md goes with them.
The answer key is added to blind-key.md here. The reader must never see that file.
"""
import random
import shutil
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
HEADING = ("# Answer key for blind readings\n\nNever show this file to a blind reader.\n\n"
           "| Date | Folder | Number | File |\n|---|---|---|---|\n")


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    out, images = Path(sys.argv[1]).resolve(), [Path(a).resolve() for a in sys.argv[2:]]
    if out == HERE or HERE in out.parents:
        sys.exit("Choose a folder outside the project. Its files would give the names away.")
    if out.exists():
        sys.exit(f"{out} is already there. Choose a new folder.")
    missing = [str(i) for i in images if not i.is_file()]
    if missing:
        sys.exit("Not found: " + ", ".join(missing))
    random.shuffle(images)
    out.mkdir(parents=True)
    shutil.copyfile(HERE / "BLIND-READING.md", out / "BLIND-READING.md")
    key = HERE / "blind-key.md"
    lines = "" if key.exists() else HEADING
    for number, image in enumerate(images, 1):
        shutil.copyfile(image, out / f"{number:02}{image.suffix.lower()}")
        lines += f"| {date.today()} | {out.name} | {number:02} | `{image.name}` |\n"
    with key.open("a", encoding="utf-8") as file:
        file.write(lines)
    print(f"{len(images)} images in {out}")


if __name__ == "__main__":
    main()
