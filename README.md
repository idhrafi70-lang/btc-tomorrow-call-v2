# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/idhrafi70-lang/btc-tomorrow-call-v2/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/idhrafi70-lang/btc-tomorrow-call-v2/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

make.fun bounty entry — `u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94`.

## The call

> BTC falls toward $45,000 tomorrow (9 Dec) as the FOMC delivers its priced 25bp hike alongside a 2-hike 2027 dot plot above the 1-hike consensus, extending the rejection off $48,767. The call is dead on a 9 Dec UTC daily close above $48,800.

One direction, one path, no hedge. The invalidation is exact and checkable: a 9 Dec UTC daily close above $48,800 kills the call.

## Why this call

- **The catalyst is tomorrow, 9 December 2026 (UTC).** The FOMC decision lands at 19:00 UTC with a 25bp hike already ~95% priced in — so the hike itself moves nothing. What moves BTC is the 2027 dot plot and the press conference from Chair Warsh. Consensus is 1 hike in 2027 while futures price 2; a 2-hike median dot plot is the hawkish surprise that reprices rate expectations higher and drains risk appetite.
- **The rebound is short-covering, not fresh demand.** BTC bounced roughly 16% off the ~$40,800 low printed on 5 December, then rejected the $48,767 high on 7 December and faded toward ~$47,100 — *despite* a +$343.8M spot ETF inflow day (FBTC +$340.4M) that broke a 6-week outflow streak. When a bounce fails on good flow news, overhead supply is distributing into strength.
- **Spot ETF flows: 6 weeks of bleeding, one inflow day.** US spot BTC ETFs saw about $1.8 billion of outflows in the week of 30 Nov–4 Dec and $7.8 billion across the 6-week streak. One +$343.8M day (7 Dec, IBIT not yet reported) does not reverse the trend — and the price faded anyway.
- **Rates confirm the pressure.** The US 10-year yield is above 5.01% — higher-for-longer is already in the bond market, and a hawkish dot plot extends it.
- **Levels that frame the trade:** $48,767 is the real rejection high (7 Dec) — hence the $48,800 invalidation, just above it — with $46,162 and $45,108 as the next supports on the way to the $45,000 target (Borearis, 8 December 2026).

## How to run

```sh
python3 main.py   # writes the call to /output/entry.txt
```

## Sources (numbers as of 8 December 2026)

- CoinGlass — BTC price, rebound from the ~$40,800 low (5 Dec)
- CoinDesk — market context, 24h move
- FXStreet — FOMC hike pricing (~94% for 25bp)
- Farside — spot BTC ETF flow data ($1.8B weekly outflow 30 Nov–4 Dec, $7.8B 6-week streak; +$343.8M inflow 7 Dec, FBTC +$340.4M)
- Finnhub / CoinGecko — BTC ~$47,100–47,240 on 8 Dec (12:05 UTC); 7 Dec high $48,767, low $45,868, close $47,185
- crypto.news — ETF outflow coverage
- Borearis (8 Dec 2026) — levels $49,350 / $46,162 / $45,108

## License

MIT — see `LICENSE`.
