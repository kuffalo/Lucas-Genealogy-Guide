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
7. **Where to write**, and what the report must contain.
8. **The rules file** to read first. Use [starter/AGENT-RULES.md](../starter/AGENT-RULES.md), so you don't rewrite the rules each time.

There is a brief to copy in [prompts.md](../prompts.md#brief-for-a-search-agent).

## Weak and strong briefs

Weak: "Find out more about the Sample family."

Strong (invented): "Read the Exampleton marriages for 1908 to 1915, page by page, for Mateo Sample marrying a Rosa. We need the parents named in the entry. His birth, about 1889, is Likely. A second Mateo Sample, a miller born in 1885, is not ours. The online index was searched and found nothing, but it was never tested."

The first gets you a pile of online trees. The second gets you a page number, or an honest "not in these years".

## Choose the model for the job

| Work | Model |
|---|---|
| Page reading, site searches, collecting lists | A mid-sized, cheaper model |
| Formatting, simple drafting, sorting | A small, fast model |
| Curating, weighing conflicts, auditing the whole tree | The strongest you have |

A cheaper model with a precise brief does better than a strong one with a vague brief. Whatever the smaller model writes, the curator reads in full before it is used.

## While they run

- Don't predict results or start work that depends on them.
- If a site blocks one agent, stop it. Don't send another to try the same thing.
- If you learn something that changes the question, tell the agent that is working on it.

## Use one agent to attack another's work

Every so often, give a fresh agent the tree and the sources and ask it to find links that are labelled too strongly, or too weakly. Tell it to disprove, not to review. Then check its claims as well. Audits contain mistakes like any other report.

Next: [Verify and file](07-verify-and-file.md)
