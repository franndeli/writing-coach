# Security & privacy

writing-coach handles very personal material: raw dictations, drafts and posts. Privacy bugs are treated as security bugs.

## What counts

- Anything that could make the coach write workspace content outside the workspace (into the skill folder, the tool repo, logs, or a remote).
- Setup adding a git remote to the workspace.
- Anything that alters a draft's `raw.md` or `answers.md` instead of leaving them verbatim.
- Command injection through file names or the writer's material.

## Reporting

Please **don't open a public issue**. Use GitHub's [private vulnerability reporting](https://github.com/franndeli/writing-coach/security/advisories/new).
You should get a response within a week.

## What this project can't protect

Your coding agent sends the files it reads to its model provider. Choose a provider (or a local model) you trust
with your writing, and if you add a git remote to your workspace, keep it private.
