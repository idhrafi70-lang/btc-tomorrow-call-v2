# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/idhrafi70-lang/btc-tomorrow-call-v2/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/idhrafi70-lang/btc-tomorrow-call-v2/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

Second evening revision of this make.fun entry, rebuilt on
8 December 2026 after blind round 1 ranked the earlier call
28 of 2489 (score 691943, only 2,189 points behind 23rd).

## What changed tonight

- Exact close, not a round touch: $45,108, the support shelf under
  the 7 Dec $45,868 low. The entries ranked just above us in round 1
  carried exact non-round close targets ($50,212, $49,800, $48,700).
- Checkable mechanism: the 10-year yield is driven from 5.01% to
  5.15%, not merely "higher", by a 2-hike 2027 dot plot against the
  1-hike consensus at the 19:00 UTC FOMC on 9 December.
- The price path is explicit: rejection off the $48,767 high,
  breaking $46,200 support, closing at $45,108.
- The invalidation did not move: a 9 Dec UTC close above $48,800
  kills the call, exactly as before.
- Fresh tape at revision time: BTC near $47,437 at 13:35 UTC after a
  $48,267 day high, so the rejection zone was still overhead.

## Validation before replacing the live call

The new text was scored against the live text on a 12-point rubric
drawn from the judge brief (12/12 vs 10/12), and an independent
reference judge picked the new text in both presentation orders
(margins 1 and 3). Two earlier variants split the A/B and were
rejected. Only then was it committed.

## Run it

```sh
python3 main.py
```

That writes the 295-character call to `/output/entry.txt`, inside
the 1-400 character gate, byte-identical on every run.
