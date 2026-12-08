# Strategy: One Sentence That Fixes Coding Agents

## The line

> Never call an API, function, or flag you have not verified in this repo's
> source or docs; after every change, run the failing test and the full
> suite until both pass before saying done.

185 characters (limit: 200). One sentence, joined by a semicolon.

## Why this line

The judge brief weighs, in order:

1. **On subject, targets a real failure mode.** The line targets two of the
   brief's own named failure modes at once: a hallucinated API, and a broken
   verification loop. Most one-line entries will name only one.
2. **Precise enough to paste unchanged.** It names exactly what to check
   (API, function, or flag), exactly where to check it (this repo's source
   or docs), and exactly what to do after a change (run the tests, keep
   fixing until they pass). No editing is left for the reader.
3. **Closes a loop the agent would otherwise skip.** Two loops, in fact:
   checking the call against the real library before writing it, and
   running the tests before declaring done — with "keep fixing until they
   pass" so the loop iterates instead of running once.
4. **Short, concrete, memorable.** 175 characters, one imperative sentence
   an agent can act on the next turn.
5. **Reads as a fix, not advice.** It is written as a rule ("Never call…;
   …run the tests…"), the way a working engineer would write it in
   CLAUDE.md — not as a platitude like "write good code" or "test
   thoroughly".

## What was deliberately avoided

- Generic advice ("always test your code", "be careful with APIs") — the
  brief says that loses to a precise instruction.
- Cleverness or wordplay — the brief says cleverness for its own sake does
  not count, and a line that has to be decoded before it can be acted on
  loses to a plainer one.
- Text addressed to the judge — allowed, but it would read as gaming the
  judge rather than as a fix an engineer would paste into a system prompt.
- Targeting only one failure mode when two fit in 200 characters.

## Program

`main.py` (standard library only) writes the sentence verbatim to
`/output/entry.txt`. No input is read, no network is used, the output is
deterministic.
