# Developing writing-coach

This repo is the **public, open-source tool**. It never holds anyone's personal writing.

- The product is two workflows, Write and Setup, plus three scripts: `init_workspace.py`, `save.py`, `check_x_length.py`. The spec is `goal-and-requirements.md`; its REQ ids are binding,
  and tests that check one carry its id in the name (`test_REQ_002_…`).
- The skill lives in `skills/writing-coach/` and must stay self-contained (portable Agent Skill):
  `SKILL.md` (router + rules), `references/` (`write.md`, `setup.md`), `scripts/` (dependency-free Python 3), `assets/workspace/` (template).
- `prompts/` (Pi) and `commands/` (Claude Code, `$ARGUMENTS` only) are slash commands. They only point at skill workflows and must stay in sync.
- `.claude-plugin/` makes the repo root a Claude Code plugin and its own marketplace. Validate with `claude plugin validate . --strict`.
- `examples/alex/` is a fictional worked example. `tests/test_examples.py` keeps it passing the coach's own checks.
- Versions: package.json, plugin.json, SKILL.md `metadata.version` and CHANGELOG must match (`tests/test_metadata.py`).
- Personal data (samples, drafts, a filled STYLE.md) belongs in a private workspace created by
  `scripts/init_workspace.py`, never here. `tests/test_init_workspace.py` enforces that the template stays clean.
- Run tests: `python3 -m unittest discover -s tests`.
