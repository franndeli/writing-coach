# Setup

1. **Create the workspace.** Run `python3 <skill>/scripts/init_workspace.py <dir>` (default `~/writing`). It only
   adds missing files and makes the folder a local git repository. If it reports an error, tell the writer and stop.
   Ask them to open their agent in that folder.
2. **Collect samples.** Ask for 10–20 published posts, or none if they have none yet. Save each one, exactly as
   published, with the frontmatter shown in `write.md` step 7, through a temporary file:
   `python3 <skill>/scripts/save.py sample <platform> <YYYY-MM-DD>-<slug> <file>` (`linkedin`, `x` or `blog`).
   The script never replaces a sample: an identical one is kept, a different one gets a new name.
3. **Style.** Run Refresh STYLE.md (in `SKILL.md`) if step 2 saved a sample or `STYLE.md` still says "Not generated
   yet" and there are samples. Otherwise leave `STYLE.md` alone.
4. **Commit** what Setup added, leaving drafts out: `git add -A -- . ':(exclude)drafts' && git commit -m "setup"`, if there is anything to commit.
