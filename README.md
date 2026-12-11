# How an Attacking Zealot Built the Premier League's #2 Defense: Roberto De Zerbi's Tottenham 2.0
### Quantifying a 52-Match Build-Up Fingerprint, De-Confounded Pure 11v11 Controls (`p = 0.109`), 370 Real 2D Shots, 150 Assisted-Shot Chains & a 5-Match Opposition Playbook

[한국어 README 보기](README.ko.md) · [KU-SDA Magazine Feature (Korean Markdown)](ku_sda_tottenham_de_zerbi_2026.md) · [Print PDF (13p)](ku_sda_tottenham_de_zerbi_2026.pdf)

---

## Executive Summary (As of December 11, 2026 — EPL GW14 Complete · v2.0 Practitioner Edition)

Sitting **10th in the Premier League (`20 pts`, `5W-5D-4L`, `16 GF / 13 GA`)**—just **4 points off 4th place** with **zero European midweek load**—Roberto De Zerbi's Tottenham Hotspur embody England's sharpest tactical paradox: the **#2 defense (`14.87 xGA`)** paired with the **#15 attack (`18.50 xG`)**, following a jarring flip from winless GW1–6 (`3 pts`) to surging GW7–14 (`17 pts`, `4` clean sheets).

Combining **115 career De Zerbi league matches** at Brighton & Marseille, all **67 Tottenham 2025/26–2026/27 raw ESPN match JSONs** (52-match EPL build-up metrics, **370 exact `(x, y)` 2D shot coordinates**, **150 assisted-shot key-pass chains**), **565 Official FPL Opta player logs** (`r = 0.9984 / 0.9996` cross-validated vs `xgmind`), primary 2026 interviews, and **10,000x Poisson Monte Carlo simulations**, this v2.0 practitioner audit strips away red-card and Opening Day confounders to expose what truly changed—and two new red flags.

### Five Core Findings

1. **Breaking a 115-Match `xGA` Floor (`1.37–1.49 → 0.78–0.79`) & Quantifying the 52-Match Build-Up Fingerprint**
   - Across Brighton (`22/23` 20G* `1.41`, `23/24` `1.49`) and Marseille (`1.37`, `1.40`), De Zerbi never dipped below `1.37 xGA`. At Spurs—retaining set-piece coach **Andreas Georgson** and GK PhD **Fabian Otte**, adding **Andrew Crofts**, investing `£330M` in a press-resistant spine, and flexing from `79.4%` possession (`5` clearances, `2.2%` long balls vs Palace) to `38.9%` (`25` clearances, `14.2%` long balls vs #1 Arsenal)—his `xGA` dropped to `0.78–0.79` (`0.85` post-GW1).
   - Across 52 EPL games, Spurs **halved their long-ball share (`Tudor 15.1% → De Zerbi 26/27 7.5%`)**, trimmed crosses per 100 passes (`4.94 → 3.47`), and **crushed opponent shot quality (`Opp xG/Sh`) by `-41%` (`0.139 → 0.077–0.082`)**.
2. **Honest De-Confounded Audit: Only `+0.06` Pure 11v11 Gap (`p = 0.109`) — Formation Is the Real Divider**
   - Excluding GW1 Brentford (`3.87 xGA`, `26%` of season total), GW2–6 already posted **`SOS-Adj xGD +0.16`** (`0.94 xGA`) under a bottom-`6.14%` luck curse (`3 pts` vs `7.76 xPts`).
   - Stripping GW9 (`13'` red) and GW12 (`12'` red—where Spurs stalled at `10–6` shots over 78 minutes of 11v10), **GW7–14 Pure 11v11 (`6G`) averages `SOS-Adj +0.22`**—only `+0.06` above GW2–6 (`10,000x permutation p = 0.109`).
   - The true structural gulf is tactical: **Pure 11v11 `4-2-3-1` (`3G`: Chelsea, Ipswich, Arsenal)** delivered **`2.33 PPG`, `1.64 xG / 0.62 xGA`, `SOS-Adj +1.06`**, while both **`4-3-3` experiments** (Leeds `32` clearances, Fulham `0.49 xG`) collapsed to **`0.61 xG / 1.40 xGA` (`SOS-Adj -0.70`)**.
3. **370 Real 2D Shots: Sharper Attack (`18.5m → 16.7m`), New Aerial/Set-Piece Warning (`24.6%` Headers)**
   - Spurs pulled median shot distance inside the box (`18.5m → 16.7m` in 11v11) and unlocked fast-break shots (`0 → 3`), cutting opponent shots `-37%` (`14.5 → 9.2/G`).
   - Yet in Pure 11v11, **opponent set-piece shot share jumped `19.4% → 27.7%`** and **opponent header share more than doubled `11.3% → 24.6%`**—foreshadowing Gabriel's `74'` FK header for Arsenal.
4. **Pure 11v11 Lineups, the ‘Through-Ball Desert’ (`3/150`), and Opta Practitioner Role Map**
   - Under strict Pure 11v11 controls: **Solanke+Kudus (`4G`: `1.67 xG / 0.74 xGA, +0.93`)**, **Solanke start (`6G`: `1.49 / 0.87, +0.62`; `2.22 CBI/90`, 10× Marmoush's `0.22`)**, and **Udogie (`4G`: `1.46 / 0.76, +0.70`)** dominate **Marmoush lone #9 (`5G`: `0.83 / 0.98, -0.15`)**.
   - Across `150` assisted shots, only **`3` (`2.0%`)** came from through-balls (`0/55` GW1–6 → `3/95` GW7–14), with **zero teammates creating `3+` chances for Solanke** (`Maddison` & `Fernandes` at `0`). Meanwhile **CB Jan Paul van Hecke ranked `#4` (`12` key passes, `100%` open play)**, **Mateus Fernandes (`£85M`)** led tackles (`3.76/90`) while ranking `#3` in creativity (`31.7/90`), **Sávio** led creativity (`40.2/90`) before injury, **18yo Luca Williams-Barnett** led threat (`48.8/90`), and **Marmoush's `Threat/90` nearly doubled (`14.4 → 27.2`)** in GW7–14 once freed from lone-#9 duty.
5. **5-Match Dec 14–Jan 3 Pre-Match Playbook & 10,000x UCL Odds (`14.0% → 73.6%`)**
   - Includes a match-by-match tactical playbook for **Hull (A), Liverpool (A), Bournemouth (H, `#2` xGD trap!), Brighton (H), and Man City (A)** (`8.16 / 15 xPts`), alongside remaining 240-fixture Top-4 probabilities (`14.0%` season avg → `42.7%` GW7–14 locked → **`73.6%`, `67.3 pts`, `#3`** with returning creators + a Jan clinical #9).

---

## Quick Verification & Reproduction

```bash
python3 portfolio_demo.py
pip install -r requirements.txt
python3 scripts/reproduce_all_charts.py
```

## Key Visuals (v2.0)

![De Zerbi 115G Evolution & 52G Build-Up Fingerprint](outputs/fig1_de_zerbi_career_evolution.png)
![370 Real 2D Shot Coordinates & Aerial Red Flag](outputs/fig3_2d_shot_map_early_vs_recent.png)
![De-Confounded 11v11 Lineups & 150-Shot Feeder Bottleneck](outputs/fig5_lineup_gravity_and_attack_bottleneck.png)
![Opta Practitioner Role Matrix & YoY BPS/90](outputs/fig6_yoy_bps_and_goal_scoring_shift.png)
