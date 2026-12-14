# Rift Draft Assistant · 峽谷選角助手

A League of Legends solo/duo ranked draft helper for the **Korean server**, built on **op.gg** data (patch 26.24).

一個以 **op.gg 韓服數據**為基礎的英雄聯盟單/雙排選角助手（版本 26.24）。

## Features · 功能

- **Draft board** – enter bans and lock-ins in ranked order; get the 8 best picks for your role, scored on op.gg win rate, lane matchup (counter) win rates, team synergy and the enemy composition.
- **Your pick order** – choose which of your team's 1st–5th turns is yours; the board tells you when it's your turn.
- **Rank bracket** – Platinum+, Emerald+, Diamond+ or Master+.
- **Tier list** – per-lane tables with computed S–D tiers and counter details.
- **Patch & scouting** – patch changes, plus links to Porofessor live game and op.gg profile from a Riot ID.
- **English / 繁體中文** switch, with official Traditional Chinese champion names from Riot Data Dragon.

## Run it · 使用方法

It's a static page: open `index.html` through any web server (it loads `data.json` next to it), or enable **GitHub Pages** on this repo (Settings → Pages → Deploy from branch → `main` / root).

純靜態網頁：用任何網頁伺服器開啟 `index.html`，或在本 repo 啟用 GitHub Pages。

## Data · 資料

- `data.json` – the dataset the page reads: tier tables for 4 brackets × 5 lanes, 40 counter tables (Platinum+), patch notes.
- `data/raw_tiers.txt`, `data/raw_counters.txt`, `data/build.py` – the collected op.gg tables and the script that builds `data.json` (`cd data && python3 build.py && mv data.json ..`).

Win, pick and ban rates and matchup win rates are from op.gg (KR, Ranked Solo/Duo). Tiers and synergy/composition suggestions are computed by this page, not by op.gg.

Not affiliated with Riot Games, op.gg or Porofessor. League of Legends is a trademark of Riot Games, Inc.
