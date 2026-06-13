"""
Evolutionary Paradigm and Interdisciplinary Foundations of Artificial Organs
Three-panel figure (A, B, C) — v2 refined layout
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Circle, Arc
import matplotlib.patheffects as pe
import numpy as np

# ── palette ──────────────────────────────────────────────────────────────────
C_BG      = '#FFFFFF'
C_PA      = '#EAF4FB'   # panel A background
C_ARROW   = '#4472C4'
C_TEAL    = '#2E9EAD'
C_GREEN   = '#70AD47'
C_ORANGE  = '#ED7D31'
C_RED     = '#C00000'
C_DARK    = '#1F2D3D'
C_GRAY    = '#6E7F8D'
C_LGRAY   = '#B0BEC5'
C_BBIO    = '#DEEAF1'   # box biocompatible
C_BORG    = '#E2EFDA'   # box organ
C_BMFG    = '#FFF2CC'   # box manufacturing
C_BIMM    = '#FCE4EC'   # box immune
C_BGEAR1  = '#C6EFCE'   # gear green
C_BGEAR2  = '#DDD9C4'   # gear brown

fig = plt.figure(figsize=(22, 17))
fig.patch.set_facecolor(C_BG)

ax_a = fig.add_axes([0.01, 0.69, 0.98, 0.29])
ax_b = fig.add_axes([0.01, 0.37, 0.98, 0.30])
ax_c = fig.add_axes([0.01, 0.02, 0.98, 0.33])
for ax in (ax_a, ax_b, ax_c):
    ax.set_xlim(0, 20); ax.set_ylim(0, 10); ax.axis('off')

# ── helpers ──────────────────────────────────────────────────────────────────
def rbox(ax,x,y,w,h,fc,ec='#90A4AE',lw=1.5,r=0.25,alpha=1,zorder=2):
    ax.add_patch(FancyBboxPatch((x,y),w,h,
        boxstyle=f"round,pad=0,rounding_size={r}",
        fc=fc,ec=ec,lw=lw,alpha=alpha,zorder=zorder))

def harrow(ax,x1,x2,y,c=C_GRAY,lw=2,hw=0.18,hl=0.22,z=5):
    ax.annotate('',xy=(x2,y),xytext=(x1,y),
        arrowprops=dict(arrowstyle=f'->,head_width={hw},head_length={hl}',
        color=c,lw=lw),zorder=z)

def person(ax,cx,cy,sc=1,color='#78909C',z=4):
    ax.add_patch(Circle((cx,cy+.38*sc),.13*sc,fc=color,ec='none',zorder=z))
    ax.add_patch(FancyBboxPatch((cx-.1*sc,cy+.05*sc),.2*sc,.28*sc,
        boxstyle="round,pad=0.02",fc=color,ec='none',zorder=z))
    ax.plot([cx-.06*sc,cx-.11*sc],[cy+.05*sc,cy-.18*sc],color=color,lw=2*sc,zorder=z)
    ax.plot([cx+.06*sc,cx+.11*sc],[cy+.05*sc,cy-.18*sc],color=color,lw=2*sc,zorder=z)

def heart(ax,cx,cy,sc=1,fc='#E05050',ec='#A00000',z=4):
    t=np.linspace(0,2*np.pi,200)
    ax.fill(sc*16*np.sin(t)**3/24+cx,
            sc*(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t))/24+cy,
            fc=fc,ec=ec,lw=1.5,zorder=z)

def dna(ax,cx,cy,sc=1,c1='#4472C4',c2='#ED7D31',z=5):
    t=np.linspace(0,2*np.pi,80)
    ys=cy+sc*.55*(t/(2*np.pi)-.5)
    ax.plot(cx+sc*.18*np.cos(t),ys,color=c1,lw=2,zorder=z)
    ax.plot(cx-sc*.18*np.cos(t),ys,color=c2,lw=2,zorder=z)
    for i in range(6):
        fi=i/5; tt=fi*2*np.pi
        ax.plot([cx+sc*.18*np.cos(tt),cx-sc*.18*np.cos(tt)],
                [cy+sc*.55*(fi-.5),cy+sc*.55*(fi-.5)],
                color=C_LGRAY,lw=1.2,zorder=z)

def kidney(ax,cx,cy,sc=1,fc='#E57373',ec='#B71C1C',z=4):
    t=np.linspace(0,2*np.pi,200)
    rx=sc*(.38+.08*np.cos(2*t)-.06*np.cos(3*t))
    ry=sc*(.52+.05*np.sin(2*t))
    ax.fill(cx+rx*np.cos(t)-.06*sc*np.cos(t)**2,cy+ry*np.sin(t),fc=fc,ec=ec,lw=1.5,zorder=z)

def liver(ax,cx,cy,sc=1,fc='#EF9A9A',ec='#C62828',z=4):
    t=np.linspace(0,2*np.pi,200)
    ax.fill(cx+sc*(.52*np.cos(t)+.15*np.cos(2*t)+.06*np.cos(3*t)),
            cy+sc*(.28*np.sin(t)-.08*np.sin(2*t)),fc=fc,ec=ec,lw=1.5,zorder=z)

def brain(ax,cx,cy,sc=1,fc='#A5D6A7',ec='#388E3C',z=4):
    ax.add_patch(mpatches.Ellipse((cx-.2*sc,cy+.08*sc),.72*sc,.52*sc,fc=fc,ec=ec,lw=1.5,zorder=z))
    ax.add_patch(mpatches.Ellipse((cx+.2*sc,cy+.08*sc),.72*sc,.52*sc,fc=fc,ec=ec,lw=1.5,zorder=z))
    for dx,dy in [(-.22,.18),(0,.22),(.22,.18),(-.1,-.04),(.1,-.04)]:
        ax.plot([cx+dx*sc,cx+(dx+.07)*sc],[cy+dy*sc,cy+(dy+.12)*sc],
                color=ec,lw=1.3,zorder=z+1)
    ax.plot([cx,cx],[cy-.17*sc,cy-.28*sc],color=ec,lw=3*sc,zorder=z)

def gear(ax,cx,cy,ro=1,ri=.65,n=12,fc='#C6EFCE',ec='#5A8C40',lw=1.5,z=3):
    ang=np.linspace(0,2*np.pi,n*4,endpoint=False)
    pts=[(cx+(ro if i%4 in(1,2) else ri)*np.cos(a),
          cy+(ro if i%4 in(1,2) else ri)*np.sin(a)) for i,a in enumerate(ang)]
    ax.add_patch(plt.Polygon(pts,fc=fc,ec=ec,lw=lw,zorder=z))
    ax.add_patch(Circle((cx,cy),ri*.55,fc=C_BG,ec=ec,lw=lw,zorder=z+1))

def cell_sphere(ax,cx,cy,r=.28,fc='#5B9BD5',z=4):
    ax.add_patch(Circle((cx,cy),r,fc=fc,ec='#2E75B6',lw=1.5,zorder=z))
    for da in range(0,360,60):
        a=np.radians(da)
        ax.add_patch(Circle((cx+r*.55*np.cos(a),cy+r*.55*np.sin(a)),
            r*.22,fc='white',ec='#2E75B6',lw=.8,alpha=.5,zorder=z+1))

def microchip(ax,cx,cy,sc=1,z=5):
    rbox(ax,cx-.55*sc,cy-.4*sc,1.1*sc,.8*sc,'white',ec='#4472C4',lw=1.8,r=.1,zorder=z)
    for yi in [cy-.15*sc,cy+.15*sc]:
        ax.plot([cx-.4*sc,cx+.4*sc],[yi,yi],color=C_ORANGE,lw=2.5,zorder=z+1)
    for xi in [cx-.2*sc,cx,cx+.2*sc]:
        ax.plot([xi,xi],[cy-.3*sc,cy+.3*sc],color='#4472C4',lw=1.5,alpha=.5,zorder=z+1)

# ════════════════════════════════════════════════════════════════════════════
# PANEL A
# ════════════════════════════════════════════════════════════════════════════
rbox(ax_a,0.1,0.4,19.8,9.3,C_PA,ec='#B8D4EE',lw=1.5)
ax_a.text(0.35,9.6,'(A)',fontsize=14,fontweight='bold',color=C_DARK)

# Phase headers
phases=[
  (1.5,  'Global Organ\nShortage'),
  (5.5,  'Mechanical Substitution Phase'),
  (10.8, 'Biohybrid Organ Phase'),
  (16.1, 'Integration of Intelligence &\nRegeneration Phase'),
]
for xp,lb in phases:
    ax_a.text(xp,9.3,lb,ha='center',va='top',fontsize=9.5,fontweight='bold',
              color=C_DARK,linespacing=1.35,zorder=4)

# Big arrow
ax_a.annotate('',xy=(19.7,2.8),xytext=(0.3,2.8),
    arrowprops=dict(arrowstyle='->,head_width=0.6,head_length=0.55',
    color=C_ARROW,lw=6),zorder=3)
# Phase band labels
for xb,txt_,ec_ in [
    (1.4,'Paradigm Shift to be Improved','white'),
    (6.6,'Mechanical Substitution Phase','white'),
    (12.0,'Biohybrid Organ Phase','white'),
]:
    ax_a.text(xb,2.8,txt_,ha='center',va='center',fontsize=8.5,
              color='white',fontweight='bold',zorder=5)
# separators on arrow
for xv in [3.1,9.5,15.4]:
    ax_a.plot([xv,xv],[2.35,3.25],color='white',lw=2,zorder=4)

# ── icons row at y≈6 ────────────────────────────────────────────────────────
# 1. Patient waiting list
person(ax_a,.85,6.1,sc=.95,color=C_TEAL)
rbox(ax_a,1.15,5.7,.8,.9,'white',ec=C_LGRAY,r=.1,zorder=4)
for yi in [6.0,6.25,6.5]: ax_a.plot([1.25,1.85],[yi,yi],color=C_LGRAY,lw=1.2,zorder=5)
ax_a.plot([1.25,1.85],[6.5,6.5],color=C_TEAL,lw=2,zorder=5)
ax_a.text(1.35,5.1,'Patient waiting List',ha='center',fontsize=8,color=C_DARK)

harrow(ax_a,2.25,3.0,6.35)

# 2. Supply-demand gap
person(ax_a,3.3,6.1,sc=.85,color=C_TEAL)
person(ax_a,3.95,6.1,sc=.85,color=C_ORANGE)
ax_a.annotate('',xy=(3.65,5.85),xytext=(3.65,6.65),
    arrowprops=dict(arrowstyle='->,head_width=0.18,head_length=0.18',
    color=C_RED,lw=2.5),zorder=5)
ax_a.text(3.65,5.1,'Supply-demand gap',ha='center',fontsize=8,color=C_DARK)

harrow(ax_a,4.65,5.4,6.35)

# 3. Dialysis
dx,dy=6.0,6.4
rbox(ax_a,dx-.48,dy-.65,.96,1.3,'#E3F2FD',ec='#90CAF9',r=.12,zorder=4)
for yi in [dy-.3,dy+.0,dy+.3]: ax_a.plot([dx-.3,dx+.3],[yi,yi],color='#90CAF9',lw=1.5,zorder=5)
ax_a.add_patch(Circle((dx,dy+.52),.12,fc='#90CAF9',ec='#5B9BD5',lw=1.5,zorder=5))
ax_a.text(6.0,5.1,'Dialysis',ha='center',fontsize=8,color=C_DARK)

harrow(ax_a,6.8,7.5,6.35)

# 4. Early artificial heart
heart(ax_a,8.0,6.3,sc=.85)
ax_a.text(8.0,5.1,'Early artificial heart',ha='center',fontsize=8,color=C_DARK)

harrow(ax_a,8.85,9.55,6.35)

# 5. Tissue engineering (well plate)
tx,ty=10.3,6.4
rbox(ax_a,tx-.6,ty-.35,1.2,.7,'#FFF9C4',ec='#F9A825',r=.1,zorder=4)
for row in range(2):
    for col in range(4):
        ax_a.add_patch(Circle((tx-.38+col*.25,ty-.06+row*.22),.08,
            fc='#EF9A9A',ec='#C62828',lw=.8,zorder=5))
ax_a.text(10.3,5.1,'Tissue engineering',ha='center',fontsize=8,color=C_DARK)

harrow(ax_a,11.15,11.9,6.35)

# 6. 3D bioprinting
bx,by=12.6,6.4
rbox(ax_a,bx-.48,by-.58,.96,1.2,'#F3E5F5',ec='#AB47BC',r=.1,zorder=4)
ax_a.plot([bx,bx],[by+.42,by+.62],color='#7B1FA2',lw=3,zorder=5)
ax_a.add_patch(plt.Polygon([[bx-.07,by+.42],[bx+.07,by+.42],[bx+.04,by+.28],[bx-.04,by+.28]],
    fc='#AB47BC',ec='none',zorder=5))
for i in range(4):
    rbox(ax_a,bx-.28,by-.5+i*.13,.56,.09,'#CE93D8',ec='#7B1FA2',lw=.7,r=.02,zorder=6)
ax_a.text(12.6,5.1,'3D bioprinting',ha='center',fontsize=8,color=C_DARK)

harrow(ax_a,13.45,14.2,6.35)

# 7. Gene editing
dna(ax_a,15.0,6.35,sc=1.0,c1='#4472C4',c2='#70AD47')
ax_a.text(15.0,5.1,'Gene editing',ha='center',fontsize=8,color=C_DARK)

harrow(ax_a,15.8,16.55,6.35)

# 8. Smart materials
cell_sphere(ax_a,17.3,6.35,r=.58,fc='#B2EBF2')
ax_a.text(17.3,5.1,'Smart materials',ha='center',fontsize=8,color=C_DARK)

# ════════════════════════════════════════════════════════════════════════════
# PANEL B
# ════════════════════════════════════════════════════════════════════════════
ax_b.text(10,9.65,'Four Core Technological Foundations',
    ha='center',va='top',fontsize=13,fontweight='bold',color=C_DARK)
ax_b.text(0.35,9.65,'(B)',fontsize=14,fontweight='bold',color=C_DARK)

boxes=[
  (0.15, 0.4, 4.65, 9.0, C_BBIO, '#64B5F6', 'Biocompatible\nMaterials'),
  (5.05, 0.4, 4.65, 9.0, C_BORG, '#81C784', 'Organ Functional\nBionics'),
  (9.95, 0.4, 4.65, 9.0, C_BMFG, '#FFD54F', 'Advanced\nManufacturing'),
  (14.85,0.4, 5.0,  9.0, C_BIMM, '#F48FB1', 'Immune Compatibility\nDesign'),
]
for bx,by,bw,bh,bfc,bec,bttl in boxes:
    rbox(ax_b,bx,by,bw,bh,bfc,ec=bec,lw=2,r=.35,zorder=2)
    ax_b.text(bx+bw/2,by+bh-.15,bttl,ha='center',va='top',fontsize=10.5,
              fontweight='bold',color=C_DARK,linespacing=1.35,zorder=4)

# BOX1: Biocompatible Materials
tc=1.35
ax_b.add_patch(mpatches.Ellipse((tc,7.1),.5,.18,fc='#B0BEC5',ec=C_GRAY,lw=1.5,zorder=4))
rbox(ax_b,tc-.25,6.3,.5,.82,'#CFD8DC',ec=C_GRAY,lw=1.5,r=.05,zorder=3)
ax_b.add_patch(mpatches.Ellipse((tc,6.3),.5,.18,fc='#90A4AE',ec=C_GRAY,lw=1.5,zorder=4))
ax_b.text(tc,6.65,'Tia',ha='center',va='center',fontsize=9,fontweight='bold',color=C_DARK,zorder=5)
cell_sphere(ax_b,2.55,6.7,r=.5,fc='#B3E5FC')
ax_b.text(2.55,7.4,'nano-coating',ha='center',fontsize=7.5,color=C_DARK)
# vascular graft
for i,yi in enumerate(np.linspace(5.3,4.5,4)):
    ax_b.add_patch(mpatches.Ellipse((2.4,yi),.75,.2,fc='#FFCDD2',ec='#E57373',lw=1.2,zorder=4+i))
ax_b.text(2.4,4.1,'Vascular grafts',ha='center',fontsize=9,color=C_DARK,fontweight='bold')
ax_b.text(2.4,3.2,'Titanium alloys with\nnano-coatings (likes\npolydopamine)',
    ha='center',fontsize=8.5,color='#455A64',linespacing=1.35)

# BOX2: Organ Functional Bionics
mc=6.6; mcy=7.0
rbox(ax_b,mc-.75,mcy-.6,1.5,1.2,'white',ec='#4472C4',lw=2,r=.1,zorder=4)
for yi in [mcy-.25,mcy+.1,mcy+.45]:
    ax_b.plot([mc-.6,mc+.6],[yi,yi],color='#4472C4',lw=2.5,zorder=5)
    ax_b.add_patch(Circle((mc-.6,yi),.05,fc='#4472C4',ec='none',zorder=6))
    ax_b.add_patch(Circle((mc+.6,yi),.05,fc='#4472C4',ec='none',zorder=6))
for xi in [mc-.25,mc+.25]:
    ax_b.plot([xi,xi],[mcy-.5,mcy+.5],color='#90CAF9',lw=1.5,zorder=5)
ax_b.text(mc,mcy-1.0,'Microfluidic\norgan-on-a-chip',ha='center',fontsize=9,color=C_DARK,fontweight='bold',linespacing=1.3)
harrow(ax_b,7.6,8.3,6.9,hw=.15,hl=.2)
liver(ax_b,9.0,6.8,sc=.9,fc='#E57373',ec='#B71C1C')
ax_b.text(9.0,5.7,'Liver chip',ha='center',fontsize=9,color=C_DARK,fontweight='bold')
ax_b.text(7.4,2.8,'Multiscale physiological\nmodeling & simulation',ha='center',fontsize=8.5,color='#455A64',linespacing=1.35)

# BOX3: Advanced Manufacturing
px,py=11.5,7.2
rbox(ax_b,px-.6,py-.8,1.2,1.6,'#FFF3E0',ec='#FF8F00',r=.12,zorder=4)
ax_b.plot([px,px],[py+.58,py+.78],color='#E65100',lw=3,zorder=5)
ax_b.add_patch(plt.Polygon([[px-.08,py+.58],[px+.08,py+.58],[px+.05,py+.38],[px-.05,py+.38]],
    fc='#FF8F00',ec='none',zorder=5))
ax_b.text(px+.42,py+.72,'bioink',fontsize=7.5,color='#E65100',zorder=5)
ax_b.annotate('',xy=(px+.1,py+.6),xytext=(px+.5,py+.7),
    arrowprops=dict(arrowstyle='->',color='#E65100',lw=1),zorder=5)
for i in range(5):
    rbox(ax_b,px-.42,py-.72+i*.14,.84,.1,'#FFCC80',ec='#E65100',lw=.8,r=.03,zorder=5)
ax_b.text(px,py-1.0,'3D bioprinting',ha='center',fontsize=9,color=C_DARK,fontweight='bold')
# cells
harrow(ax_b,12.3,13.0,6.8,hw=.15,hl=.2)
for label,color,cy_ in [('3D↑ cells','#4472C4',7.5),('iPSCk','#70AD47',6.5)]:
    ax_b.add_patch(Circle((13.5,cy_),.28,fc=color,ec='white',lw=1.5,zorder=5))
    ax_b.text(13.9,cy_,label,va='center',fontsize=8,color=C_DARK,zorder=5)
for ytgt in [7.5,6.5]:
    ax_b.annotate('',xy=(13.22,ytgt),xytext=(13.0,6.8),
        arrowprops=dict(arrowstyle='->',color=C_GRAY,lw=1.5),zorder=5)
ax_b.text(12.4,5.5,'iPSCs differentiated\ninto seed cells',fontsize=8,color=C_DARK,linespacing=1.3)

# BOX4: Immune Compatibility Design
# CRISPR schematic
cx4,cy4=16.5,7.2
t=np.linspace(0,4*np.pi,100)
ax_b.plot(cx4-.55+t/30,cy4+.3*np.sin(t)*.4,color='#4472C4',lw=2,zorder=5)
ax_b.plot(cx4-.55+t/30,cy4-.3*np.sin(t)*.4,color=C_ORANGE,lw=2,zorder=5)
rbox(ax_b,cx4-.25,cy4-.75,.9,.55,'#FFCDD2',ec='#EF9A9A',r=.12,zorder=5)
ax_b.text(cx4+.2,cy4-.48,'CRISPR-\nCas9',ha='center',fontsize=7.5,
    color=C_DARK,linespacing=1.2,fontweight='bold',zorder=6)
ax_b.text(cx4+.1,cy4-1.1,'CRISPR-Cas9',ha='center',fontsize=9,color=C_DARK,fontweight='bold')
harrow(ax_b,17.65,18.3,7.0,hw=.15,hl=.2)
# GGTA1 gene
gx,gy=18.9,6.9
dna(ax_b,gx,gy,sc=.75,c1='#4472C4',c2=C_ORANGE)
ax_b.text(gx,gy+.72,'GGTA1',ha='center',fontsize=8,fontweight='bold',color='#880000',zorder=6)
ax_b.text(gx,gy-.95,'Gene knockout\nstrategies',ha='center',fontsize=9,color=C_DARK,fontweight='bold',linespacing=1.3)
ax_b.text(17.35,2.8,'Xenotransplantation &\npig-to-human tolerance',ha='center',fontsize=8.5,color='#455A64',linespacing=1.35)

# ════════════════════════════════════════════════════════════════════════════
# PANEL C
# ════════════════════════════════════════════════════════════════════════════
ax_c.text(10,9.7,'Interdisciplinary Integration Breakthroughs',
    ha='center',va='top',fontsize=13,fontweight='bold',color=C_DARK)
ax_c.text(0.35,9.7,'(C)',fontsize=14,fontweight='bold',color=C_DARK)

# dividers
for xd in [5.0,10.0,15.0]:
    ax_c.plot([xd,xd],[.5,9.4],color=C_LGRAY,lw=.8,ls='--',alpha=.6,zorder=1)

# 1. Biology & Materials Science Synergy
ax_c.text(2.5,9.35,'Biology & Materials\nScience Synergy',
    ha='center',va='top',fontsize=10,fontweight='bold',color=C_DARK,linespacing=1.3)
gear(ax_c,2.3,5.2,ro=2.35,ri=1.55,n=16,fc='#D4E8D4',ec='#7CB87C',lw=1.5,z=2)
# scaffold grid inside
for i in range(4):
    for j in range(4):
        xi=1.85+i*.3; yi=4.8+j*.3
        ax_c.add_patch(FancyBboxPatch((xi-.12,yi-.12),.24,.24,
            boxstyle="round,pad=0.02",fc='#B2DFDB',ec='#4DB6AC',lw=1,alpha=.85,zorder=5))
ax_c.text(2.3,4.3,'Biomimetic\nscaffolds',ha='center',fontsize=9,color=C_DARK,linespacing=1.3)
# small gear
gear(ax_c,4.05,3.9,ro=.92,ri=.6,n=10,fc=C_BGEAR2,ec='#8D6E63',lw=1.2,z=3)

# 2. AI-Driven Design
ax_c.text(7.5,9.35,'AI-Driven Design',
    ha='center',va='top',fontsize=10,fontweight='bold',color=C_DARK)
gear(ax_c,7.1,5.3,ro=2.15,ri=1.4,n=14,fc='#E8F5E9',ec='#66BB6A',lw=1.5,z=2)
brain(ax_c,6.8,5.65,sc=1.0,fc='#A5D6A7',ec='#388E3C')
# thermometer
thx,thy=8.25,5.2
ax_c.add_patch(FancyBboxPatch((thx-.12,thy-.4),.24,.9,boxstyle="round,pad=0.04",
    fc='#FFCDD2',ec='#E57373',lw=1.5,zorder=5))
ax_c.add_patch(Circle((thx,thy-.4),.18,fc='#E53935',ec='#B71C1C',lw=1.5,zorder=6))
ax_c.plot([thx,thx],[thy-.4,thy+.28],color='#E53935',lw=5,zorder=6)
ax_c.text(7.2,3.3,'Reinforcement learning\nfor glycemic control',
    ha='center',fontsize=9,color=C_DARK,linespacing=1.3)

# 3. Xenotransplantation & Gene Editing
ax_c.text(12.5,9.35,'Xenotransplantation\n& Gene Editing',
    ha='center',va='top',fontsize=10,fontweight='bold',color=C_DARK,linespacing=1.3)
kidney(ax_c,11.5,5.8,sc=1.05,fc='#EF9A9A',ec='#C62828')
harrow(ax_c,12.6,13.5,5.8,lw=2.5,hw=.22,hl=.3)
kidney(ax_c,14.0,5.8,sc=.85,fc='#FFAB91',ec='#E64A19')
dna(ax_c,12.9,7.2,sc=.85,c1='#4472C4',c2=C_GREEN)
ax_c.text(12.7,3.3,'eGenesis pig\nkidney',ha='center',fontsize=9,color=C_DARK,linespacing=1.3)

# 4. Organ-on-a-Chip & Organoid Fusion
ax_c.text(17.5,9.35,'Organ-on-a-Chip\n& Organoid Fusion',
    ha='center',va='top',fontsize=10,fontweight='bold',color=C_DARK,linespacing=1.3)
gear(ax_c,17.1,5.3,ro=2.1,ri=1.38,n=14,fc='#E3F2FD',ec='#5B9BD5',lw=1.5,z=2)
microchip(ax_c,16.8,5.5,sc=.9,z=5)
# organoid hexagon
hcx,hcy=18.35,5.05
hex_pts=[(hcx+.62*np.cos(np.radians(60*i+30)),hcy+.62*np.sin(np.radians(60*i+30))) for i in range(6)]
ax_c.add_patch(plt.Polygon(hex_pts,fc='#FFECB3',ec='#FF8F00',lw=2,zorder=5))
ax_c.add_patch(mpatches.Ellipse((hcx,hcy),.72,.6,fc='#FFE082',ec='#FFA000',lw=1.5,zorder=6))
ax_c.text(17.4,3.3,'Multiscale integration\n& tissue modeling',ha='center',fontsize=9,color=C_DARK,linespacing=1.3)

# ── save ─────────────────────────────────────────────────────────────────────
plt.savefig('/mnt/user-data/outputs/bio_paradigm_figure.png',
    dpi=200,bbox_inches='tight',facecolor='white')
plt.savefig('/mnt/user-data/outputs/bio_paradigm_figure.pdf',
    bbox_inches='tight',facecolor='white')
print("Done.")
plt.close()
