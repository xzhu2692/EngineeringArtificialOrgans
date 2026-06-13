"""
Ethical, Socio-Economic, and Regulatory Landscapes of Artificial Organ Development
Three-column figure (Pillar 1, 2, 3) reproduced with Matplotlib + NumPy
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Circle, Arc, Ellipse, Wedge
import matplotlib.patheffects as pe
import numpy as np

# ── palette ───────────────────────────────────────────────────────────────────
C_BG    = '#FAFAFA'
C_P1    = '#E8F5F0'   # mint – Pillar 1
C_P2    = '#EAF4FB'   # sky  – Pillar 2
C_P3    = '#F3F0FA'   # lavender – Pillar 3
C_TEAL  = '#2E9EAD'
C_PURP  = '#7B5EA7'
C_BLUE  = '#2E75B6'
C_DBLUE = '#1A3A5C'
C_GREEN = '#27AE60'
C_RED   = '#C0392B'
C_ORG   = '#E67E22'
C_DARK  = '#1A2533'
C_GRAY  = '#607D8B'
C_LG    = '#B0BEC5'
C_GOLD  = '#D4AC0D'

fig = plt.figure(figsize=(22, 20))
fig.patch.set_facecolor(C_BG)

col_colors = [C_P1, C_P2, C_P3]
col_strokes = ['#5DADE2', '#5DADE2', '#9B59B6']
axes = []
for i in range(3):
    ax = fig.add_axes([0.015 + i*0.328, 0.01, 0.318, 0.98])
    ax.set_xlim(0, 10); ax.set_ylim(0, 34); ax.axis('off')
    axes.append(ax)
    ax.add_patch(FancyBboxPatch((0.1, 0.1), 9.8, 33.8,
        boxstyle="round,pad=0,rounding_size=0.45",
        fc=col_colors[i], ec=col_strokes[i], lw=2.5, zorder=1))

ax1, ax2, ax3 = axes

# ═════════════════════════════════════════════════════════════════════════════
# HELPERS
# ═════════════════════════════════════════════════════════════════════════════
def rbox(ax, x, y, w, h, fc, ec='#90A4AE', lw=1.4, r=0.3, z=3):
    ax.add_patch(FancyBboxPatch((x,y), w, h,
        boxstyle=f"round,pad=0,rounding_size={r}",
        fc=fc, ec=ec, lw=lw, zorder=z))

def varrow(ax, x, y1, y2, c=C_DARK, lw=2.2, hw=0.20, hl=0.25, z=7):
    ax.annotate('', xy=(x,y2), xytext=(x,y1),
        arrowprops=dict(arrowstyle=f'->,head_width={hw},head_length={hl}',
        color=c, lw=lw), zorder=z)

def harrow(ax, x1, x2, y, c=C_DARK, lw=2, hw=0.18, hl=0.22, z=7):
    ax.annotate('', xy=(x2,y), xytext=(x1,y),
        arrowprops=dict(arrowstyle=f'->,head_width={hw},head_length={hl}',
        color=c, lw=lw), zorder=z)

def section_hdr(ax, y, txt, color=C_DARK, fs=11.5):
    ax.text(5.0, y, txt, ha='center', va='top', fontsize=fs,
            fontweight='bold', color=color, linespacing=1.3, zorder=6)

def body_txt(ax, x, y, txt, fs=9, color=C_DARK, ha='center', fw='normal'):
    ax.text(x, y, txt, ha=ha, va='top', fontsize=fs,
            fontweight=fw, color=color, linespacing=1.35, zorder=6)

def pillar_title(ax, txt, color, stroke):
    rbox(ax, 0.3, 31.5, 9.4, 2.3, color, ec=stroke, lw=2.5, r=0.4, z=4)
    ax.text(5.0, 33.55, txt, ha='center', va='top',
            fontsize=12, fontweight='bold', color=C_DARK,
            linespacing=1.35, zorder=5)

# ── scales of justice ─────────────────────────────────────────────────────────
def scales(ax, cx, cy, sc=1, beam_color=C_TEAL, pan_color='#A9CCE3', z=5):
    # pole
    ax.plot([cx, cx], [cy-0.6*sc, cy+0.8*sc], color=C_GRAY, lw=2.5*sc, zorder=z)
    ax.plot([cx-0.55*sc, cx+0.55*sc], [cy-0.05*sc, cy-0.05*sc],
            color=C_GRAY, lw=1.5*sc, zorder=z)
    # beam
    ax.plot([cx-0.85*sc, cx+0.85*sc], [cy+0.5*sc, cy+0.5*sc],
            color=beam_color, lw=2.5*sc, zorder=z)
    # strings
    for side in [-1, 1]:
        ax.plot([cx+side*0.85*sc, cx+side*0.85*sc],
                [cy+0.5*sc, cy+0.18*sc], color=C_GRAY, lw=1.3*sc, zorder=z)
    # pans
    for side in [-1, 1]:
        ax.add_patch(Arc((cx+side*0.85*sc, cy+0.18*sc),
            0.75*sc, 0.28*sc, angle=0, theta1=180, theta2=360,
            color=beam_color, lw=2*sc, zorder=z+1))
    # base
    ax.add_patch(mpatches.Ellipse((cx, cy-0.6*sc), 0.7*sc, 0.18*sc,
        fc=C_GRAY, ec='none', zorder=z))

# ── brain ─────────────────────────────────────────────────────────────────────
def brain(ax, cx, cy, sc=1, fc='#E8B4B8', ec='#C0392B', z=5):
    ax.add_patch(Ellipse((cx-0.22*sc, cy+0.05*sc), 0.72*sc, 0.55*sc,
        fc=fc, ec=ec, lw=1.5, zorder=z))
    ax.add_patch(Ellipse((cx+0.22*sc, cy+0.05*sc), 0.72*sc, 0.55*sc,
        fc=fc, ec=ec, lw=1.5, zorder=z))
    for dx, dy in [(-0.22,0.18),(0.0,0.22),(0.22,0.18),(-0.1,-0.04),(0.1,-0.04)]:
        ax.plot([cx+dx*sc, cx+(dx+0.07)*sc],
                [cy+dy*sc, cy+(dy+0.12)*sc], color=ec, lw=1.2, zorder=z+1)
    ax.plot([cx, cx], [cy-0.18*sc, cy-0.30*sc], color=ec, lw=3*sc, zorder=z)

# ── eye ──────────────────────────────────────────────────────────────────────
def eye_icon(ax, cx, cy, sc=1, iris='#27AE60', z=5):
    # outer eye shape
    t = np.linspace(0, np.pi, 60)
    ax.fill(np.append(cx+sc*0.7*np.cos(t), cx+sc*0.7*np.cos(t[::-1])),
            np.append(cy+sc*0.35*np.sin(t), -sc*0.35*np.sin(t[::-1])),
            fc='white', ec=C_DARK, lw=1.8, zorder=z)
    ax.add_patch(Circle((cx, cy), 0.22*sc, fc=iris, ec='none', zorder=z+1))
    ax.add_patch(Circle((cx, cy), 0.10*sc, fc='black', ec='none', zorder=z+2))
    ax.add_patch(Circle((cx+0.07*sc, cy+0.07*sc), 0.04*sc, fc='white', ec='none', zorder=z+3))

# ── person silhouette ─────────────────────────────────────────────────────────
def person(ax, cx, cy, sc=1, color=C_GRAY, z=5):
    ax.add_patch(Circle((cx, cy+0.4*sc), 0.15*sc, fc=color, ec='none', zorder=z))
    ax.add_patch(FancyBboxPatch((cx-0.12*sc, cy+0.05*sc), 0.24*sc, 0.30*sc,
        boxstyle="round,pad=0.02", fc=color, ec='none', zorder=z))
    ax.plot([cx-0.07*sc, cx-0.12*sc], [cy+0.05*sc, cy-0.22*sc], color=color, lw=2*sc, zorder=z)
    ax.plot([cx+0.07*sc, cx+0.12*sc], [cy+0.05*sc, cy-0.22*sc], color=color, lw=2*sc, zorder=z)

# ── dog silhouette ────────────────────────────────────────────────────────────
def dog(ax, cx, cy, sc=1, color='#A0522D', z=5):
    # body
    ax.add_patch(Ellipse((cx, cy), 1.4*sc, 0.65*sc, fc=color, ec='none', zorder=z))
    # head
    ax.add_patch(Circle((cx+0.75*sc, cy+0.2*sc), 0.32*sc, fc=color, ec='none', zorder=z))
    # ear
    ax.add_patch(Ellipse((cx+0.82*sc, cy+0.42*sc), 0.18*sc, 0.28*sc,
        angle=20, fc='#8B4513', ec='none', zorder=z))
    # legs
    for lx in [cx-0.5*sc, cx-0.1*sc, cx+0.2*sc, cx+0.5*sc]:
        ax.plot([lx, lx], [cy-0.32*sc, cy-0.7*sc], color=color, lw=3*sc, zorder=z)
    # tail
    t = np.linspace(0, np.pi/2, 20)
    ax.plot(cx-0.7*sc+0.3*sc*np.cos(t), cy+0.3*sc*np.sin(t),
            color=color, lw=2.5*sc, zorder=z)
    # nose
    ax.add_patch(Circle((cx+1.06*sc, cy+0.2*sc), 0.06*sc, fc='black', ec='none', zorder=z+1))

# ── truck ─────────────────────────────────────────────────────────────────────
def truck(ax, cx, cy, sc=1, body_fc='#7B5EA7', z=5):
    # body
    rbox(ax, cx-1.5*sc, cy, 2.2*sc, 1.0*sc, body_fc, ec='#4A3470', lw=1.5, r=0.12, z=z)
    # cab
    rbox(ax, cx+0.72*sc, cy+0.1*sc, 1.0*sc, 0.9*sc, '#5D4E99', ec='#4A3470', lw=1.5, r=0.12, z=z)
    # windows
    rbox(ax, cx+0.82*sc, cy+0.45*sc, 0.75*sc, 0.4*sc, '#B3D9F5', ec='#5B9BD5', lw=1, r=0.08, z=z+1)
    # wheels
    for wx in [cx-0.9*sc, cx+0.3*sc, cx+1.1*sc]:
        ax.add_patch(Circle((wx, cy), 0.28*sc, fc='#333333', ec='black', lw=1, zorder=z+1))
        ax.add_patch(Circle((wx, cy), 0.13*sc, fc='#AAAAAA', ec='none', zorder=z+2))
    # snowflake on body
    for ang in [0, 60, 120]:
        r = np.radians(ang)
        ax.plot([cx-0.4*sc+0.3*sc*np.cos(r), cx-0.4*sc-0.3*sc*np.cos(r)],
                [cy+0.5*sc+0.3*sc*np.sin(r), cy+0.5*sc-0.3*sc*np.sin(r)],
                color='#AED6F1', lw=2, zorder=z+2)

# ── bar chart ─────────────────────────────────────────────────────────────────
def bar_chart(ax, cx, cy, sc=1, color='#5B9BD5', z=5):
    heights = [0.3, 0.55, 0.8, 1.1, 1.45]
    xs = np.linspace(cx-0.9*sc, cx+0.9*sc, 5)
    w = 0.28*sc
    for x, h in zip(xs, heights):
        rbox(ax, x-w/2, cy, w, h*sc, color, ec='white', lw=0.8, r=0.04, z=z)
    # growth curve
    t = np.linspace(0, 1, 30)
    ax.plot(cx-0.9*sc + 1.8*sc*t, cy + 1.6*sc*t**1.5,
            color=C_DARK, lw=2, zorder=z+1)
    # arrow head
    ax.annotate('', xy=(cx+0.9*sc, cy+1.6*sc),
        xytext=(cx+0.7*sc, cy+1.3*sc),
        arrowprops=dict(arrowstyle='->,head_width=0.12,head_length=0.12',
        color=C_DARK, lw=1.5), zorder=z+1)

# ── globe icon ────────────────────────────────────────────────────────────────
def globe(ax, cx, cy, sc=1, z=5):
    ax.add_patch(Circle((cx, cy), 0.7*sc, fc='#AED6F1', ec='#2980B9', lw=2, zorder=z))
    # grid lines
    for lat in [-0.3, 0.0, 0.3]:
        r = (0.7**2 - lat**2*sc**2)**0.5 if 0.49-lat**2 > 0 else 0.1
        arc_r = r / sc
        ax.add_patch(Arc((cx, cy+lat*sc), 2*r, 0.25*sc*arc_r,
            theta1=0, theta2=180, color='white', lw=1, zorder=z+1))
    for lon in [-0.35, 0.0, 0.35]:
        ax.add_patch(Ellipse((cx+lon*sc, cy), 0.25*sc, 1.3*sc,
            fc='none', ec='white', lw=1, zorder=z+1))

# ── currency stack ────────────────────────────────────────────────────────────
def money_stack(ax, cx, cy, sc=1, color='#27AE60', z=5):
    for i in range(3):
        rbox(ax, cx-0.55*sc, cy+i*0.12*sc, 1.1*sc, 0.32*sc,
             color, ec='#1A7A40', lw=1.2, r=0.06, z=z+i)
        ax.add_patch(Circle((cx, cy+0.16*sc+i*0.12*sc), 0.1*sc,
            fc='#A9DFBF', ec='none', zorder=z+i+1))
    ax.text(cx, cy+0.5*sc, '₹', ha='center', va='center',
            fontsize=12*sc, color='white', fontweight='bold', zorder=z+4)

# ── clipboard / FDA ───────────────────────────────────────────────────────────
def clipboard(ax, cx, cy, sc=1, badge='FDA', badge_color='#2E75B6', z=5):
    rbox(ax, cx-0.7*sc, cy, 1.4*sc, 1.8*sc, '#F0F0F0', ec=C_GRAY, lw=1.5, r=0.1, z=z)
    rbox(ax, cx-0.25*sc, cy+1.65*sc, 0.5*sc, 0.25*sc, C_GRAY, ec=C_GRAY, lw=1, r=0.06, z=z+1)
    # check lines
    for yi, checked in [(cy+1.35*sc, True),(cy+1.05*sc, True),(cy+0.75*sc, True),(cy+0.45*sc, False)]:
        ax.plot([cx-0.5*sc, cx+0.5*sc], [yi, yi], color=C_LG, lw=1.5, zorder=z+1)
        if checked:
            ax.text(cx-0.35*sc, yi+0.03*sc, '✓', ha='center', va='center',
                    fontsize=10*sc, color=C_GREEN, fontweight='bold', zorder=z+2)
    # badge
    ax.add_patch(Circle((cx+0.35*sc, cy+0.25*sc), 0.38*sc,
        fc=badge_color, ec='#1A4A80', lw=1.5, zorder=z+2))
    ax.text(cx+0.35*sc, cy+0.25*sc, badge, ha='center', va='center',
            fontsize=8*sc, color='white', fontweight='bold', zorder=z+3)

# ── ISO stamp ─────────────────────────────────────────────────────────────────
def iso_stamp(ax, cx, cy, sc=1, z=5):
    ax.add_patch(Circle((cx, cy), 0.7*sc, fc='white', ec='#2E75B6', lw=3, zorder=z))
    ax.add_patch(Circle((cx, cy), 0.58*sc, fc='none', ec='#2E75B6', lw=1, zorder=z+1))
    ax.text(cx, cy+0.12*sc, 'ISO', ha='center', va='center',
            fontsize=13*sc, fontweight='bold', color='#2E75B6', zorder=z+2)
    ax.text(cx, cy-0.18*sc, 'certified', ha='center', va='center',
            fontsize=7*sc, color='#2E75B6', zorder=z+2)
    # top/bottom arcs text placeholder
    ax.text(cx, cy+0.5*sc, 'OFFICIAL', ha='center', va='center',
            fontsize=5.5*sc, color='#2E75B6', rotation=0, zorder=z+2)

# ── 3D printer ────────────────────────────────────────────────────────────────
def printer3d(ax, cx, cy, sc=1, z=5):
    rbox(ax, cx-0.8*sc, cy-0.2*sc, 1.6*sc, 1.4*sc, '#F0F4F8', ec=C_GRAY, lw=2, r=0.12, z=z)
    ax.plot([cx, cx], [cy+1.0*sc, cy+1.2*sc], color='#7B5EA7', lw=4*sc, zorder=z+1)
    ax.add_patch(plt.Polygon([[cx-0.1*sc, cy+1.0*sc],[cx+0.1*sc, cy+1.0*sc],
        [cx+0.07*sc, cy+0.75*sc],[cx-0.07*sc, cy+0.75*sc]],
        fc='#9B59B6', ec='none', zorder=z+1))
    for i in range(4):
        rbox(ax, cx-0.5*sc, cy-0.1*sc+i*0.18*sc, 1.0*sc, 0.12*sc,
             '#CE93D8', ec='#7B1FA2', lw=0.8, r=0.03, z=z+2)
    # brain on plate
    ax.add_patch(Ellipse((cx, cy+0.02*sc), 0.55*sc, 0.35*sc,
        fc='#FFAB91', ec='#BF360C', lw=1.2, zorder=z+3))

# ── pipe / faucet ─────────────────────────────────────────────────────────────
def pipe_faucet(ax, cx, cy, sc=1, z=5):
    # horizontal pipe
    ax.add_patch(FancyBboxPatch((cx-1.5*sc, cy+0.15*sc), 3.0*sc, 0.5*sc,
        boxstyle="round,pad=0.04", fc='#B0BEC5', ec=C_GRAY, lw=2, zorder=z))
    # vertical drop
    ax.add_patch(FancyBboxPatch((cx+0.8*sc, cy-0.7*sc), 0.5*sc, 0.9*sc,
        boxstyle="round,pad=0.04", fc='#B0BEC5', ec=C_GRAY, lw=2, zorder=z))
    # pipe elbow
    ax.add_patch(Circle((cx+0.8*sc, cy+0.15*sc), 0.28*sc,
        fc='#90A4AE', ec=C_GRAY, lw=2, zorder=z+1))
    # drip drops
    for i, drop_y in enumerate([cy-0.95*sc, cy-1.2*sc]):
        ax.add_patch(Ellipse((cx+1.05*sc, drop_y), 0.12*sc, 0.18*sc,
            fc='#5B9BD5', ec='#2E75B6', lw=1, zorder=z+1))

# ════════════════════════════════════════════════════════════════════════════════
# PILLAR 1 – Ethical Controversies & Governance Boundaries
# ════════════════════════════════════════════════════════════════════════════════
ax = ax1
pillar_title(ax, 'Pillar 1: Ethical Controversies &\nGovernance Boundaries', C_P1, '#5DADE2')

# ── Therapy vs. Enhancement ──────────────────────────────────────────────────
section_hdr(ax, 30.9, 'Therapy vs. Enhancement', color='#1A3A5C')

# eye icons
eye_icon(ax, 2.2, 29.0, sc=1.1, iris='#27AE60')
eye_icon(ax, 4.8, 29.0, sc=1.1, iris='#7B5EA7')

# muscle arm
for (xm, ym, c) in [(2.2, 27.8, '#E57373'), (4.8, 27.8, '#9B59B6')]:
    # upper arm
    ax.add_patch(FancyBboxPatch((xm-0.55, ym-0.2), 1.1, 0.55,
        boxstyle="round,pad=0.06", fc=c, ec='none', zorder=5))
    # bicep bump
    ax.add_patch(Ellipse((xm, ym+0.25), 0.55, 0.28, fc=c, ec='none', zorder=6))

# curved arrows near eyes
ax.annotate('', xy=(4.5, 29.1), xytext=(2.8, 29.1),
    arrowprops=dict(arrowstyle='->,head_width=0.15,head_length=0.18',
    color=C_DARK, lw=1.5, connectionstyle='arc3,rad=-0.4'), zorder=7)

body_txt(ax, 2.2, 27.2, 'Enhanced\neyuscle', fs=8.5)
body_txt(ax, 4.8, 27.2, 'Enhanced beyond\nfor normal limits', fs=8.5)

# ── Neural Interfaces & Identity ─────────────────────────────────────────────
section_hdr(ax, 26.6, 'Neural Interfaces & Identity', color='#1A3A5C')

brain(ax, 2.5, 25.0, sc=1.1, fc='#FADBD8', ec='#C0392B')
# neural implant chip
rbox(ax, 3.55, 24.8, 0.9, 0.65, '#2C3E50', ec='#1A252F', lw=1.5, r=0.08, z=6)
for i in range(3):
    for j in range(3):
        ax.plot([3.65+i*0.22, 3.65+i*0.22+0.12], [24.88+j*0.18, 24.88+j*0.18],
                color='#AED6F1', lw=0.8, zorder=7)
# connecting wires
for yi in [24.95, 25.1, 25.25]:
    ax.plot([3.0, 3.55], [yi, yi+0.05], color='#5B9BD5', lw=1.2, alpha=0.7, zorder=6)

body_txt(ax, 2.0, 24.0, 'vs.', fs=11, fw='bold')

# consciousness question mark
ax.add_patch(Circle((6.5, 24.95), 0.7, fc='#D6EAF8', ec='#5B9BD5', lw=2, zorder=5))
ax.text(6.5, 24.95, '?', ha='center', va='center',
        fontsize=22, fontweight='bold', color='#2E75B6', zorder=6)
body_txt(ax, 6.5, 24.05, 'Consciousness', fs=8.5)

# ── Xenotransplantation Ethics ────────────────────────────────────────────────
section_hdr(ax, 23.4, 'Xenotransplantation Ethics', color='#1A3A5C')

person(ax, 2.0, 21.6, sc=1.0, color='#5B9BD5')
harrow(ax, 2.5, 4.5, 22.0, lw=2)
dog(ax, 6.5, 21.9, sc=0.85, color='#A0522D')

# pig organ highlight on dog
ax.add_patch(Ellipse((5.5, 21.9), 0.55, 0.42, fc='#FADBD8', ec=C_RED, lw=1.5, zorder=7))

body_txt(ax, 5.0, 21.0, 'Aiming and cineral\nboundaries', fs=8.5)

# ── Chimera Research Red Lines ────────────────────────────────────────────────
section_hdr(ax, 20.3, 'Chimera Research Red Lines', color='#C0392B')

# human-animal chimera icon: half person half dog
person(ax, 2.0, 18.6, sc=0.9, color='#5B9BD5')
dog(ax, 3.5, 18.6, sc=0.65, color='#A0522D')
ax.plot([2.75, 2.95], [18.6, 18.6], color=C_RED, lw=3, zorder=8)

body_txt(ax, 2.5, 17.7, 'Human-animal\nchimera\nboundaries', fs=8.5)

# red line bars
rbox(ax, 5.0, 18.1, 4.5, 0.55, '#FADBD8', ec=C_RED, lw=1.5, r=0.1, z=5)
ax.plot([5.1, 9.3], [18.38, 18.38], color=C_RED, lw=3, zorder=6)
ax.text(5.2, 18.55, '✕ CNS', ha='left', va='center', fontsize=9,
        color=C_RED, fontweight='bold', zorder=7)

rbox(ax, 5.0, 17.4, 4.5, 0.55, '#FADBD8', ec=C_RED, lw=1.5, r=0.1, z=5)
ax.plot([5.1, 9.3], [17.67, 17.67], color=C_RED, lw=3, zorder=6)
ax.text(5.2, 17.82, '✕ Reproductive', ha='left', va='center', fontsize=9,
        color=C_RED, fontweight='bold', zorder=7)

body_txt(ax, 7.3, 17.1, 'Strictly limiting cell\ncontribution to CNS/\nreproductive systems', fs=8.5)

# scales of justice (two sizes, two colors)
scales(ax, 2.5, 32.2, sc=1.0, beam_color=C_TEAL)
scales(ax, 6.8, 32.2, sc=1.0, beam_color=C_PURP)

# ════════════════════════════════════════════════════════════════════════════════
# PILLAR 2 – Socio-Economic Impact & Equity Dilemmas
# ════════════════════════════════════════════════════════════════════════════════
ax = ax2
pillar_title(ax, 'Pillar 2: Socio-Economic Impact &\nEquity Dilemmas', C_P2, '#5DADE2')

# ── Market Landscape ──────────────────────────────────────────────────────────
section_hdr(ax, 30.9, 'Market Landscape', color='#1A3A5C')

# globe + money
globe(ax, 2.5, 29.5, sc=1.0)
money_stack(ax, 6.8, 29.0, sc=1.0, color='#27AE60')
ax.text(6.8, 29.85, '$', ha='center', fontsize=16, color='#27AE60', fontweight='bold', zorder=7)
ax.text(7.5, 29.55, '₹', ha='center', fontsize=14, color='#27AE60', fontweight='bold', zorder=7)
ax.text(8.0, 29.1, '₹', ha='center', fontsize=11, color='#27AE60', fontweight='bold', zorder=7)

# two bar charts side by side
bar_chart(ax, 2.8, 26.8, sc=0.75, color='#9B59B6')
bar_chart(ax, 7.2, 26.8, sc=0.75, color='#27AE60')

body_txt(ax, 5.0, 25.9, 'Growing organ-on-a-chip market', fs=9.5, fw='bold')

# ── High Cost Barriers ────────────────────────────────────────────────────────
section_hdr(ax, 25.3, 'High Cost Barriers', color='#1A3A5C')

# expensive patient
person(ax, 1.8, 23.3, sc=0.9, color='#9B59B6')
# dollar stack next to person
money_stack(ax, 3.2, 22.9, sc=0.8, color='#E74C3C')
body_txt(ax, 2.5, 22.1, 'vs.', fs=11, fw='bold')
body_txt(ax, 1.8, 21.7, 'Expensive\ntherapy', fs=8.5)

harrow(ax, 3.5, 4.0, 23.5, lw=1.5)

# 3D printer reducing cost
printer3d(ax, 6.2, 22.3, sc=0.85)
body_txt(ax, 5.5, 23.7, 'vs.', fs=11, fw='bold')
# coins
for i, (xi, yi) in enumerate([(7.5, 23.1), (8.1, 23.1), (8.7, 23.1)]):
    ax.add_patch(Circle((xi, yi), 0.28, fc='#F9E79F', ec=C_GOLD, lw=1.5, zorder=5))
    ax.text(xi, yi, '$', ha='center', va='center', fontsize=8,
            color=C_GOLD, fontweight='bold', zorder=6)

harrow(ax, 7.4, 8.1, 22.5, lw=1.5)
body_txt(ax, 7.8, 21.7, 'Cost reduction via\n3D printing', fs=8.5)

# ── Medical Resource Allocation Equity ───────────────────────────────────────
section_hdr(ax, 21.2, 'Medical Resource Allocation\nEquity', color='#1A3A5C', fs=10.5)

# checklist box
rbox(ax, 0.5, 18.2, 3.5, 2.6, '#E8F5E9', ec=C_GREEN, lw=1.5, r=0.2, z=4)
for yi, item in [(20.4,'✓ Priority scoring'),(19.8,'✓ Waiting time'),
                  (19.2,'✓ Geography'),(18.6,'✓ Need-based')]:
    ax.text(1.2, yi, item, ha='left', va='center', fontsize=8.5,
            color=C_DARK, zorder=6)

scales(ax, 5.0, 19.8, sc=0.9, beam_color='#2E75B6')
body_txt(ax, 2.2, 17.9, 'Fair allocation\nalgorithms', fs=8.5)

# insurance flow
rbox(ax, 5.8, 19.0, 3.8, 1.6, '#D6EAF8', ec='#5B9BD5', lw=1.5, r=0.2, z=4)
# dollar coin
ax.add_patch(Circle((6.4, 19.8), 0.35, fc='#F9E79F', ec=C_GOLD, lw=1.5, zorder=5))
ax.text(6.4, 19.8, '$', ha='center', va='center',
        fontsize=10, color=C_GOLD, fontweight='bold', zorder=6)
harrow(ax, 6.8, 7.5, 19.8, lw=1.5)
# hand receiving
ax.plot([7.7, 8.1, 8.1, 9.2], [19.5, 19.5, 20.0, 20.0],
        color=C_GRAY, lw=2.5, solid_capstyle='round', zorder=5)
ax.add_patch(Circle((8.1, 19.8), 0.35, fc='#F9E79F', ec=C_GOLD, lw=1.5, zorder=6))

body_txt(ax, 7.5, 18.7, 'Insurance payment\nlike: total artificial\nheart coverage', fs=8.5)

# ════════════════════════════════════════════════════════════════════════════════
# PILLAR 3 – Technology Translation Bottlenecks & Regulatory Challenges
# ════════════════════════════════════════════════════════════════════════════════
ax = ax3
pillar_title(ax, 'Pillar 3: Technology Translation\nBottlenecks & Regulatory Challenges',
             C_P3, '#9B59B6')

# ── Scalable Manufacturing & Standardization ─────────────────────────────────
section_hdr(ax, 30.9, 'Scalable Manufacturing\n& Standardization', color='#1A3A5C')

pipe_faucet(ax, 3.0, 28.5, sc=1.0)

# OFFICIAL stamps (two red circles)
for cx_, col_ in [(7.2, '#C0392B'), (8.8, '#1A3A5C')]:
    ax.add_patch(Circle((cx_, 29.5), 0.72, fc='white', ec=col_, lw=3, zorder=5))
    ax.add_patch(Circle((cx_, 29.5), 0.60, fc='none', ec=col_, lw=1, zorder=5))
    ax.text(cx_, 29.6, 'OFFICIAL', ha='center', va='center',
            fontsize=5.5, color=col_, fontweight='bold', zorder=6)
    ax.text(cx_, 29.3, '★ ★ ★', ha='center', va='center',
            fontsize=5, color=col_, zorder=6)

# Lab 3D printer vs ISO
printer3d(ax, 2.8, 26.2, sc=0.9)
body_txt(ax, 2.8, 25.3, 'Laboratory 3D\nprinting', fs=9)
body_txt(ax, 5.0, 26.9, 'VS.', fs=12, fw='bold', color=C_RED)
iso_stamp(ax, 7.2, 26.7, sc=0.95)
body_txt(ax, 7.2, 25.3, 'ISO-certified\nSOPs', fs=9)

# ── Hepatocyte Preservation Challenges ───────────────────────────────────────
section_hdr(ax, 24.6, 'Hepatocyte Preservation\nChallenges', color='#1A3A5C')

truck(ax, 5.0, 22.3, sc=0.9, body_fc='#7B5EA7')
body_txt(ax, 5.0, 21.5, 'Cold-chain\ntransportation\nproblems', fs=9)

# temperature graphic
rbox(ax, 0.5, 22.0, 2.5, 1.5, '#E8EAF6', ec='#7B5EA7', lw=1.5, r=0.2, z=4)
t = np.linspace(0, 2*np.pi, 40)
ax.plot(0.8 + 2.1*t/(2*np.pi),
        22.75 + 0.45*np.sin(t) - 0.2*(t/(2*np.pi)),
        color='#E74C3C', lw=2, zorder=5)
ax.text(1.8, 22.15, '0°C → -80°C', ha='center', fontsize=8,
        color='#3498DB', fontweight='bold', zorder=6)
# snowflake
for ang in [0, 60, 120]:
    r = np.radians(ang)
    ax.plot([1.75+0.32*np.cos(r), 1.75-0.32*np.cos(r)],
            [22.75+0.32*np.sin(r), 22.75-0.32*np.sin(r)],
            color='#5B9BD5', lw=2.5, zorder=6)
ax.add_patch(Circle((1.75, 22.75), 0.1, fc='#5B9BD5', ec='none', zorder=7))

# ── Innovation in Regulatory Science ─────────────────────────────────────────
section_hdr(ax, 21.0, 'Innovation in Regulatory\nScience', color='#1A3A5C')

clipboard(ax, 3.0, 17.6, sc=1.05, badge='FDA', badge_color='#2E75B6')

# RWE label
rbox(ax, 5.8, 18.8, 3.8, 1.4, '#E8F5E9', ec=C_GREEN, lw=1.5, r=0.2, z=4)
ax.text(7.7, 19.9, 'Real-World\nEvidence (RWE)', ha='center', va='top',
        fontsize=8.5, fontweight='bold', color=C_GREEN, linespacing=1.3, zorder=5)

body_txt(ax, 7.3, 18.5, 'Use of Real-World Evidence\n(RWE) to accelerate review', fs=8.5)
body_txt(ax, 7.3, 17.7, 'FDA acceptance of\nnon-clinical data', fs=8.5)

# ── connector arrows ──────────────────────────────────────────────────────────
varrow(ax3, 5.0, 21.2, 20.5)
varrow(ax3, 5.0, 24.4, 23.7)

# ═══════════════════════════════════════════════════════════════════════════════
# DIVIDER LINES inside each column
# ═══════════════════════════════════════════════════════════════════════════════
for ax, ys in [
    (ax1, [26.3, 23.2, 20.0]),
    (ax2, [25.6, 21.0]),
    (ax3, [24.3, 20.8]),
]:
    for y in ys:
        ax.plot([0.5, 9.5], [y, y], color=C_LG, lw=1.2, ls='--', alpha=0.7, zorder=3)

# ═══════════════════════════════════════════════════════════════════════════════
# SAVE
# ═══════════════════════════════════════════════════════════════════════════════
plt.savefig('/mnt/user-data/outputs/ethical_regulatory_figure.png',
            dpi=200, bbox_inches='tight', facecolor='white')
plt.savefig('/mnt/user-data/outputs/ethical_regulatory_figure.pdf',
            bbox_inches='tight', facecolor='white')
print("Saved PNG and PDF.")
plt.close()
