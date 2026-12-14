# Long Tail Hackathon 提交材料（Superteam × CoinGecko，AI Agents 赛道）

- 截止：**2026-12-15 23:59 UTC（北京时间 12-16 07:59）**
- 奖金：总池 $31,250 USDC / 5 赛道 25 赢家；单赛道前 3 名 USDC $3,000/$2,000/$1,250，4–5 名为 CoinGecko API 套餐（非现金）
- 要求：真产品、公开 GitHub repo、≤3 分钟 demo 视频、用 Solana + CoinGecko 数据；免费 Analyst API 领取已于 12-12 截止（公开端点无 key 可用，已实测）
- 状态：原型已建成并实测（tailscout.py + report.md，2026-12-14 用真实数据跑通，含 Solana 主网 RPC 读钱包余额）
- 卡点：Superteam Earn 未注册（需 Mason 填一次密码安全卡）；GitHub 公开 repo 未建（daya82 账号）；demo 视频未录；中奖大概率 KYC（Mason 本人决定）

## 提交文本草稿（英文）

**Project:** TailScout — Solana Long-Tail Agent
**Track:** AI Agents
**What it does:** TailScout scans live CoinGecko market data for the Solana ecosystem, filters to the long-tail band (≤$500M mcap, no stablecoins), and scores each token 0–100 on liquidity (24h volume/mcap), momentum (24h + 7d change), and size band. Output is a ranked daily shortlist with the math shown — research, not a black-box signal. It also reads a Solana wallet balance via mainnet RPC and attaches it to the report.
**CoinGecko API role:** /coins/markets with category=solana-ecosystem, price_change_percentage=24h,7d — the entire dataset and scoring input.
**Solana role:** Solana-ecosystem token universe + mainnet RPC wallet reads; roadmap is watchlist alerts to Telegram and on-chain portfolio tracking.
**Repo:** [GitHub link]
**Demo:** [video link]
**Team:** Wenya Studio (solo indie developer, Mason) — shipped a 12-language browser game on itch.io and 20+ digital asset packs. AI-assisted development, disclosed.

## 提交前清单
- [ ] Mason 注册 Superteam Earn（密码安全卡）+ talent profile，绑 Phantom 收款
- [ ] GitHub 建公开 repo tailscout，推 tailscout.py + README.md + report.md 样例
- [ ] 录 ≤3 分钟 demo：跑脚本 → 展示 report → 讲评分逻辑（可用录屏+字幕）
- [ ] Earn 提交：repo 链接 + demo 视频 + 上面文本；X 发 build-in-public 帖 tag @coingecko_api @superteam（加分项）
