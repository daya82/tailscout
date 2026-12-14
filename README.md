# TailScout — Solana Long-Tail Agent

An AI-agent style research scanner for Solana's long tail: it pulls live
CoinGecko market data for the Solana ecosystem, filters to the long-tail
band (≤$500M market cap, no stablecoins), and scores every token with a
transparent rule set — liquidity (can you exit?), momentum (is it moving?),
and size band (is it actually long-tail?). The output is a ranked report
with the math shown, not a black-box signal.

It can also read a Solana wallet balance via mainnet RPC and attach it to
the report, tying the research to an on-chain account.

## Run

```bash
python3 tailscout.py                          # report.md with top 15
python3 tailscout.py --wallet <SOLANA_ADDR>   # + wallet balance via RPC
COINGECKO_API_KEY=<demo-key> python3 tailscout.py   # optional, higher limits
```

No dependencies beyond Python 3 stdlib. Public CoinGecko endpoints work
without a key; a Demo/Analyst key raises rate limits.

## How the score works (0–100)

- **Liquidity (40)** — 24h volume / market cap, capped at 1.0
- **Momentum (40)** — 24h change + half the 7d change, capped
- **Size band (20)** — $1M–$100M market cap scores full

## Why

51M tokens exist; the top 100 get all the attention. TailScout is a daily
shortlist for the other 99.9% — built for the Superteam × CoinGecko
Long Tail hackathon (AI Agents track), Dec 2026. Data: CoinGecko API.
Wallet: Solana mainnet RPC. Not financial advice.

Built by Wenya Studio (solo indie developer). AI-assisted development,
disclosed per hackathon rules.
