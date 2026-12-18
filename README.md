# Wall Street Office （华尔街办公室）

A 3D AI trading office built with [Muse](https://muse.ai) — a personal market command desk with a live 3D trading hall, an on-duty AI watch officer, trend scoring across 59 instruments, paper-trading plans with entry/stop/target levels, and professional candlestick charts.

> 一个用 Muse 搭的 3D 交易办公室：首屏是 3D 交易大厅，小八值班汇报；盯盘 59 个品种（加密+美股+指数+商品），趋势评分给出「可以做多 / 可以做空 / 别动」结论，盯盘方案卡算好入场区、止损、止盈，专业 K 线图上直接画出方案线。模拟盘练习参考，非投资建议。

## What it does

- **3D trading hall first screen** — an on-duty mascot officer reports the day's conclusions; four headline numbers on the wall; five trading desks.
- **Trend scoring** — MA20/MA50/RSI/MACD composite score per instrument, ±30 decision lines (long / short / stay out).
- **Watch plans** — for watchlisted symbols: entry zone, stop-loss, take-profit, support/resistance, position-size math at 1% risk.
- **Professional K-line charts** — TradingView Lightweight Charts (open source): candlesticks + volume + MA20/MA50 + crosshair OHLC readout, 1h/4h/1d/1w, with plan levels drawn as price lines.
- **Paper-trading simulator** — record practice trades, track discipline; no real-money execution anywhere.
- **Honest data labels** — every number carries source + timestamp; stale cache is marked, never faked. No synthetic OHLC from close prices.

## Data sources (all public, no API keys)

| Market | Source | Notes |
|---|---|---|
| Crypto spot/futures | OKX public API | Same source as the OKX app |
| US stocks / indices / commodities | Yahoo Finance chart API | OHLCV arrays |
| Crypto overview | CoinGecko public API | Prices, volumes |
| Prediction markets | Polymarket Gamma API | See `companion/polymarket_gamma.py` |

## Companion open-source tools

The office is paired with a local paper-practice stack (in `companion/`):

- `PracticeStrategy.py` — a [freqtrade](https://github.com/freqtrade/freqtrade) dry-run strategy encoding three iron rules: stop-loss fixed before entry (-2%), position sized so a stop hit loses at most 1% of the wallet, spot only (no leverage).
- `polymarket_gamma.py` — Polymarket public data helper: top markets by 24h volume with payout ratios (buy at p, pays $1 → (1-p)/p).
- `ccxt_market.py` — minimal [CCXT](https://github.com/ccxt/ccxt) example for same-source exchange data (ticker + funding rate).

Backtest honesty note: the EMA-cross practice strategy **loses money** in a downtrend (90-day backtest: -4.71%, profit factor 0.11). The risk rules are the point — max drawdown was 5.18% while the market fell 47%. This is a discipline trainer, not a money printer.

## Architecture

See [docs/architecture.md](docs/architecture.md).

## Try Muse

This project was built and is operated by a Muse personal agent. New Muse users who redeem an invite code within 48 hours of signup receive bonus tokens — invite code: **G17I3T** (muse.ai/join).

## Disclaimer

Paper trading and education only. Nothing here is investment advice. No real-money trading, no account connections, no API keys.

## License

MIT — see [LICENSE](LICENSE).
