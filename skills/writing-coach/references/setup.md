# Setup

1. **Create the workspace.** Run `python3 <skill>/scripts/init_workspace.py <dir>` (default `~/writing`). It only
   adds missing files, makes the folder a local git repository, and commits the files it added. If it reports an
   error, tell the writer and stop. Ask them to open their agent in that folder.
2. **Publishing language.** If the workspace `AGENTS.md` says "Not set yet" under "Publishing language", ask the
   writer once and write their answer there.
3. **Collect samples.** Ask for 10–20 published posts, or none if they have none yet. Save each one, exactly as
   published, with the frontmatter shown in `write.md` step 7, through a temporary file:
   `python3 <skill>/scripts/save.py sample <platform> <YYYY-MM-DD>-<slug> <file>` (`linkedin`, `x` or `blog`).
   The script never replaces a sample: an identical one is kept, a different one gets a new name.
4. **Style.** Run Refresh STYLE.md (in `SKILL.md`) if step 3 saved a sample, or if `STYLE.md` still says "Not
   generated yet" and there are samples. Otherwise leave `STYLE.md` alone.
5. **Commit** only what steps 2–4 wrote: `AGENTS.md` if you set the language, each sample path `save.py` printed,
   and `STYLE.md` if you refreshed it, with the message `setup: samples and style` (see Commits in `SKILL.md`).
