# Team420-dink-hub

Zero-spam OSRS Dink configuration hub, flattened export, and lint/build pipeline for **Team420**, maintained by **im420back**.

## Repository Layout

- `team420-core.json` — Flattened, import-ready Dink config (webhooks blanked). Use this for `::dinkimport` or Dynamic Config hosting.
- `Team420-DINK-v2.json` — Grouped, human-readable source config with metadata blocks.
- `build_dink.py` — Validates JSON, blocks committed Discord webhook URLs, catches bad filter values (like `deathIgnoredRegions: "false"`), and regenerates `team420-core.json`.
- `.gitignore` — Excludes local secret/override files (`*.local.json`, `*secrets*.json`, `webhooks.json`, `.env*`) and Python artifacts.

## How Team420 Members Import It

1. Open the **Raw** view of `team420-core.json` on `main` and copy the JSON (or point your Dynamic Config URL at the raw file).
2. In RuneLite's **Dink** plugin, import the config (`::dinkimport` or paste into the config importer).
3. Paste **your own** Discord webhook URL locally—never commit live webhook URLs back to the repo.
4. Adjust RSN/alt filtering (`nameFilterMode` / `deniedAccountTypes`) if you run dolo accounts or alts.

## Key Noise & Privacy Defaults

- **Loot:** `2M` GP minimum (`minLootValue` / `lootImageMinValue`), rarity + value intersection enabled, clue scrolls excluded from loot embeds to prevent double-posts.
- **KC & Combat Tasks:** No initial-KC spam, `250` KC interval, PBs kept, `HARD` minimum combat achievement tier.
- **Levels & Diaries:** Every `5` levels, virtual/combat level alerts off, `HARD` minimum diary difficulty.
- **PvP, Deaths & Trades:** `500k` PK minimum with friendly skips, `1M` death minimum (`TOA` in `deathSafeExceptions`), trades and GE notifications off by default.
- **Chat:** `notifyChat` off by default so clan/game chat doesn't flood embeds.

## Local Build & Lint

```bash
python3 build_dink.py
