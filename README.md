# writing-coach

Tell it what happened, in any language. Get back a post for LinkedIn, X or a blog, in your own voice.

You dictate or paste your material. The coach returns a clean post in the language you publish in, faithful to what
you said, and lists under it anything it added and the facts it still needs. It is told never to make those facts
up; no script can catch it if it does, so read the "Added by me" list:

```
I deleted about two thousand lines.

I had built the tool I thought I should have, not the one I used.

---
Added by me: nothing.
I'm missing: how long had you been using it?
```

See the [worked example](examples/README.md): a Spanish dictation that becomes an English LinkedIn post and X post.

## Install

- **Claude Code:** `/plugin install writing-coach --marketplace franndeli/writing-coach`
- **Pi:** `pi install npm:writing-coach`
- **Codex, Cursor and other agents:** `npx skills add franndeli/writing-coach -g`

You need Python 3.9+ and git. On Windows, use `python` instead of `python3`.

## Use

1. **Setup.** Say *"set up my writing workspace"*. It creates a private folder, `~/writing` by default. It asks
   once which language you publish in. Give it 10–20 of your published posts and it writes `STYLE.md`, a
   description of how you write.
2. **Write.** Open your agent in that folder and say *"write this for LinkedIn: …"*. Without a platform you get
   LinkedIn and X.
3. **Revise.** Answer its questions and say what to change. When you approve, the post joins your samples and
   `STYLE.md` is updated.

## Privacy

Your workspace is a local git repository with no remote. It stays on your machine unless you push it; if you do,
keep the remote private. Your agent sends what it reads to its model provider, so pick one you trust with your
writing.

## License

[MIT](LICENSE). Contributions: see [CONTRIBUTING.md](CONTRIBUTING.md).
