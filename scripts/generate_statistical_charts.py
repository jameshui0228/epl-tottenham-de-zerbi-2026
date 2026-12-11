"""Generate clean, high-readability statistical charts fig5–fig8 (The Athletic / KU-SDA style)."""
from pathlib import Path
import warnings
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

warnings.filterwarnings("ignore", category=UserWarning)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "outputs"

plt.rcParams["font.family"] = "Apple SD Gothic Neo"
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.facecolor"] = "#FFFFFF"
plt.rcParams["axes.facecolor"] = "#FFFFFF"
plt.rcParams["axes.edgecolor"] = "#CBD5E1"
plt.rcParams["axes.linewidth"] = 0.9
plt.rcParams["axes.spines.top"] = False
plt.rcParams["axes.spines.right"] = False

C_NAVY = "#132257"
C_TEAL = "#0D9488"
C_RED = "#C8102E"
C_AMBER = "#D97706"
C_SLATE = "#64748B"
C_BG = "#F8FAFC"

onoff = pd.read_csv(OUT / "spurs_2627_player_onoff.csv")
yoy = pd.read_csv(OUT / "spurs_yoy_bps90.csv")
goals = pd.read_csv(OUT / "spurs_67_goals_taxonomy.csv")
mc_scen = pd.read_csv(OUT / "spurs_mc_season_scenarios.csv")
mc_npz = np.load(OUT / "spurs_mc_dists.npz")
gaunt = pd.read_csv(OUT / "spurs_dec_gauntlet_5matches.csv")
sens = pd.read_csv(OUT / "spurs_xg_lift_sensitivity.csv")

# =============================================================================
# FIG 5: Focused 8-Row Lineup Gravity + Clean Player Efficiency Scatter
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 5.8), dpi=260, gridspec_kw={"width_ratios": [1.12, 1.0]})
fig.subplots_adjust(left=0.19, right=0.97, top=0.81, bottom=0.14, wspace=0.24)
fig.suptitle("공격 15위의 해답: 솔란케의 ‘중력’과 마르무시 단독 9번의 함정",
             fontsize=15.2, fontweight="bold", color=C_NAVY, y=0.95)
fig.text(0.5, 0.885,
         "좌측: 핵심 선발 조합별 팀 기대득점(xG)·순기대득실차(xGD)  |  우측: 핵심 선수 90분당 공격기여(xGI/90) vs Opta BPS/90",
         ha="center", fontsize=9.8, color=C_SLATE)

sel_rows = [
    ("최근 4-2-3-1 주력 (5G)", 1.95, 1.41),
    ("솔란케 + 쿠두스 동반 (6G)", 1.92, 1.28),
    ("솔란케 최전방 선발 (8G)", 1.72, 0.96),
    ("18세 윌리엄스-바넷 (3G)", 1.56, 0.81),
    ("LB: 우도기 선발 (4G)", 1.46, 0.70),
    ("LB: 로버트슨 선발 (10G)", 1.27, 0.08),
    ("마르무시 단독 9번 (5G)", 0.83, -0.15),
    ("최근 4-3-3 실험 (2G)", 0.61, -0.80),
]
y = np.arange(len(sel_rows))
h = 0.36
ax1.set_facecolor(C_BG)
ax1.grid(True, axis="x", ls="--", alpha=0.28, color="#94A3B8")
ax1.axvline(0, color="#334155", lw=1.1)

xgs = [r[1] for r in sel_rows]
xgds = [r[2] for r in sel_rows]
ax1.barh(y - h/2, xgs, height=h, color=C_NAVY, alpha=0.75, label="팀 기대득점 (xG/G)")
ax1.barh(y + h/2, xgds, height=h, color=[C_TEAL if v >= 0 else C_RED for v in xgds], alpha=0.92, label="팀 순기대득실차 (xGD/G)")

for i, (lbl, xg, xgd) in enumerate(sel_rows):
    ax1.text(xg + 0.04, i - h/2, f"xG {xg:.2f}", va="center", ha="left", fontsize=8.6, color=C_NAVY, fontweight="bold")
    ax1.text(xgd + (0.04 if xgd >= 0 else -0.04), i + h/2, f"{xgd:+.2f}", va="center",
             ha="left" if xgd >= 0 else "right", fontsize=8.6, fontweight="bold", color=C_TEAL if xgd >= 0 else C_RED)

ax1.set_yticks(y)
ax1.set_yticklabels([r[0] for r in sel_rows], fontsize=9.2, fontweight="bold", color="#1E293B")
ax1.invert_yaxis()
ax1.set_xlim(-1.18, 2.52)
ax1.set_xlabel("경기당 골 기대치 (xG · xGD)", fontsize=9.8, fontweight="bold", color=C_NAVY)
ax1.set_title("① 포메이션·선발 조합별 공수 지배력", fontsize=11.0, fontweight="bold", color=C_NAVY, pad=10)
ax1.legend(loc="lower right", fontsize=8.6, frameon=True, facecolor="white")
ax1.tick_params(axis="x", labelsize=9.0)

# Right: Clean Scatter labeling ONLY the 9 headline players!
ax2.set_facecolor(C_BG)
ax2.grid(True, ls="--", alpha=0.28, color="#94A3B8")
ax2.axhspan(28.5, 36.5, color=C_TEAL, alpha=0.09)
ax2.text(0.03, 35.4, "후반기 급부상 핵심 엔진\n매디슨(33.6) · 18세 윌리엄스-바넷(30.1)",
         ha="left", va="top", fontsize=8.8, fontweight="bold", color=C_TEAL)

focus_p = {
    "Maddison": ("매디슨", (-10, -16), "center"),
    "Williams-Barnett": ("윌리엄스-바넷(18세)", (-10, -18), "right"),
    "Solanke": ("솔란케", (0, -18), "center"),
    "Kudus": ("쿠두스", (10, 6), "left"),
    "Robertson": ("로버트슨(4도움)", (-10, 8), "right"),
    "Sávio": ("사비뉴(부상)", (8, 4), "left"),
    "Udogie": ("우도기", (10, 4), "left"),
    "Tonali": ("토날리(£100M)", (10, -12), "left"),
    "Marmoush": ("마르무시", (-6, -18), "center"),
}
pos_col = {"FWD": C_RED, "MID": C_NAVY, "DEF": C_TEAL}
sub_p = onoff[onoff["pos"].isin(["FWD", "MID", "DEF"]) & (onoff["mins"] >= 230)]
for _, r in sub_p.iterrows():
    nm = r["player"]
    is_f = nm in focus_p
    col = pos_col.get(r["pos"], C_SLATE) if is_f else "#CBD5E1"
    sz = max(75, r["recent_mins"] * 0.36) if is_f else 50
    ax2.scatter(r["xGI90"], r["BPS90"], s=sz, c=col, alpha=0.90 if is_f else 0.55,
                edgecolors="#0F172A" if is_f else "white", lw=1.2 if is_f else 0.6, zorder=5 if is_f else 3)
    if is_f:
        lbl, off, ha = focus_p[nm]
        ax2.annotate(lbl, (r["xGI90"], r["BPS90"]), xytext=off, textcoords="offset points", ha=ha,
                     fontsize=8.8, fontweight="bold",
                     color=C_RED if nm == "Marmoush" else (C_TEAL if nm in ("Maddison", "Williams-Barnett") else "#1E293B"))

ax2.set_xlim(0.0, 0.64)
ax2.set_ylim(13.5, 36.5)
ax2.set_xlabel("90분당 기대공격포인트 (xG + xA / 90)", fontsize=9.8, fontweight="bold", color=C_NAVY)
ax2.set_ylabel("90분당 Opta 종합 영향력 (BPS/90)", fontsize=9.8, fontweight="bold", color=C_NAVY)
ax2.set_title("② 핵심 선수 효율 vs 종합 영향력 (원 크기=최근 출전)", fontsize=10.8, fontweight="bold", color=C_NAVY, pad=10)
ax2.legend(handles=[
    patches.Patch(color=C_RED, label="공격수"),
    patches.Patch(color=C_NAVY, label="미드필더"),
    patches.Patch(color=C_TEAL, label="수비수"),
], loc="lower right", fontsize=8.5, frameon=True, facecolor="white")
ax2.tick_params(labelsize=9.0)

fig.text(0.97, 0.02, "Data: Official FPL Opta (565 Player-Match Logs, GW1–14) & ESPN Starting XIs | KU-SDA 분석",
         ha="right", fontsize=8.2, color=C_SLATE)
fig.savefig(OUT / "fig5_lineup_gravity_and_attack_bottleneck.png", dpi=260)
plt.close(fig)

# =============================================================================
# FIG 6: YoY BPS/90 Surge (15 of 18 Up) + 3-Stage Scored Goal Evolution
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 6.1), dpi=260, gridspec_kw={"width_ratios": [1.18, 1.0]})
fig.subplots_adjust(left=0.14, right=0.97, top=0.80, bottom=0.12, wspace=0.24)
fig.suptitle("선수단 집단 반등(18명 중 15명 상승)과 26/27 득점 경로의 진화",
             fontsize=15.2, fontweight="bold", color=C_NAVY, y=0.95)
fig.text(0.5, 0.885,
         "좌측: 지난 시즌 대비 Opta BPS/90 변화 (수비·GK 전원 상승, 마르무시만 급락)  |  우측: 오픈플레이 박스 안 득점 해금 과정",
         ha="center", fontsize=9.7, color=C_SLATE)

yoy_s = yoy.sort_values("delta_bps90", ascending=True).reset_index(drop=True)
kr_yoy = {
    "Marmoush": "마르무시 [FWD]", "Bentancur": "벤탕쿠르 [MID]", "Tonali": "토날리 [MID]",
    "Solanke": "솔란케 [FWD]", "Fernandes": "페르난데스 [MID]", "Tel": "텔 [MID]",
    "Van Hecke": "판 헤케 [DEF]", "Pedro Porro": "포로 [DEF]", "Gallagher": "갤러거 [MID]",
    "Gray": "그레이 [MID]", "Senesi": "세네시 [DEF]", "Bergvall": "베리발 [MID]",
    "Van de Ven": "판 더 펜 [DEF]", "Robertson": "로버트슨 [DEF]", "Sávio": "사비뉴 [MID]",
    "Kinsky": "킨스키 [GK]", "Kudus": "쿠두스 [MID]", "Udogie": "우도기 [DEF]"
}
y_pos = np.arange(len(yoy_s))
cols_y = [C_RED if v < -1.0 else (C_SLATE if abs(v) <= 0.5 else (C_TEAL if p in ("DEF", "GK") else C_NAVY))
          for v, p in zip(yoy_s["delta_bps90"], yoy_s["pos"])]
ax1.set_facecolor(C_BG)
ax1.grid(True, axis="x", ls="--", alpha=0.28, color="#94A3B8")
ax1.axvline(0, color="#334155", lw=1.0)
ax1.barh(y_pos, yoy_s["delta_bps90"], height=0.68, color=cols_y, alpha=0.90)

for i, r in yoy_s.iterrows():
    v = r["delta_bps90"]
    ax1.text(v + (0.28 if v >= 0 else -0.28), i, f"{v:+.1f}", va="center",
             ha="left" if v >= 0 else "right", fontsize=8.4, fontweight="bold",
             color=C_RED if v < -1 else "#1E293B")

ax1.axhspan(-0.5, 0.5, color=C_RED, alpha=0.10)
ax1.annotate("유일한 급락(-7.2)\n단독 9번 기용 여파", xy=(-7.2, 0.45), xytext=(-7.8, 3.6),
             fontsize=8.6, fontweight="bold", color=C_RED,
             arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.0),
             bbox=dict(boxstyle="round,pad=0.24", fc="white", ec=C_RED, lw=0.9))

ax1.set_yticks(y_pos)
ax1.set_yticklabels([kr_yoy.get(x, x) for x in yoy_s["player"]], fontsize=8.6, color="#1E293B")
ax1.set_xlim(-9.6, 12.8)
ax1.set_xlabel("25/26 대비 26/27 Opta BPS/90 증감", fontsize=9.6, fontweight="bold", color=C_NAVY)
ax1.set_title("① 25/26 → 26/27 선수별 BPS/90 (18명 중 15명↑)", fontsize=10.8, fontweight="bold", color=C_NAVY, pad=10)
ax1.legend(handles=[
    patches.Patch(color=C_TEAL, label="수비·GK (전원↑)"),
    patches.Patch(color=C_NAVY, label="미드필더·공격수↑"),
    patches.Patch(color=C_RED, label="하락"),
], loc="lower right", fontsize=8.2, frameon=True, facecolor="white")
ax1.tick_params(axis="x", labelsize=9.0)

# Right: 3-Stage Scored Goal Evolution (legend neatly placed at top outside bars!)
epl_g = goals[goals["league"] == "eng.1"].copy()
g26_sc = epl_g[(epl_g["season"] == 2026) & (epl_g["side"] == "SPURS")].copy()
g26_sc["subphase"] = np.where(g26_sc["gw"] <= 6, "초반 GW1–6\n(6G · 3골)",
                     np.where(g26_sc["gw"] <= 10, "전환기 GW7–10\n(4G · 7골)", "완성기 GW11–14\n(4G · 6골)"))
cats_sc = ["OpenPlay_Box", "OutsideBox_Long", "SetPiece_Corner", "SetPiece_FK", "Own_Goal"]
cat_kr = {"OpenPlay_Box": "오픈플레이 박스 안", "OutsideBox_Long": "박스 밖 중거리", "SetPiece_Corner": "코너킥", "SetPiece_FK": "프리킥", "Own_Goal": "자책골"}
cat_col = {"OpenPlay_Box": C_TEAL, "OutsideBox_Long": C_AMBER, "SetPiece_Corner": C_NAVY, "SetPiece_FK": "#3B82F6", "Own_Goal": "#94A3B8"}
phases_ord = ["초반 GW1–6\n(6G · 3골)", "전환기 GW7–10\n(4G · 7골)", "완성기 GW11–14\n(4G · 6골)"]
ct_sc = pd.crosstab(g26_sc["subphase"], g26_sc["category"]).reindex(index=phases_ord, columns=cats_sc, fill_value=0)

ax2.set_facecolor(C_BG)
ax2.grid(True, axis="y", ls="--", alpha=0.28, color="#94A3B8")
x_p = np.arange(3)
bottom = np.zeros(3)
for c in cats_sc:
    vals = ct_sc[c].values
    ax2.bar(x_p, vals, bottom=bottom, width=0.50, color=cat_col[c], alpha=0.92, label=cat_kr[c], edgecolor="white", lw=1.0)
    for xi, v in enumerate(vals):
        if v > 0:
            ax2.text(xi, bottom[xi] + v / 2, f"{int(v)}골", ha="center", va="center",
                     fontsize=9.2, fontweight="bold", color="white" if c != "Own_Goal" else "#0F172A")
    bottom += vals

ax2.annotate("오픈플레이 박스 안 0골!\n(중거리 4 · 코너 2 · 자책 1)", xy=(1, 7.1), xytext=(0.48, 8.7),
             fontsize=8.6, fontweight="bold", color=C_AMBER, ha="center",
             arrowprops=dict(arrowstyle="->", color=C_AMBER, lw=1.0),
             bbox=dict(boxstyle="round,pad=0.24", fc="white", ec=C_AMBER, lw=0.9))
ax2.annotate("매디슨·윌리엄스-바넷 합류\n→ 박스 안 4골 폭발!", xy=(2, 6.1), xytext=(1.88, 8.4),
             fontsize=8.6, fontweight="bold", color=C_TEAL, ha="center",
             arrowprops=dict(arrowstyle="->", color=C_TEAL, lw=1.0),
             bbox=dict(boxstyle="round,pad=0.24", fc="white", ec=C_TEAL, lw=0.9))

ax2.set_xticks(x_p)
ax2.set_xticklabels(phases_ord, fontsize=9.2, fontweight="bold", color="#1E293B")
ax2.set_ylim(0, 11.4)
ax2.set_ylabel("득점 수 (골)", fontsize=9.6, fontweight="bold", color=C_NAVY)
ax2.set_title("② 26/27 토트넘 득점 경로의 3단계 진화 (총 16골)", fontsize=10.8, fontweight="bold", color=C_NAVY, pad=10)
ax2.legend(loc="upper center", bbox_to_anchor=(0.5, 1.00), ncol=3, fontsize=8.0, frameon=True, facecolor="white")
ax2.tick_params(axis="y", labelsize=9.0)

fig.text(0.97, 0.02, "Data: Official FPL Opta (25/26 vs 26/27, min>=450 in 25/26) & ESPN Goal Play-by-Play | KU-SDA 분석",
         ha="right", fontsize=8.2, color=C_SLATE)
fig.savefig(OUT / "fig6_yoy_bps_and_goal_scoring_shift.png", dpi=260)
plt.close(fig)

# =============================================================================
# FIG 7: 10,000x Monte Carlo Audit + Clean 4-Scenario Top-4 Odds
# =============================================================================
fig = plt.figure(figsize=(12.0, 6.0), dpi=260)
gs = fig.add_gridspec(2, 2, width_ratios=[0.95, 1.30], wspace=0.26, hspace=0.44,
                      left=0.07, right=0.97, top=0.81, bottom=0.12)
fig.suptitle("10,000회 포아송 시뮬레이션: 초반 ‘하위 6.2% 불운’과 챔스(Top 4) 확률",
             fontsize=15.0, fontweight="bold", color=C_NAVY, y=0.95)
fig.text(0.5, 0.885,
         "좌측: 초반 6R·최근 8R 기대 승점 분포 검증  |  우측: 잔여 240경기 EPL 전 구단 시뮬레이션(유럽대항전 미출전)",
         ha="center", fontsize=9.8, color=C_SLATE)

axLT = fig.add_subplot(gs[0, 0])
axLT.set_facecolor(C_BG)
d_early = mc_npz["hist_DeZerbi_2627_GW1_6 (6G)"]
axLT.hist(d_early, bins=np.arange(0, 18) - 0.5, density=True, color=C_RED, alpha=0.52, edgecolor="white", lw=0.7)
axLT.axvline(d_early.mean(), color=C_NAVY, ls="--", lw=1.8)
axLT.axvline(3, color=C_RED, lw=2.6)
axLT.text(7.85 + 0.35, 0.145, "기대 7.85점", fontsize=8.5, fontweight="bold", color=C_NAVY, va="top")
axLT.text(3.3, 0.145, "실제 3점\n(하위 6.2%)", fontsize=8.5, fontweight="bold", color=C_RED, va="top")
axLT.set_xlim(0, 16)
axLT.set_ylim(0, 0.165)
axLT.set_ylabel("확률 밀도", fontsize=9.0, fontweight="bold", color=C_NAVY)
axLT.set_title("① 초반 6경기(GW1–6) 승점 검증", fontsize=10.4, fontweight="bold", color=C_NAVY, pad=6)
axLT.tick_params(labelsize=8.6)

axLB = fig.add_subplot(gs[1, 0])
axLB.set_facecolor(C_BG)
d_rec = mc_npz["hist_DeZerbi_2627_GW7_14 (8G)"]
axLB.hist(d_rec, bins=np.arange(4, 25) - 0.5, density=True, color=C_TEAL, alpha=0.58, edgecolor="white", lw=0.7)
axLB.axvline(d_rec.mean(), color=C_NAVY, ls="--", lw=1.8)
axLB.axvline(17, color=C_TEAL, lw=2.6)
axLB.text(13.4, 0.145, "기대 13.80점", fontsize=8.5, fontweight="bold", color=C_NAVY, va="top", ha="right")
axLB.text(17.3, 0.145, "실제 17점\n(상위 19.3%)", fontsize=8.5, fontweight="bold", color=C_TEAL, va="top")
axLB.set_xlim(5, 23)
axLB.set_ylim(0, 0.165)
axLB.set_xlabel("시뮬레이션 승점", fontsize=9.2, fontweight="bold", color=C_NAVY)
axLB.set_ylabel("확률 밀도", fontsize=9.0, fontweight="bold", color=C_NAVY)
axLB.set_title("② 최근 8경기(GW7–14) 승점 검증", fontsize=10.4, fontweight="bold", color=C_NAVY, pad=6)
axLB.tick_params(labelsize=8.6)

axR = fig.add_subplot(gs[:, 1])
axR.set_facecolor(C_BG)
axR.grid(True, axis="x", ls="--", alpha=0.28, color="#94A3B8")
scen_order = [
    ("C_Jan_Striker_Plus_Healthy_Core", "C. 주전 복귀 + 1월 9번\n(xG 1.82 / xGA 0.88)", C_TEAL),
    ("B_GW7_14_True_Structure", "B. 최근 8R 체질 유지\n(xG 1.48 / xGA 0.88)", C_NAVY),
    ("A_Season_Avg_Pace", "A. 시즌 평균 유지\n(xG 1.32 / xGA 1.06)", C_AMBER),
    ("D_Early_GW1_6_Relapse", "D. 초반 6R 회귀\n(xG 1.15 / xGA 1.38)", C_RED),
]
axR.axvline(64, color=C_TEAL, ls="--", lw=1.5, alpha=0.85, zorder=2)
axR.text(64.8, 3.25, "챔스권(Top 4) 기준\n(약 64점)", ha="left", va="center", fontsize=8.8, fontweight="bold", color=C_TEAL,
         bbox=dict(boxstyle="round,pad=0.20", fc="white", ec=C_TEAL, alpha=0.92, lw=0.8))

for i, (key, lbl, col) in enumerate(scen_order):
    pts = mc_npz[f"pts_{key}"]
    row = mc_scen[mc_scen["scenario"] == key].iloc[0]
    p10, p25, med, p75, p90 = np.percentile(pts, [10, 25, 50, 75, 90])
    axR.plot([p10, p90], [i, i], color=col, lw=2.5, alpha=0.55, zorder=3)
    axR.plot([p25, p75], [i, i], color=col, lw=12.0, solid_capstyle="butt", alpha=0.92, zorder=4)
    axR.scatter([row["mean_pts"]], [i], s=80, c="white", edgecolors=col, lw=2.2, zorder=6)
    txt = f"{row['mean_pts']:.1f}점 (#{int(row['med_rank'])}) · Top 4 {row['top4_ucl_pct']:.1f}%"
    axR.text(row["mean_pts"], i - 0.27, txt, ha="center", va="bottom", fontsize=9.0, fontweight="bold", color=col,
             bbox=dict(boxstyle="round,pad=0.14", fc=C_BG, ec="none", alpha=0.90), zorder=7)

axR.set_yticks(range(4))
axR.set_yticklabels([s[1] for s in scen_order], fontsize=9.2, fontweight="bold", color="#1E293B")
axR.invert_yaxis()
axR.set_xlim(36, 80)
axR.set_ylim(3.55, -0.68)
axR.set_xlabel("최종 예상 승점 (굵은 막대=IQR 25–75%, 가는 선=80% 구간)", fontsize=9.4, fontweight="bold", color=C_NAVY)
axR.set_title("③ 잔여 24경기 EPL 전 구단 시뮬레이션 (10,000회)", fontsize=11.0, fontweight="bold", color=C_NAVY, pad=10)
axR.tick_params(axis="x", labelsize=9.0)

fig.text(0.97, 0.02, "Method: Empirical-Bayes 20-Team Opta Poisson Engine (Home Adv 1.143x, 240 Remaining Fixtures, 10,000 Runs) | KU-SDA 분석",
         ha="right", fontsize=8.0, color=C_SLATE)
fig.savefig(OUT / "fig7_monte_carlo_audit_and_ucl_odds.png", dpi=260)
plt.close(fig)

# =============================================================================
# FIG 8: Dec 14–Jan 3 5-Match Truth Test + Clean Attack xG-Lift Curve
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 5.8), dpi=260, gridspec_kw={"width_ratios": [1.05, 1.12]})
fig.subplots_adjust(left=0.17, right=0.97, top=0.81, bottom=0.18, wspace=0.25)
fig.suptitle("12월 14일–1월 3일 ‘진실의 5연전’과 1월 공격 보강 민감도",
             fontsize=15.2, fontweight="bold", color=C_NAVY, y=0.95)
fig.text(0.5, 0.885,
         "좌측: 연말 강팀 5연전 경기별 승·무·패 확률 (합계 기대 8.16점)  |  우측: 수비 2위 유지 시 공격 xG 상승에 따른 Top 4 확률",
         ha="center", fontsize=9.7, color=C_SLATE)

g5 = gaunt[gaunt["mode"] == "GW7_14_Locked"].reset_index(drop=True)
opp_g_kr = {
    "Hull City": "15R 헐시티 (A · 9위)\n12월 14일",
    "Liverpool": "16R 리버풀 (A · 3위)\n12월 19일",
    "Bournemouth": "17R 본머스 (H · xGD 2위)\n12월 26일",
    "Brighton": "18R 브라이튼 (H · 4위)\n12월 29일",
    "Man City": "19R 맨시티 (A · 2위)\n1월 3일"
}
y5 = np.arange(len(g5))
ax1.set_facecolor(C_BG)
w_v, d_v, l_v = g5["win_pct"].values, g5["draw_pct"].values, g5["loss_pct"].values
ax1.barh(y5, w_v, height=0.58, color=C_TEAL, alpha=0.92, label="승 (%)")
ax1.barh(y5, d_v, left=w_v, height=0.58, color="#CBD5E1", alpha=0.95, label="무 (%)")
ax1.barh(y5, l_v, left=w_v + d_v, height=0.58, color=C_RED, alpha=0.85, label="패 (%)")

for i in range(len(g5)):
    ax1.text(w_v[i] / 2, i, f"{w_v[i]:.0f}%", ha="center", va="center", fontsize=9.0, fontweight="bold", color="white")
    ax1.text(w_v[i] + d_v[i] / 2, i, f"{d_v[i]:.0f}%", ha="center", va="center", fontsize=8.6, fontweight="bold", color="#334155")
    ax1.text(w_v[i] + d_v[i] + l_v[i] / 2, i, f"{l_v[i]:.0f}%", ha="center", va="center", fontsize=8.8, fontweight="bold", color="white")
    ax1.text(102, i, f"{g5.iloc[i]['xPts']:.2f}점", ha="left", va="center", fontsize=8.8, fontweight="bold", color=C_NAVY)

ax1.set_yticks(y5)
ax1.set_yticklabels([opp_g_kr[x] for x in g5["opp"]], fontsize=8.8, fontweight="bold", color="#1E293B")
ax1.invert_yaxis()
ax1.set_xlim(0, 118)
ax1.set_xlabel("승·무·패 확률 (%) — 5연전 합계 기대 8.16 / 15점", fontsize=9.4, fontweight="bold", color=C_NAVY)
ax1.set_title("① 연말·연초 ‘진실의 5연전’ 전망", fontsize=11.0, fontweight="bold", color=C_NAVY, pad=10)
ax1.legend(loc="lower center", bbox_to_anchor=(0.44, -0.27), ncol=3, fontsize=8.8, frameon=True, facecolor="white")
ax1.tick_params(axis="x", labelsize=8.8)

ax2.set_facecolor(C_BG)
ax2.grid(True, ls="--", alpha=0.28, color="#94A3B8")
s088 = sens[sens["sp_xGA"] == 0.88].sort_values("sp_xG")
s106 = sens[sens["sp_xGA"] == 1.06].sort_values("sp_xG")

ax2.plot(s088["sp_xG"], s088["top4_pct"], color=C_TEAL, lw=3.0, marker="o", ms=7.5, label="수비 2위(0.88 xGA) — Top 4")
ax2.plot(s088["sp_xG"], s088["top6_pct"], color=C_NAVY, lw=2.0, ls="--", marker="^", ms=6.0, label="수비 2위(0.88 xGA) — Top 6")
ax2.plot(s106["sp_xG"], s106["top4_pct"], color=C_AMBER, lw=2.2, ls=":", marker="s", ms=6.0, label="수비 평균(1.06 xGA) — Top 4")
ax2.fill_between(s088["sp_xG"], s106["top4_pct"], s088["top4_pct"], color=C_TEAL, alpha=0.10)

for xv, yv, txt, off, col in [
    (1.32, 28.6, "현재 평균 (1.32)\nTop 4 28.6%", (10, -34), C_SLATE),
    (1.48, 43.0, "최근 8R (1.48)\nTop 4 43.0%", (-92, 16), C_NAVY),
    (1.82, 73.2, "1월 9번 영입 (1.82)\nTop 4 73.2%!", (-118, 12), C_RED),
]:
    ax2.annotate(txt, (xv, yv), xytext=off, textcoords="offset points",
                 fontsize=8.6, fontweight="bold", color=col,
                 arrowprops=dict(arrowstyle="->", color=col, lw=1.0),
                 bbox=dict(boxstyle="round,pad=0.24", fc="white", ec=col, lw=0.9))

ax2.set_xlim(1.10, 2.06)
ax2.set_ylim(0, 102)
ax2.set_xlabel("잔여 24경기 토트넘 경기당 기대득점 (xG/G)", fontsize=9.6, fontweight="bold", color=C_NAVY)
ax2.set_ylabel("최종 순위 달성 확률 (%)", fontsize=9.6, fontweight="bold", color=C_NAVY)
ax2.set_title("② 공격 xG +0.17마다 챔스 확률 +15%p 급등", fontsize=11.0, fontweight="bold", color=C_NAVY, pad=10)
ax2.legend(loc="lower right", fontsize=8.4, frameon=True, facecolor="white")
ax2.tick_params(labelsize=9.0)

fig.text(0.97, 0.02, "Data: Official FPL Opta 240 Remaining Fixtures (8,000–50,000 Poisson Runs) | KU-SDA 분석",
         ha="right", fontsize=8.2, color=C_SLATE)
fig.savefig(OUT / "fig8_dec_gauntlet_and_xg_sensitivity.png", dpi=260)
plt.close(fig)

print("Redesigned fig5–fig8 cleanly!")
