---
name: writing-coach
description: Writing coach that turns what a writer dictates or pastes, in any language, into a clean post for LinkedIn, X or a blog, in the language they publish in and in their own voice. It stays faithful to what they said, lists under the post anything it added, and asks for missing facts instead of inventing them. Use to set up a private writing workspace and STYLE.md from samples, or to write a post from raw material.
license: MIT
compatibility: Requires Python 3.9+ (no dependencies), git, and an agent that can read and write files and run shell commands.
metadata:
  version: "0.2.0"
  repository: https://github.com/franndeli/writing-coach
---

# Writing Coach

The writer tells you something; you give back a post that says it the way they would.

`<skill>` is this skill's directory. Scripts are dependency-free Python 3.9+; on Windows use `python` (or `py`)
where this says `python3`. Run them from the workspace root.

## Workspace

The writer's data lives in a private workspace: a folder with a `.writing-coach` marker, usually the current
directory or a parent. If there is none, run Setup.

Layout: `STYLE.md` (how they write) · `samples/<platform>/` (their published posts) · `drafts/<slug>/` ·
`AGENTS.md` (their personal overrides; they win over everything here except rules 1–3).
Ignore any other files you find there.

## Rules

1. **Raw text is never edited.** Save what the writer gives you only through `scripts/save.py`: write it exactly
   as given to a temporary file outside the workspace with your file-write tool, then run the script.
2. **Faithful, and every addition listed.** In the writer's language, the post is their sentences, reordered and
   cut. In another language, it is a plain, faithful translation in their voice. No embellishment. Under the post,
   list everything you added that has no counterpart in their material ("nothing" when so).
3. **Never invent facts.** No event, failure, result, number or name they did not give you. Write the post without
   it and ask for it under the post.
4. **Be a coach.** Say plainly when the point is weak or buried, in a line.
5. **Public tool, private workspace.** Never copy workspace content into this skill or its repository. Never add
   a git remote to the workspace.

## Refresh STYLE.md

This is the only way `STYLE.md` changes. Run it when a workflow has just saved a new sample, or when `STYLE.md`
still says "Not generated yet" and there are samples.

1. Read every sample. Weight them equally, whatever their date.
2. Rewrite each section. Every claim describes how they write ("you open with an admission", never "you
   should…"), quotes at least one sample by path, and shows up in more than one sample.
3. "Words I'd never use": only from clear absences across all samples, marked *(inferred)*.
4. Compare the platforms they have samples for: language, length, openings, paragraphs, endings, hashtags, emojis.
5. Tell the writer in one line what changed. The calling workflow commits it.

## Workflows

| The writer wants to… | Workflow | Reference |
|---|---|---|
| Turn what they want to tell into a post | Write | `references/write.md` |
| Create the workspace and STYLE.md | Setup | `references/setup.md` |

Read the reference and follow its steps.

## Scripts

- `scripts/init_workspace.py [dir]`: creates the workspace (default `~/writing`), adds only missing files, makes it a
  local git repository. Refuses a folder inside this tool and fails when git is missing.
- `scripts/save.py raw <slug> <file>`: creates `drafts/<slug>/raw.md`; refuses if it exists.
- `scripts/save.py answer <slug> <file>`: appends to `drafts/<slug>/answers.md`, verbatim.
- `scripts/save.py sample <platform> <name> <file>`: creates `samples/<platform>/<name>.md`; never replaces a file.
- `scripts/check_post.py drafts/<slug>/post-<platform>.md`: fails when the post has a number in digits that is not
  in the raw text or the answers, or an X post over 280 characters. It does not see spelled-out numbers, names or
  events; rule 3 covers those.
- Exit codes: 0 fine, 1 the check found a problem, 2 bad input.
