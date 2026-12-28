# Family history research with an AI agent

How to set up an AI agent so that it does careful genealogy: it searches, reads old records, tries to prove itself wrong, writes down where every fact came from, and picks up next week where it left off today.

This is a working method and a starter project you can copy. It came out of a long real project run this way. Every name and date in the examples is invented.

It is written for agents that can read and write files on your computer, such as Claude Code. Using a browser and running helper agents makes it much stronger, but one agent working alone can follow it too.

## The idea in one minute

An AI agent is fast, patient and good at old handwriting. It is also able to give you a confident answer with nothing behind it. So the method puts the reliability in the **files and rules**, not in the agent's memory or its confidence.

- **Rules file:** the agent reads it at the start of every session.
- **Plain text records:** the tree, sources, searches and doubts are Markdown tables that you and the agent can both read.
- **One curator:** the main agent decides what goes into the tree. Search agents only report.
- **Evidence first:** nothing is called Confirmed until the curator has looked at the record image.
- **A blind second reading:** an important entry is read again by an agent that isn't told whose it is.
- **Your yes for big claims:** no one is added, removed or called proved without you.
- **A checker script:** it stops when the files contradict each other.
- **A handover note:** the next session starts from it.

## Quick start

1. Copy everything inside [starter/](starter/) into a new, empty folder. Include the hidden file `.gitignore`. Use a private repository, or none.
2. Fill in `intake.md` with what you know about the dead. Put living people in a new file, `living.md`, and their papers in `private/`. Git ignores both. Put the other photos and scans in `evidence/`.
3. Open the folder with your agent. The rules are in `CLAUDE.md`, which Claude Code reads by itself. If your tool looks for another file name, such as `AGENTS.md`, rename it.
4. Write in `standing-orders.md` how you want to work: when to commit, whether search agents may start without asking, and which sites are off limits.
5. Paste the [first session prompt](prompts.md#first-session).
6. At the end, ask for the handover. Next time, start with the [next session prompt](prompts.md#every-later-session).

To see what filled-in files look like, open the [example family](example/). It is invented.

## The guide

| | File | What it covers |
|---|---|---|
| 1 | [How it works](guide/01-how-it-works.md) | Who does what, and the loop every session follows |
| 2 | [Set up the project](guide/02-set-up.md) | What each file is for, numbering, file names, Git |
| 3 | [Evidence rules](guide/03-evidence-rules.md) | Confirmed, Likely, Hypothesis, and what earns each |
| 4 | [Plan searches](guide/04-plan-searches.md) | One question per search, testing indexes, honest "nothing" |
| 5 | [Read records](guide/05-read-records.md) | Getting a dependable reading from a page image |
| 6 | [Brief search agents](guide/06-brief-search-agents.md) | Splitting work, writing briefs, choosing models |
| 7 | [Verify and file](guide/07-verify-and-file.md) | What the curator does with a report |
| 8 | [Break brick walls](guide/08-break-brick-walls.md) | Where to send agents when the direct search fails |
| 9 | [Limits and safety](guide/09-limits-and-safety.md) | Logins, blocked sites, living people, what needs a yes |
| 10 | [Audit the tree](guide/10-audit-the-tree.md) | A fresh agent tries to prove the whole thing wrong |
| 11 | [Finish and share](guide/11-finish-and-share.md) | When to stop, letters to archives, telling the family, exports |
| 12 | [What goes wrong](guide/12-what-goes-wrong.md) | Common agent mistakes and the rule that catches each |

[prompts.md](prompts.md) has prompts to copy for each stage.

## What you still do

The agent can't do everything, and some things it shouldn't. You log in to sites, approve anything that is sent, posted or paid for, ask relatives, and visit archives. You approve big claims, and you decide what gets shared and when to stop. Everything else can be the agent's job, as long as you can check it.

## Licence

This guide is by [kuffalo](https://github.com/kuffalo) and is shared under the [Creative Commons Attribution 4.0 International licence](https://creativecommons.org/licenses/by/4.0/) (CC BY 4.0). You may copy, translate, adapt and share it, including commercially, as long as you give credit, link to the licence and say if you made changes. The full text is in [LICENSE](LICENSE).
