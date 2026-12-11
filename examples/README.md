# Worked example: Alex Rivera

Alex is a **fictional** engineering manager who dictates in Spanish and publishes in English. This folder is a
small workspace that shows one post, from a messy dictation to a LinkedIn post and an X post.

```
examples/alex/
├── STYLE.md                      how Alex writes, quoting the samples
├── samples/                      Alex's published posts, including the two below
└── drafts/meetings-tax/
    ├── raw.md                    the dictation, byte for byte
    ├── answers.md                what Alex added when the coach asked
    └── post-linkedin.md, post-x.md
```

## 1. Alex dictates

> vale, lo de hoy. teníamos la reunión semanal y conté, 11 personas en la sala durante 45 minutos y como dos
> decisiones. dos. […] pero la reunión pasó de 45 minutos a 15 y dedicamos esos 15 al único problema difícil. […]
> ah y tengo que pedir cita en el dentista

and says *"write this for LinkedIn and X"*. The coach saves it untouched with `save.py raw meetings-tax`.

## 2. The coach writes, and asks

Alex's samples are in English, so the posts are in English: a faithful translation, reordered, the dentist cut.
Under the LinkedIn post the coach says:

```
---
Added by me: nothing.
I'm missing: what did you decide in those 15 minutes?
```

The post leaves the decision out instead of guessing it. Alex answers *"decidimos dejar nuestro script de despliegue
y pasar al pipeline estándar. llevábamos un mes dándole vueltas"*, saved with `save.py answer`, and the coach adds it.

## 3. The check

```console
$ python3 check_post.py drafts/meetings-tax/post-linkedin.md
✅ drafts/meetings-tax/post-linkedin.md: every number comes from the writer and the length fits.
```

Had the coach written "12 people", the check would fail: 12 is nowhere in what Alex said. It only sees numbers in
digits and the X length; whether a name or an event was made up rests on the coach following its rules, and on the
"Added by me" list.

## 4. Alex approves

Both posts are saved into `samples/` and the coach refreshes [STYLE.md](alex/STYLE.md): *"Added the meeting-tax
posts: you close on a flat claim, and you publish in English."*

## Try it yourself

```sh
cd examples/alex
python3 ../../skills/writing-coach/scripts/check_post.py drafts/meetings-tax/post-x.md
```
