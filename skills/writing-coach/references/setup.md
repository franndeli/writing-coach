# Setup

1. **Create the workspace.** Run `python3 <skill>/scripts/init_workspace.py <dir>` (default `~/writing`). It only
   adds missing files and never overwrites one. It makes the folder a local git repository; never add a remote.
   Ask the writer to open their agent in that folder.
2. **Collect samples.** Ask for 10–20 published posts. Save each verbatim to `samples/<platform>/<YYYY-MM-DD>-<slug>.md`
   (`linkedin`, `x` or `blog`) with the frontmatter shown in `write.md`, step 7. Fewer is fine; say the profile will be thin.
3. **Build STYLE.md**, only if it still says "Not generated yet"; otherwise leave it.

## Build STYLE.md

1. Read every sample. Weight them equally, whatever their date.
2. Fill each section of `STYLE.md`. Every claim describes how they write ("you open with an admission", never
   "you should…"), quotes at least one sample by path, and shows up in more than one sample.
3. "Words I'd never use": only from clear absences across all samples, marked *(inferred)*.
4. Compare the platforms they have samples for: length, openings, paragraphs, endings, hashtags and emojis.
5. Write the file, tell the writer in one line what it says, and commit it (`style: <what changed>`).
