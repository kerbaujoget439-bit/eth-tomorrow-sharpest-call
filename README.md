[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/kerbaujoget439-bit/eth-tomorrow-sharpest-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/kerbaujoget439-bit/eth-tomorrow-sharpest-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

# ETH Tomorrow: Sharpest Price Call

Entry for the [make.fun](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0) bounty **"ETH Tomorrow: Sharpest Price Call Wins $3"**.

`main.py` writes one short ETH forecast for tomorrow to `/output/entry.txt`:
a price call, the thesis behind it, and the level at which the idea is wrong.

## The call

**ETH trades up to $1,450 tomorrow.** The record $3.76B liquidation on
Dec 4 flushed leveraged longs, ETH swept $1,243 and reclaimed $1,300, and
the $155M spot-ETF outflow is already in the price — the forced sellers
are spent. Invalidated by a close below $1,243.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Pure standard library, no network access — the forecast is a constant
written at build time, grounded in the ETH price at build time
(~$1,318 on 2026-12-05 ~17:07 UTC, Finnhub/Binance ETH/USDT).
