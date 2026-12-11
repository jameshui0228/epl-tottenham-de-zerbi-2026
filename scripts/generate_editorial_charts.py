"""Generate v2.0 practitioner-grade editorial charts fig1–fig4 (de-confounded, high readability)."""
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

epl52 = pd.read_csv(OUT / "spurs_52_epl_buildup_fingerprint.csv").sort_values("date").reset_index(drop=True)
epl26 = epl52[epl52["season"] == 2026].sort_values("gw").reset_index(drop=True)
st = pd.read_csv(OUT / "epl_2627_standings_gw14.csv")
sos = pd.read_csv(OUT / "spurs_2627_sos_14matches.csv")
shots = pd.read_csv(OUT / "spurs_2627_shots_2d.csv")
tele = pd.read_csv(OUT / "spurs_2627_telescoping_xga.csv")

# =============================================================================
# FIG 1: De Zerbi Career xGA Floor Break + 52-Match Build-up & Shot Suppression Fingerprint
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 5.9), dpi=260, gridspec_kw={"width_ratios": [1.05, 1.15]})
fig.subplots_adjust(left=0.07, right=0.95, top=0.80, bottom=0.14, wspace=0.28)

fig.suptitle("데 제르비 철학의 정량 지문: 115G 실점 벽 돌파와 빌드업·슈팅 질 통제",
             fontsize=14.8, fontweight="bold", color=C_NAVY, y=0.95)
fig.text(0.5, 0.882,
         "좌측: 커리어 4시즌(1.37–1.49 xGA) 대비 토트넘 2.0 진화  |  우측: 감독별 롱볼 비율(-50%)과 상대 슈팅 질(Opp xG/Sh -41%) 변화",
         ha="center", fontsize=9.6, color=C_SLATE)

# Left Panel: Career Evolution
ax1.set_facecolor(C_BG)
ax1.grid(True, ls="--", alpha=0.28, color="#94A3B8")
ax1.axhspan(1.36, 1.50, color=C_PURPLE, alpha=0.10, zorder=1)
ax1.text(2.44, 1.23, "기존 브라이튼·마르세유 고정 실점대 (1.37–1.49)",
         ha="right", va="bottom", fontsize=8.4, fontweight="bold", color=C_PURPLE)

career_pts = [
    ("브라이튼 22/23\n(후반기 20G*)", 2.34, 1.41, C_PURPLE, "o", 110, (-8, -28), "center"),
    ("브라이튼 23/24", 1.53, 1.49, C_PURPLE, "o", 110, (0, -22), "center"),
    ("마르세유 24/25", 1.91, 1.37, "#7C3AED", "D", 100, (0, 13), "center"),
    ("마르세유 25/26", 1.80, 1.40, "#7C3AED", "D", 100, (8, -22), "left"),
    ("투도르 25/26 (0.20)", 1.03, 1.83, "#64748B", "X", 110, (10, -4), "left"),
    ("데 제르비 25/26 잔류 (7G)", 1.09, 0.78, C_NAVY, "s", 130, (-4, 13), "left"),
    ("26/27 초반\n(GW1–6)", 1.11, 1.43, C_RED, "s", 145, (-2, -28), "center"),
    ("26/27 최근 (GW7–14)", 1.48, 0.79, C_TEAL, "*", 340, (12, 0), "left"),
]
for lbl, xg, xga, col, mk, sz, off, ha in career_pts:
    ax1.scatter(xg, xga, s=sz, c=col, marker=mk, edgecolors="white", lw=1.2, zorder=5)
    is_hi = "최근" in lbl or "초반" in lbl or "잔류" in lbl
    ax1.annotate(lbl, (xg, xga), xytext=off, textcoords="offset points", ha=ha,
                 fontsize=8.8 if is_hi else 8.1, fontweight="bold" if is_hi else "normal",
                 color=col if is_hi else "#334155")

ax1.annotate("", xy=(1.44, 0.84), xytext=(1.15, 1.38),
             arrowprops=dict(arrowstyle="-|>", color=C_TEAL, lw=2.4, mutation_scale=14))
ax1.text(1.36, 1.11, "체질 전환\nxGA -0.64\nxG +0.37", ha="left", va="center",
         fontsize=8.6, fontweight="bold", color=C_TEAL,
         bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=C_TEAL, lw=1.0))

ax1.invert_yaxis()
ax1.set_xlim(0.90, 2.52)
ax1.set_ylim(1.96, 0.62)
ax1.set_xlabel("경기당 기대득점 (xG/G · 오른쪽이 강함)", fontsize=9.6, fontweight="bold", color=C_NAVY)
ax1.set_ylabel("경기당 기대실점 (xGA/G · 위쪽이 강함)", fontsize=9.6, fontweight="bold", color=C_NAVY)
ax1.set_title("① 커리어 4시즌 & 토트넘 공격·수비 궤적", fontsize=11.0, fontweight="bold", color=C_NAVY, pad=10)
ax1.tick_params(labelsize=8.8)

# Right Panel: De Zerbi Build-up & Shot Suppression Fingerprint across 52 EPL Matches!
eras_ord = ["Frank_2526", "Tudor_2526", "DeZerbi_2526", "DeZerbi_2627_Early", "DeZerbi_2627_Recent"]
era_lbls = ["프랭크\n25/26(26G)", "투도르\n25/26(5G)", "데 제르비\n잔류(7G)", "데 제르비\n초반(6G)", "데 제르비\n최근(8G)"]
long_vals = [epl52[epl52["era"] == e]["long_ratio"].mean() for e in eras_ord]
opp_xgsh = [epl52[epl52["era"] == e]["opp_xg_per_shot"].mean() for e in eras_ord]
sp_xgsh = [epl52[epl52["era"] == e]["xg_per_shot"].mean() for e in eras_ord]
cross_100 = [epl52[epl52["era"] == e]["cross_per_100p"].mean() for e in eras_ord]

x = np.arange(len(eras_ord))
ax2.set_facecolor(C_BG)
ax2.grid(True, axis="y", ls="--", alpha=0.28, color="#94A3B8")

bars = ax2.bar(x, long_vals, width=0.52, color=["#94A3B8", "#64748B", C_NAVY, C_RED, C_TEAL], alpha=0.30, label="롱볼 비율 (% · 좌축)")
for xi, lv, cr in zip(x, long_vals, cross_100):
    ax2.text(xi, 0.55, f"롱볼 {lv:.1f}%\n(크로스 {cr:.1f})", ha="center", va="bottom",
             fontsize=7.6, fontweight="bold", color="#1E293B")

ax2.set_ylim(0, 21.5)
ax2.set_ylabel("전체 패스 중 롱볼 비중 (%)", fontsize=9.5, fontweight="bold", color=C_SLATE)
ax2.set_xticks(x)
ax2.set_xticklabels(era_lbls, fontsize=8.8, fontweight="bold", color="#1E293B")
ax2.tick_params(axis="y", labelsize=8.8)

# Secondary axis: Opponent xG/Shot vs Spurs xG/Shot (scaled above bar-bottom labels!)
ax2r = ax2.twinx()
ax2r.spines["top"].set_visible(False)
ax2r.spines["right"].set_visible(True)
ax2r.spines["right"].set_color(C_NAVY)

l1 = ax2r.plot(x, opp_xgsh, color=C_RED, lw=2.6, marker="o", ms=7.2, label="상대 슈팅 질 (Opp xG/Sh · 우축)")
l2 = ax2r.plot(x, sp_xgsh, color=C_NAVY, lw=2.3, ls="--", marker="s", ms=6.2, label="토트넘 슈팅 질 (Spurs xG/Sh · 우축)")

for xi, ox, sx in zip(x, opp_xgsh, sp_xgsh):
    ax2r.text(xi, ox + (0.007 if ox >= sx else -0.009), f"{ox:.3f}", ha="center", va="bottom" if ox >= sx else "top",
              fontsize=8.3, fontweight="bold", color=C_RED)
    ax2r.text(xi, sx + (-0.009 if ox >= sx else 0.007), f"{sx:.3f}", ha="center", va="top" if ox >= sx else "bottom",
              fontsize=8.3, fontweight="bold", color=C_NAVY)

ax2r.set_ylim(0.032, 0.178)
ax2r.set_ylabel("슈팅 1회당 기대득점 (xG / Shot)", fontsize=9.5, fontweight="bold", color=C_NAVY)
ax2r.tick_params(axis="y", labelsize=8.8)
ax2.set_title("② 52경기 빌드업 전환(롱볼 반토막)과 상대 슈팅 질 억제(-41%)", fontsize=10.5, fontweight="bold", color=C_NAVY, pad=10)

# Combined legend cleanly placed top-right
h1, lb1 = ax2.get_legend_handles_labels()
h2, lb2 = ax2r.get_legend_handles_labels()
ax2.legend(h1 + h2, lb1 + lb2, loc="upper right", fontsize=7.8, frameon=True, facecolor="white")

fig.text(0.95, 0.018, "*브라이튼 22/23은 xgmind 수록 시작(2023.01.18) 이후 20G 기준 | 괄호 크로스=100패스당 크로스 수 | KU-SDA 분석",
         ha="right", fontsize=8.0, color=C_SLATE)
fig.savefig(OUT / "fig1_de_zerbi_career_evolution.png", dpi=260)
plt.close(fig)

# =============================================================================
# FIG 2: EPL 20-Team Quadrant + Honest Statistical 3-Layer SOS Check (with p=0.109!)
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 5.8), dpi=260, gridspec_kw={"width_ratios": [1.06, 1.08]})
fig.subplots_adjust(left=0.07, right=0.97, top=0.80, bottom=0.14, wspace=0.30)
fig.suptitle("초반 vs 최근의 냉정한 검증: 수비는 2R부터 좋았고, 진짜 차이는 ‘포메이션’이었다",
             fontsize=14.6, fontweight="bold", color=C_NAVY, y=0.95)
fig.text(0.5, 0.882,
         "좌측: EPL 20개 구단 수비 2위·공격 15위 역설  |  우측: 개막전·퇴장 제거 시 초반(+0.16) vs 최근 11v11(+0.22, p=0.109) — 포메이션이 갈랐다",
         ha="center", fontsize=9.5, color=C_SLATE)

ax1.set_facecolor(C_BG)
ax1.grid(True, ls="--", alpha=0.28, color="#94A3B8")
ax1.axvline(st["xG"].mean(), color="#94A3B8", lw=1.1, ls="--")
ax1.axhline(st["xGA"].mean(), color="#94A3B8", lw=1.1, ls="--")
ax1.text(15.0, 12.6, "수비 2위 · 공격 15위\n(토트넘 위치)", ha="left", va="top",
         fontsize=8.6, fontweight="bold", color=C_NAVY,
         bbox=dict(boxstyle="round,pad=0.22", fc="#E0E7FF", ec=C_NAVY, lw=0.8))
ax1.text(27.0, 12.6, "우승·챔스권", ha="right", va="top", fontsize=8.8, fontweight="bold", color=C_TEAL)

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
                     fontsize=9.0 if is_sp else 8.3, fontweight="bold" if is_sp else "normal",
                     color=C_NAVY if is_sp else "#334155")

ax1.invert_yaxis()
ax1.set_xlim(14.5, 27.6)
ax1.set_ylim(30.4, 11.8)
ax1.set_xlabel("14경기 기대득점 (xG · 토트넘 15위)", fontsize=9.6, fontweight="bold", color=C_NAVY)
ax1.set_ylabel("14경기 기대실점 (xGA · 토트넘 2위)", fontsize=9.6, fontweight="bold", color=C_NAVY)
ax1.set_title("① 26/27 EPL 20개 구단 공격 vs 수비", fontsize=11.0, fontweight="bold", color=C_NAVY, pad=10)
ax1.tick_params(labelsize=8.8)

segs = [
    ("초반 전체 (GW1–6)", sos[sos["gw"] <= 6]),
    ("개막전 제외 (GW2–6)", sos[(sos["gw"] >= 2) & (sos["gw"] <= 6)]),
    ("최근 순수 11v11 (6G)", sos[sos["gw"].isin([7, 8, 10, 11, 13, 14])]),
    ("최근 전체 (퇴장2G 포함)", sos[sos["gw"] >= 7]),
    ("최근 11v11 4-2-3-1 (3G)", sos[sos["gw"].isin([8, 11, 14])]),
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
             ha="left" if rv >= 0 else "right", fontsize=8.6, fontweight="bold", color=C_RED if rv < 0 else C_NAVY)
    ax2.text(sv + (0.04 if sv >= 0 else -0.04), i + h/2, f"{sv:+.2f}", va="center",
             ha="left" if sv >= 0 else "right", fontsize=8.6, fontweight="bold", color=C_AMBER if sv < 0 else C_TEAL)

# Highlight the honest "+0.06 only" bracket between GW2-6 and GW7-14 Pure 11v11!
ax2.annotate("순수 11v11 차이 +0.06뿐\n(전체 퍼뮤테이션 p=0.109)", xy=(0.35, 1.65), xytext=(0.62, 1.45),
             fontsize=8.0, fontweight="bold", color=C_NAVY,
             arrowprops=dict(arrowstyle="->", color=C_NAVY, lw=0.9),
             bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=C_NAVY, lw=0.8))

ax2.set_yticks(y)
ax2.set_yticklabels([s[0] for s in segs], fontsize=8.9, fontweight="bold", color="#1E293B")
ax2.invert_yaxis()
ax2.set_xlim(-1.18, 1.56)
ax2.set_xlabel("경기당 순기대득실차 (xGD/G)", fontsize=9.6, fontweight="bold", color=C_NAVY)
ax2.set_title("② 교란 제거 검증: 1R·퇴장 제거 후 포메이션 비교", fontsize=10.8, fontweight="bold", color=C_NAVY, pad=10)
ax2.legend(loc="lower right", fontsize=8.5, frameon=True, facecolor="white")
ax2.tick_params(axis="x", labelsize=8.8)

fig.text(0.97, 0.018, "Data: Official FPL Opta GW14 & Leave-Spurs-Out SOS Control (10,000x Permutation p=0.109) | KU-SDA 분석",
         ha="right", fontsize=8.0, color=C_SLATE)
fig.savefig(OUT / "fig2_epl_paradox_and_sos_shift.png", dpi=260)
plt.close(fig)

# =============================================================================
# FIG 3: 370 REAL (x, y) 2D SHOT MAPS + DISTANCE, FAST-BREAKS & AERIAL WARNING!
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

fig, axes = plt.subplots(2, 2, figsize=(11.8, 8.1), dpi=260)
fig.subplots_adjust(left=0.03, right=0.97, top=0.83, bottom=0.11, wspace=0.10, hspace=0.35)
fig.suptitle("실제 370개 2D 슈팅 좌표: 공격 거리 단축(18.5m→16.7m)과 새 약점(공중볼·세트피스)",
             fontsize=14.6, fontweight="bold", color=C_NAVY, y=0.955)
fig.text(0.5, 0.892,
         "상단: 공격 슈팅 거리 단축 & 인위적 역습 해금(0→3회)  |  하단: 허용 슈팅 -37% 감소 속 11v11 상대 세트피스(27.7%)·헤더(24.6%) 급증 경고",
         ha="center", fontsize=9.4, color=C_SLATE)

panels = [
    (axes[0, 0], "SPURS", "DeZerbi_2627_Early", 6, "① 초반 6R(GW1–6) 토트넘 공격", C_NAVY,
     "84회(14.0/G) · 중앙거리 18.5m · 역습 0회 · xG/Sh 0.079"),
    (axes[0, 1], "SPURS", "DeZerbi_2627_Recent", 8, "② 최근 8R(GW7–14) 토트넘 공격", C_TEAL,
     "125회(15.6/G) · 거리 17.1m(11v11 16.7m) · 역습 3회 · 0.095"),
    (axes[1, 0], "OPP", "DeZerbi_2627_Early", 6, "③ 초반 6R(GW1–6) 상대 허용 슈팅", C_RED,
     "87회(14.5/G) · 9실점 · 2–6R 세트피스 19.4% · 헤더 11.3%"),
    (axes[1, 1], "OPP", "DeZerbi_2627_Recent", 8, "④ 최근 8R(GW7–14) 상대 허용 슈팅", C_AMBER,
     "74회(9.2/G, -37%) · 4실점 · 11v11 세트피스 27.7% · 헤더 24.6%!"),
]
for ax, side, era, ng, title, col, badge in panels:
    draw_half_pitch(ax)
    sub = shots[(shots["side"] == side) & (shots["era"] == era)].dropna(subset=["x", "y"])
    non_g = sub[~sub["is_goal"]]
    g_pts = sub[sub["is_goal"]]
    ax.scatter(non_g["x"], non_g["y"], s=42, c=col, alpha=0.44, edgecolors=col, lw=0.7, zorder=4)
    ax.scatter(g_pts["x"], g_pts["y"], s=180, c="#EF4444" if side == "OPP" else "#F59E0B",
               marker="*", edgecolors="#0F172A", lw=1.0, zorder=6)
    ax.text(0.50, -0.03, badge, transform=ax.transAxes, ha="center", va="top", fontsize=8.3, fontweight="bold", color="#0F172A",
            bbox=dict(boxstyle="round,pad=0.24", fc="white", ec=col, alpha=0.96, lw=1.0))
    ax.set_title(title, fontsize=10.8, fontweight="bold", color=col, pad=7)

# Accurate fixed annotation for Maddison 70' Sunderland goal (following a corner, NOT Olimpico!)
axes[0, 1].annotate("매디슨 70' 코너 후 좌측 감아차기\n(12R 선덜랜드전)", xy=(99.3, 99.1), xytext=(55, 86),
                    fontsize=8.2, fontweight="bold", color=C_NAVY,
                    arrowprops=dict(arrowstyle="->", color=C_NAVY, lw=1.0),
                    bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=C_NAVY, lw=0.8))

# Warning annotation in bottom-right pointing to Gabriel's Arsenal header / aerial box cluster
axes[1, 1].annotate("새 경고등: 11v11 상대 헤더 2배↑\n(14R 아스날 가브리엘 FK 헤더 실점)", xy=(91.5, 50.0), xytext=(54.5, 82),
                    fontsize=8.2, fontweight="bold", color=C_RED,
                    arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.0),
                    bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=C_RED, lw=0.9))

h_leg = [
    plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=C_NAVY, markersize=8, alpha=0.65, label="일반 슈팅"),
    plt.Line2D([0], [0], marker="*", color="w", markerfacecolor="#F59E0B", markeredgecolor="#0F172A", markersize=13, label="득점 / 실점 (★)")
]
fig.legend(handles=h_leg, loc="lower left", ncol=2, fontsize=9.0, frameon=True, facecolor="white", bbox_to_anchor=(0.03, 0.015))
fig.text(0.97, 0.022, "Data: ESPN Play-by-Play 2D Shot Coordinates (26/27 EPL GW1–14, N=370, 첼시 자책골 제외) | KU-SDA 분석",
         ha="right", fontsize=8.0, color=C_SLATE)
fig.savefig(OUT / "fig3_2d_shot_map_early_vs_recent.png", dpi=260)
plt.close(fig)

# =============================================================================
# FIG 4: 15-Min Interval xGA + Chameleon Gameplan (Possession + Long Balls + Clearances!)
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 6.4), dpi=260, gridspec_kw={"width_ratios": [1.12, 1.08]})
fig.subplots_adjust(left=0.14, right=0.94, top=0.80, bottom=0.16, wspace=0.24)
fig.suptitle("실무자용 경기 운용 해부: 15분 단위 xGA와 ‘카멜레온 게임플랜’",
             fontsize=14.8, fontweight="bold", color=C_NAVY, y=0.95)
fig.text(0.5, 0.882,
         "좌측: 개막전·10R 리즈(4-3-3) 외 12경기 철벽 통제  |  우측: 점유율(막대) + 롱볼 비중·클리어링(선)으로 본 상대별 전술 스위치",
         ha="center", fontsize=9.5, color=C_SLATE)

bins = ["0-15", "15-30", "30-45", "45-60", "60-75", "75-90+"]
mat = tele[bins].values
cmap = LinearSegmentedColormap.from_list("spurs_heat", ["#F8FAFC", "#FEF3C7", "#F59E0B", "#DC2626", "#7F1D1D"])
ax1.imshow(mat, aspect="auto", cmap=cmap, vmin=0, vmax=0.95)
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
ax1.set_xticklabels(["0–15'", "15–30'", "30–45'", "45–60'", "60–75'", "75–90+'"], fontsize=8.5, fontweight="bold")
ax1.set_title("① 15분 단위 기대실점(xGA) & 실점(★)", fontsize=10.8, fontweight="bold", color=C_NAVY, pad=10)

# Right: Chameleon Gameplan — Possession bars + Clearances overlay line!
ax2.set_facecolor(C_BG)
ax2.grid(True, axis="y", ls="--", alpha=0.28, color="#94A3B8")
gws = epl26["gw"].values
poss = epl26["poss"].values
clrs = epl26["clearances"].values
lrat = epl26["long_ratio"].values
bar_c = [C_RED if g <= 6 else (C_AMBER if f == "4-3-3" else C_TEAL) for g, f in zip(gws, epl26["formation"])]
ax2.bar(gws, poss, width=0.62, color=bar_c, alpha=0.45, zorder=2)
ax2.axvline(6.5, color=C_NAVY, lw=1.5, ls="--", zorder=2)

for g, p in zip(gws, poss):
    ax2.text(g, 2.5, f"{p:.0f}%", ha="center", va="bottom", fontsize=7.3, fontweight="bold", color="#1E293B", zorder=4)

ax2r = ax2.twinx()
ax2r.spines["top"].set_visible(False)
ax2r.spines["right"].set_visible(True)
ax2r.spines["right"].set_color(C_NAVY)
ax2r.plot(gws, clrs, color=C_NAVY, lw=2.2, marker="o", ms=5.5, label="클리어링 수 (우축)", zorder=5)

ax2.annotate("9R 팰리스 (11v10)\n점유 79% · 롱볼 2.2%\n클리어링 단 5회!", xy=(9, 80), xytext=(3.8, 111),
             fontsize=7.9, fontweight="bold", color=C_TEAL, ha="center",
             arrowprops=dict(arrowstyle="->", color=C_TEAL, lw=0.9),
             bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=C_TEAL, lw=0.8))
ax2r.annotate("10R 리즈 (4-3-3 패)\n클리어링 32회 · 롱볼 11.6%\n→ 빌드업 붕괴!", xy=(10, 32), xytext=(10.2, 39.8),
              fontsize=7.9, fontweight="bold", color=C_AMBER, ha="center",
              arrowprops=dict(arrowstyle="->", color=C_AMBER, lw=0.9),
              bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=C_AMBER, lw=0.8))
ax2r.annotate("14R 1위 아스날\n점유 39% · 롱볼 14.2%(47회)\n클리어링 25회 → 보정 +1.43!", xy=(14, 25), xytext=(12.7, 30.8),
              fontsize=7.8, fontweight="bold", color=C_RED, ha="center",
              arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.0),
              bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=C_RED, lw=0.9))

ax2.set_xlim(0.3, 15.2)
ax2.set_ylim(0, 128)
ax2r.set_ylim(0, 44.8)
ax2.set_xticks(range(1, 15))
ax2.set_xticklabels([f"{i}R" for i in range(1, 15)], fontsize=8.4)
ax2.set_ylabel("점유율 (% · 막대)", fontsize=9.4, fontweight="bold", color=C_SLATE)
ax2r.set_ylabel("경기별 클리어링 횟수 (실선)", fontsize=9.4, fontweight="bold", color=C_NAVY)
ax2.set_title("② 점유율 × 클리어링 × 롱볼: 상대별 전술 스위치", fontsize=10.6, fontweight="bold", color=C_NAVY, pad=10)
ax2.legend(handles=[
    patches.Patch(color=C_RED, alpha=0.45, label="초반 6R 점유"),
    patches.Patch(color=C_TEAL, alpha=0.45, label="최근 4-2-3-1"),
    patches.Patch(color=C_AMBER, alpha=0.45, label="최근 4-3-3"),
    plt.Line2D([0], [0], color=C_NAVY, lw=2.2, marker="o", ms=5, label="클리어링 수"),
], loc="upper center", bbox_to_anchor=(0.48, -0.10), fontsize=7.8, frameon=True, facecolor="white", ncol=4)

fig.text(0.95, 0.018, "Data: Official FPL Opta (xGC Telescoping) & ESPN Boxscore (Passes/Long Balls/Clearances) | KU-SDA 분석",
         ha="right", fontsize=8.0, color=C_SLATE)
fig.savefig(OUT / "fig4_telescoping_xga_and_chameleon.png", dpi=260)
plt.close(fig)

print("Generated v2.0 fig1–fig4 cleanly!")
