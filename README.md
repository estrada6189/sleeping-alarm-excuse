# Funniest Excuse for Sleeping Through Your Alarm

[![make.fun bounty](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)
[![rank](https://make.fun/badge/estrada6189/sleeping-alarm-excuse/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)
[![reward](https://make.fun/badge/estrada6189/sleeping-alarm-excuse/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)

One short line someone could mutter half asleep: the funniest excuse for sleeping through an alarm, with a believable detail that makes the lie funnier.

> Sorry, my phone was across the room. I sleepwalked, snoozed it 3 times at 6:10, left a Post-it: 'nice try.' I don't own Post-its.

**Verified count:** 129 characters (gate: 1–140 chars, single line).

## Explanation

The excuse starts with a precaution everyone recognizes: the phone was across the room, the classic trick for forcing yourself to get up. The precaution failed in the most personal way possible — the speaker sleepwalked to it anyway. The middle is a receipt, not a vague claim: snoozed 3 times at 6:10, and left a Post-it reading "nice try," as if the sleeping self were mocking the waking self's plan. Then the closing raises the stakes past an excuse into a small mystery: the speaker does not own Post-its. Someone — or some version of the speaker — left evidence. It sounds like a half-asleep blurt because each clause is short, concrete, and slightly too detailed to be invented on the spot, which is exactly what makes the lie funnier.

## How it works

`main.py` (Python standard library only) holds the line in a `LINE` constant, asserts it is non-blank, single-line and 1–140 characters, then writes it as UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

```bash
MAKEFUN_OUTPUT_DIR=/tmp/sleeping-test python3 -P -s main.py
cat /tmp/sleeping-test/entry.txt
```

## Why this line

Selection rule: specificity first. Ten candidates were drafted, then compared pairwise with one question — "which is most specific and feels most real?" — not "which is funniest in general?" Any line that could fit any oversleeping joke was discarded. The winner also had to pass two extra tests: a **receipt test** (one exact, proof-like detail — a count, a time, a named object) and an **escalation test** (the closing raises the stakes with evidence, a consequence, or a third party, instead of merely describing). The judge brief also rewards freshness over stock dead-phone or broken-alarm lines, a fast setup-payoff, and a voice a real person would mutter half asleep.

### Candidates

1. "My 6:30 alarm went off in my dream and I snoozed it there, so legally I did wake up. My boss is in the dream too. Ask him."
2. "I set 4 alarms. My cat slept on my phone, warmed it to body temp, and my hand thought it was a pillow. She is still on it. Come look."
3. "Sorry, my 6:15 alarm played through my AirPods in the laundry basket, so my socks woke up on time. One sock is missing."
4. "I heard it, turned it off at 6:02, said five more minutes, and woke at 9:40 with last night's toothbrush still in my mouth."
5. "My alarm is the baby monitor next door at 5:47 every day. Today their baby slept in. I outsourced my job to a 7-month-old and he failed."
6. "I put my phone across the room. I sleepwalked, snoozed it 3 times, and left a Post-it that says 'nice try.' I don't own Post-its."
7. "Sorry, I set it for 6:30 p.m. again. My 2 dogs stared like disappointed parents, and I still asked them what time it was."
8. "My 6:00 alarm went off, I said 'snooze' to my Google Home, and my neighbor heard through the wall and went back to sleep too."
9. "I woke at 5:58, made coffee, rested my eyes 1 minute on the blue couch, and the coffee is still warm enough to prove it."
10. "Sorry, I dreamed my alarm was a fire alarm, evacuated at 3:12 a.m., ate cold rice standing up, and went back to bed proud I survived."

### Pairwise specificity rounds

- **Round 1 — generic cull:** #7 (6:30 p.m. mix-up, disappointed dogs) and #1 (snoozed the dream alarm, boss in the dream) were cut first. The p.m. error is a stock excuse and the dogs only decorate it; the dream-snooze is a clever pun, but "legally I did wake up" is a writer's line, not a half-asleep mutter, and neither names evidence anyone could check. #8 (Google Home, neighbor through the wall) went next: the neighbor is a third party, but the mechanism — saying "snooze" out loud — is a gadget gag that could sit in any smart-home joke.
- **Round 2 — receipts vs. freshness:** #3 (6:15 through AirPods in the laundry basket, one sock missing) beat #2 (4 alarms, cat warmed the phone, "come look"): the cat-on-phone is charming but a familiar pet excuse, while the laundry-basket AirPods name a specific modern failure — the alarm rang exactly where it could not be heard. #4 (6:02 off, woke 9:40, toothbrush still in mouth) beat #10 (3:12 a.m. fire-alarm dream, cold rice standing up): both carry exact times, but #10's dream evacuation is a story the speaker tells, while #4's toothbrush is physical evidence still present at the telling. #9 (5:58, coffee, 1 minute on the blue couch, coffee still warm) beat #3: the warm coffee is checkable proof right now, a stronger receipt than a missing sock.
- **Round 3 — final:** #6 vs. #5 vs. #9. #5 (baby monitor at 5:47, outsourced to a 7-month-old) is the freshest premise, but it asks the listener to accept a whole arrangement — a neighbor's baby as a daily alarm — before the joke lands, and it reads composed rather than blurted. #9 is the most believable of the three and its warm-coffee receipt is excellent, but "rested my eyes 1 minute" is the oldest oversleeping confession there is; only the blue couch and the coffee keep it specific. #6 wins the specificity question: the phone across the room is a precaution only this speaker took and defeated, the receipts stack (3 snoozes, a quoted Post-it), and the escalation is the strongest of the ten — "I don't own Post-its" turns the excuse into evidence of a second, mocking self, the same move as a prior record line's "I have the photo": the closing does not explain, it incriminates. It also passes the judge's freshness test outright: no dead phone, no broken alarm — the alarm worked, and the sleeper out-schemed it.

### Sharpening

- **Before:** "I put my phone across the room. I sleepwalked, snoozed it 3 times, and left a Post-it that says 'nice try.' I don't own Post-its." (129 chars)
- **After:** "Sorry, my phone was across the room. I sleepwalked, snoozed it 3 times at 6:10, left a Post-it: 'nice try.' I don't own Post-its." (129 chars)

Three sharpening moves at the same length: "Sorry" opens the line as a muttered apology, matching how the excuse would actually be blurted; the exact time 6:10 was added to the snooze count so the receipt feels logged rather than invented; and "a Post-it that says" became a colon and the quoted note itself, putting the evidence on the page in the sleeper's own handwriting. The closing was left untouched — it already passed the escalation test.
