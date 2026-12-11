"""Generate clean, high-readability editorial charts fig1–fig4 (The Athletic / KU-SDA style)."""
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
plt.rcParams["axes.linewidth"] = 0.9
plt.rcParams["axes.spines.top"] = False
plt.rcParams["axes.spines.right"] = False

C_NAVY = "#132257"
C_TEAL = "#0D9488"
C_RED = "#C8102E"
C_AMBER = "#D97706"
C_PURPLE = "#6D28D9"
C_SLATE = "#64748B"
C_BG = "#F8FAFC"

master = pd.read_csv(OUT / "spurs_67_matches_master.csv")
st = pd.read_csv(OUT / "epl_2627_standings_gw14.csv")
sos = pd.read_csv(OUT / "spurs_2627_sos_14matches.csv")
shots = pd.read_csv(OUT / "spurs_2627_shots_2d.csv")
tele = pd.read_csv(OUT / "spurs_2627_telescoping_xga.csv")

epl52 = master[master["league"] == "eng.1"].sort_values("date").reset_index(drop=True)
epl26 = epl52[epl52["season"] == 2026].sort_values("gw").reset_index(drop=True)

# =============================================================================
# FIG 1: De Zerbi 4-Season Career Evolution + 26/27 14-Match Shift (Clean 2-Panel!)
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 5.8), dpi=260, gridspec_kw={"width_ratios": [1.05, 1.15]})
fig.subplots_adjust(left=0.07, right=0.97, top=0.81, bottom=0.14, wspace=0.22)

fig.suptitle("데 제르비볼의 진화: 브라이튼·마르세유(115G)를 깬 토트넘 2.0",
             fontsize=15.5, fontweight="bold", color=C_NAVY, y=0.95)
fig.text(0.5, 0.885,
         "좌측: 커리어 4시즌 내내 1.37–1.49였던 xGA가 토트넘에서 0.78–0.79로 급감  |  우측: 26/27 초반 6R vs 최근 8R 경기별 xGD",
         ha="center", fontsize=9.8, color=C_SLATE)

# Left Panel: Career Evolution Scatter (wide spacing, zero colliding lines!)
ax1.set_facecolor(C_BG)
ax1.grid(True, ls="--", alpha=0.28, color="#94A3B8")
ax1.axhspan(1.36, 1.50, color=C_PURPLE, alpha=0.10, zorder=1)
ax1.text(2.44, 1.23, "기존 브라이튼·마르세유 고정 실점대 (1.37–1.49)",
         ha="right", va="bottom", fontsize=8.6, fontweight="bold", color=C_PURPLE)

career_pts = [
    ("브라이튼 22/23", 2.34, 1.41, C_PURPLE, "o", 110, (-8, -22), "center"),
    ("브라이튼 23/24", 1.53, 1.49, C_PURPLE, "o", 110, (0, -22), "center"),
    ("마르세유 24/25", 1.91, 1.37, "#7C3AED", "D", 100, (0, 13), "center"),
    ("마르세유 25/26", 1.80, 1.40, "#7C3AED", "D", 100, (8, -22), "left"),
    ("투도르 25/26 (0.20)", 1.03, 1.83, "#64748B", "X", 110, (10, -4), "left"),
    ("데 제르비 25/26 잔류", 1.09, 0.78, C_NAVY, "s", 130, (-4, 13), "left"),
    ("26/27 초반 (GW1–6)", 1.11, 1.43, C_RED, "s", 145, (10, -20), "left"),
    ("26/27 최근 (GW7–14)", 1.48, 0.79, C_TEAL, "*", 340, (12, 0), "left"),
]
for lbl, xg, xga, col, mk, sz, off, ha in career_pts:
    ax1.scatter(xg, xga, s=sz, c=col, marker=mk, edgecolors="white", lw=1.2, zorder=5)
    is_hi = "최근" in lbl or "초반" in lbl or "잔류" in lbl
    ax1.annotate(lbl, (xg, xga), xytext=off, textcoords="offset points", ha=ha,
                 fontsize=9.0 if is_hi else 8.4, fontweight="bold" if is_hi else "normal",
                 color=col if is_hi else "#334155")

# Single clean focal arrow: GW1-6 -> GW7-14
ax1.annotate("", xy=(1.44, 0.84), xytext=(1.15, 1.38),
             arrowprops=dict(arrowstyle="-|>", color=C_TEAL, lw=2.4, mutation_scale=14))
ax1.text(1.36, 1.11, "체질 전환\nxGA -0.64\nxG +0.37", ha="left", va="center",
         fontsize=8.8, fontweight="bold", color=C_TEAL,
         bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=C_TEAL, lw=1.0))

ax1.invert_yaxis()
ax1.set_xlim(0.90, 2.50)
ax1.set_ylim(1.96, 0.62)
ax1.set_xlabel("경기당 기대득점 (xG/G · 오른쪽이 강함)", fontsize=9.8, fontweight="bold", color=C_NAVY)
ax1.set_ylabel("경기당 기대실점 (xGA/G · 위쪽이 강함)", fontsize=9.8, fontweight="bold", color=C_NAVY)
ax1.set_title("① 커리어 4시즌 & 토트넘 공격·수비 궤적", fontsize=11.2, fontweight="bold", color=C_NAVY, pad=10)
ax1.tick_params(labelsize=9.0)

# Right Panel: Clean 26/27 GW1-14 xGD vs GD
ax2.set_facecolor(C_BG)
ax2.grid(True, axis="y", ls="--", alpha=0.28, color="#94A3B8")
ax2.axvspan(0.5, 6.5, color="#FEE2E2", alpha=0.38, zorder=0)
ax2.axvspan(6.5, 14.5, color="#CCFBF1", alpha=0.38, zorder=0)
ax2.axvline(6.5, color=C_NAVY, lw=1.6, ls="--", zorder=2)
ax2.axhline(0, color="#475569", lw=1.0, zorder=2)

gws = epl26["gw"].values
bar_c = [C_TEAL if v >= 0 else C_RED for v in epl26["gd"]]
ax2.bar(gws, epl26["gd"], width=0.58, color=bar_c, alpha=0.35, label="실제 득실차 (GD)", zorder=3)
ax2.plot(gws, epl26["xgd"], color=C_NAVY, lw=2.3, marker="o", ms=5.8, label="기대득실차 (xGD)", zorder=5)

ax2.text(3.5, 3.85, "초반 6R (승점 3 · xGD -0.32)", ha="center", va="top",
         fontsize=9.2, fontweight="bold", color=C_RED)
ax2.text(10.5, 3.85, "최근 8R (승점 17 · xGD +0.70)", ha="center", va="top",
         fontsize=9.2, fontweight="bold", color=C_TEAL)

ax2.annotate("1R 브렌트포드 0-3\n(xGD -3.30)", xy=(1, -3.30), xytext=(3.8, -2.45),
             fontsize=8.5, fontweight="bold", color=C_RED, ha="center", va="center",
             arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.0),
             bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=C_RED, lw=0.8))
ax2.annotate("9R 팰리스 2-0\n(+3.32 · 상대퇴장)", xy=(9, 3.32), xytext=(7.2, 2.35),
             fontsize=8.4, fontweight="bold", color=C_NAVY, ha="center",
             arrowprops=dict(arrowstyle="->", color=C_NAVY, lw=0.9),
             bbox=dict(boxstyle="round,pad=0.20", fc="white", ec=C_NAVY, lw=0.7))
ax2.annotate("14R 1위 아스날 1-1\n(xGD +0.60)", xy=(14, 0.60), xytext=(11.3, -2.55),
             fontsize=8.6, fontweight="bold", color=C_TEAL, ha="center",
             arrowprops=dict(arrowstyle="->", color=C_TEAL, lw=1.0),
             bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=C_TEAL, lw=0.8))

ax2.set_xlim(0.3, 14.7)
ax2.set_ylim(-4.0, 4.2)
ax2.set_xticks(range(1, 15))
ax2.set_xticklabels([f"{i}R" for i in range(1, 15)], fontsize=8.8)
ax2.set_xlabel("2026/27 프리미어리그 라운드", fontsize=9.8, fontweight="bold", color=C_NAVY)
ax2.set_ylabel("경기당 득실차 (골)", fontsize=9.8, fontweight="bold", color=C_NAVY)
ax2.set_title("② 26/27 토트넘 14경기 경기별 xGD vs 실제 GD", fontsize=11.2, fontweight="bold", color=C_NAVY, pad=10)
ax2.legend(loc="lower center", bbox_to_anchor=(0.35, 0.02), ncol=2, fontsize=8.6, frameon=True, facecolor="white")
ax2.tick_params(labelsize=9.0)

fig.text(0.97, 0.02, "Data: Official FPL Opta (26/27 EPL 14G) & xgmind (Brighton/Marseille/Spurs 25/26, r=0.9996) | KU-SDA 분석",
         ha="right", fontsize=8.2, color=C_SLATE)
fig.savefig(OUT / "fig1_de_zerbi_career_evolution.png", dpi=260)
plt.close(fig)

# =============================================================================
# FIG 2: EPL 20-Team Paradox Quadrant + Clean 5-Row 3-Layer SOS Check
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 5.7), dpi=260, gridspec_kw={"width_ratios": [1.08, 1.05]})
fig.subplots_adjust(left=0.07, right=0.97, top=0.81, bottom=0.14, wspace=0.28)
fig.suptitle("토트넘의 역설: EPL 수비 2위·공격 15위와 초반 vs 최근 3단계 검증",
             fontsize=15.2, fontweight="bold", color=C_NAVY, y=0.95)
fig.text(0.5, 0.885,
         "좌측: 26/27 EPL 20개 구단 공격(xG) vs 수비(xGA) 분포  |  우측: 퇴장·일정(SOS)·포메이션을 분리한 순기대득실차(xGD)",
         ha="center", fontsize=9.8, color=C_SLATE)

ax1.set_facecolor(C_BG)
ax1.grid(True, ls="--", alpha=0.28, color="#94A3B8")
ax1.axvline(st["xG"].mean(), color="#94A3B8", lw=1.1, ls="--")
ax1.axhline(st["xGA"].mean(), color="#94A3B8", lw=1.1, ls="--")

ax1.text(15.0, 12.6, "수비 강팀 · 공격 정체\n(토트넘 위치)", ha="left", va="top",
         fontsize=8.8, fontweight="bold", color=C_NAVY,
         bbox=dict(boxstyle="round,pad=0.22", fc="#E0E7FF", ec=C_NAVY, lw=0.8))
ax1.text(27.0, 12.6, "우승·챔스권", ha="right", va="top", fontsize=9.0, fontweight="bold", color=C_TEAL)

show_teams = {
    "Spurs": ("토트넘 (10위)", (0, -21), "center"),
    "Arsenal": ("아스날 (1위)", (0, -16), "center"),
    "Man City": ("맨시티 (2위)", (-6, -16), "center"),
    "Liverpool": ("리버풀 (3위)", (-10, 12), "right"),
    "Bournemouth": ("본머스 (8위)", (0, 12), "center"),
    "Brighton": ("브라이튼 (4위)", (-10, -12), "right"),
    "Leeds": ("리즈 (5위)", (6, 8), "left"),
    "Hull City": ("헐시티 (9위)", (6, 8), "left"),
    "Man Utd": ("맨유 (19위)", (-8, -14), "center"),
    "Crystal Palace": ("팰리스 (20위)", (0, -15), "center"),
}
for _, r in st.iterrows():
    nm = r["team"]
    is_sp = nm == "Spurs"
    is_top = nm in ("Arsenal", "Man City", "Liverpool", "Bournemouth")
    col = C_NAVY if is_sp else (C_TEAL if is_top else (C_RED if r["Pos"] >= 19 else "#94A3B8"))
    sz = 300 if is_sp else (95 if is_top else 55)
    ax1.scatter(r["xG"], r["xGA"], s=sz, c=col, marker="*" if is_sp else "o",
                edgecolors="white", lw=1.0, zorder=6 if is_sp else 4)
    if nm in show_teams:
        lbl, off, ha = show_teams[nm]
        ax1.annotate(lbl, (r["xG"], r["xGA"]), xytext=off, textcoords="offset points", ha=ha,
                     fontsize=9.2 if is_sp else 8.4, fontweight="bold" if is_sp else "normal",
                     color=C_NAVY if is_sp else "#334155")

ax1.invert_yaxis()
ax1.set_xlim(14.5, 27.6)
ax1.set_ylim(30.4, 11.8)
ax1.set_xlabel("14경기 기대득점 (xG · 토트넘 15위)", fontsize=9.8, fontweight="bold", color=C_NAVY)
ax1.set_ylabel("14경기 기대실점 (xGA · 토트넘 2위)", fontsize=9.8, fontweight="bold", color=C_NAVY)
ax1.set_title("① 26/27 EPL 20개 구단 공격 vs 수비", fontsize=11.2, fontweight="bold", color=C_NAVY, pad=10)
ax1.tick_params(labelsize=9.0)

# Right: Clean 6-row SOS check (crisp spacing, large labels)
segs = [
    ("초반 전체 (GW1–6)", sos[sos["gw"] <= 6]),
    ("개막전 제외 (GW2–6)", sos[(sos["gw"] >= 2) & (sos["gw"] <= 6)]),
    ("최근 전체 (GW7–14)", sos[sos["gw"] >= 7]),
    ("최근 순수 11대11 (6G)", sos[sos["gw"].isin([7, 8, 10, 11, 13, 14])]),
    ("최근 11대11 4-2-3-1 (3G)", sos[sos["gw"].isin([8, 11, 14])]),
    ("최근 4-3-3 실험 (2G)", sos[(sos["gw"] >= 7) & (sos["formation"] == "4-3-3")]),
]
y = np.arange(len(segs))
h = 0.35
raw_v = [s[1]["xgd"].mean() for s in segs]
sos_v = [s[1]["sos_adj_xgd"].mean() for s in segs]

ax2.set_facecolor(C_BG)
ax2.grid(True, axis="x", ls="--", alpha=0.28, color="#94A3B8")
ax2.axvline(0, color="#334155", lw=1.1)
ax2.barh(y - h/2, raw_v, height=h, color=[C_RED if v < 0 else C_NAVY for v in raw_v], alpha=0.82, label="원시 xGD")
ax2.barh(y + h/2, sos_v, height=h, color=[C_AMBER if v < 0 else C_TEAL for v in sos_v], alpha=0.92, label="상대 보정(SOS) xGD")

for i, (rv, sv) in enumerate(zip(raw_v, sos_v)):
    ax2.text(rv + (0.04 if rv >= 0 else -0.04), i - h/2, f"{rv:+.2f}", va="center",
             ha="left" if rv >= 0 else "right", fontsize=8.8, fontweight="bold", color=C_RED if rv < 0 else C_NAVY)
    ax2.text(sv + (0.04 if sv >= 0 else -0.04), i + h/2, f"{sv:+.2f}", va="center",
             ha="left" if sv >= 0 else "right", fontsize=8.8, fontweight="bold", color=C_AMBER if sv < 0 else C_TEAL)

ax2.set_yticks(y)
ax2.set_yticklabels([s[0] for s in segs], fontsize=9.1, fontweight="bold", color="#1E293B")
ax2.invert_yaxis()
ax2.set_xlim(-1.18, 1.48)
ax2.set_xlabel("경기당 순기대득실차 (xGD/G)", fontsize=9.8, fontweight="bold", color=C_NAVY)
ax2.set_title("② 초반 vs 최근: 퇴장·일정·포메이션 분리", fontsize=11.2, fontweight="bold", color=C_NAVY, pad=10)
ax2.legend(loc="lower right", fontsize=8.8, frameon=True, facecolor="white")
ax2.tick_params(axis="x", labelsize=9.0)

fig.text(0.97, 0.02, "Data: Official FPL Opta GW14 & Leave-Spurs-Out Opponent xG/xGA Control | KU-SDA 분석",
         ha="right", fontsize=8.2, color=C_SLATE)
fig.savefig(OUT / "fig2_epl_paradox_and_sos_shift.png", dpi=260)
plt.close(fig)

# =============================================================================
# FIG 3: 370 REAL (x, y) 2D SHOT MAPS — CLEAN HIGH-CONTRAST PITCHES
# =============================================================================
def draw_half_pitch(ax):
    ax.set_facecolor("#F8FAFC")
    ax.plot([50, 100, 100, 50, 50], [0, 0, 100, 100, 0], color="#64748B", lw=1.3)
    ax.plot([83, 100, 100, 83, 83], [21, 21, 79, 79, 21], color="#64748B", lw=1.3)
    ax.plot([94.5, 100, 100, 94.5, 94.5], [36.8, 36.8, 63.2, 63.2, 36.8], color="#64748B", lw=1.1)
    ax.plot([100, 100], [44.6, 55.4], color=C_NAVY, lw=4.0)
    ax.scatter([88.5], [50], s=18, c="#64748B", zorder=3)
    arc = patches.Arc((88.5, 50), width=17.4, height=26.6, angle=0, theta1=128, theta2=232, color="#64748B", lw=1.1)
    ax.add_patch(arc)
    ax.set_xlim(52, 101.6)
    ax.set_ylim(-2, 102)
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)

fig, axes = plt.subplots(2, 2, figsize=(11.6, 7.6), dpi=260)
fig.subplots_adjust(left=0.03, right=0.97, top=0.82, bottom=0.09, wspace=0.10, hspace=0.25)
fig.suptitle("실제 370개 2D 슈팅 좌표: 초반 6경기 vs 최근 8경기의 공간 변화",
             fontsize=15.2, fontweight="bold", color=C_NAVY, y=0.955)
fig.text(0.5, 0.892,
         "상단: 토트넘 공격 (박스 안 슈팅 53.6% → 61.6%, 득점 3 → 12골)  |  하단: 상대 허용 슈팅 (14.5 → 9.2회/G, -37%)",
         ha="center", fontsize=9.8, color=C_SLATE)

panels = [
    (axes[0, 0], "SPURS", "DeZerbi_2627_Early", 6, "① 초반 6경기(GW1–6) 토트넘 슈팅", C_NAVY),
    (axes[0, 1], "SPURS", "DeZerbi_2627_Recent", 8, "② 최근 8경기(GW7–14) 토트넘 슈팅", C_TEAL),
    (axes[1, 0], "OPP", "DeZerbi_2627_Early", 6, "③ 초반 6경기(GW1–6) 상대 허용 슈팅", C_RED),
    (axes[1, 1], "OPP", "DeZerbi_2627_Recent", 8, "④ 최근 8경기(GW7–14) 상대 허용 슈팅", C_AMBER),
]
for ax, side, era, ng, title, col in panels:
    draw_half_pitch(ax)
    sub = shots[(shots["side"] == side) & (shots["era"] == era)].dropna(subset=["x", "y"])
    non_g = sub[~sub["is_goal"]]
    g_pts = sub[sub["is_goal"]]
    ax.scatter(non_g["x"], non_g["y"], s=42, c=col, alpha=0.45, edgecolors=col, lw=0.7, zorder=4)
    ax.scatter(g_pts["x"], g_pts["y"], s=180, c="#EF4444" if side == "OPP" else "#F59E0B",
               marker="*", edgecolors="#0F172A", lw=1.0, zorder=6)
    ibox = sub["in_box"].mean() * 100
    badge = f"총 {len(sub)}회 ({len(sub)/ng:.1f}/G) · 박스안 {ibox:.1f}% · 골 {len(g_pts)}개"
    ax.text(53.5, 5.5, badge, ha="left", va="bottom", fontsize=9.0, fontweight="bold", color="#0F172A",
            bbox=dict(boxstyle="round,pad=0.28", fc="white", ec=col, alpha=0.95, lw=1.0))
    ax.set_title(title, fontsize=11.0, fontweight="bold", color=col, pad=7)

axes[0, 1].annotate("매디슨 70' 코너킥 직접 골", xy=(99.3, 99.1), xytext=(60, 91),
                    fontsize=8.6, fontweight="bold", color=C_NAVY,
                    arrowprops=dict(arrowstyle="->", color=C_NAVY, lw=1.0),
                    bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=C_NAVY, lw=0.8))

h_leg = [
    plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=C_NAVY, markersize=8, alpha=0.65, label="일반 슈팅"),
    plt.Line2D([0], [0], marker="*", color="w", markerfacecolor="#F59E0B", markeredgecolor="#0F172A", markersize=13, label="득점 / 실점 (★)")
]
fig.legend(handles=h_leg, loc="lower left", ncol=2, fontsize=9.2, frameon=True, facecolor="white", bbox_to_anchor=(0.03, 0.015))
fig.text(0.97, 0.022, "Data: ESPN Play-by-Play 2D Shot Coordinates (26/27 EPL GW1–14, N=370, 첼시 자책골 제외) | KU-SDA 분석",
         ha="right", fontsize=8.0, color=C_SLATE)
fig.savefig(OUT / "fig3_2d_shot_map_early_vs_recent.png", dpi=260)
plt.close(fig)

# =============================================================================
# FIG 4: 15-Min Interval Opta xGA Heatmap + Chameleon Possession (Airy 2-Panel!)
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 6.2), dpi=260, gridspec_kw={"width_ratios": [1.15, 1.0]})
fig.subplots_adjust(left=0.14, right=0.97, top=0.81, bottom=0.12, wspace=0.22)
fig.suptitle("언제 수비가 잠겼는가: 15분 단위 xGA와 ‘카멜레온 점유율’",
             fontsize=15.2, fontweight="bold", color=C_NAVY, y=0.95)
fig.text(0.5, 0.885,
         "좌측: 개막전(3.87) 이후 13경기 평균 xGA 0.85 철벽  |  우측: 팰리스 79% 압살 vs 1위 아스날 39% 실리 전환",
         ha="center", fontsize=9.8, color=C_SLATE)

bins = ["0-15", "15-30", "30-45", "45-60", "60-75", "75-90+"]
mat = tele[bins].values
cmap = LinearSegmentedColormap.from_list("spurs_heat", ["#F8FAFC", "#FEF3C7", "#F59E0B", "#DC2626", "#7F1D1D"])
im = ax1.imshow(mat, aspect="auto", cmap=cmap, vmin=0, vmax=0.95)
ax1.spines["top"].set_visible(True); ax1.spines["right"].set_visible(True)

opp_short = {
    "Brentford": "브렌트", "Newcastle": "뉴캐슬", "Nott'm Forest": "노팅엄", "Everton": "에버턴",
    "Aston Villa": "빌라", "Man Utd": "맨유", "Coventry City": "코번트리", "Chelsea": "첼시",
    "Crystal Palace": "팰리스", "Leeds": "리즈", "Ipswich Town": "입스위치", "Sunderland": "선덜랜드",
    "Fulham": "풀럼", "Arsenal": "아스날"
}
conceded_bins = {1: [0, 2, 3], 2: [4, 4], 5: [2, 4, 5], 6: [4], 7: [3], 10: [5], 13: [1], 14: [4]}
ylabels = [f"{int(r['gw'])}R {opp_short.get(r['opp'], r['opp'])}({r['H_A']}) {r['score']}" for _, r in tele.iterrows()]

for i in range(len(tele)):
    gw_i = int(tele.iloc[i]["gw"])
    smap = {}
    for b_idx in conceded_bins.get(gw_i, []):
        smap[b_idx] = smap.get(b_idx, 0) + 1
    for j in range(6):
        val = mat[i, j]
        st_s = "★" * smap.get(j, 0)
        lbl = f"{val:.2f}{' ' + st_s if st_s else ''}"
        ax1.text(j, i, lbl, ha="center", va="center", fontsize=8.3,
                 fontweight="bold" if (val >= 0.35 or st_s) else "normal",
                 color="white" if val >= 0.48 else "#1E293B")

ax1.axhline(5.5, color=C_NAVY, lw=2.4, ls="--")
ax1.set_yticks(range(len(tele)))
ax1.set_yticklabels(ylabels, fontsize=8.8, fontweight="bold", color="#1E293B")
ax1.set_xticks(range(6))
ax1.set_xticklabels(["0–15'", "15–30'", "30–45'", "45–60'", "60–75'", "75–90+'"], fontsize=8.6, fontweight="bold")
ax1.set_title("① 15분 단위 xGA & 실점(★) — 점선 아래 최근 8R", fontsize=10.6, fontweight="bold", color=C_NAVY, pad=10)

# Right: Chameleon Possession
ax2.set_facecolor(C_BG)
ax2.grid(True, axis="y", ls="--", alpha=0.28, color="#94A3B8")
gws = epl26["gw"].values
poss = epl26["poss"].values
bar_c = [C_RED if g <= 6 else (C_AMBER if f == "4-3-3" else C_TEAL) for g, f in zip(gws, epl26["formation"])]
ax2.bar(gws, poss, width=0.64, color=bar_c, alpha=0.84, zorder=3)
ax2.axvline(6.5, color=C_NAVY, lw=1.6, ls="--")

for g, p in zip(gws, poss):
    ax2.text(g, p + 1.5, f"{p:.0f}%", ha="center", va="bottom", fontsize=8.0, fontweight="bold", color="#1E293B")

ax2.annotate("9R 팰리스 (13' 퇴장)\n79.4% · 816패스", xy=(9, 85), xytext=(7.2, 98),
             fontsize=8.4, fontweight="bold", color=C_NAVY, ha="center",
             arrowprops=dict(arrowstyle="->", color=C_NAVY, lw=0.9),
             bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=C_NAVY, lw=0.8))
ax2.annotate("4-3-3 실험 2경기\n(리즈·풀럼 무승)", xy=(10, 67), xytext=(11.8, 96),
             fontsize=8.4, fontweight="bold", color=C_AMBER, ha="center",
             arrowprops=dict(arrowstyle="->", color=C_AMBER, lw=0.9),
             bbox=dict(boxstyle="round,pad=0.20", fc="white", ec=C_AMBER, lw=0.8))
ax2.annotate("14R 1위 아스날\n의도적 38.9% 전환\n→ 보정 xGD +1.43!", xy=(14, 39), xytext=(9.8, 19),
             fontsize=8.6, fontweight="bold", color=C_RED, ha="center",
             arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.1),
             bbox=dict(boxstyle="round,pad=0.24", fc="white", ec=C_RED, lw=0.9))

ax2.set_xlim(0.3, 14.8)
ax2.set_ylim(0, 112)
ax2.set_xticks(range(1, 15))
ax2.set_xticklabels([f"{i}R" for i in range(1, 15)], fontsize=8.6)
ax2.set_ylabel("경기별 점유율 (%)", fontsize=9.8, fontweight="bold", color=C_NAVY)
ax2.set_title("② 데 제르비의 ‘카멜레온 점유율’ (GW1–14)", fontsize=10.8, fontweight="bold", color=C_NAVY, pad=10)
ax2.legend(handles=[
    patches.Patch(color=C_RED, alpha=0.84, label="초반 6R (58.6%)"),
    patches.Patch(color=C_TEAL, alpha=0.84, label="최근 4-2-3-1 / 3백"),
    patches.Patch(color=C_AMBER, alpha=0.84, label="최근 4-3-3 (무승)")
], loc="lower left", fontsize=8.4, frameon=True, facecolor="white")
ax2.tick_params(axis="y", labelsize=9.0)

fig.text(0.97, 0.02, "Data: Official FPL Opta (xGC Telescoping) & ESPN Match Logs | KU-SDA 분석 (2026년 12월)",
         ha="right", fontsize=8.2, color=C_SLATE)
fig.savefig(OUT / "fig4_telescoping_xga_and_chameleon.png", dpi=260)
plt.close(fig)

print("Redesigned fig1–fig4 cleanly!")
