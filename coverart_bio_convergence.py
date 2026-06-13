"""
Intelligent Bio-Convergence Engine Figure
Recreates the paradigm shift schematic using Matplotlib
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Arc, Circle, Wedge
from matplotlib.patches import PathPatch
from matplotlib.path import Path
import matplotlib.patheffects as pe
import numpy as np

# ── colour palette ──────────────────────────────────────────────────────────
BG_LEFT      = '#F5F0EB'
BG_CENTER    = '#DEEAF5'
BG_RIGHT     = '#DCE9F5'
COL_BLUE     = '#7BB3D4'   # biomaterials
COL_GREEN    = '#9BBD8C'   # immune design
COL_TEAL     = '#4AABB5'   # functional bionics
COL_YELLOW   = '#E8B84B'   # advanced biomanufacturing
COL_CENTER   = '#C8DCF0'   # AI circle fill
COL_ARROW    = '#8AACBF'   # large arrows
COL_DARK     = '#2C3E50'
COL_RED      = '#C0392B'
COL_ORANGE   = '#E67E22'

# ── figure setup ────────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(22, 13))
ax.set_xlim(0, 22)
ax.set_ylim(0, 13)
ax.axis('off')
fig.patch.set_facecolor('white')

# ════════════════════════════════════════════════════════════════════════════
# HELPER FUNCTIONS
# ════════════════════════════════════════════════════════════════════════════

def rounded_rect(ax, x, y, w, h, r, fc, ec='none', lw=1.5, alpha=1.0, zorder=2):
    box = FancyBboxPatch((x, y), w, h,
                         boxstyle=f"round,pad=0,rounding_size={r}",
                         fc=fc, ec=ec, lw=lw, alpha=alpha, zorder=zorder)
    ax.add_patch(box)
    return box

def draw_arrow(ax, x1, y1, x2, y2, color=COL_ARROW, lw=3, hw=0.35, hl=0.45, zorder=3):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle=f'->,head_width={hw},head_length={hl}',
                                color=color, lw=lw),
                zorder=zorder)

def bold(s): return s   # used as label; fontweight handled in text calls

def shadow_text(ax, x, y, s, **kw):
    t = ax.text(x, y, s, **kw)
    t.set_path_effects([pe.withStroke(linewidth=3, foreground='white')])
    return t

# ════════════════════════════════════════════════════════════════════════════
# SECTION BACKGROUNDS
# ════════════════════════════════════════════════════════════════════════════
# Left panel
rounded_rect(ax,  0.2,  0.3, 4.4, 12.4, 0.4, BG_LEFT,  ec='#CCBFB0', lw=1.5, zorder=1)
# Center panel
rounded_rect(ax,  4.9,  0.3, 11.6, 12.4, 0.4, BG_CENTER, ec='#A8C4DC', lw=1.5, zorder=1)
# Right panel
rounded_rect(ax, 16.7,  0.3, 5.1, 12.4, 0.4, BG_RIGHT,  ec='#A8C4DC', lw=1.5, zorder=1)

# ════════════════════════════════════════════════════════════════════════════
# (A) LEFT PANEL — Clinical Crisis & Limitations
# ════════════════════════════════════════════════════════════════════════════
ax.text(0.55, 12.35, '(A)', fontsize=14, fontweight='bold', color=COL_DARK, va='top')
ax.text(1.15, 12.35, 'CLINICAL CRISIS\n& LIMITATIONS',
        fontsize=12, fontweight='bold', color=COL_DARK, va='top', linespacing=1.4)

# ── icon 1: people silhouettes ───────────────────────────────────────────
def person(ax, cx, cy, sc=1.0, color='#888888'):
    head = Circle((cx, cy + 0.38*sc), 0.13*sc, fc=color, ec='none', zorder=4)
    ax.add_patch(head)
    body = mpatches.FancyBboxPatch((cx-0.09*sc, cy+0.05*sc), 0.18*sc, 0.28*sc,
                                    boxstyle="round,pad=0.02", fc=color, ec='none', zorder=4)
    ax.add_patch(body)
    # legs
    ax.plot([cx-0.06*sc, cx-0.1*sc], [cy+0.05*sc, cy-0.18*sc], color=color, lw=2.5*sc, zorder=4)
    ax.plot([cx+0.06*sc, cx+0.1*sc], [cy+0.05*sc, cy-0.18*sc], color=color, lw=2.5*sc, zorder=4)

xs = [0.9, 1.3, 1.7, 2.1, 2.5]
for i, xi in enumerate(xs):
    col = '#888888' if i < 3 else '#BBBBBB'
    person(ax, xi, 10.5, sc=0.85, color=col)

# warning triangle
tri_x, tri_y = 3.0, 10.35
tri = plt.Polygon([[tri_x, tri_y+0.55], [tri_x-0.38, tri_y],
                    [tri_x+0.38, tri_y]],
                   fc='#E8C090', ec=COL_RED, lw=2, zorder=4)
ax.add_patch(tri)
ax.text(tri_x, tri_y+0.14, '!', ha='center', va='center',
        fontsize=16, fontweight='bold', color=COL_RED, zorder=5)

ax.text(2.4, 9.65, 'Long waiting Lists',
        ha='center', fontsize=10.5, color=COL_DARK, fontweight='bold')

# ── icon 2: hourglass ────────────────────────────────────────────────────
hx, hy = 2.4, 8.4
# outer shape
pts = [[hx-0.4, hy+0.6],[hx+0.4, hy+0.6],
        [hx+0.05, hy],[hx+0.4, hy-0.6],[hx-0.4, hy-0.6],[hx-0.05, hy]]
hg = plt.Polygon(pts, fc='#E8D8C0', ec='#888888', lw=1.5, zorder=4)
ax.add_patch(hg)
# sand (orange) bottom half
bot = [[hx-0.05, hy],[hx+0.35, hy-0.55],[hx-0.35, hy-0.55]]
ax.add_patch(plt.Polygon(bot, fc='#E87050', ec='none', zorder=5))
# thin neck line
ax.plot([hx-0.05, hx+0.05], [hy, hy], color='#888888', lw=2, zorder=6)

ax.text(2.4, 7.45, 'Time constraints',
        ha='center', fontsize=10.5, color=COL_DARK, fontweight='bold')

# ── icon 3: mechanical valve ─────────────────────────────────────────────
mx, my = 2.4, 5.9
outer = Circle((mx, my), 0.42, fc='#D0D8E0', ec='#778899', lw=2.5, zorder=4)
inner = Circle((mx, my), 0.20, fc='#B0C0D0', ec='#778899', lw=1.5, zorder=5)
ax.add_patch(outer)
ax.add_patch(inner)
for ang in [0, 60, 120, 180, 240, 300]:
    r = np.radians(ang)
    x0, y0 = mx + 0.22*np.cos(r), my + 0.22*np.sin(r)
    x1, y1 = mx + 0.40*np.cos(r), my + 0.40*np.sin(r)
    ax.plot([x0, x1], [y0, y1], color='#778899', lw=3, zorder=6)
# struts
ax.plot([mx-0.4, mx+0.4], [my, my], color='#778899', lw=1.5, zorder=6, alpha=0.5)
ax.plot([mx, mx], [my-0.4, my+0.4], color='#778899', lw=1.5, zorder=6, alpha=0.5)

ax.text(2.4, 5.1, 'Limits of traditional\nmechanical therapy',
        ha='center', fontsize=10.5, color=COL_DARK, fontweight='bold', linespacing=1.4)

# ── CORE CATALYST arrow ──────────────────────────────────────────────────
ax.annotate('', xy=(5.15, 6.5), xytext=(4.1, 6.5),
            arrowprops=dict(arrowstyle='->,head_width=0.55,head_length=0.55',
                            color='#888888', lw=3.5), zorder=5)
ax.text(2.9, 6.5, 'CORE\nCATALYST',
        ha='center', va='center', fontsize=10, fontweight='bold',
        color=COL_DARK, linespacing=1.4)

# ════════════════════════════════════════════════════════════════════════════
# CENTER PANEL — Intelligent Bio-Convergence Engine
# ════════════════════════════════════════════════════════════════════════════
ax.text(5.4, 12.35, 'INTELLIGENT BIO-CONVERGENCE ENGINE',
        fontsize=13, fontweight='bold', color=COL_DARK, va='top')

# ── four quadrant boxes ──────────────────────────────────────────────────
quad = {
    'bio':  (5.25, 7.2,  5.4, 4.7),   # x,y,w,h
    'imm':  (11.0, 7.2,  5.4, 4.7),
    'fun':  (5.25, 1.8,  5.4, 4.7),
    'adv':  (11.0, 1.8,  5.4, 4.7),
}
colors = {'bio': COL_BLUE, 'imm': COL_GREEN, 'fun': COL_TEAL, 'adv': COL_YELLOW}

for k,(x,y,w,h) in quad.items():
    rounded_rect(ax, x, y, w, h, 0.35, colors[k], ec='white', lw=2, alpha=0.92, zorder=3)

# ── test tube icon (biomaterials) ────────────────────────────────────────
def test_tube(ax, cx, cy):
    # tube body
    tube = FancyBboxPatch((cx-0.12, cy-0.35), 0.24, 0.65,
                           boxstyle="round,pad=0.04", fc='#D0EAF8', ec='#6699BB', lw=1.5, zorder=6)
    ax.add_patch(tube)
    # liquid inside
    liq = FancyBboxPatch((cx-0.1, cy-0.32), 0.20, 0.25,
                          boxstyle="round,pad=0.02", fc='#3A9AD9', ec='none', zorder=7)
    ax.add_patch(liq)
    # opening
    ax.plot([cx-0.14, cx+0.14], [cy+0.30, cy+0.30], color='#6699BB', lw=2, zorder=7)
    # bubbles
    for bx, by in [(cx-0.04, cy+0.05), (cx+0.05, cy-0.05)]:
        ax.add_patch(Circle((bx, by), 0.035, fc='white', ec='#6699BB', lw=1, zorder=8))

test_tube(ax, 8.1, 11.2)

ax.text(7.95, 10.55, 'BIOMATERIALS\nENGINEERING',
        ha='center', va='top', fontsize=10.5, fontweight='bold',
        color='white', linespacing=1.4, zorder=5)
ax.text(7.95, 9.55, 'Polydopamine Coatings\nFunctional Interfaces',
        ha='center', va='top', fontsize=9, color='white',
        linespacing=1.45, zorder=5)

# ── DNA helix icon (immune design) ───────────────────────────────────────
def dna_icon(ax, cx, cy):
    t = np.linspace(0, 2*np.pi, 60)
    x1 = cx + 0.18*np.cos(t)
    y1 = cy + 0.45*(t/(2*np.pi) - 0.5) + 0.12*np.sin(t)
    x2 = cx - 0.18*np.cos(t)
    y2 = cy + 0.45*(t/(2*np.pi) - 0.5) - 0.12*np.sin(t)
    ax.plot(x1, y1, color='white', lw=2, zorder=7)
    ax.plot(x2, y2, color='#AADDAA', lw=2, zorder=7)
    for i in range(5):
        fi = i/(4)
        tt = fi*2*np.pi
        ax.plot([cx+0.18*np.cos(tt), cx-0.18*np.cos(tt)],
                [cy+0.45*(fi-0.5)+0.12*np.sin(tt), cy+0.45*(fi-0.5)-0.12*np.sin(tt)],
                color='white', lw=1.5, alpha=0.7, zorder=7)

dna_icon(ax, 13.75, 11.1)

ax.text(13.75, 10.55, 'IMMUNE\nDESIGN',
        ha='center', va='top', fontsize=10.5, fontweight='bold',
        color='white', linespacing=1.4, zorder=5)
ax.text(13.75, 9.55, 'CRISPR-Cas9 Gene Editing\nXenotransplantation',
        ha='center', va='top', fontsize=9, color='white',
        linespacing=1.45, zorder=5)

# ── flask icon (functional bionics) ─────────────────────────────────────
def flask_icon(ax, cx, cy):
    # flask body
    body = plt.Polygon([[cx-0.32, cy-0.3],[cx+0.32, cy-0.3],
                          [cx+0.14, cy+0.2],[cx+0.1, cy+0.4],
                          [cx-0.1, cy+0.4],[cx-0.14, cy+0.2]],
                         fc='#B0E8F0', ec='white', lw=1.8, zorder=6)
    ax.add_patch(body)
    # liquid
    liq = plt.Polygon([[cx-0.30, cy-0.28],[cx+0.30, cy-0.28],
                         [cx+0.30, cy-0.05],[cx-0.30, cy-0.05]],
                        fc='#1AA0B0', ec='none', zorder=7)
    ax.add_patch(liq)
    ax.plot([cx-0.1, cx+0.1], [cy+0.4, cy+0.4], color='white', lw=3, zorder=7)

flask_icon(ax, 7.95, 4.85)

ax.text(7.95, 4.1, 'FUNCTIONAL\nBIONICS',
        ha='center', va='top', fontsize=10.5, fontweight='bold',
        color='white', linespacing=1.4, zorder=5)
ax.text(7.95, 3.1, 'Organ-on-a-Chip\nMultiscale Modeling',
        ha='center', va='top', fontsize=9, color='white',
        linespacing=1.45, zorder=5)

# ── 3D printer icon (advanced biomanufacturing) ──────────────────────────
def printer_icon(ax, cx, cy):
    # printer body
    body = FancyBboxPatch((cx-0.32, cy-0.25), 0.64, 0.45,
                           boxstyle="round,pad=0.04", fc='#F8E080', ec='white', lw=1.8, zorder=6)
    ax.add_patch(body)
    # print bed
    ax.add_patch(FancyBboxPatch((cx-0.25, cy-0.22), 0.5, 0.12,
                                  boxstyle="round,pad=0.02", fc='#D0A830', ec='none', zorder=7))
    # nozzle
    ax.plot([cx, cx], [cy+0.20, cy+0.38], color='white', lw=3, zorder=7)
    ax.add_patch(plt.Polygon([[cx-0.06, cy+0.20],[cx+0.06, cy+0.20],[cx+0.03, cy+0.10],[cx-0.03, cy+0.10]],
                               fc='white', ec='none', zorder=8))
    # printed layers
    for i in range(3):
        ax.add_patch(FancyBboxPatch((cx-0.15, cy-0.18+i*0.07), 0.30, 0.05,
                                     boxstyle="round,pad=0.01", fc='#FFB830', ec='none', zorder=8))

printer_icon(ax, 13.75, 4.85)

ax.text(13.75, 4.1, 'ADVANCED\nBIOMANUFACTURING',
        ha='center', va='top', fontsize=10.5, fontweight='bold',
        color='white', linespacing=1.4, zorder=5)
ax.text(13.75, 3.05, '3D Bioprinting\nStem Cell Engineering',
        ha='center', va='top', fontsize=9, color='white',
        linespacing=1.45, zorder=5)

# ── AI central circle ────────────────────────────────────────────────────
cx_ai, cy_ai = 10.7, 6.6
ai_outer = Circle((cx_ai, cy_ai), 1.65, fc=COL_CENTER, ec='#7AAFCC', lw=2.5, zorder=8)
ax.add_patch(ai_outer)

# neural network nodes inside circle
nodes = [(cx_ai, cy_ai+0.55), (cx_ai-0.55, cy_ai+0.1), (cx_ai+0.55, cy_ai+0.1),
         (cx_ai-0.4, cy_ai-0.45), (cx_ai+0.4, cy_ai-0.45),
         (cx_ai-0.8, cy_ai+0.5), (cx_ai+0.8, cy_ai+0.5),
         (cx_ai-0.9, cy_ai-0.1), (cx_ai+0.9, cy_ai-0.1)]
# draw connections
for i, n1 in enumerate(nodes[:5]):
    for j, n2 in enumerate(nodes[:5]):
        if i < j:
            ax.plot([n1[0], n2[0]], [n1[1], n2[1]],
                    color='#4A8AAF', lw=0.8, alpha=0.5, zorder=9)
for n in nodes[5:]:
    closest = min(nodes[:5], key=lambda p: (p[0]-n[0])**2+(p[1]-n[1])**2)
    ax.plot([n[0], closest[0]], [n[1], closest[1]],
            color='#4A8AAF', lw=0.8, alpha=0.5, zorder=9)
for nx_, ny_ in nodes:
    ax.add_patch(Circle((nx_, ny_), 0.065, fc='#2A7AAF', ec='white', lw=1, zorder=10))

# Brain outline inside
def draw_brain(ax, cx, cy, sc=0.35):
    # simplified brain shape
    brain_pts_x = np.array([-0.5,-0.7,-0.65,-0.45,-0.2, 0.0, 0.2, 0.45, 0.65, 0.7, 0.5,
                              0.3, 0.1,-0.1,-0.3,-0.5])*sc + cx
    brain_pts_y = np.array([ 0.1, 0.3, 0.6,  0.8,  0.75,0.8,0.75, 0.8, 0.6, 0.3, 0.1,
                               0.0, 0.1, 0.1,  0.0,  0.1])*sc + cy
    from scipy.interpolate import make_interp_spline
    t = np.linspace(0, 1, len(brain_pts_x))
    t_new = np.linspace(0, 1, 200)
    spl_x = make_interp_spline(t, brain_pts_x, k=3)
    spl_y = make_interp_spline(t, brain_pts_y, k=3)
    ax.plot(spl_x(t_new), spl_y(t_new), color='#2A7AAF', lw=2, zorder=11, alpha=0.8)

try:
    draw_brain(ax, cx_ai, cy_ai+0.08)
except Exception:
    # fallback simple brain ellipse
    from matplotlib.patches import Ellipse
    ax.add_patch(Ellipse((cx_ai, cy_ai+0.2), 0.85, 0.6,
                          fc='none', ec='#2A7AAF', lw=2, zorder=11))

ax.text(cx_ai, cy_ai-0.58, 'AI Era:',
        ha='center', fontsize=9, fontweight='bold', color=COL_DARK, zorder=12)
ax.text(cx_ai, cy_ai-0.82, 'GENERATIVE DESIGN\n& OPTIMIZATION',
        ha='center', fontsize=8.5, fontweight='bold', color=COL_DARK,
        linespacing=1.3, zorder=12)
ax.text(cx_ai, cy_ai-1.22, 'Digital Twins',
        ha='center', fontsize=8, color='#3A6A8F', zorder=12, style='italic')

# ── PARADIGM SHIFT arrow ─────────────────────────────────────────────────
ax.annotate('', xy=(16.85, 6.5), xytext=(16.3, 6.5),
            arrowprops=dict(arrowstyle='->,head_width=0.55,head_length=0.55',
                            color='#888888', lw=3.5), zorder=5)
ax.text(14.5, 6.5, 'PARADIGM\nSHIFT',
        ha='center', va='center', fontsize=10, fontweight='bold',
        color=COL_DARK, linespacing=1.4)

# ════════════════════════════════════════════════════════════════════════════
# (B) RIGHT PANEL — Future Regeneration & Strategic Roadmap
# ════════════════════════════════════════════════════════════════════════════
ax.text(16.85, 12.35, '(B)', fontsize=14, fontweight='bold', color=COL_DARK, va='top')
ax.text(17.35, 12.35, 'FUTURE REGENERATION\n& STRATEGIC ROADMAP',
        fontsize=11.5, fontweight='bold', color=COL_DARK, va='top', linespacing=1.4)

# ── PERSONALIZED THERAPY ─────────────────────────────────────────────────
# target/crosshair icon
tx, ty = 17.4, 10.7
ax.add_patch(Circle((tx, ty), 0.32, fc='none', ec=COL_RED, lw=2.5, zorder=5))
ax.add_patch(Circle((tx, ty), 0.16, fc=COL_RED, ec='none', zorder=5))
ax.plot([tx-0.32, tx-0.46], [ty, ty], color=COL_RED, lw=2, zorder=5)
ax.plot([tx+0.32, tx+0.46], [ty, ty], color=COL_RED, lw=2, zorder=5)
ax.plot([tx, tx], [ty+0.32, ty+0.46], color=COL_RED, lw=2, zorder=5)
ax.plot([tx, tx], [ty-0.32, ty-0.46], color=COL_RED, lw=2, zorder=5)

ax.text(18.0, 10.95, 'PERSONALIZED THERAPY',
        fontsize=10.5, fontweight='bold', color=COL_DARK)
ax.text(18.0, 10.6, 'Autologous Seed Cells,\nPatient-Specific models',
        fontsize=9, color='#445566', linespacing=1.35)

# ── INTELLIGENT BIO-HEART ────────────────────────────────────────────────
def draw_heart(ax, cx, cy, sc=1.0):
    """Draw a stylised anatomical heart."""
    t = np.linspace(0, 2*np.pi, 300)
    # parametric heart
    hx = sc*(16*np.sin(t)**3)/26 + cx
    hy = sc*(13*np.cos(t) - 5*np.cos(2*t) - 2*np.cos(3*t) - np.cos(4*t))/26 + cy
    ax.fill(hx, hy, fc='#E05050', ec='#C03030', lw=1.5, zorder=5)
    # highlight
    t2 = np.linspace(0.9, 1.8, 60)
    hx2 = sc*(16*np.sin(t2)**3)/26 + cx - 0.05*sc
    hy2 = sc*(13*np.cos(t2) - 5*np.cos(2*t2) - 2*np.cos(3*t2) - np.cos(4*t2))/26 + cy + 0.05*sc
    ax.plot(hx2, hy2, color='#F07878', lw=2.5, zorder=6, alpha=0.6)
    # aorta/vessels
    ax.plot([cx+0.02*sc, cx+0.18*sc, cx+0.22*sc],
            [cy+0.35*sc, cy+0.52*sc, cy+0.38*sc],
            color='#4488CC', lw=4*sc, solid_capstyle='round', zorder=6)
    ax.plot([cx-0.1*sc, cx-0.18*sc],
            [cy+0.30*sc, cy+0.50*sc],
            color='#4488CC', lw=3*sc, solid_capstyle='round', zorder=6)

draw_heart(ax, 19.25, 8.85, sc=1.05)

ax.text(19.25, 7.85, 'INTELLIGENT\nBIO-HEART',
        ha='center', fontsize=10.5, fontweight='bold', color=COL_DARK,
        linespacing=1.35)

# ── ETHICAL GOVERNANCE ───────────────────────────────────────────────────
# scales of justice icon
sx, sy = 17.45, 6.45
ax.plot([sx, sx], [sy+0.35, sy-0.15], color='#445566', lw=2, zorder=5)
ax.plot([sx-0.38, sx+0.38], [sy+0.2, sy+0.2], color='#445566', lw=2.5, zorder=5)
# left pan
ax.add_patch(Arc((sx-0.38, sy+0.2), 0.38, 0.18, angle=0,
                  theta1=180, theta2=360, color='#445566', lw=1.8, zorder=5))
# right pan
ax.add_patch(Arc((sx+0.38, sy+0.2), 0.38, 0.18, angle=0,
                  theta1=180, theta2=360, color='#445566', lw=1.8, zorder=5))
ax.plot([sx-0.35, sx+0.35], [sy-0.15, sy-0.15], color='#445566', lw=2.5, zorder=5)

ax.text(18.05, 6.7, 'ETHICAL GOVERNANCE',
        fontsize=10.5, fontweight='bold', color=COL_DARK)
ax.text(18.05, 6.35, 'Therapy vs Enhancement\nSocio-Economic Equity',
        fontsize=9, color='#445566', linespacing=1.35)

# ── 20-YEAR STRATEGIC ROADMAP ────────────────────────────────────────────
# winding road icon
road_x = [17.15, 17.4, 17.6, 17.8, 18.05, 18.3, 18.55, 18.75, 19.0]
road_y = [4.55, 4.7, 4.55, 4.75, 4.55, 4.7, 4.55, 4.7, 4.55]
ax.plot(road_x, road_y, color=COL_ARROW, lw=5, solid_capstyle='round',
        solid_joinstyle='round', alpha=0.7, zorder=5)
ax.annotate('', xy=(19.5, 4.55), xytext=(19.0, 4.55),
            arrowprops=dict(arrowstyle='->,head_width=0.3,head_length=0.3',
                            color=COL_ARROW, lw=3), zorder=6)
# rocket
rx, ry = 20.2, 4.8
rocket_body = FancyBboxPatch((rx-0.1, ry-0.25), 0.2, 0.5,
                               boxstyle="round,pad=0.04", fc='#CC4444', ec='#882222', lw=1.5, zorder=7)
ax.add_patch(rocket_body)
ax.add_patch(plt.Polygon([[rx, ry+0.25],[rx-0.1, ry+0.05],[rx+0.1, ry+0.05]],
                           fc='#FFAAAA', ec='none', zorder=8))
# fins
ax.add_patch(plt.Polygon([[rx-0.1, ry-0.25],[rx-0.22, ry-0.45],[rx-0.1, ry-0.1]],
                           fc='#884444', ec='none', zorder=7))
ax.add_patch(plt.Polygon([[rx+0.1, ry-0.25],[rx+0.22, ry-0.45],[rx+0.1, ry-0.1]],
                           fc='#884444', ec='none', zorder=7))
# flame
ax.add_patch(plt.Polygon([[rx, ry-0.25],[rx-0.07, ry-0.42],[rx+0.07, ry-0.42]],
                           fc=COL_ORANGE, ec='none', zorder=8, alpha=0.85))

ax.text(19.25, 4.05, '20-YEAR STRATEGIC ROADMAP',
        ha='center', fontsize=10, fontweight='bold', color=COL_DARK)
ax.text(19.25, 3.65, 'Moving from Temporary to Self-\nHealing Permanent Solutions',
        ha='center', fontsize=9, color='#445566', linespacing=1.35)

# ════════════════════════════════════════════════════════════════════════════
# PANEL SEPARATORS (thin vertical lines)
# ════════════════════════════════════════════════════════════════════════════
ax.plot([4.85, 4.85], [0.3, 12.7], color='#A8C4DC', lw=1, zorder=2, alpha=0.5)
ax.plot([16.65, 16.65], [0.3, 12.7], color='#A8C4DC', lw=1, zorder=2, alpha=0.5)

# ════════════════════════════════════════════════════════════════════════════
# CENTER TITLE
# ════════════════════════════════════════════════════════════════════════════
# already placed above; add subtitle line
ax.plot([5.1, 16.4], [11.95, 11.95], color='#A8C4DC', lw=1, zorder=2, alpha=0.6)

# ════════════════════════════════════════════════════════════════════════════
# FINAL STYLING
# ════════════════════════════════════════════════════════════════════════════
plt.tight_layout(pad=0.5)

# Save PNG
fig.savefig('/mnt/user-data/outputs/bio_convergence_figure.png',
            dpi=200, bbox_inches='tight', facecolor='white')

# Save PDF
fig.savefig('/mnt/user-data/outputs/bio_convergence_figure.pdf',
            bbox_inches='tight', facecolor='white')

print("Saved: bio_convergence_figure.png  &  bio_convergence_figure.pdf")
plt.close()
