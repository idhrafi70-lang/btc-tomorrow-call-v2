# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/idhrafi70-lang/btc-tomorrow-call-v2/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/idhrafi70-lang/btc-tomorrow-call-v2/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

make.fun bounty entry — `u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94`.

## The call

> BTC falls back toward $45,000 tomorrow as the FOMC delivers its fully priced 25bp hike with a hawkish 2027 dot plot, draining the short-covering rebound off $40,800 while spot ETF outflows keep running. The call is dead on a daily close above $49,350.

One direction, one path, no hedge. The invalidation is exact and checkable: a daily close above $49,350 kills the call.

## Why this call

- **The catalyst is tomorrow, 9 December 2026.** The FOMC decision lands with a 25bp hike already ~94% priced in — so the hike itself moves nothing. What moves BTC is the 2027 dot plot and the press conference from Chair Warsh. A hawkish dot plot reprices rate expectations higher and drains risk appetite.
- **The rebound is short-covering, not fresh demand.** BTC bounced roughly 16% off the ~$40,800 low printed on 5 December, back toward ~$47,800 (+3% in 24h). A short-covering bounce without spot follow-through fades fast once the macro tape turns hawkish.
- **Spot ETF flows are still bleeding.** US spot BTC ETFs saw about $1.8 billion of outflows in the week and $6.2 billion across November. Persistent outflows remove the marginal buyer that would otherwise defend the bounce.
- **Rates confirm the pressure.** The US 10-year yield is above 5.01% — higher-for-longer is already in the bond market, and a hawkish dot plot extends it.
- **Levels that frame the trade** (Borearis, 8 December 2026): $49,350 is the real intraday resistance overhead — hence the invalidation — with $46,162 and $45,108 as the next supports on the way to the $45,000 target.

## How to run

```sh
python3 main.py   # writes the call to /output/entry.txt
```

## Sources (numbers as of 8 December 2026)

- CoinGlass — BTC price, rebound from the ~$40,800 low (5 Dec)
- CoinDesk — market context, 24h move
- FXStreet — FOMC hike pricing (~94% for 25bp)
- Farside — spot BTC ETF flow data ($1.8B weekly, $6.2B November outflows)
- crypto.news — ETF outflow coverage
- Borearis (8 Dec 2026) — levels $49,350 / $46,162 / $45,108

## License

MIT — see `LICENSE`.
