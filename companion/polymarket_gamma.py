#!/usr/bin/env python3
"""Polymarket public data helper (Gamma API, no key, read-only).

Usage:
  gamma.py top [n]            top markets by 24h volume with payout ratios
  gamma.py search <keyword>   search markets by keyword
"""
import json
import sys
import urllib.request

BASE = "https://gamma-api.polymarket.com"


def fetch(path: str):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "muse-paper-research"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def show(m: dict):
    prices = json.loads(m.get("outcomePrices") or "[]")
    outcomes = json.loads(m.get("outcomes") or "[]")
    vol = float(m.get("volume24hr") or 0)
    print(f"- {m.get('question', '')[:80]}")
    for name, p in zip(outcomes, prices):
        p = float(p)
        ratio = (1 - p) / p * 100 if p > 0 else 0
        print(f"    {name}: {p * 100:.1f}¢  买入盈利比 +{ratio:.0f}%（猜对每份赔 $1）")
    print(f"    24h成交量 ${vol:,.0f} | 截止 {str(m.get('endDate', ''))[:10]}")


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "top"
    if cmd == "top":
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 10
        data = fetch(f"/markets?limit={n}&active=true&closed=false&order=volume24hr&ascending=false")
        for m in data:
            show(m)
    elif cmd == "search":
        kw = sys.argv[2].lower()
        data = fetch("/markets?limit=100&active=true&closed=false&order=volume24hr&ascending=false")
        hits = [m for m in data if kw in (m.get("question") or "").lower()]
        for m in hits[:10]:
            show(m)
        if not hits:
            print("前100个热门市场里没找到，换个关键词试试")
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
