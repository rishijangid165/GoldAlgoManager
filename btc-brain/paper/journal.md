# Paper trade journal

Account assumed for sizing: **1,000 USDT notional** (paper only, no real money). Trades #1–4 were taken under earlier, looser rules, before the advanced tests failed and before the Stage 2 A+ / 3×-reward filters. Estimated XM costs were **not** deducted in this log. All five trades are closed. No trade is open (checked 22 Nov 2026, 08:15 IST).

Kul paper P/L: **+$29.80 USDT** (5 trades, XM costs not deducted on #1–4).

## Trade #1 — BUY (long) — closed, +5.32 USDT

- Opened: 17 Nov 2026, 15:41 IST
- Entry: $64,273.8 · original stop: $63,700 · Target 1: $64,900 · Target 2: $65,500
- Size: 0.017 BTC
- Exits: half at Target 1 ($64,900) for **+$5.32**; remainder stopped at entry (breakeven) around 21:00 IST
- Closed: 17 Nov 2026, ~21:00 IST
- Note at entry: paper trade, about 1% risk; at Target 1 close half and move stop to entry
- What went right: Target 1 was reached and the rest was protected at breakeven (0 on the second half)
- What went wrong / open point: Target 2 was not reached. Grade and thesis were not written in the first version of this log (discipline was added later)
- Grade (retroactive): C for journal quality (missing thesis / grade at the time); result itself was a partial win

## Trade #2 — BUY (long) — closed, +6.50 USDT

- Opened: 18 Nov 2026, 03:30 IST
- Entry: $64,309.3 · original stop: $63,850 · Target 1: $64,900 · Target 2: $65,500
- Size: 0.022 BTC
- Exits: half at Target 1 ($64,900) for **+$6.50**; remainder stopped at entry around 07:20 IST
- Closed: 18 Nov 2026, ~07:20 IST
- Note at entry: paper trade on a confirmed 1H close above $64,100; about 1% risk
- What went right: same pattern as #1 — Target 1 hit, remainder flat at entry
- What went wrong: Target 2 not reached; journal grade/thesis missing at open
- Grade (retroactive): C for journal quality; partial win

## Trade #3 — SELL (short) — closed, +7.84 USDT

- Opened: 18 Nov 2026, 20:42 IST
- Entry: $63,625 · original stop: $64,150 · Target 1: $62,800 · Target 2: $62,000
- Size: 0.019 BTC
- Exits: half at Target 1 ($62,800) for **+$7.84**; remainder stopped at entry on 19 Nov 2026, ~10:20 IST (price bounced to about $63,732)
- Closed: 19 Nov 2026, ~10:20 IST
- Note at entry: paper short after a confirmed 1H close below $63,700 and a retest; about 1% risk
- What went right: Target 1 hit; rest flat
- What went wrong: Target 2 not reached; the bounce the next morning took out the breakeven stop
- Grade (retroactive): C for journal quality; partial win

## Trade #4 — SELL (short) — closed, +6.80 USDT

- Opened: 19 Nov 2026, ~21:45 IST
- Entry: $63,300 · original stop: $63,900 · Target 1: $62,500 · Target 2: $62,000
- Size: 0.017 BTC
- Exits: half at Target 1 ($62,500, ~22:40 IST) for **+$6.80**; remainder stopped at entry ~23:00 IST after a bounce to about $63,392
- Closed: 19 Nov 2026, ~23:00 IST
- Thesis (from the later note): bounce-and-sell in the $63,300–63,500 resistance zone
- What went right: Target 1 arrived quickly; remainder was already protected at entry, so the bounce did not create a loss
- What went wrong: Target 2 ($62,000) was not reached
- Grade (retroactive): B/C — a short reason was stored, but the full Stage 2 journal fields were still incomplete
- This trade was later described as a training / paper trade. It does not mean the strategy has an edge.

## Trade #5 — SELL (short), XM demo — closed, +3.34 USD (approx)

- Opened: 19 Nov 2026, 19:58 IST · Entry: $62,334.45 · stop: $63,360 · Target 1: $59,260
- Size: 0.01 lot (risk about $10.26)
- Exit: about $61,981, closed outside the bridge (likely by hand) between ~05:12 and 05:41 IST on 20 Nov; not stop or target. Exit price is estimated from the demo balance change.
- Result: +3.34 USD (swap -0.19), about 0.33x the risk
- Thesis: 4H trend down, price breaking the ~$62.3k support
- Grade: manual order (Rishi's call), not an A/A+ setup; rules followed: no
- What went right: traded with the 4H downtrend; price did move below $62.3k
- What went wrong: no checklist before entry; closed long before target; exit data is approximate
- Note: a small win from a rule-break is still a rule-break.

## Trade #6 — SELL (short), XM demo — closed, -6.14 USD (-1R)

- Opened: 25 Nov 2026, 13:44 IST · Entry: $58,896.65 · stop: $59,510 · Target 1: $57,066
- Size: 0.01 lot (risk about $6.13; lot calc: 1,003.34 x 1% = 10.03 / 613.35 = 0.016 -> 0.01)
- Exit: stop hit about $59,510.65 between ~22:19 and 22:46 IST on 25 Nov (Delta 22:30 IST hour high 59,533). Exit price is estimated from the demo balance change.
- Result: -6.14 USD, -1R (planned risk only)
- Thesis: 4H + 1H trend down; the 12:30 IST hour rejected $59,364 resistance and closed below $58,750 support on 1.22x volume
- Grade: A+ · rules followed: yes (entry ~190 past ideal, under half the stop distance; news window clear)
- What went right: stop was in place from the start, so the loss stayed at the planned ~$6; all rules followed
- What went wrong: price reached $57,257 but turned before Target 1 ($57,066); the short came in extreme fear (F&G 13) and very stretched (-5.6 ATR below the 4H EMA50), and the oversold short-squeeze took the stop
- Emotion risk: revenge trade after the loss — 1 hour pause was set, next size smaller

## Running score

| # | Side | Entry | Result | P/L (USDT) |
|---|---|---|---|---|
| 1 | long | 64,273.8 | TP1 + breakeven | +5.32 |
| 2 | long | 64,309.3 | TP1 + breakeven | +6.50 |
| 3 | short | 63,625.0 | TP1 + breakeven | +7.84 |
| 4 | short | 63,300.0 | TP1 + breakeven | +6.80 |
| 5 | short (XM demo, manual) | 62,334.45 | manual close ~61,981 | +3.34 |
| 6 | short (XM demo, A+) | 58,896.65 | stop hit | -6.14 |
| **Total** |  |  | 6 closed, 0 open | **+23.66** |

These six trades (5 small wins, 1 loss) are a very small sample, taken in a few days, without XM costs, and with a strategy that failed the 3-month and 12-month backtests. Do not treat this as a reason to trade real money.
