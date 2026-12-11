---
id: writing-coach
type: goal-and-requirements
title: Writing Coach
status: active
---

# Writing Coach

An open-source AI coach that helps a writer write. The writer gives it raw material; it gives back a post that
sounds like them.

## Problem

General-purpose AI rewriting makes posts sound like AI. A writer with something to say wants it ordered and
finished for LinkedIn, X or a blog, in their own voice, and wants to see exactly which words are not theirs.

## What it does

- **Write.** The writer dictates or pastes what they want to tell and names the platforms (default: LinkedIn and X).
  The coach saves the raw text, builds the post for each platform from the writer's own sentences, and fills any gap
  in the writer's voice, taken from `STYLE.md`. The writer says what to change; the coach revises. When the writer
  approves, the final goes into `samples/` and the coach refreshes `STYLE.md` from the samples, saying in one line
  what changed.
- **Setup.** Create the writer's private workspace and build `STYLE.md` from their published samples.

It runs inside an existing coding agent (Claude Code, Codex, Cursor, Pi and others) as a portable Agent Skill:
Markdown instructions plus dependency-free Python scripts. It does not post anywhere and is not a hosted service.

## Requirements

**REQ-001** The writer's raw text is saved verbatim and never edited. Later material from the writer is added
beside it, also verbatim.
Example: given a dictation full of filler and typos, when the coach saves it and later revises the post, then the
saved raw text still matches the dictation byte for byte.

**REQ-002** Every word in a post that the coach added is marked, and the word check lists each marked word. Any
unmarked word that is not the writer's fails the check.
Example: given a post where the coach wrote a bridging sentence, when the check runs, then it lists that sentence
as added by the coach; and if the sentence is left unmarked, the check fails.

**REQ-003** The coach never invents an event, a failure, a result, a number or a name. Where the post needs one,
it leaves a single marked placeholder and asks the writer; the post is not ready while one remains.
Example: given a story with no outcome, when the coach builds the post, then it shows `[ASK: what happened next?]`
instead of an outcome, and the check reports the post as not ready; an added number fails the check.

**REQ-004** Setup never overwrites a file that already exists in the workspace.
Example: given a workspace with a filled `STYLE.md` and samples, when setup runs again, then those files are
unchanged and only missing ones are added.

**REQ-005** The tool is public and the writer's workspace is private: no writer content is ever committed to this
repository, and the workspace is a local git repository with no remote added by the tool.
Example: given a fresh setup, when it finishes, then the workspace has its own git repository with no remote, and
this repository's workspace template still holds no writing.

## Decisions

- The coach adds words only to fill gaps, in the writer's voice, and marks every one so the writer can review what
  is not theirs. The check is mechanical (`check_words.py`), not left to the model's discipline.
- `STYLE.md` describes how the writer writes, with quotes from their samples. Approved finals become samples, so the
  profile follows the writer. Git history of the workspace is the record of how it changed.
- Distribution: `skills/writing-coach/` follows the Agent Skills format. Install through `npx skills add`, the Claude
  Code plugin (the repo root is the plugin and its marketplace, `commands/`), or the Pi package (`prompts/`). Both
  command sets only point at the skill's workflows. One version string lives in `package.json`, `plugin.json`,
  `SKILL.md` and `CHANGELOG.md`.
- Scripts are Python 3.9+ with no dependencies and run on macOS, Linux and Windows.
