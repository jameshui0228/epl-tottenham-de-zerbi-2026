# How an Attacking Zealot Built the Premier League's #2 Defense: Roberto De Zerbi's Tottenham 2.0
### Breaking a 115-Match Career xGA Ceiling, 370 Real 2D Shot Coordinates, Early (GW1–6) vs. Recent (GW7–14) 11v11/SOS Audit & 10,000x Champions League Simulation

[한국어 README 보기](README.ko.md) · [KU-SDA Magazine Feature (Korean Markdown)](ku_sda_tottenham_de_zerbi_2026.md) · [Print PDF (12p)](ku_sda_tottenham_de_zerbi_2026.pdf)

---

## Executive Summary (As of December 11, 2026 — EPL GW14 Complete)

Sitting **10th in the Premier League (`20 pts`, `5W-5D-4L`, `16 GF / 13 GA`)**—just **4 points off 4th place** with **zero European midweek fixture load**—Roberto De Zerbi's Tottenham Hotspur embody the sharpest statistical paradox in England: the **#2 defense (`14.87 xGA`)** paired with the **#15 attack (`18.50 xG`)**, following a jarring split between a winless opening six games (`3 pts`, `0.50 PPG`) and a surging eight-game run (`17 pts`, `2.12 PPG`, `4` clean sheets).

Using **115 career De Zerbi league matches** at Brighton & Marseille, all **67 Tottenham 2025/26–2026/27 raw ESPN match JSONs** (including **370 exact `(x, y)` 2D shot coordinates**), **565 Official Premier League FPL Opta player-match logs** (`r = 0.9984 / 0.9996` cross-validated vs. `xgmind`), primary 2026 interviews, and **10,000x Poisson Monte Carlo simulations**, this study dissects both De Zerbi's tactical philosophy and Spurs' real trajectory.

### Five Core Findings

1. **De Zerbi Shattered His 4-Season, 115-Match `xGA` Floor (`1.37–1.49 → 0.78–0.79`)**
   - Across Brighton (`1.41`, `1.49`) and Marseille (`1.37`, `1.40`), De Zerbi's `xGA` never dipped below `1.37`. At Spurs—retaining set-piece specialist **Andreas Georgson** and PhD GK coach **Fabian Otte**, adding Brighton dual-lineage assistant **Andrew Crofts**, investing `£330M` in a press-resistant spine (`Kinský–Van Hecke–Van de Ven–Tonali–Mateus Fernandes–Robertson`), and deploying **chameleon possession (`79.4%` vs Palace, `38.9%` vs #1 Arsenal)**—his `xGA` plunged to `0.78` (25/26 rescue) and `0.79` (GW7–14; `0.85` across all 13 matches post-GW1).
2. **Early (`3 pts`) vs. Recent (`17 pts`) Is Half Variance/Reds, Half True Tactical Leap**
   - In GW1–6, excluding Opening Day Brentford (`3.87 xGA`, `26%` of season total), Spurs already posted `0.94 xGA / +0.27 xGD` in GW2–6 but hit a **bottom-`6.18%` Monte Carlo luck tail** (`3 pts` vs `7.85 xPts`).
   - In GW7–14, two wins featured early opponent reds (Palace `13'`, Sunderland `12'`). Controlling for BOTH red cards AND opponent strength (`Leave-Spurs-Out SOS`), Spurs' **pure 11v11 `4-2-3-1` matches (Chelsea, Ipswich, Arsenal)** delivered **`2.33 PPG`, `1.64 xG / 0.62 xGA`, `SOS-Adj xGD +1.06`**, whereas both **`4-3-3` experiments** (Leeds, Fulham — without Solanke/Maddison) crashed to **`0.61 xG / 1.40 xGA` (`-0.79 xGD`)**.
3. **370 Exact 2D Shot Coordinates Prove Spatial Evolution**
   - Spurs' shots inside the penalty box jumped from **`53.6% → 61.6%` (`+8.0%p`)**, while opponent shots allowed plunged **`14.5 → 9.2/G` (`-37%`)**.
4. **The #15 Attack Bottleneck: Solanke's Invisible Gravity & Marmoush's Lone-#9 Trap**
   - **Dominic Solanke starts (`8G`)**: team `xG 1.72 / xGA 0.76` (`+0.96 xGD`; **`+1.28`** alongside Kudus). **Omar Marmoush lone #9 (`5G`, no Solanke)**: team **`xG 0.83` (cut in half!) · `-0.15 xGD`**.
   - YoY Opta `BPS/90` improved for **15 of 18 Spurs players** (every defender & GK rose: Udogie `+10.7`, Kudus `+8.4`, Kinský `+7.1`, Robertson `+5.9`, Van de Ven `+4.8`), with **Marmoush (`-7.2`)** the sole major casualty. Meanwhile **James Maddison (`33.6 BPS/90`, #1)** and **18-year-old Luca Williams-Barnett (`30.1 BPS/90`, #2; `0.56 xGI/90`, #1)** unlocked open-play box goals (`4` in GW11–14 vs `0` in GW7–10).
5. **10,000x Full-League Simulation: Top-4 (UCL) Odds Jump `14.0% → 73.6%` With a Jan #9**
   - Across all `240` remaining fixtures, maintaining season averages yields `14.0%` Top-4 odds (`56.2 pts`); locking GW7–14 structure lifts Top-4 odds to **`42.7%`** (`62.2 pts`, `#5`); returning injured creators + a January clinical #9 (`Samu Aghehowa` / `Gustavo Varela` / `Vangelis Pavlidis`, `1.82 xG`) propels Spurs to **`73.6%` Top-4 (`67.3 pts`, `#3`, `89.9%` Top-6)**—hinging on the **Dec 14–Jan 3 five-match truth test** (`8.16 / 15 xPts` vs Hull, Liverpool, Bournemouth, Brighton, Man City).

---

## Quick Verification & Reproduction

```bash
python3 portfolio_demo.py
pip install -r requirements.txt
python3 scripts/reproduce_all_charts.py
```

## Key Visuals

![De Zerbi Career Evolution & 52-Match Spurs Trajectory](outputs/fig1_de_zerbi_career_evolution.png)
![370 Real 2D Shot Coordinates: Early vs Recent](outputs/fig3_2d_shot_map_early_vs_recent.png)
![Lineup Gravity & Attacking Bottleneck](outputs/fig5_lineup_gravity_and_attack_bottleneck.png)
![10,000x Monte Carlo Audit & Top-4 Odds](outputs/fig7_monte_carlo_audit_and_ucl_odds.png)
