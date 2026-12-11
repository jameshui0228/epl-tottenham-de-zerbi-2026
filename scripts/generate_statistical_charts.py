"""Generate v2.0 practitioner-grade statistical charts fig5–fig8 (de-confounded 11v11, feeders, Opta micro-roles)."""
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

cc = pd.read_csv(OUT / "spurs_2627_lineup_combos_deconfounded.csv")
feed = pd.read_csv(OUT / "spurs_2627_shot_creation_feeders.csv")
roles = pd.read_csv(OUT / "spurs_2627_opta_micro_roles.csv")
yoy = pd.read_csv(OUT / "spurs_yoy_bps90.csv")
mc_scen = pd.read_csv(OUT / "spurs_mc_season_scenarios.csv")
mc_npz = np.load(OUT / "spurs_mc_dists.npz")
gaunt = pd.read_csv(OUT / "spurs_dec_gauntlet_5matches.csv")
sens = pd.read_csv(OUT / "spurs_xg_lift_sensitivity.csv")

# =============================================================================
# FIG 5: DE-CONFOUNDED PURE 11v11 LINEUP GRAVITY + SHOT-CREATION FEEDERS (N=150)
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 5.9), dpi=260, gridspec_kw={"width_ratios": [1.14, 1.05]})
fig.subplots_adjust(left=0.20, right=0.97, top=0.80, bottom=0.14, wspace=0.28)
fig.suptitle("교란 제거(순수 11v11) 조합별 지배력과 ‘스루패스 사막(150회 중 3회)’의 실체",
             fontsize=14.6, fontweight="bold", color=C_NAVY, y=0.95)
fig.text(0.5, 0.882,
         "좌측: 상대 초반 퇴장(9R·12R)·개막전 교란을 제거한 순수 11v11 조합 지표  |  우측: 14경기 150개 슈팅 기회 창출자(Key Pass) 순위",
         ha="center", fontsize=9.5, color=C_SLATE)

# Left: Strict De-confounded Pure 11v11 Combos!
sel_clean = [
    ("최근 4-2-3-1 순수 11v11 (3G)", 1.64, 1.02),
    ("솔란케 + 쿠두스 11v11 (4G)", 1.67, 0.93),
    ("LB: 우도기 선발 11v11 (4G)", 1.46, 0.70),
    ("솔란케 최전방 11v11 (6G)", 1.49, 0.62),
    ("LB: 로버트슨 11v11·1R제외 (7G)", 1.03, 0.02),
    ("마르무시 단독 9번 11v11 (5G)", 0.83, -0.15),
    ("최근 4-3-3 실험 11v11 (2G)", 0.61, -0.80),
]
y = np.arange(len(sel_clean))
h = 0.36
ax1.set_facecolor(C_BG)
ax1.grid(True, axis="x", ls="--", alpha=0.28, color="#94A3B8")
ax1.axvline(0, color="#334155", lw=1.1)

xgs = [r[1] for r in sel_clean]
xgds = [r[2] for r in sel_clean]
ax1.barh(y - h/2, xgs, height=h, color=C_NAVY, alpha=0.76, label="팀 기대득점 (xG/G)")
ax1.barh(y + h/2, xgds, height=h, color=[C_TEAL if v >= 0 else C_RED for v in xgds], alpha=0.92, label="팀 순기대득실차 (xGD/G)")

for i, (lbl, xg, xgd) in enumerate(sel_clean):
    ax1.text(xg + 0.04, i - h/2, f"xG {xg:.2f}", va="center", ha="left", fontsize=8.5, color=C_NAVY, fontweight="bold")
    ax1.text(xgd + (0.04 if xgd >= 0 else -0.04), i + h/2, f"{xgd:+.2f}", va="center",
             ha="left" if xgd >= 0 else "right", fontsize=8.5, fontweight="bold", color=C_TEAL if xgd >= 0 else C_RED)

ax1.set_yticks(y)
ax1.set_yticklabels([r[0] for r in sel_clean], fontsize=8.9, fontweight="bold", color="#1E293B")
ax1.invert_yaxis()
ax1.set_xlim(-1.18, 2.22)
ax1.set_xlabel("순수 11v11 경기당 골 기대치 (xG · xGD)", fontsize=9.5, fontweight="bold", color=C_NAVY)
ax1.set_title("① 순수 11v11 통제 조합별 지배력 (거품 제거)", fontsize=10.8, fontweight="bold", color=C_NAVY, pad=10)
ax1.legend(loc="lower right", fontsize=8.4, frameon=True, facecolor="white")
ax1.tick_params(axis="x", labelsize=8.8)

# Right: Top 10 Real Shot-Creation Feeders (Open-Play vs Set-Piece Key Passes!)
f_top = feed.groupby("assister").agg(
    tot=("gw", "count"),
    op=("is_setpiece", lambda s: (~s).sum()),
    sp=("is_setpiece", "sum"),
    tb=("is_throughball", "sum")
).sort_values("tot", ascending=False).head(10).reset_index()

kr_feed = {
    "Andy Robertson": "로버트슨 (LB)", "Mohammed Kudus": "쿠두스 (RW)",
    "Mateus Fernandes": "M.페르난데스 (CM)", "Jan Paul van Hecke": "판 헤케 (CB!)",
    "Sandro Tonali": "토날리 (DM)", "Sávio": "사비뉴 (355'·부상)",
    "Mathys Tel": "텔 (LW·부상)", "Dominic Solanke": "솔란케 (#9)",
    "Omar Marmoush": "마르무시 (FW)", "Pedro Porro": "페드로 포로 (RB)"
}
yf = np.arange(len(f_top))
ax2.set_facecolor(C_BG)
ax2.grid(True, axis="x", ls="--", alpha=0.28, color="#94A3B8")

ax2.barh(yf, f_top["op"], height=0.62, color=C_TEAL, alpha=0.90, label="오픈플레이 기회 창출")
ax2.barh(yf, f_top["sp"], left=f_top["op"], height=0.62, color=C_NAVY, alpha=0.80, label="세트피스 기회 창출")

for i, r in f_top.iterrows():
    extra = " (100% 오픈!)" if r["assister"] == "Jan Paul van Hecke" else (" (부상 전)" if r["assister"] == "Sávio" else "")
    ax2.text(r["tot"] + 0.35, i, f"{int(r['tot'])}회{extra}", va="center", ha="left",
             fontsize=8.3, fontweight="bold",
             color=C_TEAL if r["assister"] == "Jan Paul van Hecke" else ("#C8102E" if r["assister"] == "Sávio" else "#1E293B"))

ax2.text(23.5, 8.7, "핵심 병목 경고\n150개 찬스 중 스루패스 단 3회(2.0%)\n솔란케 향한 3회+ 연결 페어 0쌍!",
         ha="right", va="bottom", fontsize=8.1, fontweight="bold", color=C_RED,
         bbox=dict(boxstyle="round,pad=0.26", fc="white", ec=C_RED, lw=0.9))

ax2.set_yticks(yf)
ax2.set_yticklabels([kr_feed.get(a, a) for a in f_top["assister"]], fontsize=8.8, fontweight="bold", color="#1E293B")
ax2.invert_yaxis()
ax2.set_xlim(0, 24.5)
ax2.set_xlabel("26/27 EPL 14경기 슈팅 연결 키패스 (회)", fontsize=9.5, fontweight="bold", color=C_NAVY)
ax2.set_title("② 누가 슈팅을 만드는가: CB 판 헤케 4위 · 사비뉴 공백", fontsize=10.6, fontweight="bold", color=C_NAVY, pad=10)
ax2.legend(loc="center right", bbox_to_anchor=(0.98, 0.56), fontsize=8.2, frameon=True, facecolor="white")
ax2.tick_params(axis="x", labelsize=8.8)

fig.text(0.97, 0.018, "Data: ESPN Commentary Assisted-Shot Chains (N=150) & Official FPL Opta 11v11 Controls | KU-SDA 분석",
         ha="right", fontsize=8.0, color=C_SLATE)
fig.savefig(OUT / "fig5_lineup_gravity_and_attack_bottleneck.png", dpi=260)
plt.close(fig)

# =============================================================================
# FIG 6: PRACTITIONER ROLE MATRIX (DEF ACTIONS vs CREATIVITY+THREAT) + YoY BPS/90
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 6.0), dpi=260, gridspec_kw={"width_ratios": [1.08, 1.08]})
fig.subplots_adjust(left=0.07, right=0.97, top=0.80, bottom=0.13, wspace=0.28)
fig.suptitle("실무자용 스쿼드 역할 지도: 수비 기여 × 공격 창출·위협 & 시즌별 반등",
             fontsize=14.8, fontweight="bold", color=C_NAVY, y=0.95)
fig.text(0.5, 0.882,
         "좌측: Opta 90분당 수비 행동(리커버리+태클+CBI) vs 공격 지수(창출+위협)  |  우측: 지난 시즌 대비 BPS/90 (18명 중 15명 상승)",
         ha="center", fontsize=9.5, color=C_SLATE)

# Left: Opta Practitioner Role Matrix (Outfield players only so GK Kinsky doesn't skew 0 attack!)
of = roles[roles["pos"] != "GK"].copy()
of["att_idx"] = of["creat90"] + of["threat90"]

ax1.set_facecolor(C_BG)
ax1.grid(True, ls="--", alpha=0.28, color="#94A3B8")
ax1.axvline(of["def_act90"].median(), color="#94A3B8", lw=1.0, ls="--")
ax1.axhline(of["att_idx"].median(), color="#94A3B8", lw=1.0, ls="--")

ax1.text(17.1, 82.5, "공수 만능 축\n(압박 + 창출)", ha="right", va="top", fontsize=8.3, fontweight="bold", color=C_TEAL)
ax1.text(3.9, 82.5, "공격 특화\n(창출·피니셔)", ha="left", va="top", fontsize=8.3, fontweight="bold", color=C_NAVY)

pos_col = {"FWD": C_RED, "MID": C_NAVY, "DEF": C_TEAL}
role_lbls = {
    "Sávio": ("사비뉴(창출 1위)", (9, 0), "left"),
    "Williams-Barnett": ("윌리엄스-바넷(위협 1위)", (9, 0), "left"),
    "Maddison": ("매디슨", (9, 2), "left"),
    "Tel": ("텔", (-8, 2), "right"),
    "Solanke": ("솔란케(CBI 2.22)", (-2, -16), "center"),
    "Kudus": ("쿠두스(리커버리 1위)", (6, 10), "left"),
    "Robertson": ("로버트슨", (-2, 10), "center"),
    "Fernandes": ("M.페르난데스(£85M)", (10, -1), "left"),
    "Gallagher": ("갤러거", (-4, 10), "right"),
    "Marmoush": ("마르무시", (0, -16), "center"),
    "Tonali": ("토날리(£100M)", (-10, -2), "right"),
    "Van Hecke": ("판 헤케(CB)", (10, -1), "left"),
    "Bentancur": ("벤탕쿠르", (0, 10), "center"),
    "Senesi": ("세네시", (-4, 10), "center"),
    "Van de Ven": ("판 더 펜", (0, -14), "center"),
    "Udogie": ("우도기", (-10, 1), "right"),
}
for _, r in of.iterrows():
    nm = r["player"]
    col = pos_col.get(r["pos"], C_SLATE)
    is_hi = nm in ("Fernandes", "Kudus", "Williams-Barnett", "Sávio", "Maddison", "Solanke", "Marmoush", "Van Hecke", "Tonali")
    ax1.scatter(r["def_act90"], r["att_idx"], s=110 if is_hi else 65, c=col,
                alpha=0.90 if is_hi else 0.65, edgecolors="#0F172A" if is_hi else "white", lw=1.1 if is_hi else 0.7, zorder=5 if is_hi else 4)
    if nm in role_lbls:
        lbl, off, ha = role_lbls[nm]
        ax1.annotate(lbl, (r["def_act90"], r["att_idx"]), xytext=off, textcoords="offset points", ha=ha,
                     fontsize=8.0 if is_hi else 7.6, fontweight="bold" if is_hi else "normal",
                     color=C_RED if nm == "Marmoush" else (C_TEAL if nm in ("Fernandes", "Kudus", "Van Hecke") else "#1E293B"))

ax1.set_xlim(3.4, 17.6)
ax1.set_ylim(4, 85)
ax1.set_xlabel("90분당 수비 행동 (리커버리 + 태클 + CBI)", fontsize=9.5, fontweight="bold", color=C_NAVY)
ax1.set_ylabel("90분당 공격 지수 (Opta Creativity + Threat)", fontsize=9.5, fontweight="bold", color=C_NAVY)
ax1.set_title("① 필드 플레이어 18인 전술 역할 분담표 (GW1–14)", fontsize=10.8, fontweight="bold", color=C_NAVY, pad=10)
ax1.legend(handles=[
    patches.Patch(color=C_RED, label="공격수"),
    patches.Patch(color=C_NAVY, label="미드필더"),
    patches.Patch(color=C_TEAL, label="수비수"),
], loc="upper right", bbox_to_anchor=(0.98, 0.84), fontsize=8.0, frameon=True, facecolor="white")
ax1.tick_params(labelsize=8.8)

# Right: YoY BPS/90 (18 players) + Marmoush GW7-14 Threat rebound callout!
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
ax2.set_facecolor(C_BG)
ax2.grid(True, axis="x", ls="--", alpha=0.28, color="#94A3B8")
ax2.axvline(0, color="#334155", lw=1.0)
ax2.barh(y_pos, yoy_s["delta_bps90"], height=0.68, color=cols_y, alpha=0.90)

for i, r in yoy_s.iterrows():
    v = r["delta_bps90"]
    ax2.text(v + (0.28 if v >= 0 else -0.28), i, f"{v:+.1f}", va="center",
             ha="left" if v >= 0 else "right", fontsize=8.2, fontweight="bold",
             color=C_RED if v < -1 else "#1E293B")

ax2.axhspan(-0.5, 0.5, color=C_RED, alpha=0.10)
ax2.annotate("단독 9번 기용으로 -7.2 급락\n(단, 최근 Threat 14.4→27.2 반등)", xy=(-7.2, 0.45), xytext=(-9.1, 4.3),
             fontsize=8.0, fontweight="bold", color=C_RED,
             arrowprops=dict(arrowstyle="->", color=C_RED, lw=0.9),
             bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=C_RED, lw=0.8))

ax2.set_yticks(y_pos)
ax2.set_yticklabels([kr_yoy.get(x, x) for x in yoy_s["player"]], fontsize=8.3, color="#1E293B")
ax2.set_xlim(-9.8, 12.8)
ax2.set_xlabel("25/26 대비 26/27 Opta BPS/90 증감", fontsize=9.5, fontweight="bold", color=C_NAVY)
ax2.set_title("② 25/26 → 26/27 선수별 BPS/90 (18명 중 15명↑)", fontsize=10.8, fontweight="bold", color=C_NAVY, pad=10)
ax2.legend(handles=[
    patches.Patch(color=C_TEAL, label="수비·GK (전원↑)"),
    patches.Patch(color=C_NAVY, label="미드필더·공격수↑"),
    patches.Patch(color=C_RED, label="하락"),
], loc="lower right", fontsize=8.0, frameon=True, facecolor="white")
ax2.tick_params(axis="x", labelsize=8.8)

fig.text(0.97, 0.018, "Data: Official FPL Opta (565 Match Logs: Recoveries/Tackles/CBI/Creativity/Threat & YoY BPS) | KU-SDA 분석",
         ha="right", fontsize=8.0, color=C_SLATE)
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

print("Generated v2.0 fig5–fig8 cleanly!")
