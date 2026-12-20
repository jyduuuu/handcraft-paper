"""Pinned support routines for the Figure 3C closeout.
Derived locally from v2 source readers and drawing primitives; contains no rendering entry point.
The old draft script is not imported or executed at build time.
"""
from pathlib import Path
import csv, json, hashlib, re, math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties, fontManager
from matplotlib.patches import Circle, Rectangle, RegularPolygon, Polygon, FancyArrowPatch
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
BASE=ROOT/'06_manuscript/figure_exploration_2026-11-26_external/research_layers_v1'
ATLAS=BASE/'evidence_atlas_v1'
STYLE=Path(__file__).resolve().parent/'inputs/shared_style.json'
C=json.loads(STYLE.read_text())
for k in ['font_regular_path','font_bold_path']: fontManager.addfont(C[k])
FP=FontProperties(fname=C['font_regular_path']); FB=FontProperties(fname=C['font_bold_path'])
plt.rcParams.update({'font.family':FP.get_name(),'pdf.fonttype':42,'ps.fonttype':42,'svg.fonttype':'none','axes.unicode_minus':False})
def tsv(p): return list(csv.DictReader(p.open(),delimiter='\t'))
grid=tsv(ATLAS/'data/ATLAS_REVIEWED_GRID_V1.tsv')
display=json.loads((ATLAS/'data/ATLAS_DISPLAY_CELLS_V1.json').read_text())
display_lookup={(r['record_id'],r['target_id']):r for r in display}
prov=tsv(BASE/'round2_source_first_v1/ROUND2_PROVENANCE_AUDIT_RESTRICTED.tsv')
pack=tsv(BASE/'round2_source_first_v1/ROUND2_MASKED_SOURCE_PACKET_V1.tsv')
meta={r['pilot_record_id']:r for r in prov}; packet={r['pilot_record_id']:r for r in pack}
lookup={(r['record_id'],r['target_id']):r for r in grid}
selected=['R01','R04','R05','R09','R14','R15']
targets=['T03','T06','T07','T09','T10']
main=[]; textlog=[]; figtag=''
def norm(s):return re.sub(r'\s+',' ',s).strip()
for rid in selected:
 for tid in targets:
  r=dict(lookup[(rid,tid)])
  r.update(paper_id=meta[rid]['record_id_restricted'],pilot_record_id=rid)
  q=r['quote_text']
  quotes=json.loads(q) if q.startswith('[') else ([q] if q else [])
  r['quote_checks']=[norm(q) in norm(packet[rid]['source_excerpt_for_coding']) for q in quotes]
  # Includes the original source wording and pilot codes; no semantic recoding.
  main.append(r)
quote='BaF3 cells were tested to confirm their dependence on IL-3.'
assert quote in packet['R15']['source_excerpt_for_coding']
assert all(all(r['quote_checks']) for r in main)
def setup(w,h):
 f=plt.figure(figsize=(w/25.4,h/25.4),facecolor='white');a=f.add_axes([0,0,1,1]);a.set_xlim(0,w);a.set_ylim(h,0);a.axis('off');return f,a
def text(a,x,y,s,size=7.5,bold=False,color='ink',ha='left',va='center',rotation=0):
 color=C.get(color,color)
 artist=a.text(x,y,s,fontsize=size,fontproperties=FB if bold else FP,color=color,ha=ha,va=va,rotation=rotation,linespacing=1.3)
 textlog.append((figtag,artist,s))
 return artist
def line(a,x1,y1,x2,y2,color='plum',lw=.65,alpha=1):
 a.plot([x1,x2],[y1,y2],color=C.get(color,color),lw=lw,alpha=alpha,solid_capstyle='butt',zorder=0)
def arrow(a,x1,y1,x2,y2): a.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle='->',mutation_scale=6,linewidth=.65,color=C['plum']))
def shape(a,x,y,scope,r=2.05,fill=True):
 fc=C['rose'] if fill else 'white';ec=C['plum']
 kw=dict(facecolor=fc,edgecolor=ec,linewidth=.85,zorder=2)
 if scope=='named_cell_line':p=Circle((x,y),r,**kw)
 elif scope=='group_or_panel':p=Rectangle((x-r,y-r),2*r,2*r,**{**kw,'facecolor':'white'})
 elif scope=='construct_or_derivative':p=RegularPolygon((x,y),4,radius=r*1.24,orientation=0,**kw)
 elif scope=='sample_or_preparation':p=RegularPolygon((x,y),3,radius=r*1.24,orientation=math.pi,**kw)
 elif scope=='test_or_assay':p=RegularPolygon((x,y),5,radius=r*1.16,orientation=math.pi,**{**kw,'facecolor':'white'})
 elif scope=='mixed_scope':p=RegularPolygon((x,y),6,radius=r*1.1,orientation=math.pi/2,**kw)
 else:return False
 a.add_patch(p)
 if scope=='mixed_scope':a.plot([x-.5,x+.5],[y+1.1,y-1.1],color=C['plum'],lw=.85,zorder=3)
 return True
def mark(a,x,y,r,radius=2.05):
 status=r['observation_status'];scope=display_lookup.get((r.get('record_id'),r.get('target_id')),{}).get('display_scope',r['scope_level']);state=r['result_reporting_state']
 if status=='no_claim_located_in_reviewed_scope':line(a,x-1,y,x+1,y,color='muted',lw=1,alpha=.45);return
 if status=='explicitly_not_performed':
  line(a,x-1.35,y-1.35,x+1.35,y+1.35,color='rose_dark',lw=1.25);line(a,x-1.35,y+1.35,x+1.35,y-1.35,color='rose_dark',lw=1.25);return
 present=shape(a,x,y,scope,r=radius,fill=status!='ambiguous')
 if not present:text(a,x,y,'?',size=9,bold=True,color='gold',ha='center')
 if present and status=='ambiguous':text(a,x+radius+.9,y-radius-.1,'?',size=7.5,bold=True,color='gold',ha='center')
 if r['target_id'] in ['T07','T08','T09','T10','T11']:
  letter={'method_only':'M','method_unspecified':'M','purpose_only':'P','result_stated':'R'}.get(state,'')
  if letter:text(a,x,y+.05,letter,size=7.5,ha='center')
def export(f,name,w,h):
 f.canvas.draw();renderer=f.canvas.get_renderer();bounds=f.bbox
 checks=[]
 for tag,artist,s in textlog:
  if tag!=name:continue
  bb=artist.get_window_extent(renderer=renderer)
  if bb.x0<-.1 or bb.y0<-.1 or bb.x1>bounds.width+.1 or bb.y1>bounds.height+.1:checks.append(s)
 assert not checks,checks
 for ext in ['svg','pdf','png']:f.savefig(OUT/f'{name}.{ext}',dpi=260,facecolor='white')
 plt.close(f)
 return {'file':name,'native_mm':[w,h],'min_font_pt':7.5,'text_bounds_check':'passed','text_count':sum(tag==name for tag,_,_ in textlog)}
