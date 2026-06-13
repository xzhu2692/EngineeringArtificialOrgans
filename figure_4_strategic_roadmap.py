"""
Strategic Roadmap: Near-Term / Mid-Term / Long-Term Vision  — v2
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Circle, Arc, Ellipse, Wedge
import numpy as np

C_BG   = '#FAFAFA'
C_A    = '#D6EEF5'
C_B    = '#E8F5E9'
C_C    = '#FDF3E3'
C_TEAL   = '#1B7A7A'
C_GREEN  = '#2E7D32'
C_DGRN   = '#1B5E20'
C_ORANGE = '#D4680A'
C_RED    = '#C0392B'
C_BLUE   = '#2E75B6'
C_DARK   = '#1A2533'
C_GRAY   = '#607D8B'
C_LG     = '#B0BEC5'

fig = plt.figure(figsize=(24, 16))
fig.patch.set_facecolor(C_BG)

col_bg  = [C_A, C_B, C_C]
col_ec  = ['#3A9EBD', '#4CAF50', '#E59866']
col_ft  = [C_TEAL, C_GREEN, C_ORANGE]
axes = []
for i in range(3):
    ax = fig.add_axes([0.008 + i*0.331, 0.04, 0.322, 0.955])
    ax.set_xlim(0, 10); ax.set_ylim(0, 28); ax.axis('off')
    axes.append(ax)
    ax.add_patch(FancyBboxPatch((0.1,0.1), 9.8, 27.8,
        boxstyle="round,pad=0,rounding_size=0.5",
        fc=col_bg[i], ec=col_ec[i], lw=2.8, zorder=1))
axA, axB, axC = axes

# ── helpers ──────────────────────────────────────────────────────────────────
def rbox(ax,x,y,w,h,fc,ec='#90A4AE',lw=1.4,r=0.3,z=3):
    ax.add_patch(FancyBboxPatch((x,y),w,h,
        boxstyle=f"round,pad=0,rounding_size={r}",
        fc=fc,ec=ec,lw=lw,zorder=z))

def harrow(ax,x1,x2,y,c=C_DARK,lw=2,hw=0.18,hl=0.22,z=7):
    ax.annotate('',xy=(x2,y),xytext=(x1,y),
        arrowprops=dict(arrowstyle=f'->,head_width={hw},head_length={hl}',
        color=c,lw=lw),zorder=z)

def col_title(ax, label, title, subtitle):
    rbox(ax, 0.25, 24.85, 9.5, 2.95, 'white', ec=col_ec[['(A)','(B)','(C)'].index(label)], lw=2.5, r=0.4, z=4)
    ax.text(0.65, 27.55, label, fontsize=14, fontweight='bold', color=C_DARK, va='top', zorder=5)
    ax.text(5.0, 27.55, title, ha='center', va='top',
            fontsize=13, fontweight='bold', color=C_DARK, linespacing=1.3, zorder=5)
    ax.text(5.0, 26.5, subtitle, ha='center', va='top',
            fontsize=10, color=C_GRAY, style='italic', linespacing=1.3, zorder=5)

def footer(ax, txt, color):
    rbox(ax, 0.25, 0.2, 9.5, 1.6, color, ec='none', lw=0, r=0.4, z=4)
    ax.text(5.0, 1.75, txt, ha='center', va='top',
            fontsize=12, fontweight='bold', color='white', zorder=5)

def draw_fat_arrow(ax, x1, y1, x2, y2, color, width=1.0, z=2):
    """Draw a large filled arrow using a polygon."""
    # direction
    dx, dy = x2-x1, y2-y1
    length = np.hypot(dx, dy)
    ux, uy = dx/length, dy/length
    px, py = -uy, ux  # perpendicular
    hw = width/2
    aw = width*1.4  # arrowhead width
    al = width*1.2  # arrowhead length
    # shaft end (before arrowhead)
    sx = x2 - ux*al; sy = y2 - uy*al
    pts = [
        (x1+px*hw, y1+py*hw), (sx+px*hw, sy+py*hw),
        (sx+px*aw, sy+py*aw), (x2, y2),
        (sx-px*aw, sy-py*aw), (sx-px*hw, sy-py*hw),
        (x1-px*hw, y1-py*hw),
    ]
    ax.add_patch(plt.Polygon(pts, fc=color, ec='none', zorder=z, alpha=0.92))

def draw_curved_fat_arrow(ax, pts_xy, color, width=0.9, z=2):
    """Draw a thick curved arrow along a polyline."""
    from matplotlib.patches import PathPatch
    from matplotlib.path import Path
    xs = [p[0] for p in pts_xy]
    ys = [p[1] for p in pts_xy]
    # interpolate
    t = np.linspace(0, 1, len(xs))
    t_new = np.linspace(0, 1, 200)
    from scipy.interpolate import make_interp_spline
    spl_x = make_interp_spline(t, xs, k=min(3, len(xs)-1))
    spl_y = make_interp_spline(t, ys, k=min(3, len(ys)-1))
    px = spl_x(t_new); py = spl_y(t_new)
    # draw as thick line + arrowhead
    ax.plot(px, py, color=color, lw=width*14, solid_capstyle='round',
            solid_joinstyle='round', alpha=0.88, zorder=z)
    # arrowhead
    ax.annotate('', xy=(px[-1], py[-1]), xytext=(px[-8], py[-8]),
        arrowprops=dict(arrowstyle=f'->,head_width={width*1.1},head_length={width*0.9}',
        color=color, lw=2), zorder=z+1)

def heart_shape(ax, cx, cy, sc=1, fc='#E05050', ec='#A00000', z=5):
    t = np.linspace(0, 2*np.pi, 200)
    ax.fill(sc*16*np.sin(t)**3/24+cx,
            sc*(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t))/24+cy,
            fc=fc, ec=ec, lw=1.5, zorder=z)

def kidney_shape(ax, cx, cy, sc=1, fc='#8B1A1A', ec='#5C0000', z=5):
    t = np.linspace(0, 2*np.pi, 200)
    rx = sc*(.42+.09*np.cos(2*t)-.07*np.cos(3*t))
    ry = sc*(.58+.05*np.sin(2*t))
    ax.fill(cx+rx*np.cos(t)-.08*sc*np.cos(t)**2, cy+ry*np.sin(t),
            fc=fc, ec=ec, lw=1.5, zorder=z)

def liver_shape(ax, cx, cy, sc=1, fc='#8B4513', ec='#5C2A00', z=5):
    t = np.linspace(0, 2*np.pi, 200)
    lx = cx + sc*(.55*np.cos(t)+.16*np.cos(2*t)+.07*np.cos(3*t))
    ly = cy + sc*(.30*np.sin(t)-.09*np.sin(2*t))
    ax.fill(lx, ly, fc=fc, ec=ec, lw=1.5, zorder=z)

def draw_cell(ax, cx, cy, r=0.35, fc='#AED6F1', ec='#2980B9', z=5):
    ax.add_patch(Circle((cx, cy), r, fc=fc, ec=ec, lw=2, zorder=z))
    ax.add_patch(Circle((cx, cy), r*0.42, fc=ec, ec='none', zorder=z+1))

def draw_vad(ax, cx, cy, sc=1.0, z=5):
    ax.add_patch(Circle((cx, cy), 0.92*sc, fc='#ECEFF1', ec='#546E7A', lw=2.5, zorder=z))
    ax.add_patch(Circle((cx, cy), 0.62*sc, fc='#90A4AE', ec='#455A64', lw=2, zorder=z+1))
    for ang in range(0, 360, 60):
        r = np.radians(ang)
        x0, y0 = cx+0.12*sc*np.cos(r), cy+0.12*sc*np.sin(r)
        x1, y1 = cx+0.55*sc*np.cos(r+0.5), cy+0.55*sc*np.sin(r+0.5)
        ax.plot([x0, x1], [y0, y1], color='#263238', lw=2.5*sc, zorder=z+2)
    ax.plot([cx-0.92*sc, cx-1.55*sc], [cy, cy+0.55*sc],
            color='#78909C', lw=6.5*sc, solid_capstyle='round', zorder=z)
    ax.plot([cx+0.92*sc, cx+1.55*sc], [cy, cy-0.45*sc],
            color='#78909C', lw=5.5*sc, solid_capstyle='round', zorder=z)
    ax.plot([cx, cx+0.3*sc], [cy-0.92*sc, cy-1.5*sc],
            color='#37474F', lw=3*sc, solid_capstyle='round', zorder=z)

def draw_heart_valve(ax, cx, cy, sc=1.0, z=5):
    ax.add_patch(Circle((cx, cy), 1.05*sc, fc='#FFCCBC', ec='#BF360C', lw=2.5, zorder=z))
    ax.add_patch(Circle((cx, cy), 0.88*sc, fc='#FFE0B2', ec='#E64A19', lw=1.5, zorder=z+1))
    for ang in [90, 210, 330]:
        pts_x, pts_y = [cx], [cy]
        for da in np.linspace(0, np.radians(110), 10):
            r = np.radians(ang) + da
            pts_x.append(cx + 0.78*sc*np.cos(r))
            pts_y.append(cy + 0.78*sc*np.sin(r))
        pts_x.append(cx); pts_y.append(cy)
        ax.fill(pts_x, pts_y, fc='#FFAB91', ec='#E64A19', lw=1, alpha=0.88, zorder=z+2)
    for ang in range(0, 360, 30):
        r = np.radians(ang)
        ax.add_patch(Circle((cx+0.98*sc*np.cos(r), cy+0.98*sc*np.sin(r)),
            0.08*sc, fc='#FFE0B2', ec='#BF360C', lw=1, zorder=z+3))

def draw_liver_organoid(ax, cx, cy, sc=1.0, z=5):
    liver_shape(ax, cx, cy, sc=sc, fc='#C0392B', ec='#7B1C1C', z=z)
    for ang in range(0, 360, 60):
        r = np.radians(ang)
        ax.plot([cx+0.15*sc*np.cos(r), cx+0.42*sc*np.cos(r)],
                [cy+0.15*sc*np.sin(r), cy+0.42*sc*np.sin(r)],
                color='#2980B9', lw=2*sc, zorder=z+1)
    ax.add_patch(Circle((cx, cy), 0.14*sc, fc='#E74C3C', ec='#7B1C1C', lw=1, zorder=z+2))

def draw_chip(ax, cx, cy, sc=1.0, z=5):
    rbox(ax, cx-0.9*sc, cy-0.6*sc, 1.8*sc, 1.2*sc,
         'white', ec='#E64A19', lw=2.5, r=0.15, z=z)
    ax.plot([cx-0.72*sc, cx+0.72*sc], [cy, cy],
            color='#E64A19', lw=4*sc, solid_capstyle='round', zorder=z+1)
    ax.plot([cx, cx], [cy-0.45*sc, cy+0.45*sc],
            color='#3F51B5', lw=4*sc, solid_capstyle='round', zorder=z+1)
    for (nx, ny, nc) in [(cx-0.72*sc,cy,'#E64A19'),(cx+0.72*sc,cy,'#E64A19'),
                          (cx,cy-0.45*sc,'#3F51B5'),(cx,cy+0.45*sc,'#3F51B5')]:
        ax.add_patch(Circle((nx, ny), 0.11*sc, fc=nc, ec='white', lw=1.2, zorder=z+2))

def draw_fusion(ax, cx, cy, sc=1.0, z=5):
    draw_cell(ax, cx-0.55*sc, cy, r=0.4*sc, fc='#A8D8A8', ec='#2E7D32', z=z)
    ax.add_patch(Ellipse((cx+0.18*sc, cy), 0.72*sc, 0.36*sc,
        fc='#FFCCBC', ec='#E64A19', lw=1.8, zorder=z))
    for fy in [-0.15, 0.0, 0.15]:
        ax.add_patch(Ellipse((cx+0.62*sc, cy+fy*sc), 0.22*sc, 0.1*sc,
            fc='#FFAB91', ec='#E64A19', lw=1, zorder=z+1))

def dna_small(ax, cx, cy, sc=0.8, c1='#4472C4', c2='#E64A19', z=5):
    t = np.linspace(0, 2*np.pi, 60)
    ys = cy + sc*.5*(t/(2*np.pi)-.5)
    ax.plot(cx+sc*.19*np.cos(t), ys, color=c1, lw=2, zorder=z)
    ax.plot(cx-sc*.19*np.cos(t), ys, color=c2, lw=2, zorder=z)
    for i in range(5):
        fi=i/4; tt=fi*2*np.pi
        ax.plot([cx+sc*.19*np.cos(tt), cx-sc*.19*np.cos(tt)],
                [cy+sc*.5*(fi-.5)]*2, color=C_LG, lw=1, zorder=z)

def party_icon(ax, cx, cy, sc=1.0, z=5):
    ax.add_patch(plt.Polygon([[cx,cy],[cx-.5*sc,cy-.7*sc],[cx+.12*sc,cy-.7*sc]],
        fc='#FF9800', ec='#E65100', lw=1.5, zorder=z))
    cols_s=['#E53935','#43A047','#1E88E5','#FB8C00','#8E24AA']
    for dx,dy,ci in [(-.35,.5,0),(.2,.7,1),(-.1,.9,2),(.45,.4,3),(0.05,.95,4)]:
        ax.plot([cx, cx+dx*sc],[cy, cy+dy*sc], color=cols_s[ci], lw=2.5, zorder=z+1)
        ax.add_patch(Circle((cx+dx*sc,cy+dy*sc), 0.07*sc,
            fc=cols_s[ci], ec='none', zorder=z+2))

# ══════════════════════════════════════════════════════════════════════════════
# COLUMN A
# ══════════════════════════════════════════════════════════════════════════════
ax = axA
col_title(ax, '(A)', 'Near-Term Goals', '(Organ-Specific Breakthroughs)')

# icons
draw_heart_valve(ax, 2.6, 21.5, sc=1.05)
ax.text(2.6, 20.1, 'Heart valve\nvalve', ha='center', fontsize=9.5,
        color=C_DARK, fontweight='bold', linespacing=1.3, zorder=6)

draw_vad(ax, 7.2, 21.5, sc=1.0)
ax.text(8.35, 22.4, 'VAD', ha='center', fontsize=11, fontweight='bold',
        color=C_DARK, zorder=6)
ax.text(7.2, 20.1, 'Ventricular\nassist device', ha='center', fontsize=9.5,
        color=C_DARK, fontweight='bold', linespacing=1.3, zorder=6)

# Large teal right-pointing arrow
try:
    from scipy.interpolate import make_interp_spline
    draw_curved_fat_arrow(ax,
        [(0.8,15.0),(3.0,16.5),(5.0,17.0),(7.0,16.5),(9.2,15.0)],
        color=C_TEAL, width=1.1, z=2)
except ImportError:
    ax.annotate('', xy=(9.2,15.0), xytext=(0.8,15.0),
        arrowprops=dict(arrowstyle='->,head_width=1.1,head_length=0.8',
        color=C_TEAL, lw=18), zorder=2)

# text box
rbox(ax, 0.5, 5.5, 9.0, 6.5, 'white', ec='#90CAF9', lw=1.5, r=0.3, z=3)
ax.text(5.0, 11.7, 'Focus on Improving',
        ha='center', fontsize=11, color=C_DARK, fontweight='normal', zorder=6)
for i, item in enumerate([
    '- Mechanical pump durability',
    '- Long-term biocompatibility',
    '- Automated organoid culture',
]):
    ax.text(1.0, 10.6-i*1.35, item, ha='left', va='top',
            fontsize=10.5, color=C_DARK, zorder=6)

footer(ax, 'Improved Replacement Therapy', C_TEAL)

# ══════════════════════════════════════════════════════════════════════════════
# COLUMN B
# ══════════════════════════════════════════════════════════════════════════════
ax = axB
col_title(ax, '(B)', 'Mid-Term Goals', '(Deep Integration)')

# Fusion icon
draw_fusion(ax, 3.8, 22.8, sc=1.1)
ax.text(5.8, 22.85, '+ Fusion', ha='left', fontsize=11,
        fontweight='bold', color=C_DARK, va='center', zorder=6)

# dashed oval loop
t_ov = np.linspace(0, 2*np.pi, 200)
ax.plot(5.0 + 4.0*np.cos(t_ov), 17.0 + 4.8*np.sin(t_ov),
        color=C_DARK, lw=1.8, ls='--', alpha=0.6, zorder=3)
# arrows on the loop
for ang, (dx, dy) in [(np.radians(90),(0.5,0)), (np.radians(270),(-0.5,0))]:
    x0 = 5.0 + 4.0*np.cos(ang); y0 = 17.0 + 4.8*np.sin(ang)
    ax.annotate('', xy=(x0+dx, y0+dy), xytext=(x0, y0),
        arrowprops=dict(arrowstyle='->,head_width=0.2,head_length=0.25',
        color=C_DARK, lw=1.8), zorder=4)

ax.text(5.0, 21.5, 'Organoid-on-a-Chip Systems',
        ha='center', fontsize=11.5, fontweight='bold', color=C_DARK, zorder=6)

draw_liver_organoid(ax, 2.8, 19.4, sc=1.0)
ax.text(2.8, 18.1, 'Vascularized\nliver organoids',
        ha='center', fontsize=9.5, color=C_DARK, linespacing=1.3, zorder=6)

draw_chip(ax, 7.2, 19.4, sc=1.0)
ax.text(7.2, 18.1, 'Brain-gut\naxis chip',
        ha='center', fontsize=9.5, color=C_DARK, linespacing=1.3, zorder=6)

# green sweep arrow
try:
    draw_curved_fat_arrow(ax,
        [(0.8,11.5),(3.0,13.0),(5.0,13.5),(7.0,13.0),(9.2,11.5)],
        color=C_GREEN, width=1.1, z=2)
except ImportError:
    pass

ax.text(5.0, 16.0, 'Routine Gene-Edited\nXenotransplantation',
        ha='center', fontsize=11, fontweight='bold', color=C_DARK,
        linespacing=1.3, zorder=6)

for i, item in enumerate([
    '- Clinical path validation',
    '- Standardize manufacturing\n  protocols',
]):
    ax.text(1.0, 14.7-i*1.6, item, ha='left', va='top',
            fontsize=10, color=C_DARK, linespacing=1.35, zorder=6)

dna_small(ax, 8.3, 13.2, sc=1.2)

footer(ax, 'Personalized Functional Models', C_GREEN)

# ══════════════════════════════════════════════════════════════════════════════
# COLUMN C
# ══════════════════════════════════════════════════════════════════════════════
ax = axC
col_title(ax, '(C)', 'Long-Term Vision',
          '(Regenerative Medicine\nUltimate Potential)')

# stem cell cluster
for cx_,cy_,fc_,ec_ in [
    (2.5,22.4,'#AED6F1','#2980B9'),
    (4.0,22.9,'#A9DFBF','#27AE60'),
    (3.2,21.6,'#FADBD8','#E74C3C'),
]:
    draw_cell(ax, cx_, cy_, r=0.47, fc=fc_, ec=ec_, z=5)

# arrow between cells → party
harrow(ax, 4.7, 5.8, 22.3, c=C_DARK, lw=2)
party_icon(ax, 7.3, 22.2, sc=1.0)

ax.text(5.0, 24.1, 'Mature humanized organs\nAutologous Stem Cells',
        ha='center', fontsize=11, fontweight='bold', color=C_DARK,
        linespacing=1.3, zorder=6)

# orange sweep arrow
try:
    draw_curved_fat_arrow(ax,
        [(0.8,15.0),(3.0,17.5),(5.0,19.0),(7.0,17.5),(9.2,15.0)],
        color=C_ORANGE, width=1.2, z=2)
except ImportError:
    pass

# organs row
heart_shape(ax, 2.0, 13.5, sc=1.2, fc='#E74C3C', ec='#A93226')
ax.plot([2.0,2.9],[14.3,15.1], color='#2980B9', lw=3.5, zorder=6)
ax.plot([2.0,1.1],[14.3,15.1], color='#2980B9', lw=2.8, zorder=6)

kidney_shape(ax, 5.0, 13.4, sc=1.0, fc='#922B21', ec='#641E16')
kidney_shape(ax, 6.6, 13.4, sc=0.88, fc='#A93226', ec='#7B1C1C')

liver_shape(ax, 8.9, 13.5, sc=1.05, fc='#8B4513', ec='#5C2A00')

# bullet box
rbox(ax, 0.4, 4.8, 9.2, 7.0, 'white', ec='#FFCC80', lw=1.5, r=0.3, z=3)
for i, item in enumerate([
    '- Complete hearts, kidneys, &',
    '  constructed via 3D bioprinting',
    '  & Synthetic biological niches',
    '',
    '- Eliminating immune rejection',
]):
    ax.text(0.9, 11.5-i*1.3, item, ha='left', va='top',
            fontsize=10.5, color=C_DARK, linespacing=1.3, zorder=6)

footer(ax, 'Regeneration & Symbiosis', C_ORANGE)

# ══════════════════════════════════════════════════════════════════════════════
plt.savefig('/mnt/user-data/outputs/strategic_roadmap_figure.png',
    dpi=200, bbox_inches='tight', facecolor='white')
plt.savefig('/mnt/user-data/outputs/strategic_roadmap_figure.pdf',
    bbox_inches='tight', facecolor='white')
print("Done.")
plt.close()
