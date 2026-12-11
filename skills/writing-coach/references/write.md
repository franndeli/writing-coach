# Write

Input: the writer's raw material (dictated or pasted) and the platforms: `linkedin`, `x`, `blog`. Default:
LinkedIn and X. Paths are relative to the workspace root.

1. **Read the voice.** Read `STYLE.md` and 2–3 samples per platform from `samples/`. If `STYLE.md` still says
   "Not generated yet", tell the writer in one line that the voice will be thin until Setup has samples, and go on.
2. **Save the raw text.** Pick a short kebab-case slug and write the material, exactly as given, to
   `drafts/<slug>/raw.md`. Commit it in the workspace (`git add drafts/<slug>/raw.md && git commit -m "raw: <slug>"`).
3. **Build each post** in `drafts/<slug>/post-<platform>.md`, holding only the post text:
   - order the writer's sentences for the platform: the strongest line first, one point, cut the rest;
   - fill what is missing in their voice, inside `{+…+}`;
   - leave `[ASK: question]` for every missing event, failure, result, number or name.

   Platform shape, unless `STYLE.md` shows otherwise: **LinkedIn** short paragraphs, no hashtags; **X** one post of
   at most 280 characters, or a short thread with posts separated by a line holding `---`; **blog** a title line
   (`# …`) and a few sections.
4. **Check.** Run `python3 <skill>/scripts/check_words.py drafts/<slug>/post-<platform>.md` for each post. Fix
   anything listed as not marked, or as an added number, before showing it.
5. **Show** each post, then the check's list of added words and open questions, and a line or two on what you did.
6. **Revise.** The writer says what to change. Append any new words of theirs verbatim to
   `drafts/<slug>/answers.md`, edit the post, and check again. Repeat until they approve.
7. **Finish**, once the writer approves a platform and it has no `[ASK]` left:
   - write `drafts/<slug>/final-<platform>.md`: the post with the `{+` and `+}` markers removed, words kept;
   - copy it to `samples/<platform>/<YYYY-MM-DD>-<slug>.md` with this frontmatter:
     ```
     ---
     platform: <platform>
     date: <YYYY-MM-DD>
     url: ""
     ---
     ```
   - refresh `STYLE.md` from all samples, as in Setup → Build STYLE.md, and tell the writer in one line what changed;
   - commit the draft folder, the sample and `STYLE.md` together (`post: <slug>`).
