# Empire Autopsy — YouTube Studio Setup Kit (Channel #12)

## 1. Basic Channel Info
- **Channel Name:** `Empire Autopsy`
- **Handle:** `@EmpireAutopsy` *(fallback if taken: `@EmpireAutopsyTV` or `@EmpireAutopsyHQ`)*
- **Language:** English (United States)
- **Category:** Education (`27`)
- **Audience:** Not made for kids (`selfDeclaredMadeForKids = false`)

## 2. Channel Description (Copy & Paste)
```text
How billion-dollar empires rise, dominate, and collapse.

Empire Autopsy delivers tight, documentary-grade breakdowns of the greatest corporate collapses, tech monopolies, luxury scarcity machines, and Wall Street heists in modern history.

New Shorts daily + full deep-dive documentaries twice a week.

Start investing & tracking markets on Binance: https://www.binance.com/register?ref=62934241
(Educational business history only — not financial advice. Affiliate links may earn a commission at no extra cost to you.)

Business & inquiries: pablogonzalez1515@gmail.com
```

## 3. Channel Keywords (YouTube Studio → Settings → Channel → Basic info)
```text
empire autopsy, business documentary, corporate collapse, tech monopolies, wall street history, financial history, startup failures, billionaire stories, economics explained, luxury brands strategy, stock market crashes, company case study, modern business history, MagnatesMedia style, ColdFusion style
```

## 4. Brand Assets
- **Profile Picture (`800×800`):** `logo_800x800.png`
- **Channel Banner (`2560×1440`):** `banner_2560x1440.png`

## 5. Required Verification & OAuth Connection
1. Create the **Empire Autopsy** Brand Account under your Google Cloud **Project #3** owner account.
2. **Verify phone number** in YouTube Studio → Settings → Channel → Feature eligibility → *Intermediate features* (required so custom `1280×720` thumbnails upload without `403`).
3. Run locally inside `12_Empire_Autopsy`:
   ```powershell
   python auth_empire.py
   ```
   This connects Project #3 (`virtual-flux-518719-a6` / `765561713150`, already **En producción**), verifies the channel title/handle, saves `brain/youtube_token.json`, and uploads `YOUTUBE_TOKEN_B64` directly to `HeatoX/empire-autopsy-auto`.

## 6. Recommended Automation Schedule (`cron-job.org`, `America/Caracas`)
- **Daily Short (`35–42s`):** `05:30 AM VET` → `workflow_dispatch` `mode=short`, `upload_youtube=true`, `publish_now=false` (auto-schedules premiere at `16:00 UTC` / `12:00 PM VET` / `11:00 AM EST`).
- **Long Documentary (`6–7 min`):** Tuesdays & Fridays `06:00 AM VET` → `workflow_dispatch` `mode=long`, `upload_youtube=true`, `publish_now=false` (auto-schedules premiere at `20:00 UTC` / `4:00 PM VET` / `3:00 PM EST`).
- **Daily Super Analyst:** Daily `08:30 AM VET` → `workflow_dispatch` on `daily_analytics_report.yml`.

## 7. Monetization Stack (Active Day 1, Venezuela-compatible)
- **YouTube AdSense (Tier-1 English Finance/Business):** Est. `$18–$35` RPM on 6–7 min Longs once YPP approved.
- **Binance Referral (USDT):** `https://www.binance.com/register?ref=62934241`
- **eBay Partner Network (PayPal):** `campid=5338932253`, `customid=empire-autopsy` (dynamic business/biography book search per case).
- **Cost:** `$0/month` · **0% HuggingFace ZeroGPU usage** (all 24 HF tokens stay reserved for `ZukuBum Kids` & `The Clay Dossier`).
