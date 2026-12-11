---
id: writing-coach
type: goal-and-requirements
title: Writing Coach
status: active
---

# Writing Coach

An open-source AI coach that helps a writer write. The writer tells it something, in any language; it gives back a
post that says it the way they would.

## Problem

A writer with something to say wants it ordered and finished for LinkedIn, X or a blog, in their own voice and in
the language they publish in, often not the language they think in. General-purpose AI rewriting embellishes,
sounds like AI, and slips in things that never happened.

## What it does

- **Write.** The writer dictates or pastes what they want to tell and names the platforms (default: LinkedIn and X).
  The coach saves the raw text and returns a clean post per platform, in the language of the writer's samples for
  that platform unless they say otherwise. Under the post it lists what it added and the facts it is missing. The
  writer says what to change; the coach revises. When the writer approves, the post joins the samples and the coach
  refreshes `STYLE.md`, saying in one line what changed.
- **Setup.** Create the writer's private workspace and build `STYLE.md` from their published samples.

It writes: a post can be a translation and can carry short additions of the coach's, always listed. It does not
post anywhere and is not a hosted service. It runs inside an existing coding agent as a portable Agent Skill.

## Requirements

**REQ-001** The writer's raw text is saved byte for byte and never edited. Later material from the writer is
appended beside it, also byte for byte.
Example: given a dictation with typos, curly quotes and accents, when it is saved and two answers are added later,
then `raw.md` still matches the dictation byte for byte, `answers.md` holds both answers verbatim, and saving
another dictation under the same draft name is refused.

**REQ-002** The post is faithful to what the writer said: in their language it is their sentences, reordered and
cut; in another language it is a plain, faithful translation in their voice. Everything the coach added that has
no counterpart in their material is listed under the post, or "nothing". This rests on the coach's judgement; no
script checks it.
Example: given a dictation in Spanish and English samples, when the coach writes the LinkedIn post, then the post
is in English with no marks in it, and under it reads "Added by me: nothing." or the list of additions.

**REQ-003** The coach never invents an event, failure, result, number or name. It writes the post without the
missing fact and asks for it under the post. A post with a number in digits that appears nowhere in the raw text
or the answers fails the post check; spelled-out numbers, names and events rest on the coach following this rule.
Example: given a story with no outcome, when the coach writes the post, then the outcome is absent and "I'm
missing: what happened next?" is under it; and a post saying "12 people" when the writer said "11" fails the check.

**REQ-004** Setup never overwrites a file that already exists in the workspace, including samples. `STYLE.md`
changes only through the style refresh, which runs after a new sample is saved.
Example: given a workspace with a filled `STYLE.md` and a sample at a given path, when Setup runs again and imports
a different post under that name, then `STYLE.md` and the existing sample are unchanged byte for byte and the new
post is saved under a new name.

**REQ-005** The tool is public and the writer's workspace is private: the workspace can never be created inside
the tool, no writer content is committed to the tool's repository, and Setup leaves the workspace a local git
repository with no remote.
Example: given Setup pointed at the tool's own folder, when it runs, then it refuses without writing anything; given
a fresh folder, then the workspace has its own git repository and no remote.

## Decisions

- Only cheap mechanical checks: the raw text is saved by a script that cannot replace it, and a post check catches
  numbers in digits that the writer never gave (digits survive translation) and X posts over 280 characters.
  Faithfulness and the "Added by me" list are the coach's judgement. A word-by-word checker was dropped because it
  cannot work across languages.
- `STYLE.md` describes how the writer writes, with quotes from their samples. Approved posts become samples, so the
  profile follows the writer. The workspace's git history is the record of how it changed.
