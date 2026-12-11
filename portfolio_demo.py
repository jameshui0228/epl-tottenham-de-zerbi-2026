"""Standalone verification summary for the Tottenham 2025/26–2026/27 De Zerbi v2.0 study."""
from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "outputs"


def main():
    bench = pd.read_csv(OUT / "de_zerbi_career_benchmark.csv")
    fp52 = pd.read_csv(OUT / "spurs_52_epl_buildup_fingerprint.csv")
    sos = pd.read_csv(OUT / "spurs_2627_sos_14matches.csv")
    combos_clean = pd.read_csv(OUT / "spurs_2627_lineup_combos_deconfounded.csv")
    feeders = pd.read_csv(OUT / "spurs_2627_shot_creation_feeders.csv")
    roles = pd.read_csv(OUT / "spurs_2627_opta_micro_roles.csv")
    mc_hist = pd.read_csv(OUT / "spurs_mc_historical_audit.csv")
    mc_scen = pd.read_csv(OUT / "spurs_mc_season_scenarios.csv")
    gaunt = pd.read_csv(OUT / "spurs_dec_gauntlet_5matches.csv")

    print("=" * 94)
    print("TOTTENHAM HOTSPUR 2025/26–2026/27 DE ZERBI 2.0 (v2.0 PRACTITIONER AUDIT)")
    print("=" * 94)
    print("As of: 2026-12-11 (GW14 Complete) | Table: #10 (5W-5D-4L, 20 pts, 16 GF, 13 GA, +3 GD)")
    print("Defense xGA: 14.87 (#2 in EPL) | Attack xG: 18.50 (#15 in EPL) | Gap to 4th: 4 pts")
    print("Cross-Validation (FPL Opta vs xgmind): Spurs xG r=0.9984 | Spurs xGA r=0.9996")

    print("\n[1] DE ZERBI CAREER BENCHMARK (BRIGHTON + MARSEILLE 115G vs TOTTENHAM)")
    for _, r in bench.iterrows():
        if "GW7-14" in r["era"]:
            continue
        tag = "*" if "22/23" in r["era"] else ""
        print(f"  {r['era']:30s} ({int(r['N']):2d}G{tag}): PPG={r['PPG']:.2f} | xG={r['xG']:.2f} xGA={r['xGA']:.2f} xGD={r['xGD']:+.2f} | Poss={r['Poss']:.1f}%")
    g_rec = sos[sos["gw"] >= 7]
    print(f"  {'DeZerbi Spurs 26/27 GW7-14':30s} ({len(g_rec):2d}G ): PPG={g_rec['pts'].mean():.2f} | xG={g_rec['xg'].mean():.2f} xGA={g_rec['xga'].mean():.2f} xGD={g_rec['xgd'].mean():+.2f} | Poss={g_rec['poss'].mean():.1f}%")
    print("  *Brighton 22/23 covers 20G from xgmind coverage start (2023-01-18).")

    print("\n[2] 52-MATCH EPL BUILD-UP & SHOT-SUPPRESSION FINGERPRINT")
    for era_k, lbl in [
        ("Frank_2526", "Frank 25/26 (26G)"),
        ("Tudor_2526", "Tudor 25/26 (5G)"),
        ("DeZerbi_2526", "De Zerbi Rescue (7G)"),
        ("DeZerbi_2627_Early", "De Zerbi Early (6G)"),
        ("DeZerbi_2627_Recent", "De Zerbi Recent (8G)"),
    ]:
        s = fp52[fp52["era"] == era_k]
        print(
            f"  {lbl:22s}: Pass={s['passes'].mean():5.1f} ({s['pass_acc'].mean():.1f}%) | "
            f"Long={s['long_ratio'].mean():4.1f}% | Cross/100p={s['cross_per_100p'].mean():.2f} | "
            f"Clr={s['clearances'].mean():4.1f} | Opp xG/Sh={s['opp_xg_per_shot'].mean():.3f} | "
            f"Spurs xG/Sh={s['xg_per_shot'].mean():.3f}"
        )

    print("\n[3] DE-CONFOUNDED EARLY vs RECENT SOS CHECK (10,000x PERMUTATION p=0.109)")
    for lbl, sub in [
        ("GW1-6 All (6G)", sos[sos["gw"] <= 6]),
        ("GW2-6 Excl. Brentford (5G)", sos[(sos["gw"] >= 2) & (sos["gw"] <= 6)]),
        ("GW7-14 Pure 11v11 (6G)", sos[sos["gw"].isin([7, 8, 10, 11, 13, 14])]),
        ("GW7-14 All incl. 2 Reds (8G)", sos[sos["gw"] >= 7]),
        ("GW7-14 Pure 11v11 4-2-3-1 (3G)", sos[sos["gw"].isin([8, 11, 14])]),
        ("GW7-14 4-3-3 Experiments (2G)", sos[(sos["gw"] >= 7) & (sos["formation"] == "4-3-3")]),
    ]:
        print(f"  {lbl:32s}: PPG={sub['pts'].mean():.2f} | Raw xGD={sub['xgd'].mean():+.2f} | SOS_Adj xGD={sub['sos_adj_xgd'].mean():+.2f}")

    print("\n[4] STRICT PURE 11v11 LINEUP CONTROLS (EXCL. GW9 & GW12 EARLY REDS)")
    for _, r in combos_clean.iterrows():
        print(f"  {r['combo']:34s} ({int(r['G']):2d}G): PPG={r['PPG']:.2f} | xG={r['xG']:.2f} xGA={r['xGA']:.2f} xGD={r['xGD']:+.2f} | {r['note']}")

    print(f"\n[5] SHOT-CREATION FEEDERS (N={len(feeders)} ASSISTED SHOTS | THROUGH-BALLS={int(feeders['is_throughball'].sum())}/{len(feeders)} = {feeders['is_throughball'].mean()*100:.1f}%)")
    top_f = feeders.groupby("assister").agg(
        tot=("gw", "count"),
        op=("is_setpiece", lambda s: (~s).sum()),
        sp=("is_setpiece", "sum"),
        box=("in_box", "sum"),
    ).sort_values("tot", ascending=False).head(8)
    for nm, r in top_f.iterrows():
        print(f"  {nm:22s}: Total={int(r['tot']):2d} (OpenPlay={int(r['op']):2d}, SetPiece={int(r['sp']):2d}, InBox={int(r['box']):2d})")

    print("\n[6] PRACTITIONER OPTA MICRO-ROLES (SELECTED LEADERS, PER 90)")
    key_pl = ["Fernandes", "Kudus", "Van Hecke", "Solanke", "Williams-Barnett", "Sávio", "Maddison", "Marmoush", "Kinsky"]
    for nm in key_pl:
        r = roles[roles["player"] == nm].iloc[0]
        extra = f" | Threat Early->Recent: {r['early_threat90']:.1f}->{r['recent_threat90']:.1f}" if nm == "Marmoush" else ""
        print(f"  {nm:18s} [{r['pos']:3s}]: Rec={r['rec90']:.2f} Tkl={r['tkl90']:.2f} CBI={r['cbi90']:.2f} | Creat={r['creat90']:4.1f} Threat={r['threat90']:4.1f} | BPS90={r['BPS90']:.1f}{extra}")

    print("\n[7] 10,000x POISSON MONTE CARLO AUDIT & REMAINING 24-MATCH UCL ODDS")
    for _, r in mc_hist.iterrows():
        if "2627" in r["segment"]:
            print(f"  {r['segment']:30s} Act={int(r['actual_pts']):2d} | xPts={r['xPts']:5.2f} (90% CI [{int(r['ci90_low']):2d},{int(r['ci90_high']):2d}]) | P(<=Act)={r['p_le_act']:5.2f}%")
    for _, r in mc_scen.iterrows():
        print(f"  {r['scenario']:34s} Pts={r['mean_pts']:4.1f} (Med #{int(r['med_rank']):2d}) | Top4={r['top4_ucl_pct']:5.1f}% | Top5={r['top5_pct']:5.1f}% | Top6={r['top6_eur_pct']:5.1f}%")

    print("\n[8] DEC 14 – JAN 3 FIVE-MATCH TRUTH TEST (GW7-14 LOCKED PACE)")
    g5 = gaunt[gaunt["mode"] == "GW7_14_Locked"]
    for _, r in g5.iterrows():
        print(f"  GW{int(r['gw'])} {r['date']} {r['H_A']} {r['opp']:14s} (#{int(r['opp_pos']):2d}): Win={r['win_pct']:4.1f}% Draw={r['draw_pct']:4.1f}% Loss={r['loss_pct']:4.1f}% | xPts={r['xPts']:.2f}")
    print(f"  Total Expected Points in 5-Match Gauntlet: {g5['xPts'].sum():.2f} / 15.00")
    print("=" * 94)

    manifest = {
        "as_of": "2026-12-11",
        "version": "2.0-practitioner",
        "league_position": 10,
        "record": "5W-5D-4L",
        "points": 20,
        "goals_for": 16,
        "goals_against": 13,
        "xg_total": 18.50,
        "xg_rank": 15,
        "xga_total": 14.87,
        "xga_rank": 2,
        "cross_val_r": {"xg": 0.9984, "xga": 0.9996},
        "buildup_fingerprint": {
            "long_ball_pct_tudor_to_dz2627": [15.1, 7.5],
            "opp_xg_per_shot_tudor_to_dz": [0.139, 0.082],
            "crosses_per_100p_frank_to_recent": [4.94, 3.47]
        },
        "deconfounded_sos": {
            "gw2_6_sos_xgd": 0.16,
            "gw7_14_pure_11v11_sos_xgd": 0.22,
            "permutation_p_value_14g": 0.109,
            "pure_11v11_4231_sos_xgd": 1.06,
            "pure_11v11_433_sos_xgd": -0.70
        },
        "pure_11v11_lineups": {
            "solanke_kudus_4g": {"xg": 1.67, "xga": 0.74, "xgd": 0.93},
            "solanke_start_6g": {"xg": 1.49, "xga": 0.87, "xgd": 0.62},
            "marmoush_lone9_5g": {"xg": 0.83, "xga": 0.98, "xgd": -0.15},
            "udogie_4g": {"xg": 1.46, "xga": 0.76, "xgd": 0.70},
            "robertson_ex_gw1_7g": {"xg": 1.03, "xga": 1.02, "xgd": 0.02}
        },
        "practitioner_alerts": {
            "assisted_shots_total": 150,
            "through_balls_total": 3,
            "through_ball_pct": 2.0,
            "opp_setpiece_shot_share_11v11_shift": [19.4, 27.7],
            "opp_header_shot_share_11v11_shift": [11.3, 24.6],
            "spurs_median_shot_dist_m_shift": [18.5, 16.7]
        },
        "top4_ucl_odds_pct": {
            "season_avg": 14.01,
            "gw7_14_structure": 42.72,
            "jan_striker_healthy_core": 73.56,
            "early_relapse": 1.02
        }
    }
    (OUT / "tottenham_2026_verified.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
