"""
Comparative Overview of Clinical Milestones & Emerging Bio-Artificial Organ Applications
Five-column figure (A–E) reproduced with Matplotlib + NumPy
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Circle, Arc, FancyArrowPatch, Wedge, Ellipse
import matplotlib.patheffects as pe
import numpy as np

# ── palette ───────────────────────────────────────────────────────────────────
C_BG   = '#FFFFFF'
C_A    = '#DDEEF8'   # blue  – heart
C_B    = '#FAE5D3'   # peach – liver
C_C    = '#FDFAE3'   # cream – xeno
C_D    = '#E8F5E9'   # green – pancreas
C_E    = '#FCE4EC'   # pink  – kidney
C_DARK = '#1A2533'
C_GRAY = '#607D8B'
C_LG   = '#B0BEC5'
C_RED  = '#C0392B'
C_ORED = '#E64A19'
C_BLUE = '#2E75B6'
C_TEAL = '#00897B'
C_GRN  = '#43A047'
C_PURP = '#7B1FA2'

fig = plt.figure(figsize=(24, 14))
fig.patch.set_facecolor(C_BG)

# five column axes (equal width)
cols = [C_A, C_B, C_C, C_D, C_E]
axes = []
for i in range(5):
    ax = fig.add_axes([0.01 + i*0.198, 0.02, 0.192, 0.96])
    ax.set_xlim(0, 10); ax.set_ylim(0, 24); ax.axis('off')
    axes.append(ax)
    # column background
    ax.add_patch(FancyBboxPatch((0.05, 0.05), 9.9, 23.8,
        boxstyle="round,pad=0,rounding_size=0.4",
        fc=cols[i], ec='#90A4AE', lw=2, zorder=1))

axA, axB, axC, axD, axE = axes

# ═════════════════════════════════════════════════════════════════════════════
# SHARED HELPERS
# ═════════════════════════════════════════════════════════════════════════════
def rbox(ax, x, y, w, h, fc, ec='#90A4AE', lw=1.4, r=0.3, z=3):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={r}",
        fc=fc, ec=ec, lw=lw, zorder=z))

def varrow(ax, x, y1, y2, c=C_DARK, lw=2.5, hw=0.22, hl=0.28, z=6):
    ax.annotate('', xy=(x, y2), xytext=(x, y1),
        arrowprops=dict(arrowstyle=f'->,head_width={hw},head_length={hl}',
        color=c, lw=lw), zorder=z)

def harrow(ax, x1, x2, y, c=C_DARK, lw=2, hw=0.18, hl=0.22, z=6):
    ax.annotate('', xy=(x2, y), xytext=(x1, y),
        arrowprops=dict(arrowstyle=f'->,head_width={hw},head_length={hl}',
        color=c, lw=lw), zorder=z)

def title_box(ax, label, title, bg, ec):
    rbox(ax, 0.25, 21.8, 9.5, 1.9, bg, ec=ec, lw=2.5, r=0.35, z=4)
    ax.text(0.6, 23.35, label, fontsize=13, fontweight='bold',
            color=C_DARK, va='top', zorder=5)
    ax.text(5.0, 23.45, title, ha='center', va='top',
            fontsize=12, fontweight='bold', color=C_DARK,
            linespacing=1.3, zorder=5)

def section_label(ax, x, y, txt, fs=10, fw='bold', color=C_DARK, ha='center'):
    ax.text(x, y, txt, ha=ha, va='top', fontsize=fs,
            fontweight=fw, color=color, linespacing=1.3, zorder=6)

def heart_shape(ax, cx, cy, sc=1, fc='#E05050', ec='#A00000', z=5):
    t = np.linspace(0, 2*np.pi, 200)
    hx = sc*16*np.sin(t)**3/24 + cx
    hy = sc*(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t))/24 + cy
    ax.fill(hx, hy, fc=fc, ec=ec, lw=1.5, zorder=z)

def kidney_shape(ax, cx, cy, sc=1, fc='#E57373', ec='#B71C1C', z=5):
    t = np.linspace(0, 2*np.pi, 200)
    rx = sc*(.40+.08*np.cos(2*t)-.06*np.cos(3*t))
    ry = sc*(.55+.05*np.sin(2*t))
    ax.fill(cx+rx*np.cos(t)-.07*sc*np.cos(t)**2, cy+ry*np.sin(t),
            fc=fc, ec=ec, lw=1.5, zorder=z)

def dna_icon(ax, cx, cy, sc=1, c1='#2196F3', c2='#FF9800', z=5):
    t = np.linspace(0, 2*np.pi, 80)
    ys = cy + sc*.6*(t/(2*np.pi)-.5)
    ax.plot(cx+sc*.2*np.cos(t), ys, color=c1, lw=2, zorder=z)
    ax.plot(cx-sc*.2*np.cos(t), ys, color=c2, lw=2, zorder=z)
    for i in range(6):
        fi = i/5; tt = fi*2*np.pi
        ax.plot([cx+sc*.2*np.cos(tt), cx-sc*.2*np.cos(tt)],
                [cy+sc*.6*(fi-.5)]*2, color=C_LG, lw=1.2, zorder=z)

def lung_shape(ax, cx, cy, sc=1, fc='#FFCCBC', ec='#E64A19', z=5):
    for side, xoff in [(-1, -.35*sc), (1, .35*sc)]:
        t = np.linspace(0, 2*np.pi, 200)
        rx = sc*(.28+.05*np.cos(2*t))
        ry = sc*(.42+.04*np.sin(2*t))
        ax.fill(cx+xoff+rx*side*np.cos(t), cy+ry*np.sin(t),
                fc=fc, ec=ec, lw=1.5, zorder=z)

def bone_shape(ax, cx, cy, sc=1, fc='#F5F5DC', ec='#A0A0A0', z=5):
    # simple bone: shaft + knobs
    ax.add_patch(FancyBboxPatch((cx-.1*sc, cy-.4*sc), .2*sc, .8*sc,
        boxstyle="round,pad=0.02", fc=fc, ec=ec, lw=1.5, zorder=z))
    for ycap in [cy+.38*sc, cy-.38*sc]:
        ax.add_patch(Ellipse((cx, ycap), .35*sc, .2*sc, fc=fc, ec=ec, lw=1.5, zorder=z))

# ═════════════════════════════════════════════════════════════════════════════
# COLUMN A – Artificial Heart
# ═════════════════════════════════════════════════════════════════════════════
ax = axA
title_box(ax, '(A)', 'Artificial\nHeart', C_A, '#5B9BD5')

# SynCardia label
section_label(ax, 5.0, 21.3, 'SynCardia TAH', fs=10.5)

# TAH device (rounded box with tubing)
rbox(ax, 1.5, 17.5, 3.2, 2.8, '#D6EAF8', ec='#5B9BD5', lw=2, r=0.25, z=4)
# pump body
ax.add_patch(Ellipse((3.1, 19.1), 2.0, 1.5, fc='#AED6F1', ec='#5B9BD5', lw=2, zorder=5))
ax.add_patch(Ellipse((3.1, 19.1), 1.2, 0.9, fc='#5B9BD5', ec='#2E75B6', lw=1.5, zorder=6))
# tubing
ax.plot([3.1, 3.1], [19.85, 20.5], color='#5B9BD5', lw=4, zorder=5)
ax.plot([3.1, 4.1], [20.5, 20.5], color='#5B9BD5', lw=3, solid_capstyle='round', zorder=5)
# valves
for xv in [2.4, 3.8]:
    ax.add_patch(Circle((xv, 19.1), 0.2, fc='#2E75B6', ec='#1A5276', lw=1.5, zorder=7))

# External driver (screen box)
rbox(ax, 5.5, 17.5, 3.2, 2.8, '#EBF5FB', ec='#5B9BD5', lw=2, r=0.2, z=4)
rbox(ax, 5.9, 18.2, 2.4, 1.6, '#1A5276', ec='#5B9BD5', lw=1, r=0.1, z=5)
ax.text(7.1, 19.0, '▶  ■', ha='center', va='center',
        fontsize=11, color='#AED6F1', zorder=6)
for yi in [18.6, 19.2, 19.8]:
    ax.plot([6.1, 8.1], [yi, yi], color='#AED6F1', lw=0.8, alpha=0.5, zorder=6)

ax.text(3.1, 17.2, 'SynCardia TAH', ha='center', fontsize=9, color=C_DARK)
ax.text(7.1, 17.2, 'External driver', ha='center', fontsize=9, color=C_DARK)

varrow(ax, 5.0, 17.0, 16.1)
section_label(ax, 5.0, 16.0, 'Future Biohybrid\nHeart', fs=10.5)

# 3D bioprinted biohybrid heart (two hearts side by side)
heart_shape(ax, 3.2, 13.0, sc=1.5, fc='#E74C3C', ec='#A93226')
# vascular network on heart
for ang in [30, 90, 150, 210, 270, 330]:
    r = np.radians(ang)
    ax.plot([3.2+0.4*np.cos(r), 3.2+0.9*np.cos(r)],
            [13.0+0.4*np.sin(r), 13.0+0.9*np.sin(r)],
            color='#2980B9', lw=1.5, zorder=6)

heart_shape(ax, 6.8, 13.0, sc=1.5, fc='#EC7063', ec='#A93226')
# blue vessels
ax.plot([6.8, 7.6], [13.7, 14.3], color='#2980B9', lw=3, zorder=6)
ax.plot([6.8, 6.0], [13.7, 14.3], color='#2980B9', lw=2.5, zorder=6)

ax.text(3.2, 11.2, '3D bioprinted', ha='center', fontsize=9, color=C_DARK)
ax.text(6.8, 11.2, 'miniature hearts', ha='center', fontsize=9, color=C_DARK)

# ═════════════════════════════════════════════════════════════════════════════
# COLUMN B – Bioartificial Liver
# ═════════════════════════════════════════════════════════════════════════════
ax = axB
title_box(ax, '(B)', 'Bioartificial\nLiver', C_B, '#E59866')

section_label(ax, 5.0, 21.3, 'ELAD Extracorporeal\nSystem', fs=10.5)

# Bioreactor column
rbox(ax, 2.0, 16.8, 2.8, 4.5, '#FAD7A0', ec='#E59866', lw=2, r=0.2, z=4)
# column fill (red cells)
for yi in np.linspace(17.2, 21.0, 12):
    ax.plot([2.2, 4.6], [yi, yi], color='#E74C3C', lw=3, alpha=0.7, zorder=5)
# top/bottom caps
ax.add_patch(Ellipse((3.4, 21.3), 2.8, 0.5, fc='#FAD7A0', ec='#E59866', lw=2, zorder=5))
ax.add_patch(Ellipse((3.4, 16.8), 2.8, 0.5, fc='#D4A574', ec='#E59866', lw=2, zorder=5))
# inlet/outlet
ax.plot([3.4, 3.4], [21.3, 21.9], color='#E59866', lw=4, zorder=5)
ax.plot([3.4, 3.4], [16.3, 16.8], color='#E59866', lw=4, zorder=5)

# zoom circle – hollow fibers
ax.add_patch(Circle((7.2, 19.0), 1.6, fc='#FFF3E0', ec='#E59866', lw=2, zorder=5))
for xi in np.linspace(5.9, 8.5, 8):
    ax.plot([xi, xi], [17.5, 20.5], color='#E74C3C', lw=2.5, zorder=6, alpha=0.8)
# dashed zoom lines
ax.plot([4.8, 5.6], [20.2, 20.6], color=C_GRAY, lw=1, ls='--', zorder=4)
ax.plot([4.8, 5.6], [17.8, 17.4], color=C_GRAY, lw=1, ls='--', zorder=4)
ax.text(7.2, 17.2, 'Hollow\nfibers', ha='center', fontsize=8.5, color=C_DARK)

varrow(ax, 5.0, 16.3, 15.4)
section_label(ax, 5.0, 15.3, 'Implantable Liver\nLiver Chip', fs=10.5)

# hepatic lobule model (circle with sectors)
lx, ly = 5.0, 11.8
ax.add_patch(Circle((lx, ly), 2.4, fc='#FADBD8', ec='#E74C3C', lw=2, zorder=4))
# lobule sectors
for ang in range(0, 360, 60):
    r1 = np.radians(ang); r2 = np.radians(ang+60)
    xs = [lx] + [lx+2.3*np.cos(r1+0.02), lx+2.3*np.cos(r2-0.02)] + [lx]
    ys = [ly] + [ly+2.3*np.sin(r1+0.02), ly+2.3*np.sin(r2-0.02)] + [ly]
    ax.fill(xs, ys, fc='#F1948A', ec='#E74C3C', lw=1, alpha=0.6, zorder=5)
# sinusoids (concentric arcs)
for r_s in [0.7, 1.3, 1.9]:
    ax.add_patch(Circle((lx, ly), r_s, fc='none', ec='#C0392B', lw=1, alpha=0.5, zorder=6))
ax.add_patch(Circle((lx, ly), 0.35, fc='#C0392B', ec='#922B21', lw=2, zorder=7))

ax.text(5.0, 9.1, 'hiPSC-derived\nhepatic lobule model',
        ha='center', fontsize=9, color=C_DARK, linespacing=1.3)

# ═════════════════════════════════════════════════════════════════════════════
# COLUMN C – Xenotransplantation Milestones
# ═════════════════════════════════════════════════════════════════════════════
ax = axC
title_box(ax, '(C)', 'Xenotransplantation\nMilestones', C_C, '#F9E79F')

section_label(ax, 5.0, 21.3, 'Genetically Edited\nPig Organs', fs=10.5)

# Two sub-columns: knockouts / knock-ins
ax.text(2.8, 20.5, 'Knockouts\nof GGTA1', ha='center', fontsize=9,
        color=C_DARK, linespacing=1.3)
ax.text(7.2, 20.5, 'Knock-ins\nof human', ha='center', fontsize=9,
        color=C_DARK, linespacing=1.3)

# Pig heart (left)
heart_shape(ax, 2.8, 18.2, sc=1.4, fc='#E74C3C', ec='#A93226')
# blue vessels on pig heart
ax.plot([2.8, 3.6], [18.9, 19.6], color='#2980B9', lw=3, zorder=6)
ax.plot([2.8, 2.0], [18.9, 19.6], color='#2980B9', lw=2.5, zorder=6)

# Pig kidney (right)
kidney_shape(ax, 7.2, 18.2, sc=1.2, fc='#E57373', ec='#B71C1C')

# knockout list
ax.text(2.8, 17.1, '10 genetic\nmodifications\n– GGTA1\n– Human genes\n– Human gene',
        ha='center', fontsize=8, color=C_DARK, linespacing=1.35)

ax.text(7.2, 17.1, 'Knock-ins\n– GGTA1\n– Human genes\n  of human\n  genes',
        ha='center', fontsize=8, color=C_DARK, linespacing=1.35)

varrow(ax, 5.0, 15.1, 14.2)
section_label(ax, 5.0, 14.1, 'Co-transplantation\nof thymic tissue', fs=10.5)

# Lung/thymus shape
lung_shape(ax, 5.0, 11.2, sc=1.6, fc='#FDEBD0', ec='#E67E22')
# trachea
ax.plot([5.0, 5.0], [12.0, 13.0], color='#E67E22', lw=3, zorder=6)
ax.plot([4.3, 5.7], [12.4, 12.4], color='#E67E22', lw=2, zorder=6)

# scissors / edit symbol
ax.text(5.0, 9.5, '✂', ha='center', fontsize=18, color='#7F8C8D', zorder=5)
ax.text(5.0, 8.8, 'Thymic tissue\nengraftment',
        ha='center', fontsize=9, color=C_DARK, linespacing=1.3)

# ═════════════════════════════════════════════════════════════════════════════
# COLUMN D – Artificial Pancreas
# ═════════════════════════════════════════════════════════════════════════════
ax = axD
title_box(ax, '(D)', 'Artificial\nPancreas', C_D, '#81C784')

section_label(ax, 5.0, 21.3, 'Closed-Loop\nSystem', fs=10.5)

# CGM sensor (small circle label)
ax.add_patch(Circle((2.8, 20.0), 0.75, fc='#B2EBF2', ec=C_TEAL, lw=2, zorder=4))
ax.text(2.8, 20.0, 'CGM', ha='center', va='center',
        fontsize=8, fontweight='bold', color=C_TEAL, zorder=5)
ax.text(2.8, 18.9, 'CGM\nsensor', ha='center', fontsize=9, color=C_DARK)

# Insulin pump device
rbox(ax, 5.5, 18.5, 3.2, 2.2, '#E8F8F5', ec=C_TEAL, lw=2, r=0.2, z=4)
rbox(ax, 5.8, 18.8, 2.6, 1.4, '#1ABC9C', ec=C_TEAL, lw=1, r=0.1, z=5)
ax.text(7.1, 19.55, '≡  ▲▼', ha='center', va='center',
        fontsize=11, color='white', zorder=6)
ax.text(7.1, 18.3, 'Insulin pump', ha='center', fontsize=9, color=C_DARK)

# Arrow from CGM to pump (curved)
ax.annotate('', xy=(5.5, 19.6), xytext=(3.55, 20.0),
    arrowprops=dict(arrowstyle='->,head_width=0.2,head_length=0.22',
    color=C_DARK, lw=1.8, connectionstyle='arc3,rad=-0.3'), zorder=6)

# Control algorithm box
rbox(ax, 2.0, 16.5, 6.0, 1.4, '#F0FFF0', ec=C_GRN, lw=1.8, r=0.2, z=4)
# waveform
t = np.linspace(0, 2*np.pi, 60)
yw = 17.2 + 0.35*np.sin(t)
xw = 2.4 + 5.2*t/(2*np.pi)
ax.plot(xw, yw, color=C_GRN, lw=2, zorder=5)
ax.text(5.0, 16.3, 'control algorithm', ha='center', fontsize=9, color=C_DARK)

varrow(ax, 5.0, 16.3, 15.4)
section_label(ax, 5.0, 15.3, 'Bionic Pancreas', fs=10.5)

# Microencapsulated islet
ix, iy = 5.0, 12.2
ax.add_patch(Circle((ix, iy), 2.2, fc='#E8F8F5', ec=C_TEAL, lw=2.5, zorder=4))
# islet cells inside
for ang in range(0, 360, 45):
    r = np.radians(ang)
    cx_ = ix + 1.2*np.cos(r)
    cy_ = iy + 1.2*np.sin(r)
    ax.add_patch(Circle((cx_, cy_), 0.3, fc='#FFDAB9', ec='#E59866', lw=1.5, zorder=5))
ax.add_patch(Circle((ix, iy), 0.35, fc='#FF8C00', ec='#E67E22', lw=1.5, zorder=6))
# hydrogel coating (dashed ring)
ax.add_patch(Circle((ix, iy), 2.2, fc='none', ec=C_TEAL,
    lw=2, ls='--', zorder=7))

ax.text(5.0, 9.7, 'Microencapsulated islet\nglucose-responsive\nhydrogel',
        ha='center', fontsize=9, color=C_DARK, linespacing=1.35)

# ═════════════════════════════════════════════════════════════════════════════
# COLUMN E – Artificial Kidney & Bone Marrow
# ═════════════════════════════════════════════════════════════════════════════
ax = axE
title_box(ax, '(E)', 'Artificial Kidney\n& Bone Marrow', C_E, '#F06292')

section_label(ax, 5.0, 21.3, 'Wearable Artificial\nKidney (WAK)', fs=10.5)

# Kidney
kidney_shape(ax, 2.5, 19.0, sc=1.1, fc='#C0392B', ec='#922B21')

# Arrow
harrow(ax, 3.8, 5.2, 19.0, c=C_DARK, lw=2)

# Dialysate bag
rbox(ax, 5.4, 18.1, 3.2, 1.9, '#D6EAF8', ec='#5B9BD5', lw=2, r=0.3, z=4)
ax.add_patch(Circle((5.4, 19.0), 0.35, fc='#5B9BD5', ec='#2E75B6', lw=1.5, zorder=5))
ax.add_patch(Circle((8.6, 19.0), 0.35, fc='#5B9BD5', ec='#2E75B6', lw=1.5, zorder=5))
# fluid lines
ax.plot([5.4, 5.75], [19.0, 19.0], color='#5B9BD5', lw=3, zorder=5)
ax.plot([8.25, 8.6], [19.0, 19.0], color='#5B9BD5', lw=3, zorder=5)
for yi in [18.5, 19.0, 19.5]:
    ax.plot([5.75, 8.25], [yi, yi], color='#AED6F1', lw=1.2, alpha=0.8, zorder=5)

varrow(ax, 5.0, 17.9, 17.0)
ax.text(5.0, 16.85, 'Dialysate regeneration',
        ha='center', fontsize=9, color=C_DARK, fontweight='bold')

varrow(ax, 5.0, 16.5, 15.6)
section_label(ax, 5.0, 15.5, 'iPSC-Derived Bone\nMarrow Organoids', fs=10.5)

# Bone
bone_shape(ax, 2.5, 12.5, sc=1.3, fc='#F5F5DC', ec='#A0A0A0')
# marrow (red inside)
ax.add_patch(FancyBboxPatch((2.1, 11.7), 0.8, 1.6,
    boxstyle="round,pad=0.05", fc='#E74C3C', ec='none', zorder=6))
ax.plot([2.3, 2.7], [12.2, 12.8], color='#C0392B', lw=1.5, zorder=7)

# Arrow to organoid
harrow(ax, 3.8, 5.0, 12.5, c=C_DARK, lw=2)

# Organoid (hexagon)
hcx, hcy = 6.8, 12.5
hex_pts = [(hcx + 1.8*np.cos(np.radians(60*i+30)),
            hcy + 1.8*np.sin(np.radians(60*i+30))) for i in range(6)]
ax.add_patch(plt.Polygon(hex_pts, fc='#B2EBF2', ec='#00ACC1', lw=2, alpha=0.5, zorder=4))
ax.add_patch(Ellipse((hcx, hcy), 2.5, 2.1, fc='#FFE0B2', ec='#FF8F00', lw=2, zorder=5))
# organoid interior texture
for ang in range(0, 360, 40):
    r = np.radians(ang)
    ax.plot([hcx + 0.4*np.cos(r), hcx + 0.9*np.cos(r)],
            [hcy + 0.4*np.sin(r), hcy + 0.9*np.sin(r)],
            color='#E67E22', lw=1.5, alpha=0.7, zorder=6)
ax.add_patch(Circle((hcx, hcy), 0.35, fc='#FF8F00', ec='#E65100', lw=1.5, zorder=7))

ax.text(5.0, 10.4, '3D hematopoietic niche\nfor drug screening',
        ha='center', fontsize=9, color=C_DARK, linespacing=1.3)

# ═════════════════════════════════════════════════════════════════════════════
# GLOBAL BOTTOM LABELS (shared x-axis legend strip)
# ═════════════════════════════════════════════════════════════════════════════
# Each panel – add divider line between mechanical and bio sections
for ax in axes:
    ax.plot([0.5, 9.5], [16.1, 16.1], color=C_LG, lw=1.5, ls=':', zorder=3)

# ═════════════════════════════════════════════════════════════════════════════
# SAVE
# ═════════════════════════════════════════════════════════════════════════════
plt.savefig('/mnt/user-data/outputs/bio_organs_figure.png',
            dpi=200, bbox_inches='tight', facecolor='white')
plt.savefig('/mnt/user-data/outputs/bio_organs_figure.pdf',
            bbox_inches='tight', facecolor='white')
print("Saved PNG and PDF.")
plt.close()
