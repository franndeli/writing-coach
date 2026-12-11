# Write

Input: what the writer wants to tell, dictated or pasted, in any language, and the platforms: `linkedin`, `x`,
`blog`. Default: LinkedIn and X.

1. **Read the voice.** Read `STYLE.md` and 2–3 samples per platform. The post's language is the language of their
   samples for that platform, unless they say otherwise. If `STYLE.md` says "Not generated yet", say in one line
   that the voice will be thin, and go on.
2. **Save the raw text.** Pick a short kebab-case slug. Write the material exactly as given to a temporary file,
   then run `python3 <skill>/scripts/save.py raw <slug> <file>`. If the slug is taken, pick another.
3. **Write each post** to `drafts/<slug>/post-<platform>.md`, holding only the post, clean, following rules 2–3.
   Platform shape, unless `STYLE.md` shows otherwise: **LinkedIn** short paragraphs, no hashtags; **X** one post of
   at most 280 characters, or a thread with posts separated by a line holding only `---`; **blog** a `# Title` line
   and a few sections.
4. **Check.** Run `python3 <skill>/scripts/check_post.py drafts/<slug>/post-<platform>.md` for each post. Fix what
   it reports before showing anything: take out the number, or ask for it.
5. **Show** each post, then under it:
   ```
   ---
   Added by me: <each addition, or "nothing">.
   I'm missing: <each missing fact as a question, or "nothing">.
   ```
6. **Revise.** The writer answers and says what to change. Save their new words with
   `python3 <skill>/scripts/save.py answer <slug> <file>`, edit the post, and go back to step 4.
7. **Finish**, once the writer approves a platform:
   - save it as a sample with this frontmatter above the post, through a temporary file:
     `python3 <skill>/scripts/save.py sample <platform> <YYYY-MM-DD>-<slug> <file>`
     ```
     ---
     platform: <platform>
     date: <YYYY-MM-DD>
     url: ""
     ---
     ```
   - run Refresh STYLE.md (in `SKILL.md`);
   - commit the draft folder, the sample and `STYLE.md` together: `git add -A drafts/<slug> samples STYLE.md && git commit -m "post: <slug>"`.
