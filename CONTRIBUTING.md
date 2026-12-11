# Contributing

Thanks for helping! This project is small on purpose: Markdown instructions plus a few dependency-free Python scripts.

## Ground rules

1. **The requirements in `goal-and-requirements.md` are binding.** Above all: the raw text is never edited, the post
   stays faithful and lists what the coach added, and the coach never invents an event, a result, a number or a name. Changes that weaken this won't be
   merged, even as options.
2. **Never include real personal writing**: not in issues, PRs, tests, or the template. Use invented text, like
   the fictional writer in `examples/alex/`. A test fails if the workspace template contains real content.
3. **No runtime dependencies.** Scripts run on a stock Python 3.9+ on macOS, Linux and Windows.
4. **Agent-agnostic.** Instructions must work in any skills-capable agent. Pi (`prompts/`) and Claude Code
   (`commands/`) commands only point at skill workflows, and both sets must stay in sync (a test enforces it).

## Layout

| Path | What it is |
|---|---|
| `skills/writing-coach/SKILL.md` | Find the workspace, the rules, pick a workflow |
| `skills/writing-coach/references/` | `write.md` and `setup.md`, the two workflows |
| `skills/writing-coach/scripts/` | `init_workspace.py`, `save.py`, `check_x_length.py`, `inputs.py` |
| `skills/writing-coach/assets/workspace/` | Template copied into a new private workspace |
| `prompts/`, `commands/` | Pi and Claude Code slash commands |
| `examples/alex/` | Worked example (fictional) |
| `goal-and-requirements.md` | Product spec. Its REQ ids are binding; tests name the REQ they check. |

## Development

```sh
python3 -m unittest discover -s tests        # all tests
claude plugin validate . --strict            # if you touch .claude-plugin/
```

Try the skill against a scratch workspace:

```sh
python3 skills/writing-coach/scripts/init_workspace.py /tmp/ws
cd /tmp/ws && claude --plugin-dir /path/to/writing-coach   # or: pi -e /path/to/writing-coach
```

## Pull requests

- Keep each PR focused, and describe the behavior change from the writer's point of view.
- Update `CHANGELOG.md` (Unreleased section) and, if a requirement changes, `goal-and-requirements.md`.
- For a release, bump the version in `package.json`, `.claude-plugin/plugin.json`, the SKILL.md `metadata.version`,
  and `CHANGELOG.md`. A test checks they match.
