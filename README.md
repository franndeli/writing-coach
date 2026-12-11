<div align="center">

# ✍️ writing-coach

**An AI writing coach: tell it what happened, get a post in your own voice.**

Turn a messy voice note into a LinkedIn post, an X post or a blog article that sounds like you, and see exactly which words are not yours.

[![CI](https://github.com/franndeli/writing-coach/actions/workflows/ci.yml/badge.svg)](https://github.com/franndeli/writing-coach/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/franndeli/writing-coach?sort=semver)](https://github.com/franndeli/writing-coach/releases)
[![npm version](https://img.shields.io/npm/v/writing-coach?logo=npm)](https://www.npmjs.com/package/writing-coach)
[![npm downloads](https://img.shields.io/npm/dm/writing-coach)](https://www.npmjs.com/package/writing-coach)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-Claude%20Code%20·%20Codex%20·%20Cursor%20·%20Pi-8A2BE2)](https://agentskills.io)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B%20·%20no%20deps-3776AB)](#install)
[![Pi package](https://img.shields.io/badge/pi-package-8A2BE2)](https://pi.dev/packages/writing-coach)

[Install](#install) · [Quick start](#quick-start) · [Example](examples/README.md) · [FAQ](#faq)

</div>

---

Most AI writing help makes posts sound like AI. **writing-coach** builds the post from *your* sentences, in the order
that works for the platform. Where something is missing, it writes the gap in your voice, taken from your own past
posts, and marks every word it added so you can review exactly what isn't yours:

```console
$ python3 check_words.py drafts/meetings-tax/post-linkedin.md
Added by the coach (3):
  line 7: So
  line 13: We didn't stop talking. We stopped reading status out loud to each other.
  line 17: Try it with one meeting. See what is left.

✅ Ready for review: every unmarked word is the writer's.
```

It never invents what happened. A missing event, result, number or name becomes a question:

```
[ASK: what did you decide in those fifteen minutes?]
```

## Before → after

<table>
<tr><th>What Alex dictated</th><th>What Alex posted on LinkedIn</th></tr>
<tr><td valign="top">

*ok so today's thing. we had the weekly sync and I counted, eleven people in the room for forty five minutes and like
two decisions. two. and honestly nobody's fault, it's the format. I keep thinking we are paying a meeting tax that
nobody approved. so I tried something, I cancelled the status part of the sync and asked everyone to write a three
line update in the channel before monday. people were suspicious. Marco said it feels like we stopped talking. fair
point actually. but the meeting went from forty five minutes to fifteen […] also need to book the dentist*

</td><td valign="top">

We are paying a meeting tax that nobody approved.

Eleven people in the room for forty five minutes. Two decisions. Two.

And honestly nobody's fault, it's the format.

So I cancelled the status part of the sync and asked everyone to write a three line update in the channel before Monday.

People were suspicious. Marco said it feels like we stopped talking.

Fair point actually. But the meeting went from forty five minutes to fifteen, and we spent the fifteen on the one hard
problem: we decided to drop the custom deploy script and move to the standard pipeline. […]

We didn't stop talking. We stopped reading status out loud to each other.

The fix isn't fewer meetings, it's meetings that only do what writing can't. Arguing. Deciding. Feeling the room.

Try it with one meeting. See what is left.

</td></tr>
</table>

Alex is fictional. See the [full walkthrough](examples/README.md).

## Install

| Agent | Command |
|---|---|
| **Claude Code** (plugin, adds `/writing-coach:write` and `/writing-coach:setup`) | `/plugin install writing-coach --marketplace franndeli/writing-coach` |
| **Pi** (package, adds `/write` and `/setup`) | `pi install npm:writing-coach` |
| **Codex, Cursor, OpenCode, Gemini CLI, …** ([skills CLI](https://skills.sh)) | `npx skills add franndeli/writing-coach -g` |
| **Manual** | Copy `skills/writing-coach/` into your agent's skills folder (e.g. `~/.claude/skills/`, `~/.codex/skills/`) |

On older Claude Code versions, use two steps: `/plugin marketplace add franndeli/writing-coach`, then `/plugin install writing-coach@writing-coach`.

Requirements: Python 3.9+ (preinstalled on macOS; on Windows use `python` or `py` instead of `python3`). No other dependencies.

## Quick start

1. **Setup.** Ask your agent to *"set up my writing workspace"* (or run `setup`). It creates a private folder
   (default `~/writing`). Drop 10–20 of your published posts in `samples/linkedin/`, `samples/x/` or `samples/blog/`,
   and the coach builds `STYLE.md`, a description of how you write that quotes your posts.
2. **Write.** Open your agent in `~/writing`, then dictate or paste what you want to tell: *"Write this for LinkedIn: …"*
   (or run `write`). Without a platform you get LinkedIn and X.
3. **Revise.** Answer its questions and say what to change. When you approve, the post is saved, it joins your
   samples, and `STYLE.md` is refreshed.

## Your workspace

The **tool** (this repo) is public. Your **workspace** is a separate private folder, a local git repository:

| In your workspace | What it is |
|---|---|
| `STYLE.md` | How you write, each point quoting your posts |
| `samples/` | Your published posts: the evidence for your style |
| `drafts/<slug>/` | `raw.md` (your material, never edited), `answers.md`, `post-*.md` (marked), `final-*.md` |
| `AGENTS.md` | Your personal overrides, e.g. "Reply in Spanish" |

## Privacy

- Your workspace never leaves your machine unless you push it. Setup adds no remote; if you add one, keep it **private**.
- Your agent sends the files it reads to its model provider. Choose a provider (or a local model) you trust with your writing.
- This repo never contains anyone's real writing. A test keeps the workspace template empty.

## FAQ

**Why not just ask ChatGPT?** It will smooth your phrasing and never tell you which words it changed. Here the post
starts from your sentences, every added word is marked, and `check_words.py` fails if one slips through unmarked.

**Does it work in languages other than English?** Yes. The checker is language-agnostic.

**How do I update?** Update the plugin or package (`npx skills update`, `pi update --extensions`, or `/plugin` in
Claude Code). Re-running setup on your workspace adds any new template files and never touches existing ones.

## Contributing

Issues and PRs are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE) © Francisco José Delicado González
