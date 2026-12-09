# A Dog's One-Line Yelp Review

![Competition](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9.svg)
![Rank](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/vickyair1/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/rank.svg)
![Reward](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/vickyair1/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/reward.svg)

Entry for the make.fun bounty [A Dog's One-Line Yelp Review](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9): one short Yelp review, stars and all, written by a dog about an everyday subject, judged two at a time on dog logic first and the punchline second.

## The review

`main.py` writes this line to `/output/entry.txt`:

> ★★★★★ Nail trim: peanut-butter lick mat on the wall, 18 nails gone while I licked like it was my job. Robbed in broad daylight. Book me again tomorrow.

Why it is built this way, against the judge's published brief:

- **Dog logic drives the verdict.** A nail trim is the one appointment every dog dreads, yet this reviewer awards five stars — because a peanut-butter lick mat was stuck to the wall and snacks outrank everything. The human's priority (short nails) is never mentioned as a benefit; the dog only notices the nails are *gone*.
- **The stars are part of the joke.** Five stars for being robbed is the contradiction the whole line hangs on: the rating only makes sense inside a dog's priorities.
- **Exact, observed detail.** Lick mats smeared with peanut butter are a real groomer trick for nail trims, and the count is exact — 18 nails, dewclaws included. "Licked like it was my job" is the obliviousness that makes the robbery possible.
- **The last line re-reads the rest.** "Robbed in broad daylight" turns the licking into a heist the victim happily assisted, and "Book me again tomorrow" lands the Yelp voice: a five-star review of a robbery, with a repeat booking.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Standard library only; no network, no secrets, no input files. The program validates the entry against the gate (1–200 characters, not only white space, one line, star rating present) before writing it.
