#!/usr/bin/env python3
"""Minimal CCXT example: same-source public market data (no API key).

Pulls ETH/USDT and BTC/USDT tickers plus the ETH perpetual funding rate
from OKX, and cross-checks ETH on Bitget. Public endpoints only.
"""
import ccxt


def main():
    okx = ccxt.okx()
    eth = okx.fetch_ticker("ETH/USDT")
    print(f"OKX ETH/USDT last: {eth['last']}  24h%: {eth['percentage']:.2f}")
    funding = okx.fetch_funding_rate("ETH/USDT:USDT")
    print(f"OKX ETH funding rate: {funding['fundingRate']}")
    btc = okx.fetch_ticker("BTC/USDT")
    print(f"OKX BTC/USDT last: {btc['last']}  24h%: {btc['percentage']:.2f}")

    bitget = ccxt.bitget()
    eth_bg = bitget.fetch_ticker("ETH/USDT")
    print(f"Bitget ETH/USDT last: {eth_bg['last']}")


if __name__ == "__main__":
    main()
