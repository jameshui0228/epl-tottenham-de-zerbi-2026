"""Generate editorial charts fig1–fig4 for Tottenham 2025/26–2026/27 De Zerbi analysis."""
from pathlib import Path
import warnings
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.colors import LinearSegmentedColormap

warnings.filterwarnings("ignore", category=UserWarning)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "outputs"

plt.rcParams["font.family"] = "Apple SD Gothic Neo"
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.facecolor"] = "#FFFFFF"
plt.rcParams["axes.facecolor"] = "#FFFFFF"
plt.rcParams["axes.edgecolor"] = "#CBD5E1"
plt.rcParams["axes.linewidth"] = 0.8

C_NAVY = "#132257"     # Spurs Navy
C_TEAL = "#0D9488"     # De Zerbi 2.0 / Positive
C_RED = "#C8102E"      # Early crisis / Negative
C_AMBER = "#D97706"    # Caution / Mid
C_PURPLE = "#6D28D9"   # Brighton/Marseille career ref
C_SLATE = "#64748B"    # Neutral
C_LIGHT = "#F8FAFC"

# Load verified outputs
bench = pd.read_csv(OUT / "de_zerbi_career_benchmark.csv")
master = pd.read_csv(OUT / "spurs_67_matches_master.csv")
st = pd.read_csv(OUT / "epl_2627_standings_gw14.csv")
sos = pd.read_csv(OUT / "spurs_2627_sos_14matches.csv")
shots = pd.read_csv(OUT / "spurs_2627_shots_2d.csv")
tele = pd.read_csv(OUT / "spurs_2627_telescoping_xga.csv")

epl52 = master[master["league"] == "eng.1"].sort_values("date").reset_index(drop=True)
epl26 = epl52[epl52["season"] == 2026].sort_values("gw").reset_index(drop=True)

# =============================================================================
# FIG 1: De Zerbi 4-Season Career Evolution + 52-Match Tottenham EPL Trajectory
# =============================================================================
fig = plt.figure(figsize=(14.5, 7.6), dpi=260)
gs = fig.add_gridspec(2, 2, width_ratios=[1.05, 1.35], height_ratios=[1.15, 0.85],
                      wspace=0.22, hspace=0.34, left=0.06, right=0.97, top=0.84, bottom=0.10)

fig.suptitle("데 제르비볼의 진화: 브라이튼·마르세유(115경기)에서 토트넘 2.0까지",
             fontsize=15.5, fontweight="bold", color=C_NAVY, y=0.955)
fig.text(0.5, 0.905,
         "좌측: 데 제르비 커리어 4시즌 xG vs xGA 궤적 (115경기 내내 1.37~1.49였던 xGA가 토트넘에서 0.78~0.79로 급감)  |  우측: 토트넘 최근 52경기 EPL 흐름",
         ha="center", fontsize=9.8, color=C_SLATE)

# Left full-height panel: Career Evolution Scatter
axL = fig.add_subplot(gs[:, 0])
axL.set_facecolor(C_LIGHT)
axL.grid(True, linestyle="--", alpha=0.35, color="#94A3B8")

# Shade "Old De Zerbi xGA Band" (1.37-1.49)
axL.axhspan(1.36, 1.50, color=C_PURPLE, alpha=0.09, zorder=1)
axL.annotate("기존 데 제르비볼\n고정 실점 구간\n(1.37~1.49 xGA)", xy=(2.28, 1.36), xytext=(2.18, 1.06),
             ha="center", va="center", fontsize=8.2, color=C_PURPLE, fontweight="bold",
             arrowprops=dict(arrowstyle="->", color=C_PURPLE, lw=1.0),
             bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=C_PURPLE, alpha=0.92, lw=0.8))

# Plot points with exact verified values (use FPL Opta for GW1-6 & GW7-14!)
pts_data = [
    ("브라이튼 22/23\n(20G · 점유 63.7%)", 2.34, 1.41, C_PURPLE, "o", 120, (-48, -32)),
    ("브라이튼 23/24\n(38G · 점유 60.2%)", 1.53, 1.49, C_PURPLE, "o", 120, (-12, -32)),
    ("마르세유 24/25\n(34G · 점유 63.6%)", 1.91, 1.37, "#7C3AED", "D", 110, (-22, 18)),
    ("마르세유 25/26\n(23G · 점유 58.1%)", 1.80, 1.40, "#7C3AED", "D", 110, (4, -36)),
    ("프랭크 토트넘 25/26\n(26G · 1.12 PPG)", 1.06, 1.44, "#94A3B8", "X", 115, (-6, 22)),
    ("투도르 토트넘 25/26\n(5G · 0.20 PPG)", 1.03, 1.83, "#64748B", "X", 115, (10, -6)),
    ("데 제르비 25/26 잔류\n(7G · 1.57 PPG)", 1.09, 0.78, C_NAVY, "s", 130, (10, -22)),
    ("데 제르비 26/27 초반\n(GW1-6 · 0.50 PPG)", 1.11, 1.43, C_RED, "s", 145, (10, -32)),
    ("데 제르비 26/27 최근\n(GW7-14 · 2.12 PPG)", 1.48, 0.79, C_TEAL, "*", 320, (12, -2)),
]

for lbl, xg, xga, col, mk, sz, off in pts_data:
    axL.scatter(xg, xga, s=sz, c=col, marker=mk, edgecolors="white", linewidth=1.2, zorder=5)
    fw = "bold" if ("최근" in lbl or "초반" in lbl or "잔류" in lbl) else "normal"
    axL.annotate(lbl, (xg, xga), xytext=off, textcoords="offset points",
                 fontsize=8.0, fontweight=fw, color=col if fw == "bold" else "#334155",
                 arrowprops=dict(arrowstyle="-", color=col, lw=0.7, alpha=0.6))

# Arrows showing Spurs evolution: Tudor -> DZ 25/26 -> DZ GW1-6 -> DZ GW7-14
axL.annotate("", xy=(1.09, 0.84), xytext=(1.03, 1.77),
             arrowprops=dict(arrowstyle="->", color=C_NAVY, lw=1.4, ls="--", alpha=0.6))
axL.annotate("", xy=(1.11, 1.37), xytext=(1.09, 0.84),
             arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.4, ls=":", alpha=0.75))
axL.annotate("", xy=(1.44, 0.82), xytext=(1.15, 1.39),
             arrowprops=dict(arrowstyle="->", color=C_TEAL, lw=2.3, alpha=0.9))
axL.text(1.37, 1.13, "체질 전환\nxGA -0.64\nxG +0.37", ha="center", va="center",
         fontsize=8.3, fontweight="bold", color=C_TEAL,
         bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=C_TEAL, lw=0.9))

axL.invert_yaxis()
axL.set_xlim(0.85, 2.48)
axL.set_ylim(1.98, 0.58)
axL.set_xlabel("경기당 기대득점 (xG/G · 오른쪽일수록 공격 강함)", fontsize=9.5, fontweight="bold", color=C_NAVY)
axL.set_ylabel("경기당 기대실점 (xGA/G · 위쪽일수록 수비 강함)", fontsize=9.5, fontweight="bold", color=C_NAVY)
axL.set_title("① 데 제르비 커리어 4시즌 & 토트넘 감독별 공격·수비 궤적", fontsize=10.8, fontweight="bold", color=C_NAVY, pad=10)

# Right top panel: 52-Match EPL xGD vs GD
axRT = fig.add_subplot(gs[0, 1])
x52 = np.arange(1, len(epl52) + 1)
eras_bg = [
    (0.5, 26.5, "#F1F5F9", "프랭크 25/26 (26G)\n1.12 PPG · xGD -0.38", "#475569"),
    (26.5, 31.5, "#FEE2E2", "투도르\n(5G · 0.20)", C_RED),
    (31.5, 38.5, "#E0E7FF", "데 제르비\n잔류(7G)", C_NAVY),
    (38.5, 44.5, "#FFEDD5", "26/27 초반\n(6G · 0.50)", C_RED),
    (44.5, 52.5, "#CCFBF1", "26/27 최근\n(8G · 2.12)", C_TEAL),
]
for x0, x1, bg, t, tc in eras_bg:
    axRT.axvspan(x0, x1, color=bg, alpha=0.55, zorder=0)
    axRT.text((x0 + x1) / 2, 3.65, t, ha="center", va="top", fontsize=7.6, fontweight="bold", color=tc)

bar_cols = [C_TEAL if v >= 0 else C_RED for v in epl52["gd"]]
axRT.bar(x52, epl52["gd"], width=0.62, color=bar_cols, alpha=0.35, label="실제 득실차 (GD)", zorder=2)
axRT.plot(x52, epl52["xgd"], color=C_NAVY, lw=1.7, marker="o", ms=3.2, label="기대득실차 (xGD = xG-xGA)", zorder=4)
axRT.axhline(0, color="#475569", lw=0.8)

# Callouts for GW1 Brentford, GW9 Palace, GW14 Arsenal
axRT.annotate("GW1 브렌트포드 0-3\n(xGD -3.30)", xy=(39, -3.30), xytext=(30.5, -3.45),
              fontsize=7.6, fontweight="bold", color=C_RED,
              arrowprops=dict(arrowstyle="->", color=C_RED, lw=0.9),
              bbox=dict(boxstyle="round,pad=0.18", fc="white", ec=C_RED, lw=0.7))
axRT.annotate("GW9 팰리스 2-0\n(xGD +3.32 · 상대퇴장)", xy=(47, 3.32), xytext=(30.8, 2.05),
              fontsize=7.5, color=C_NAVY,
              arrowprops=dict(arrowstyle="->", color=C_NAVY, lw=0.8),
              bbox=dict(boxstyle="round,pad=0.18", fc="white", ec=C_NAVY, lw=0.6))
axRT.annotate("GW14 아스날 1-1\n(xGD +0.60)", xy=(52, 0.60), xytext=(46.2, -2.55),
              fontsize=7.6, fontweight="bold", color=C_TEAL,
              arrowprops=dict(arrowstyle="->", color=C_TEAL, lw=0.9),
              bbox=dict(boxstyle="round,pad=0.18", fc="white", ec=C_TEAL, lw=0.7))

axRT.set_xlim(0.3, 52.8)
axRT.set_ylim(-3.9, 4.0)
axRT.set_ylabel("경기당 득실차 (골)", fontsize=9, fontweight="bold", color=C_NAVY)
axRT.set_title("② 토트넘 최근 52경기 EPL 흐름 (25/26 38G + 26/27 14G)", fontsize=10.5, fontweight="bold", color=C_NAVY, pad=8)
axRT.legend(loc="lower left", fontsize=7.8, frameon=True, facecolor="white")
axRT.set_xticks([1, 13, 26, 31, 38, 44, 52])
axRT.set_xticklabels(["25/26\n1R", "13R", "26R\n프랭크끝", "31R\n투도르끝", "38R\n잔류확정", "26/27\n6R", "14R\n아스날"], fontsize=7.8)

# Right bottom panel: 26/27 Cumulative Finishing vs Defense Variance
axRB = fig.add_subplot(gs[1, 1])
gws = epl26["gw"].values
cum_fin = np.cumsum(epl26["gf"].values - epl26["xg"].values)
cum_def = np.cumsum(epl26["xga"].values - epl26["ga"].values)
cum_tot = cum_fin + cum_def

axRB.axvspan(0.5, 6.5, color="#FFEDD5", alpha=0.5)
axRB.axvspan(6.5, 14.5, color="#CCFBF1", alpha=0.5)
axRB.axhline(0, color="#475569", lw=0.8)
axRB.plot(gws, cum_fin, color=C_RED, lw=1.9, ls="--", marker="s", ms=4, label="누적 결정력 편차 (GF - xG)")
axRB.plot(gws, cum_def, color=C_TEAL, lw=1.9, ls=":", marker="^", ms=4.2, label="누적 실점 방어 편차 (xGA - GA)")
axRB.plot(gws, cum_tot, color=C_NAVY, lw=2.4, marker="o", ms=4.5, label="누적 총 편차 (GD - xGD)")

axRB.annotate(f"6R 시점 결정력 {cum_fin[5]:+.2f}골\n(하위 6.2% 불운)", xy=(6, cum_fin[5]), xytext=(1.8, -5.2),
              fontsize=7.8, fontweight="bold", color=C_RED,
              arrowprops=dict(arrowstyle="->", color=C_RED, lw=0.9),
              bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=C_RED, lw=0.7))
axRB.annotate(f"14R 마감\n방어 {cum_def[-1]:+.2f} · 결정력 {cum_fin[-1]:+.2f}", xy=(14, cum_def[-1]), xytext=(9.4, 2.7),
              fontsize=7.8, fontweight="bold", color=C_NAVY,
              arrowprops=dict(arrowstyle="->", color=C_NAVY, lw=0.9),
              bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=C_NAVY, lw=0.7))

axRB.set_xlim(0.5, 14.6)
axRB.set_ylim(-6.2, 4.3)
axRB.set_xticks(range(1, 15))
axRB.set_xticklabels([f"{i}R" for i in range(1, 15)], fontsize=8)
axRB.set_ylabel("누적 편차 (골)", fontsize=9, fontweight="bold", color=C_NAVY)
axRB.set_title("③ 26/27 누적 결정력·실점 방어 편차: 초반 6경기 불운(-3.64골)이 후반 정상화로 반전", fontsize=10.2, fontweight="bold", color=C_NAVY, pad=6)
axRB.legend(loc="lower right", fontsize=7.6, frameon=True, facecolor="white", ncol=2)

fig.text(0.97, 0.015, "Data: Official FPL Opta (26/27 EPL 14G) & xgmind (Brighton/Marseille/Spurs 25/26, r=0.9996) | KU-SDA 분석 (2026년 12월 11일 기준)",
         ha="right", fontsize=7.8, color=C_SLATE)
fig.savefig(OUT / "fig1_de_zerbi_career_evolution.png", dpi=260)
plt.close(fig)

# =============================================================================
# FIG 2: EPL 20-Team Quadrant Paradox + 3-Layer SOS & 11v11 Reality Check
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.5, 6.4), dpi=260, gridspec_kw={"width_ratios": [1.1, 1.05]})
fig.subplots_adjust(left=0.06, right=0.97, top=0.83, bottom=0.12, wspace=0.26)
fig.suptitle("토트넘의 역설: EPL 수비 2위·공격 15위의 실체와 초반 vs 최근 3단계 검증",
             fontsize=15, fontweight="bold", color=C_NAVY, y=0.955)
fig.text(0.5, 0.895,
         "좌측: 26/27 EPL 20개 구단 공격(xG) vs 수비(xGA) 지형도  |  우측: 원시 xGD vs 상대 전력 보정(SOS) xGD (퇴장·포메이션 분리)",
         ha="center", fontsize=9.8, color=C_SLATE)

# Left: 20-Team Quadrant
ax1.set_facecolor(C_LIGHT)
ax1.grid(True, ls="--", alpha=0.35, color="#94A3B8")
avg_xg = st["xG"].mean()
avg_xga = st["xGA"].mean()
ax1.axvline(avg_xg, color="#94A3B8", lw=1.1, ls="--")
ax1.axhline(avg_xga, color="#94A3B8", lw=1.1, ls="--")

# Highlight quadrant labels
ax1.text(26.8, 12.6, "우승·챔스권\n(강공 + 철벽수비)", ha="right", va="top", fontsize=8.3, color=C_TEAL, fontweight="bold", alpha=0.85)
ax1.text(15.2, 12.6, "수비 강팀 · 공격 정체\n(토트넘 위치!)", ha="left", va="top", fontsize=8.5, color=C_NAVY, fontweight="bold",
         bbox=dict(boxstyle="round,pad=0.2", fc="#E0E7FF", ec=C_NAVY, lw=0.8))
ax1.text(15.2, 29.4, "강등 위험권\n(빈공 + 수비 불안)", ha="left", va="bottom", fontsize=8.2, color=C_RED, fontweight="bold", alpha=0.8)

kr_team = {
    "Arsenal": "아스날(1위)", "Man City": "맨시티(2위)", "Liverpool": "리버풀(3위)",
    "Brighton": "브라이튼(4위)", "Leeds": "리즈(5위)", "Brentford": "브렌트포드(6위)",
    "Chelsea": "첼시(7위)", "Bournemouth": "본머스(8위)", "Hull City": "헐시티(9위)",
    "Spurs": "토트넘(10위)", "Aston Villa": "빌라(11위)", "Newcastle": "뉴캐슬(12위)",
    "Everton": "에버턴(13위)", "Coventry City": "코번트리(14위)", "Nott'm Forest": "노팅엄(15위)",
    "Fulham": "풀럼(16위)", "Ipswich Town": "입스위치(17위)", "Sunderland": "선덜랜드(18위)",
    "Man Utd": "맨유(19위)", "Crystal Palace": "팰리스(20위)"
}
offsets_q = {
    "Spurs": (-18, -20), "Arsenal": (-15, -14), "Leeds": (-2, 10), "Man City": (-24, 11),
    "Bournemouth": (-15, 10), "Liverpool": (-52, 4), "Brighton": (-64, -12),
    "Man Utd": (-28, -14), "Chelsea": (-26, 9), "Hull City": (6, 6),
    "Crystal Palace": (-22, -14), "Nott'm Forest": (-35, 9), "Brentford": (-12, 9),
    "Fulham": (6, -11), "Everton": (-12, -13), "Aston Villa": (6, -3),
    "Newcastle": (-18, 8), "Sunderland": (6, 4), "Ipswich Town": (6, -12), "Coventry City": (6, -5)
}
for _, r in st.iterrows():
    is_sp = r["team"] == "Spurs"
    is_top = r["team"] in ("Arsenal", "Man City", "Liverpool", "Bournemouth")
    col = C_NAVY if is_sp else (C_TEAL if is_top else ("#DC2626" if r["Pos"] >= 18 else "#64748B"))
    sz = 260 if is_sp else (90 if is_top else 55)
    mk = "*" if is_sp else "o"
    ax1.scatter(r["xG"], r["xGA"], s=sz, c=col, marker=mk, edgecolors="white", lw=1.0, zorder=6 if is_sp else 4)
    lbl = kr_team.get(r["team"], r["team"])
    if is_sp or r["team"] in ("Arsenal", "Man City", "Liverpool", "Bournemouth", "Leeds", "Brighton", "Chelsea", "Hull City", "Man Utd", "Crystal Palace", "Nott'm Forest"):
        ax1.annotate(lbl, (r["xG"], r["xGA"]), xytext=offsets_q.get(r["team"], (6, 4)),
                     textcoords="offset points", fontsize=8.4 if is_sp else 7.7,
                     fontweight="bold" if is_sp else "normal", color=C_NAVY if is_sp else "#334155")

ax1.invert_yaxis()
ax1.set_xlim(14.5, 27.6)
ax1.set_ylim(30.2, 11.8)
ax1.set_xlabel("14경기 누적 기대득점 (xG · 리그 15위 = 18.50)", fontsize=9.3, fontweight="bold", color=C_NAVY)
ax1.set_ylabel("14경기 누적 기대실점 (xGA · 리그 2위 = 14.87)", fontsize=9.3, fontweight="bold", color=C_NAVY)
ax1.set_title("① 26/27 EPL 20개 구단 공격 vs 수비 분포 (GW14)", fontsize=10.8, fontweight="bold", color=C_NAVY, pad=9)

# Right: 3-Layer Reality Check (Raw xGD vs SOS-Adjusted xGD)
segs = [
    ("초반 전체\nGW1~6 (6G)", sos[sos["gw"] <= 6]),
    ("초반 개막전 제외\nGW2~6 (5G)", sos[(sos["gw"] >= 2) & (sos["gw"] <= 6)]),
    ("최근 전체\nGW7~14 (8G)", sos[sos["gw"] >= 7]),
    ("최근 순수 11대11\n(6G · 퇴장2G제외)", sos[sos["gw"].isin([7, 8, 10, 11, 13, 14])]),
    ("최근 4-2-3-1\n(5G · 주력전술)", sos[(sos["gw"] >= 7) & (sos["formation"] == "4-2-3-1")]),
    ("최근 11대11 4-2-3-1\n(3G · 첼·입·아)", sos[sos["gw"].isin([8, 11, 14])]),
    ("최근 4-3-3 실험\n(2G · 리즈·풀럼)", sos[(sos["gw"] >= 7) & (sos["formation"] == "4-3-3")]),
]
labels_s = [s[0] for s in segs]
raw_vals = [s[1]["xgd"].mean() for s in segs]
sos_vals = [s[1]["sos_adj_xgd"].mean() for s in segs]

y = np.arange(len(segs))
h = 0.34
ax2.set_facecolor(C_LIGHT)
ax2.grid(True, axis="x", ls="--", alpha=0.35, color="#94A3B8")
ax2.axvline(0, color="#334155", lw=1.0)

b1 = ax2.barh(y - h/2, raw_vals, height=h, color=[C_RED if v < 0 else C_NAVY for v in raw_vals], alpha=0.82, label="원시 경기당 xGD")
b2 = ax2.barh(y + h/2, sos_vals, height=h, color=[C_AMBER if v < 0 else C_TEAL for v in sos_vals], alpha=0.90, label="상대 전력 보정(SOS) xGD")

for i, (rv, sv) in enumerate(zip(raw_vals, sos_vals)):
    ax2.text(rv + (0.04 if rv >= 0 else -0.04), i - h/2, f"{rv:+.2f}", va="center",
             ha="left" if rv >= 0 else "right", fontsize=8.0, fontweight="bold", color=C_RED if rv < 0 else C_NAVY)
    ax2.text(sv + (0.04 if sv >= 0 else -0.04), i + h/2, f"{sv:+.2f}", va="center",
             ha="left" if sv >= 0 else "right", fontsize=8.0, fontweight="bold", color=C_AMBER if sv < 0 else C_TEAL)

ax2.set_yticks(y)
ax2.set_yticklabels(labels_s, fontsize=8.4, fontweight="bold", color="#1E293B")
ax2.invert_yaxis()
ax2.set_xlim(-1.18, 1.82)
ax2.set_xlabel("경기당 순기대득실차 (xGD/G)", fontsize=9.3, fontweight="bold", color=C_NAVY)
ax2.set_title("② 초반 vs 최근 3단계 검증: 퇴장·일정·포메이션 분리", fontsize=10.8, fontweight="bold", color=C_NAVY, pad=9)
ax2.legend(loc="lower right", fontsize=8.2, frameon=True, facecolor="white")

fig.text(0.97, 0.015, "Data: Official FPL Opta GW14 & ESPN Logs (Leave-Spurs-Out Opponent xG/xGA Control) | KU-SDA 분석 (2026년 12월)",
         ha="right", fontsize=7.8, color=C_SLATE)
fig.savefig(OUT / "fig2_epl_paradox_and_sos_shift.png", dpi=260)
plt.close(fig)

# =============================================================================
# FIG 3: 370 REAL (x, y) 2D SHOT MAPS — EARLY (GW1-6) vs RECENT (GW7-14)
# =============================================================================
def draw_half_pitch(ax):
    ax.set_facecolor("#F0FDF4")
    # Pitch range: x in [50, 100], y in [0, 100] (ESPN normalized pitch: goal at x=100, y=50)
    # Outer boundary
    ax.plot([50, 100, 100, 50, 50], [0, 0, 100, 100, 0], color="#475569", lw=1.3)
    # Penalty box (approx 16.5m / 105m = 15.7 units -> x=83..100, y=21..79)
    ax.plot([83, 100, 100, 83, 83], [21, 21, 79, 79, 21], color="#475569", lw=1.2)
    # Six-yard box (x=94.5..100, y=36.8..63.2)
    ax.plot([94.5, 100, 100, 94.5, 94.5], [36.8, 36.8, 63.2, 63.2, 36.8], color="#475569", lw=1.1)
    # Goal line mouth
    ax.plot([100, 100], [44.6, 55.4], color=C_NAVY, lw=3.5)
    # Penalty spot
    ax.scatter([88.5], [50], s=14, c="#475569", zorder=3)
    # Penalty arc
    arc = patches.Arc((88.5, 50), width=17.4, height=26.6, angle=0, theta1=128, theta2=232, color="#475569", lw=1.0)
    ax.add_patch(arc)
    ax.set_xlim(52, 101.5)
    ax.set_ylim(-2, 102)
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)

fig, axes = plt.subplots(2, 2, figsize=(13.6, 8.2), dpi=260)
fig.subplots_adjust(left=0.04, right=0.96, top=0.83, bottom=0.08, wspace=0.14, hspace=0.25)
fig.suptitle("실제 370개 2D 슈팅 좌표로 본 초반 6경기 vs 최근 8경기의 공간 변화",
             fontsize=15.2, fontweight="bold", color=C_NAVY, y=0.955)
fig.text(0.5, 0.898,
         "상단: 토트넘 공격 슈팅 좌표 (박스 안 비중 53.6% → 61.6%, 득점 3 → 12골)  |  하단: 상대 허용 슈팅 좌표 (경기당 14.5 → 9.2회 -37% 감소)",
         ha="center", fontsize=9.7, color=C_SLATE)

panels = [
    (axes[0, 0], "SPURS", "DeZerbi_2627_Early", 6,
     "① 초반 6경기(GW1~6) 토트넘 슈팅", C_NAVY, "외곽 중거리 의존 · 박스 안 53.6%"),
    (axes[0, 1], "SPURS", "DeZerbi_2627_Recent", 8,
     "② 최근 8경기(GW7~14) 토트넘 슈팅", C_TEAL, "박스 진입 확대 · 박스 안 61.6% (+8.0%p)"),
    (axes[1, 0], "OPP", "DeZerbi_2627_Early", 6,
     "③ 초반 6경기(GW1~6) 상대 허용 슈팅", C_RED, "경기당 14.5회 허용 · 9실점 (GW1 26슈팅)"),
    (axes[1, 1], "OPP", "DeZerbi_2627_Recent", 8,
     "④ 최근 8경기(GW7~14) 상대 허용 슈팅", C_AMBER, "경기당 9.2회(-37%) · 4실점 · 클린시트 4회"),
]

for ax, side, era, ng, title, col, sub_note in panels:
    draw_half_pitch(ax)
    sub = shots[(shots["side"] == side) & (shots["era"] == era)].dropna(subset=["x", "y"])
    non_g = sub[~sub["is_goal"]]
    g_pts = sub[sub["is_goal"]]
    # Plot non-goals & goals
    ax.scatter(non_g["x"], non_g["y"], s=34, c=col, alpha=0.42, edgecolors=col, lw=0.6, zorder=4, label="일반 슈팅")
    ax.scatter(g_pts["x"], g_pts["y"], s=145, c="#EF4444" if side == "OPP" else "#F59E0B",
               marker="*", edgecolors="#0F172A", lw=0.9, zorder=6, label="득점 / 실점")
    # Mean shot x vertical dashed guide
    mx = sub["x"].mean()
    ax.axvline(mx, color=col, ls=":", lw=1.3, alpha=0.8)
    ax.text(mx - 1.0, 95, f"평균 X={mx:.1f}", ha="right", va="top", fontsize=7.8, fontweight="bold", color=col,
            bbox=dict(boxstyle="round,pad=0.16", fc="white", ec=col, alpha=0.85, lw=0.6))
    # Summary badge bottom-left
    ibox = sub["in_box"].mean() * 100
    badge = f"총 {len(sub)}회 ({len(sub)/ng:.1f}/G) | 박스안 {ibox:.1f}% | 골 {len(g_pts)}개"
    ax.text(54, 5, badge, ha="left", va="bottom", fontsize=8.2, fontweight="bold", color="#0F172A",
            bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#94A3B8", alpha=0.92, lw=0.8))
    ax.set_title(f"{title}\n{sub_note}", fontsize=10.0, fontweight="bold", color=col if side == "SPURS" else "#1E293B", pad=6)

# Callout for Maddison's direct corner-kick goal at Sunderland in top-right panel
axes[0, 1].annotate("매디슨 70' 코너킥 직접 골\n(12R 선덜랜드전)", xy=(99.4, 99.1), xytext=(64, 91),
                    fontsize=7.6, fontweight="bold", color=C_NAVY,
                    arrowprops=dict(arrowstyle="->", color=C_NAVY, lw=0.9),
                    bbox=dict(boxstyle="round,pad=0.18", fc="white", ec=C_NAVY, alpha=0.92, lw=0.7))

handles, labels = axes[0, 1].get_legend_handles_labels()
fig.legend(handles, ["일반 슈팅 (색상: 구간별)", "실제 득점/실점 (★)"], loc="lower left",
           ncol=2, fontsize=8.6, frameon=True, facecolor="white", bbox_to_anchor=(0.04, 0.012))
fig.text(0.96, 0.018, "Data: ESPN Play-by-Play Exact 2D Shot Coordinates (26/27 EPL GW1–14, N=370, 첼시 자책골 1건 제외) | KU-SDA 분석",
         ha="right", fontsize=7.5, color=C_SLATE)
fig.savefig(OUT / "fig3_2d_shot_map_early_vs_recent.png", dpi=260)
plt.close(fig)

# =============================================================================
# FIG 4: 15-Min Interval Opta xGA Heatmap + Chameleon Possession (79.4% vs 38.9%)
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.6, 6.8), dpi=260, gridspec_kw={"width_ratios": [1.18, 1.0]})
fig.subplots_adjust(left=0.12, right=0.96, top=0.83, bottom=0.12, wspace=0.25)
fig.suptitle("언제 수비가 잠겼는가: 15분 단위 기대실점(xGA)과 데 제르비의 ‘카멜레온 점유율’",
             fontsize=15, fontweight="bold", color=C_NAVY, y=0.955)
fig.text(0.5, 0.898,
         "좌측: GW1 브렌트포드(3.87) 이후 13경기 평균 xGA 0.85 철벽 유지  |  우측: 팰리스 79.4% 지배 vs 아스날 38.9% 역습 전환의 유연성",
         ha="center", fontsize=9.7, color=C_SLATE)

# Left: Heatmap
bins = ["0-15", "15-30", "30-45", "45-60", "60-75", "75-90+"]
mat = tele[bins].values
cmap = LinearSegmentedColormap.from_list("spurs_heat", ["#F8FAFC", "#FEF3C7", "#F59E0B", "#DC2626", "#7F1D1D"])
im = ax1.imshow(mat, aspect="auto", cmap=cmap, vmin=0, vmax=0.95)

opp_kr_short = {
    "Brentford": "브렌트포드", "Newcastle": "뉴캐슬", "Nott'm Forest": "노팅엄", "Everton": "에버턴",
    "Aston Villa": "아스톤빌라", "Man Utd": "맨유", "Coventry City": "코번트리", "Chelsea": "첼시",
    "Crystal Palace": "팰리스", "Leeds": "리즈", "Ipswich Town": "입스위치", "Sunderland": "선덜랜드",
    "Fulham": "풀럼", "Arsenal": "아스날"
}
# Exact conceded minutes per GW from verified goal table
conceded_bins = {
    1: [0, 2, 3],       # 12', 33', 49'
    2: [4, 4],          # 62', 72'
    5: [2, 4, 5],       # 45+4', 67', 79'
    6: [4],             # 73'
    7: [3],             # 49'
    10: [5],            # 79'
    13: [1],            # 21'
    14: [4],            # 74'
}
ylabels = []
for _, r in tele.iterrows():
    g = int(r["gw"])
    tag = "초반" if g <= 6 else "최근"
    ylabels.append(f"{g}R {opp_kr_short.get(r['opp'], r['opp'])}({r['H_A']}) {r['score']} [{tag}]")

for i in range(len(tele)):
    gw_i = int(tele.iloc[i]["gw"])
    stars_map = {}
    for b_idx in conceded_bins.get(gw_i, []):
        stars_map[b_idx] = stars_map.get(b_idx, 0) + 1
    for j in range(6):
        val = mat[i, j]
        st_str = " ★" * stars_map.get(j, 0)
        txt_col = "white" if val >= 0.50 else "#1E293B"
        ax1.text(j, i, f"{val:.2f}{st_str}", ha="center", va="center", fontsize=7.6,
                 fontweight="bold" if (val >= 0.40 or st_str) else "normal", color=txt_col)

# Dividing line between GW6 & GW7
ax1.axhline(5.5, color=C_NAVY, lw=2.3, ls="--")

ax1.set_yticks(range(len(tele)))
ax1.set_yticklabels(ylabels, fontsize=8.0, color="#1E293B")
ax1.set_xticks(range(6))
ax1.set_xticklabels(["0-15'", "15-30'", "30-45'", "45-60'", "60-75'", "75-90+'"], fontsize=8.4, fontweight="bold")
ax1.set_title("① 15분 단위 기대실점(xGA) & 실점(★) — 점선 위 초반(1.43) / 아래 최근(0.79)", fontsize=9.8, fontweight="bold", color=C_NAVY, pad=9)
cb = fig.colorbar(im, ax=ax1, fraction=0.032, pad=0.02)
cb.set_label("15분 구간 xGA", fontsize=8)

# Right: Chameleon Possession + Passes + xGD overlay
ax2.set_facecolor(C_LIGHT)
ax2.grid(True, axis="y", ls="--", alpha=0.35, color="#94A3B8")
gws = epl26["gw"].values
poss = epl26["poss"].values
xgd_v = epl26["xgd"].values
bar_c = [C_RED if g <= 6 else (C_AMBER if f == "4-3-3" else C_TEAL) for g, f in zip(gws, epl26["formation"])]
ax2.bar(gws, poss, width=0.62, color=bar_c, alpha=0.78, zorder=3)
ax2.axvline(6.5, color=C_NAVY, lw=1.6, ls="--")

for g, p, f, x in zip(gws, poss, epl26["formation"], xgd_v):
    ax2.text(g, p + 1.4, f"{p:.0f}%", ha="center", va="bottom", fontsize=7.5, fontweight="bold", color="#1E293B")

ax2.annotate("GW9 팰리스(13'퇴장)\n점유 79.4% · 816패스\nxGD +3.32", xy=(9, 84.5), xytext=(6.8, 95.5),
             fontsize=7.5, fontweight="bold", color=C_NAVY,
             arrowprops=dict(arrowstyle="->", color=C_NAVY, lw=0.9),
             bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=C_NAVY, lw=0.7))
ax2.annotate("GW14 1위 아스날\n점유 38.9%로 의도적 하향\n→ xGD +0.60(보정 +1.43)!", xy=(14, 38.9), xytext=(9.3, 21.0),
             fontsize=7.8, fontweight="bold", color=C_RED,
             arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.1),
             bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=C_RED, lw=0.8))
ax2.annotate("4-3-3 실험 2경기\n(리즈·풀럼: 0승)", xy=(10, 65.5), xytext=(10.7, 94.0),
             fontsize=7.5, fontweight="bold", color=C_AMBER,
             arrowprops=dict(arrowstyle="->", color=C_AMBER, lw=0.9),
             bbox=dict(boxstyle="round,pad=0.18", fc="white", ec=C_AMBER, lw=0.7))

ax2.set_xlim(0.3, 14.8)
ax2.set_ylim(0, 108)
ax2.set_xticks(range(1, 15))
ax2.set_xticklabels([f"{i}R" for i in range(1, 15)], fontsize=8.1)
ax2.set_ylabel("경기별 점유율 (%)", fontsize=9.2, fontweight="bold", color=C_NAVY)
ax2.set_title("② 데 제르비의 ‘카멜레온 점유율’: 약팀 79% 압살 vs 1위 아스날 39% 실리", fontsize=10.2, fontweight="bold", color=C_NAVY, pad=9)

# Custom legend patches for right panel
leg_p = [
    patches.Patch(color=C_RED, alpha=0.78, label="초반 6경기 (평균 58.6%)"),
    patches.Patch(color=C_TEAL, alpha=0.78, label="최근 4-2-3-1 / 3-1-4-2"),
    patches.Patch(color=C_AMBER, alpha=0.78, label="최근 4-3-3 실험 (무승)"),
]
ax2.legend(handles=leg_p, loc="lower left", fontsize=7.8, frameon=True, facecolor="white")

fig.text(0.96, 0.015, "Data: Official FPL Opta (Player xGC Telescoping) & ESPN Match Logs | KU-SDA 분석 (2026년 12월)",
         ha="right", fontsize=7.8, color=C_SLATE)
fig.savefig(OUT / "fig4_telescoping_xga_and_chameleon.png", dpi=260)
plt.close(fig)

print("Generated fig1, fig2, fig3, fig4 cleanly!")
