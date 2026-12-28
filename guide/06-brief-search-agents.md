# 6. Brief search agents

Helper agents, sometimes called subagents, let several questions run at once and keep long page-by-page reading out of the curator's conversation. A helper starts knowing nothing about your family. It knows what the brief tells it.

## When to use one

Use a helper for reading a whole book, working through one website, or checking another agent's work. Don't use one for a quick lookup, or for anything where the next step depends on an answer you'll have in a minute.

## Split by question and by site

- One question per agent, or a few that need the same book.
- Two agents shouldn't work the same website at once unless it copes well. Fast repeated requests get you blocked, and they are unfair to the archive.
- Two agents never write to the same file. Give each its own output folder.
- If they share a browser, each opens its own tab and touches no other.

## What a good brief contains

1. **The question**, in one sentence.
2. **What we know**, with labels. Say which facts are proved and which are guesses, or the agent will treat them all as true.
3. **What would settle it and what would break it.**
4. **Where to look**, in order, with exact book or film numbers if you have them.
5. **What has been done**, so it isn't repeated.
6. **People not to confuse** with ours.
7. **A stopping point**, in pages or searches. Without one, an agent either gives up early or wanders.
8. **Where to write**, and what the report must contain.
9. **The rules file** to read first. Use [starter/AGENT-RULES.md](../starter/AGENT-RULES.md), so you don't rewrite the rules each time.

There is a brief to copy in [prompts.md](../prompts.md#brief-for-a-search-agent).

## Weak and strong briefs

Weak: "Find out more about the Sample family."

Strong (invented): "Read the Exampleton marriages for 1908 to 1915, page by page, for Mateo Sample marrying a Rosa. We need the parents named in the entry. His birth, about 1889, is Likely. A second Mateo Sample, a miller born in 1885, is not ours. The online index was searched and found nothing, but it was never tested."

Give it an end as well: "Stop after 1915, or when you find the entry."

The first gets you a pile of online trees. The second gets you a page number, or an honest "not in these years".

## How many, and with whose permission

Agents use up your allowance and the patience of the sites they visit. Decide how many may run at once, and whether the curator may start them without asking. Write it in `standing-orders.md` with an end date. When you withdraw the permission, it is withdrawn for new agents. Say whether the running ones may finish.

File what has come back before you send the next round. Five unread reports are worth less than one that has been checked.

## Choose the model for the job

| Work | Model |
|---|---|
| Page reading, site searches, collecting lists | A mid-sized, cheaper model |
| Formatting, simple drafting, sorting | A small, fast model |
| Hard handwriting, working out who is who | A strong model |
| Curating, weighing conflicts, auditing the whole tree | The strongest you have |

A cheaper model with a precise brief does better than a strong one with a vague brief. Whatever the smaller model writes, the curator reads in full before it is used.

## While they run

- Don't predict results or start work that depends on them.
- If a site blocks one agent, stop it. Don't send another to try the same thing.
- If you learn something that changes the question, tell the agent that is working on it.

## Read to the end

Agents like to close a record at the first reason to: a name that looks wrong, a person who may be living, a long article. The useful line is often further down. Tell them to read each one to the end, decide what to keep, and list what they skipped with a link and the reason. "Skipped a few" can't be checked.

## Use one agent to attack another's work

Give a fresh agent the tree and the sources, and tell it to disprove, not to review. See [Audit the tree](10-audit-the-tree.md).

Next: [Verify and file](07-verify-and-file.md)
