"""Generate statistical & scouting charts fig5–fig8 for Tottenham 2025/26–2026/27 De Zerbi analysis."""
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
plt.rcParams["axes.linewidth"] = 0.8

C_NAVY = "#132257"
C_TEAL = "#0D9488"
C_RED = "#C8102E"
C_AMBER = "#D97706"
C_PURPLE = "#6D28D9"
C_SLATE = "#64748B"
C_LIGHT = "#F8FAFC"

combos = pd.read_csv(OUT / "spurs_2627_lineup_combos.csv")
onoff = pd.read_csv(OUT / "spurs_2627_player_onoff.csv")
yoy = pd.read_csv(OUT / "spurs_yoy_bps90.csv")
goals = pd.read_csv(OUT / "spurs_67_goals_taxonomy.csv")
mc_hist = pd.read_csv(OUT / "spurs_mc_historical_audit.csv")
mc_scen = pd.read_csv(OUT / "spurs_mc_season_scenarios.csv")
mc_npz = np.load(OUT / "spurs_mc_dists.npz")
gaunt = pd.read_csv(OUT / "spurs_dec_gauntlet_5matches.csv")
sens = pd.read_csv(OUT / "spurs_xg_lift_sensitivity.csv")

# =============================================================================
# FIG 5: Lineup Gravity (Solanke/Kudus/Maddison vs Marmoush #9) & Player Efficiency
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.6, 6.6), dpi=260, gridspec_kw={"width_ratios": [1.12, 1.0]})
fig.subplots_adjust(left=0.17, right=0.96, top=0.83, bottom=0.12, wspace=0.25)
fig.suptitle("공격 15위의 해답: 솔란케·쿠두스·매디슨의 ‘중력’과 마르무시 단독 9번의 함정",
             fontsize=15, fontweight="bold", color=C_NAVY, y=0.955)
fig.text(0.5, 0.898,
         "좌측: 선발 조합별 팀 기대득점(xG)·기대실점(xGA)·순기대득실차(xGD)  |  우측: 선수별 90분당 공격기여(xGI/90) vs Opta BPS/90",
         ha="center", fontsize=9.7, color=C_SLATE)

# Left: Key combinations horizontal diverging/grouped bars
sel_rows = [
    ("최근 4-2-3-1 주력 (5G)", 1.95, 0.54, 1.41),
    ("솔란케 + 쿠두스 동반 선발 (6G)", 1.92, 0.63, 1.28),
    ("솔란케 최전방 선발 전체 (8G)", 1.72, 0.76, 0.96),
    ("매디슨 + 솔란케 동반 선발 (4G)", 1.61, 0.72, 0.89),
    ("18세 윌리엄스-바넷 선발 (3G)", 1.56, 0.75, 0.81),
    ("LB: 데스티니 우도기 선발 (4G)", 1.46, 0.76, 0.70),
    ("CB: 판 더 펜 + 판 헤케 (11G)", 1.24, 0.88, 0.36),
    ("LB: 앤디 로버트슨 선발 (10G)", 1.27, 1.18, 0.08),
    ("CB: 세네시 + 판 헤케 (3G)", 1.62, 1.71, -0.10),
    ("마르무시 단독 9번 (솔란케 결장 5G)", 0.83, 0.98, -0.15),
    ("최근 4-3-3 실험 (리즈·풀럼 2G)", 0.61, 1.40, -0.80),
]
y = np.arange(len(sel_rows))
ax1.set_facecolor(C_LIGHT)
ax1.grid(True, axis="x", ls="--", alpha=0.35, color="#94A3B8")
ax1.axvline(0, color="#334155", lw=1.0)

xgs = [r[1] for r in sel_rows]
xgds = [r[3] for r in sel_rows]
h = 0.36
ax1.barh(y - h/2, xgs, height=h, color=C_NAVY, alpha=0.72, label="팀 기대득점 (xG/G)")
ax1.barh(y + h/2, xgds, height=h, color=[C_TEAL if v >= 0 else C_RED for v in xgds], alpha=0.92, label="팀 순기대득실차 (xGD/G)")

for i, (lbl, xg, xga, xgd) in enumerate(sel_rows):
    ax1.text(xg + 0.04, i - h/2, f"xG {xg:.2f}", va="center", ha="left", fontsize=7.6, color=C_NAVY, fontweight="bold")
    ax1.text(xgd + (0.04 if xgd >= 0 else -0.04), i + h/2, f"{xgd:+.2f}", va="center",
             ha="left" if xgd >= 0 else "right", fontsize=7.8, fontweight="bold", color=C_TEAL if xgd >= 0 else C_RED)

ax1.set_yticks(y)
ax1.set_yticklabels([r[0] for r in sel_rows], fontsize=8.3, fontweight="bold", color="#1E293B")
ax1.invert_yaxis()
ax1.set_xlim(-1.15, 2.52)
ax1.set_xlabel("경기당 골 기대치 (xG · xGD)", fontsize=9.2, fontweight="bold", color=C_NAVY)
ax1.set_title("① 포메이션·선발 조합별 공수 지배력 (26/27 EPL 14G)", fontsize=10.5, fontweight="bold", color=C_NAVY, pad=9)
ax1.legend(loc="lower right", fontsize=8.0, frameon=True, facecolor="white")

# Right: Player xGI/90 vs BPS/90 (size = recent minutes share!)
ax2.set_facecolor(C_LIGHT)
ax2.grid(True, ls="--", alpha=0.35, color="#94A3B8")
att_mid = onoff[onoff["pos"].isin(["FWD", "MID", "DEF"]) & (onoff["mins"] >= 230)].copy()
kr_name = {
    "Maddison": "매디슨", "Williams-Barnett": "윌리엄스-바넷(18세)", "Solanke": "솔란케",
    "Kudus": "쿠두스", "Sávio": "사비뉴(부상)", "Gallagher": "갤러거", "Robertson": "로버트슨(4도움)",
    "Pedro Porro": "포로", "Tonali": "토날리(£100M)", "Udogie": "우도기", "Tel": "텔(부상)",
    "Van Hecke": "판 헤케", "Bergvall": "베리발", "Fernandes": "M.페르난데스",
    "Marmoush": "마르무시", "Gray": "아치 그레이", "Bentancur": "벤탕쿠르",
    "Van de Ven": "판 더 펜", "Senesi": "세네시"
}
pos_col = {"FWD": C_RED, "MID": C_NAVY, "DEF": C_TEAL}
offs_p = {
    "Maddison": (-52, -14), "Williams-Barnett": (-95, 8), "Solanke": (-12, -16),
    "Kudus": (9, 8), "Sávio": (8, -3), "Robertson": (-84, 3),
    "Marmoush": (8, -11), "Tonali": (8, -12), "Udogie": (8, -2),
    "Fernandes": (-68, 9), "Gallagher": (8, -9), "Tel": (8, 7),
    "Bentancur": (7, -5), "Van Hecke": (-48, -14)
}
for _, r in att_mid.iterrows():
    nm = r["player"]
    col = pos_col.get(r["pos"], C_SLATE)
    sz = max(55, r["recent_mins"] * 0.35)
    is_hi = nm in ("Maddison", "Williams-Barnett", "Marmoush", "Solanke", "Kudus", "Robertson")
    ax2.scatter(r["xGI90"], r["BPS90"], s=sz, c=col, alpha=0.88 if is_hi else 0.58,
                edgecolors="#0F172A" if is_hi else "white", lw=1.2 if is_hi else 0.8, zorder=5 if is_hi else 4)
    if nm in offs_p:
        ax2.annotate(kr_name.get(nm, nm), (r["xGI90"], r["BPS90"]), xytext=offs_p[nm],
                     textcoords="offset points", fontsize=8.0 if is_hi else 7.4,
                     fontweight="bold" if is_hi else "normal",
                     color=C_RED if nm == "Marmoush" else (C_TEAL if nm in ("Williams-Barnett", "Maddison") else "#1E293B"))

ax2.axhspan(28, 36.5, color=C_TEAL, alpha=0.07)
ax2.text(0.03, 35.3, "후반기 급부상 핵심 엔진\n매디슨(33.6) · 18세 윌리엄스-바넷(30.1)",
         ha="left", va="top", fontsize=8.0, fontweight="bold", color=C_TEAL)
ax2.set_xlim(0.0, 0.64)
ax2.set_ylim(13.5, 36.5)
ax2.set_xlabel("90분당 기대공격포인트 (xG + xA / 90)", fontsize=9.2, fontweight="bold", color=C_NAVY)
ax2.set_ylabel("90분당 Opta 종합 영향력 (BPS/90)", fontsize=9.2, fontweight="bold", color=C_NAVY)
ax2.set_title("② 선수별 효율 vs 종합 영향력 (원 크기 = 최근 8R 출전시간)", fontsize=10.3, fontweight="bold", color=C_NAVY, pad=9)

leg_p2 = [
    patches.Patch(color=C_RED, label="공격수 (FWD)"),
    patches.Patch(color=C_NAVY, label="미드필더 (MID)"),
    patches.Patch(color=C_TEAL, label="수비수 (DEF)"),
]
ax2.legend(handles=leg_p2, loc="lower right", fontsize=8.0, frameon=True, facecolor="white")

fig.text(0.96, 0.015, "Data: Official FPL Opta (565 Player-Match Logs, GW1–14) & ESPN Starting XIs | KU-SDA 분석 (2026년 12월)",
         ha="right", fontsize=7.8, color=C_SLATE)
fig.savefig(OUT / "fig5_lineup_gravity_and_attack_bottleneck.png", dpi=260)
plt.close(fig)

# =============================================================================
# FIG 6: YoY BPS/90 Surge (15 of 18 Up, Marmoush Alone Down) & Goal Taxonomy
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.6, 6.4), dpi=260, gridspec_kw={"width_ratios": [1.15, 1.0]})
fig.subplots_adjust(left=0.14, right=0.96, top=0.83, bottom=0.12, wspace=0.25)
fig.suptitle("선수단 집단 반등(18명 중 15명 상승)과 26/27 득점·실점 경로의 변화",
             fontsize=15, fontweight="bold", color=C_NAVY, y=0.955)
fig.text(0.5, 0.898,
         "좌측: 지난 시즌(25/26) 대비 90분당 Opta BPS 변화 (맨유 '수비 7명 추락'과 정반대!)  |  우측: 26/27 득점 경로 전환 & 감독별 실점 구조",
         ha="center", fontsize=9.7, color=C_SLATE)

# Left: YoY BPS/90
yoy_s = yoy.sort_values("delta_bps90", ascending=True).reset_index(drop=True)
kr_yoy = {
    "Marmoush": "마르무시 [FWD]", "Bentancur": "벤탕쿠르 [MID]", "Tonali": "토날리 [MID]",
    "Solanke": "솔란케 [FWD]", "Fernandes": "M.페르난데스 [MID]", "Tel": "텔 [MID]",
    "Van Hecke": "판 헤케 [DEF]", "Pedro Porro": "포로 [DEF]", "Gallagher": "갤러거 [MID]",
    "Gray": "그레이 [MID]", "Senesi": "세네시 [DEF]", "Bergvall": "베리발 [MID]",
    "Van de Ven": "판 더 펜 [DEF]", "Robertson": "로버트슨 [DEF]", "Sávio": "사비뉴 [MID]",
    "Kinsky": "킨스키 [GK]", "Kudus": "쿠두스 [MID]", "Udogie": "우도기 [DEF]"
}
y_pos = np.arange(len(yoy_s))
cols_y = [C_RED if v < -1.0 else (C_SLATE if abs(v) <= 0.5 else (C_TEAL if p == "DEF" or p == "GK" else C_NAVY))
          for v, p in zip(yoy_s["delta_bps90"], yoy_s["pos"])]
ax1.set_facecolor(C_LIGHT)
ax1.grid(True, axis="x", ls="--", alpha=0.35, color="#94A3B8")
ax1.axvline(0, color="#334155", lw=1.0)
ax1.barh(y_pos, yoy_s["delta_bps90"], height=0.68, color=cols_y, alpha=0.88)

for i, r in yoy_s.iterrows():
    v = r["delta_bps90"]
    ax1.text(v + (0.25 if v >= 0 else -0.25), i, f"{v:+.1f}", va="center",
             ha="left" if v >= 0 else "right", fontsize=7.9, fontweight="bold",
             color=C_RED if v < -1 else "#1E293B")

ax1.axhspan(-0.5, 0.5, color=C_RED, alpha=0.10)
ax1.annotate("유일한 급락(-7.2)\n단독 9번 기용 여파", xy=(-7.2, 0.35), xytext=(-7.5, 3.3),
             ha="left", va="center", fontsize=7.9, fontweight="bold", color=C_RED,
             arrowprops=dict(arrowstyle="->", color=C_RED, lw=0.9),
             bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=C_RED, lw=0.8))

ax1.set_yticks(y_pos)
ax1.set_yticklabels([kr_yoy.get(x, x) for x in yoy_s["player"]], fontsize=8.0, color="#1E293B")
ax1.set_xlim(-9.2, 12.6)
ax1.set_xlabel("25/26 대비 26/27 90분당 Opta BPS 증감", fontsize=9.2, fontweight="bold", color=C_NAVY)
ax1.set_title("① 25/26 → 26/27 선수별 BPS/90 변화 (18명 중 15명 상승)", fontsize=10.5, fontweight="bold", color=C_NAVY, pad=9)

leg_y = [
    patches.Patch(color=C_TEAL, label="수비수·GK 상승 (전원 상승!)"),
    patches.Patch(color=C_NAVY, label="미드필더·공격수 상승"),
    patches.Patch(color=C_RED, label="하락 (마르무시·벤탕쿠르)"),
]
ax1.legend(handles=leg_y, loc="lower right", fontsize=7.6, frameon=True, facecolor="white")

# Right: Stacked Bar — 26/27 Tottenham Scored Goals by Phase (GW1-6 vs GW7-10 vs GW11-14) + Conceded by Era
epl_g = goals[goals["league"] == "eng.1"].copy()
g26_sc = epl_g[(epl_g["season"] == 2026) & (epl_g["side"] == "SPURS")].copy()
g26_sc["subphase"] = np.where(g26_sc["gw"] <= 6, "초반 GW1~6\n(6G · 3골)",
                     np.where(g26_sc["gw"] <= 10, "전환기 GW7~10\n(4G · 7골)", "완성기 GW11~14\n(4G · 6골)"))
cats_sc = ["OpenPlay_Box", "OutsideBox_Long", "SetPiece_Corner", "SetPiece_FK", "Own_Goal"]
cat_kr = {
    "OpenPlay_Box": "오픈플레이 박스 안",
    "OutsideBox_Long": "박스 밖 중거리 슛",
    "SetPiece_Corner": "코너킥 세트피스",
    "SetPiece_FK": "프리킥 세트피스",
    "Own_Goal": "상대 자책골"
}
cat_col = {
    "OpenPlay_Box": C_TEAL,
    "OutsideBox_Long": C_AMBER,
    "SetPiece_Corner": C_NAVY,
    "SetPiece_FK": "#3B82F6",
    "Own_Goal": "#94A3B8"
}
phases_ord = ["초반 GW1~6\n(6G · 3골)", "전환기 GW7~10\n(4G · 7골)", "완성기 GW11~14\n(4G · 6골)"]
ct_sc = pd.crosstab(g26_sc["subphase"], g26_sc["category"]).reindex(index=phases_ord, columns=cats_sc, fill_value=0)

ax2.set_facecolor(C_LIGHT)
ax2.grid(True, axis="y", ls="--", alpha=0.35, color="#94A3B8")
x_p = np.arange(3)
bottom = np.zeros(3)
for c in cats_sc:
    vals = ct_sc[c].values
    ax2.bar(x_p, vals, bottom=bottom, width=0.52, color=cat_col[c], alpha=0.90, label=cat_kr[c], edgecolor="white", lw=0.8)
    for xi, v in enumerate(vals):
        if v > 0:
            ax2.text(xi, bottom[xi] + v / 2, f"{int(v)}골", ha="center", va="center",
                     fontsize=8.5, fontweight="bold", color="white" if c != "Own_Goal" else "#0F172A")
    bottom += vals

ax2.annotate("GW7~10은 중거리 4골 +\n코너킥 2골 + 자책골 1골\n(오픈플레이 박스 안 0골!)",
             xy=(1, 7.05), xytext=(0.45, 8.65), fontsize=7.8, fontweight="bold", color=C_AMBER,
             arrowprops=dict(arrowstyle="->", color=C_AMBER, lw=1.0),
             bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=C_AMBER, lw=0.8))
ax2.annotate("매디슨·솔란케·윌리엄스-바넷\n복귀 후 오픈플레이 박스 안\n4골 폭발! (아스날전 포함)",
             xy=(2.22, 3.6), xytext=(1.42, 7.55), fontsize=7.8, fontweight="bold", color=C_TEAL,
             arrowprops=dict(arrowstyle="->", color=C_TEAL, lw=1.0),
             bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=C_TEAL, lw=0.8))

ax2.set_xticks(x_p)
ax2.set_xticklabels(phases_ord, fontsize=8.8, fontweight="bold", color="#1E293B")
ax2.set_ylim(0, 11.2)
ax2.set_ylabel("득점 수 (골)", fontsize=9.2, fontweight="bold", color=C_NAVY)
ax2.set_title("② 26/27 토트넘 득점 경로의 3단계 진화 (총 16골)", fontsize=10.5, fontweight="bold", color=C_NAVY, pad=9)
ax2.legend(loc="upper left", fontsize=7.4, frameon=True, facecolor="white")

fig.text(0.96, 0.015, "Data: Official FPL Opta (25/26 vs 26/27, min>=450 in 25/26) & ESPN Goal Play-by-Play | KU-SDA 분석 (2026년 12월)",
         ha="right", fontsize=7.8, color=C_SLATE)
fig.savefig(OUT / "fig6_yoy_bps_and_goal_scoring_shift.png", dpi=260)
plt.close(fig)

# =============================================================================
# FIG 7: 10,000x Monte Carlo Historical Audit + Remaining 24-Match Top 4 Odds
# =============================================================================
fig = plt.figure(figsize=(14.6, 6.8), dpi=260)
gs = fig.add_gridspec(2, 2, width_ratios=[1.0, 1.25], wspace=0.24, hspace=0.38,
                      left=0.06, right=0.97, top=0.83, bottom=0.10)
fig.suptitle("10,000회 포아송 시뮬레이션: 초반 ‘하위 6.2% 불운’ 검증과 잔여 24경기 챔스(Top 4) 확률",
             fontsize=15, fontweight="bold", color=C_NAVY, y=0.955)
fig.text(0.5, 0.898,
         "좌측: 경기별 Opta xG/xGA 기반 10,000회 승점 분포 검증  |  우측: 잔여 240경기 EPL 전 구단 시뮬레이션(유럽대항전 없는 휴식 이점)",
         ha="center", fontsize=9.7, color=C_SLATE)

# Left top: GW1-6 Historical Audit
axLT = fig.add_subplot(gs[0, 0])
d_early = mc_npz["hist_DeZerbi_2627_GW1_6 (6G)"]
bins_e = np.arange(0, 18) - 0.5
axLT.hist(d_early, bins=bins_e, density=True, color=C_RED, alpha=0.52, edgecolor="white", lw=0.7)
axLT.axvline(d_early.mean(), color=C_NAVY, ls="--", lw=1.7, label=f"기대 승점 평균: {d_early.mean():.2f}점")
axLT.axvline(3, color=C_RED, lw=2.5, label="실제 획득 승점: 3점 (-4.85점)")
axLT.annotate("하위 6.18% 불운 구간\n(90% 신뢰구간 [3, 13점])\n개막전 제외 GW2~6도 하위 6.14%!",
              xy=(3, 0.045), xytext=(8.5, 0.105), fontsize=7.9, fontweight="bold", color=C_RED,
              arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.0),
              bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=C_RED, lw=0.8))
axLT.set_xlim(-0.5, 16.5)
axLT.set_ylabel("확률 밀도", fontsize=8.8, fontweight="bold", color=C_NAVY)
axLT.set_title("① 초반 6경기(GW1~6) 승점 검증 (10,000회)", fontsize=10.0, fontweight="bold", color=C_NAVY, pad=6)
axLT.legend(loc="upper right", fontsize=7.6, frameon=True, facecolor="white")

# Left bottom: GW7-14 Historical Audit
axLB = fig.add_subplot(gs[1, 0])
d_rec = mc_npz["hist_DeZerbi_2627_GW7_14 (8G)"]
bins_r = np.arange(4, 25) - 0.5
axLB.hist(d_rec, bins=bins_r, density=True, color=C_TEAL, alpha=0.58, edgecolor="white", lw=0.7)
axLB.axvline(d_rec.mean(), color=C_NAVY, ls="--", lw=1.7, label=f"기대 승점 평균: {d_rec.mean():.2f}점")
axLB.axvline(17, color=C_TEAL, lw=2.5, label="실제 획득 승점: 17점 (+3.20점)")
axLB.annotate("상위 19.3% 호조 구간\n(90% 신뢰구간 [9, 19점])\n→ 초반 불운의 반등 + 구조 개선",
              xy=(17, 0.085), xytext=(4.5, 0.095), fontsize=7.9, fontweight="bold", color=C_TEAL,
              arrowprops=dict(arrowstyle="->", color=C_TEAL, lw=1.0),
              bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=C_TEAL, lw=0.8))
axLB.set_xlim(3.5, 23.5)
axLB.set_xlabel("시뮬레이션 승점", fontsize=8.8, fontweight="bold", color=C_NAVY)
axLB.set_ylabel("확률 밀도", fontsize=8.8, fontweight="bold", color=C_NAVY)
axLB.set_title("② 최근 8경기(GW7~14) 승점 검증 (10,000회)", fontsize=10.0, fontweight="bold", color=C_NAVY, pad=6)
axLB.legend(loc="upper left", fontsize=7.6, frameon=True, facecolor="white")

# Right full panel: 4 Scenarios Remaining 24-Match Full-League Simulation
axR = fig.add_subplot(gs[:, 1])
axR.set_facecolor(C_LIGHT)
axR.grid(True, axis="x", ls="--", alpha=0.35, color="#94A3B8")

scen_order = [
    ("C_Jan_Striker_Plus_Healthy_Core", "C. 주전 복귀 + 1월 9번 보강\n(xG 1.82 / xGA 0.88)", C_TEAL),
    ("B_GW7_14_True_Structure", "B. 최근 8R 체질 유지\n(xG 1.48 / xGA 0.88)", C_NAVY),
    ("A_Season_Avg_Pace", "A. 1~14R 시즌 평균 유지\n(xG 1.32 / xGA 1.06)", C_AMBER),
    ("D_Early_GW1_6_Relapse", "D. 초반 6R 회귀 · 부상 악화\n(xG 1.15 / xGA 1.38)", C_RED),
]
# Typical Top 4 line (~64 pts)
axR.axvline(64, color=C_TEAL, ls="--", lw=1.4, alpha=0.8)
axR.text(64.4, -0.45, "챔스권(Top 4) 기준선 (~64점)", ha="left", va="top", fontsize=8.2, fontweight="bold", color=C_TEAL)

for i, (key, lbl, col) in enumerate(scen_order):
    pts = mc_npz[f"pts_{key}"]
    row = mc_scen[mc_scen["scenario"] == key].iloc[0]
    p10, p25, med, p75, p90 = np.percentile(pts, [10, 25, 50, 75, 90])
    # 80% CI thin bar + IQR thick bar + mean dot
    axR.plot([p10, p90], [i, i], color=col, lw=2.2, alpha=0.55)
    axR.plot([p25, p75], [i, i], color=col, lw=10.5, solid_capstyle="butt", alpha=0.90)
    axR.scatter([row["mean_pts"]], [i], s=70, c="white", edgecolors=col, lw=2.0, zorder=6)
    txt = (f"평균 {row['mean_pts']:.1f}점 (중앙 {int(row['med_rank'])}위)\n"
           f"Top 4(챔스) {row['top4_ucl_pct']:.1f}% | Top 6 {row['top6_eur_pct']:.1f}%")
    x_txt = p90 + 1.1 if p90 < 73 else p10 - 1.1
    ha_t = "left" if p90 < 73 else "right"
    axR.text(x_txt, i, txt, va="center", ha=ha_t, fontsize=8.2, fontweight="bold", color=col,
             bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=col, alpha=0.92, lw=0.8))

axR.set_yticks(range(4))
axR.set_yticklabels([s[1] for s in scen_order], fontsize=8.8, fontweight="bold", color="#1E293B")
axR.invert_yaxis()
axR.set_xlim(35, 89)
axR.set_ylim(3.6, -0.65)
axR.set_xlabel("2026/27 최종 예상 승점 (굵은 막대=IQR 25~75%, 가는 선=80% 신뢰구간)", fontsize=9.2, fontweight="bold", color=C_NAVY)
axR.set_title("③ 잔여 24경기 EPL 전 구단(240경기) 10,000회 시뮬레이션", fontsize=10.8, fontweight="bold", color=C_NAVY, pad=9)

fig.text(0.97, 0.015, "Method: Empirical-Bayes Shrunk 20-Team Opta xG/xGA Poisson Engine (Home Advantage 1.143x, 240 Remaining Fixtures, 10,000 Runs) | KU-SDA 분석",
         ha="right", fontsize=7.5, color=C_SLATE)
fig.savefig(OUT / "fig7_monte_carlo_audit_and_ucl_odds.png", dpi=260)
plt.close(fig)

# =============================================================================
# FIG 8: Dec 14–Jan 3 5-Match Truth Test + Attack xG-Lift Sensitivity Curve
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.6, 6.6), dpi=260, gridspec_kw={"width_ratios": [1.05, 1.15]})
fig.subplots_adjust(left=0.15, right=0.96, top=0.83, bottom=0.17, wspace=0.24)
fig.suptitle("12월 14일~1월 3일 ‘진실의 5연전’ 전망과 1월 공격 보강 시 챔스 확률 민감도",
             fontsize=15, fontweight="bold", color=C_NAVY, y=0.955)
fig.text(0.5, 0.898,
         "좌측: 연말 강팀 5연전(헐·리버풀·본머스·브라이튼·맨시티) 경기별 승·무·패 확률  |  우측: 수비 2위(0.88 xGA) 유지 시 공격 xG 상승에 따른 Top 4 확률 곡선",
         ha="center", fontsize=9.6, color=C_SLATE)

# Left: Stacked horizontal W/D/L probabilities for the 5-match gauntlet
g5 = gaunt[gaunt["mode"] == "GW7_14_Locked"].reset_index(drop=True)
opp_g_kr = {
    "Hull City": "15R 헐시티 (A · 9위)\n12월 14일",
    "Liverpool": "16R 리버풀 (A · 3위)\n12월 19일",
    "Bournemouth": "17R 본머스 (H · xGD 2위)\n12월 26일",
    "Brighton": "18R 브라이튼 (H · 4위·친정)\n12월 29일",
    "Man City": "19R 맨시티 (A · 2위)\n1월 3일"
}
y5 = np.arange(len(g5))
ax1.set_facecolor(C_LIGHT)
w_v = g5["win_pct"].values
d_v = g5["draw_pct"].values
l_v = g5["loss_pct"].values

ax1.barh(y5, w_v, height=0.58, color=C_TEAL, alpha=0.9, label="토트넘 승 (%)")
ax1.barh(y5, d_v, left=w_v, height=0.58, color="#CBD5E1", alpha=0.95, label="무승부 (%)")
ax1.barh(y5, l_v, left=w_v + d_v, height=0.58, color=C_RED, alpha=0.82, label="패배 (%)")

for i in range(len(g5)):
    ax1.text(w_v[i] / 2, i, f"승 {w_v[i]:.0f}%", ha="center", va="center", fontsize=8.3, fontweight="bold", color="white")
    ax1.text(w_v[i] + d_v[i] / 2, i, f"무 {d_v[i]:.0f}%", ha="center", va="center", fontsize=8.0, fontweight="bold", color="#334155")
    ax1.text(w_v[i] + d_v[i] + l_v[i] / 2, i, f"패 {l_v[i]:.0f}%", ha="center", va="center", fontsize=8.2, fontweight="bold", color="white")
    ax1.text(101.5, i, f"기대 {g5.iloc[i]['xPts']:.2f}점", ha="left", va="center", fontsize=8.1, fontweight="bold", color=C_NAVY)

ax1.set_yticks(y5)
ax1.set_yticklabels([opp_g_kr[x] for x in g5["opp"]], fontsize=8.2, fontweight="bold", color="#1E293B")
ax1.invert_yaxis()
ax1.set_xlim(0, 118)
ax1.set_xlabel("시뮬레이션 승·무·패 확률 (%) — 5연전 합계 기대 승점 8.16 / 15점", fontsize=9.0, fontweight="bold", color=C_NAVY)
ax1.set_title("① 연말·연초 ‘진실의 5연전’ 시뮬레이션 (GW7~14 체질 기준)", fontsize=10.3, fontweight="bold", color=C_NAVY, pad=9)
ax1.legend(loc="lower center", bbox_to_anchor=(0.46, -0.24), ncol=3, fontsize=8.0, frameon=True, facecolor="white")

# Right: Attack xG-Lift Sensitivity Curve
ax2.set_facecolor(C_LIGHT)
ax2.grid(True, ls="--", alpha=0.35, color="#94A3B8")
s088 = sens[sens["sp_xGA"] == 0.88].sort_values("sp_xG")
s106 = sens[sens["sp_xGA"] == 1.06].sort_values("sp_xG")

ax2.plot(s088["sp_xG"], s088["top4_pct"], color=C_TEAL, lw=2.8, marker="o", ms=7, label="수비 2위 유지 (xGA 0.88) — Top 4 확률")
ax2.plot(s088["sp_xG"], s088["top6_pct"], color=C_NAVY, lw=2.0, ls="--", marker="^", ms=5.5, label="수비 2위 유지 (xGA 0.88) — Top 6 확률")
ax2.plot(s106["sp_xG"], s106["top4_pct"], color=C_AMBER, lw=2.2, ls=":", marker="s", ms=6, label="수비 시즌평균 후퇴 (xGA 1.06) — Top 4 확률")

# Fill bonus gained from keeping defense at 0.88
ax2.fill_between(s088["sp_xG"], s106["top4_pct"], s088["top4_pct"], color=C_TEAL, alpha=0.10)

# Milestones along the 0.88 curve
milestones = [
    (1.32, 28.6, "현재 시즌 평균\n(1.32 → 28.6%)", (10, -34), C_SLATE),
    (1.48, 43.0, "최근 8R 수준\n(1.48 → 43.0%)", (-92, 16), C_NAVY),
    (1.65, 58.5, "매디슨·사비뉴 정상화\n(1.65 → 58.5%)", (-106, 16), C_TEAL),
    (1.82, 73.2, "1월 9번 영입 시\n(사무·바렐라 · 73.2%!)", (-16, -42), C_RED),
]
for xv, yv, txt, off, col in milestones:
    ax2.annotate(txt, (xv, yv), xytext=off, textcoords="offset points",
                 fontsize=7.9, fontweight="bold", color=col,
                 arrowprops=dict(arrowstyle="->", color=col, lw=0.9),
                 bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=col, lw=0.8))

ax2.set_xlim(1.10, 2.06)
ax2.set_ylim(0, 102)
ax2.set_xlabel("잔여 24경기 토트넘 경기당 기대득점 (xG/G)", fontsize=9.2, fontweight="bold", color=C_NAVY)
ax2.set_ylabel("최종 순위 달성 확률 (%)", fontsize=9.2, fontweight="bold", color=C_NAVY)
ax2.set_title("② 공격 xG +0.17 상승마다 챔스 확률 +15%p 급등", fontsize=10.5, fontweight="bold", color=C_NAVY, pad=9)
ax2.legend(loc="lower right", fontsize=7.8, frameon=True, facecolor="white")

fig.text(0.96, 0.015, "Data: Official FPL Opta 240 Remaining Fixtures (8,000–50,000 Poisson Runs) | KU-SDA 분석 (2026년 12월 11일 기준)",
         ha="right", fontsize=7.6, color=C_SLATE)
fig.savefig(OUT / "fig8_dec_gauntlet_and_xg_sensitivity.png", dpi=260)
plt.close(fig)

print("Generated fig5, fig6, fig7, fig8 cleanly!")
