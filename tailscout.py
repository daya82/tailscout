#!/usr/bin/env python3
"""TailScout — an AI-agent style scanner for Solana's long tail.

Uses live CoinGecko market data (Solana ecosystem category) to surface
small-cap tokens with real liquidity and momentum, and scores them with a
transparent rule set. Optionally reads a Solana wallet balance via public
RPC so the report is tied to an on-chain account.

No API key required for the public CoinGecko endpoints used here.
Set COINGECKO_API_KEY to use a Demo/Analyst key if you have one.

Usage:
    python3 tailscout.py [--wallet <solana-address>] [--out report.md]
"""
import argparse
import json
import os
import sys
import urllib.request

CG = "https://api.coingecko.com/api/v3"
SOLANA_RPC = "https://api.mainnet-beta.solana.com"


def get_json(url, headers=None):
    req = urllib.request.Request(url, headers=headers or {"User-Agent": "TailScout/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())


def fetch_solana_market(pages=2, per_page=100):
    headers = {"User-Agent": "TailScout/1.0"}
    key = os.environ.get("COINGECKO_API_KEY")
    if key:
        headers["x-cg-demo-api-key"] = key
    coins = []
    for page in range(1, pages + 1):
        url = (
            f"{CG}/coins/markets?vs_currency=usd&category=solana-ecosystem"
            f"&order=market_cap_desc&per_page={per_page}&page={page}"
            f"&price_change_percentage=24h,7d"
        )
        coins.extend(get_json(url, headers))
    return coins


def score(coin):
    """Transparent 0-100 score: liquidity, momentum, size sweet spot."""
    mcap = coin.get("market_cap") or 0
    vol = coin.get("total_volume") or 0
    ch24 = coin.get("price_change_percentage_24h_in_currency") or coin.get("price_change_percentage_24h") or 0
    ch7 = coin.get("price_change_percentage_7d_in_currency") or 0
    liq = min(vol / mcap, 1.0) * 40 if mcap else 0          # volume/mcap, capped
    mom = max(min((ch24 + ch7 / 2) / 50, 1.0), -0.5) * 40   # momentum, capped
    size = 20 if 1e6 <= mcap <= 1e8 else (10 if mcap <= 5e8 else 0)  # long-tail band
    return round(liq + mom + size, 1), round(vol / mcap, 3) if mcap else 0


def sol_balance(address):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "getBalance", "params": [address]}).encode()
    req = urllib.request.Request(SOLANA_RPC, data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.loads(r.read().decode())
    return data["result"]["value"] / 1e9


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--wallet", help="Solana wallet address to read balance for")
    ap.add_argument("--out", default="report.md")
    args = ap.parse_args()

    coins = fetch_solana_market()
    # Long tail only: skip stablecoins and mega caps
    tail = [c for c in coins if (c.get("market_cap") or 0) <= 5e8
            and c["symbol"].lower() not in ("usdt", "usdc", "dai", "jupusd", "xusd", "pyusd", "usdg", "eurc")]
    ranked = sorted(tail, key=lambda c: score(c)[0], reverse=True)[:15]

    lines = ["# TailScout — Solana Long-Tail Report", "",
             "Live CoinGecko data (Solana ecosystem), scored by liquidity + momentum + size band.",
             "Not financial advice — a research shortlist with the math shown.", ""]
    if args.wallet:
        try:
            lines += [f"Wallet `{args.wallet}` balance: **{sol_balance(args.wallet):.4f} SOL** (Solana mainnet RPC)", ""]
        except Exception as e:
            lines += [f"Wallet balance read failed: {e}", ""]
    lines += ["| # | Token | Price | MCap | Vol/MCap | 24h | 7d | Score |",
              "|---|---|---|---|---|---|---|---|"]
    for i, c in enumerate(ranked, 1):
        s, liq = score(c)
        ch24 = c.get("price_change_percentage_24h_in_currency") or c.get("price_change_percentage_24h") or 0
        ch7 = c.get("price_change_percentage_7d_in_currency") or 0
        lines.append(
            f"| {i} | {c['name']} ({c['symbol'].upper()}) | ${c['current_price']:,.6g} "
            f"| ${c['market_cap']/1e6:,.1f}M | {liq} | {ch24:+.1f}% | {ch7:+.1f}% | {s} |")
    lines += ["", "## How the score works",
              "- Liquidity (40): 24h volume / market cap, capped at 1.0 — can you actually exit?",
              "- Momentum (40): 24h change + half the 7d change, capped — is it moving?",
              "- Size band (20): $1M–$100M market cap is the long-tail sweet spot.",
              "", "Data: CoinGecko API (Solana ecosystem category). Wallet: Solana mainnet RPC."]
    report = "\n".join(lines)
    with open(args.out, "w") as f:
        f.write(report + "\n")
    print(report)


if __name__ == "__main__":
    sys.exit(main())
