# Architecture

## Overview

Wall Street Office is a Muse Space (fullstack web artifact) plus a local
paper-practice stack. The space renders the office; scheduled refreshes keep
its data current; the local stack (freqtrade dry-run + CCXT) runs disciplined
paper practice outside the space.

```
Public data sources                Space server (actions)              Client
───────────────────                ──────────────────────              ──────
OKX public API      ──►            refreshMarket / refreshFutures ──►  3D hall (three.js)
Yahoo Finance chart ──►            trend scoring (MA/RSI/MACD)    ──►  watch plans
CoinGecko public    ──►            getCandles + candle_cache      ──►  ProChart (Lightweight Charts)
Polymarket Gamma    ──►            (companion helper)             ──►  paper ledger
```

## Design rules

1. **3D first screen, always.** The trading hall with the on-duty officer is
   the main view; data panels live below it. Layout changes that demote the
   hall are treated as defects.
2. **Real data or honest emptiness.** Every figure shows source + timestamp.
   Stale cache is labelled. OHLC is never synthesized from close prices.
3. **Paper only.** No exchange accounts, no API keys, no order placement.
   The simulator records practice trades and grades discipline, not luck.
4. **Risk math before signals.** Watch plans compute entry zone, stop and
   target first; position size derives from the stop distance at 1% risk.

## Trend scoring

Per instrument, from daily closes:

- MA20 vs MA50 alignment and slope
- RSI(14) zone
- MACD histogram sign/momentum

Composite score maps to three conclusions: score ≥ +30 → "can long",
≤ -30 → "can short", otherwise "stay out". The same SMA code path feeds the
K-line MA overlays so chart and score never disagree.

## K-line data path

`getCandles(symbol, timeframe)` with a `(symbol, timeframe)` cache table:

- Crypto: OKX `GET /api/v5/market/candles` (1H/4H/1D/1Wutc), reversed,
  deduplicated, ascending. CoinGecko `/ohlc` as fallback with its native
  granularity labelled.
- Stocks/indices/commodities: Yahoo chart `open/high/low/close/volume`
  arrays; 4h resampled from 60m buckets server-side.
- TTLs: 1h/4h → 10 min, 1d → 60 min, 1w → 6 h. On fetch failure the stale
  cache is served with a "待刷新" (stale) marker.

## Paper-practice stack (companion/)

- freqtrade dry-run, spot, OKX public data, 10,000 USDT paper wallet.
- Strategy: EMA12/26 cross + RSI<65 entry, -2% hard stop,
  `stake = wallet * 1% / stop_distance`, leverage fixed at 1.
- Backtests are audited for curve-fitting (deflated Sharpe, ex-top-5
  stripping) before any parameter change is trusted.

## What is NOT in this repo

- No credentials, tokens, or account data of any kind.
- No real-money trading code paths. The Polymarket helper is read-only
  market data; the freqtrade config example is dry-run only.
