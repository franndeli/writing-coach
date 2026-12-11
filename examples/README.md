# Worked example: Alex Rivera

Alex is a **fictional** engineering manager. This folder is a small workspace that shows one post, from a messy
voice dictation to a published LinkedIn post and X post.

```
examples/alex/
├── STYLE.md                       how Alex writes, quoting the samples
├── samples/                       Alex's published posts, including the two below
└── drafts/meetings-tax/
    ├── raw.md                     the dictation, verbatim
    ├── answers.md                 what Alex added when the coach asked
    ├── post-linkedin.md, post-x.md    the posts, coach-added words marked {+like this+}
    └── final-linkedin.md, final-x.md  what Alex approved and posted
```

## 1. Alex dictates

> ok so today's thing. we had the weekly sync and I counted, eleven people in the room for forty five minutes and like
> two decisions. two. and honestly nobody's fault, it's the format. I keep thinking we are paying a meeting tax that
> nobody approved. so I tried something, I cancelled the status part of the sync […] also need to book the dentist

and says *"write this for LinkedIn and X"*. The coach saves it exactly like that in [raw.md](alex/drafts/meetings-tax/raw.md).

## 2. The coach builds the posts and asks

Alex's sentences are reordered and the warm-ups and the dentist are cut. One fact is missing, so the coach asks
instead of making it up:

```
Fair point actually. But the meeting went from forty five minutes to fifteen, and we spent the fifteen on the one
hard problem: [ASK: what did you decide in those fifteen minutes?]
```

Alex answers *"we decided to drop the custom deploy script and move to the standard pipeline. we'd been circling that
for a month"*, and the answer is saved verbatim in [answers.md](alex/drafts/meetings-tax/answers.md).

## 3. The check lists every word that isn't Alex's

Where the post needed a bridge or an ending, the coach wrote one in Alex's voice and marked it:

```console
$ python3 check_words.py drafts/meetings-tax/post-linkedin.md
drafts/meetings-tax/post-linkedin.md

Added by the coach (3):
  line 7: So
  line 13: We didn't stop talking. We stopped reading status out loud to each other.
  line 17: Try it with one meeting. See what is left.

✅ Ready for review: every unmarked word is the writer's.
```

If the coach had slipped in a word without marking it, or added a number, the check would say *Not ready*.

## 4. Alex approves

The finals are the posts without the markers. They are copied into `samples/`, and the coach refreshes
[STYLE.md](alex/STYLE.md): *"Added the meeting-tax post: you close with a short action, and your X posts keep the
claim and the result."*

## Try it yourself

```sh
cd examples/alex
python3 ../../skills/writing-coach/scripts/check_words.py drafts/meetings-tax/post-linkedin.md
```
