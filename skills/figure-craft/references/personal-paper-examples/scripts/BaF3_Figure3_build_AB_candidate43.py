#!/usr/bin/env python3
"""Render isolated Figure 3 A/B panels from the pinned local input snapshot.
The candidate directory is the only write target. Figures remain unadopted until author review.
"""
from pathlib import Path
from collections import Counter
import hashlib, json, datetime, subprocess, re
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, ConnectionPatch, Circle
from scipy.cluster.hierarchy import dendrogram

OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[2]
INP=OUT/'inputs'
A_HEIGHT_MM=112.0
W,H=180.0,263.0
EXPORT_H=239.18  # recomputed from the final content edge below; fixed drawing coordinates
YSHIFT=0.0
STYLE=json.loads((INP/'shared_style.json').read_text())
for k in ['font_regular_path','font_bold_path']:
    fm.fontManager.addfont(STYLE[k])
REG=fm.FontProperties(fname=STYLE['font_regular_path'])
BOLD=fm.FontProperties(fname=STYLE['font_bold_path'])
INK=STYLE['ink']; MUTED=STYLE['muted']; PLUM=STYLE['plum']; ROSE=STYLE['rose']; DARK=STYLE['rose_dark']
GOLD=STYLE['gold']; BLUE=STYLE['blue']; LIGHT=STYLE['light']; WHITE='#FFFFFF'; GRID='#E7E2E8'
TREE_GREY='#73767D'
COUNT_SECONDARY='#73767D'
plt.rcParams.update({'font.family':'BentonSans','font.size':7.5,'pdf.fonttype':42,
                     'ps.fonttype':42,'svg.fonttype':'none','axes.unicode_minus':False,
                     'figure.facecolor':'white','savefig.facecolor':'white',
                     'svg.hashsalt':'figure3-ab-coherent-academic-copy-v1'})
fig=plt.figure(figsize=(W/25.4,H/25.4),dpi=350)
base=fig.add_axes([0,0,1,1]); base.set_xlim(0,W); base.set_ylim(H,0); base.axis('off')

def txt(x,y,s,size=7.5,color=INK,bold=False,ha='left',va='center',**kw):
    return base.text(x,y+YSHIFT,str(s),fontsize=size,fontproperties=BOLD if bold else REG,color=color,
                     ha=ha,va=va,clip_on=False,**kw)
def ln(x1,y1,x2,y2,color=GRID,lw=.5,**kw):
    return base.plot([x1,x2],[y1+YSHIFT,y2+YSHIFT],color=color,lw=lw,**kw)
def rect(x,y,w,h,fc='none',ec='none',lw=.45,**kw):
    p=Rectangle((x,y+YSHIFT),w,h,facecolor=fc,edgecolor=ec,lw=lw,**kw); base.add_patch(p); return p
KEY_ICONS=[]
def layered_key(x,cy,col):
    # Restore the layered version; reduce only the front side by 0.10mm (about5%).
    front=1.95; back=1.48; dx=.82; rise=.42
    rect(x+dx,cy-front/2-rise,back,back,WHITE,col,.42)
    rect(x,cy-front/2,front,front,col,WHITE,.28)
    KEY_ICONS.append({'x_mm':x,'centre_y_mm':cy+YSHIFT,'front_side_mm':front,
                      'rear_side_mm':back,'rear_offset_x_mm':dx,'rear_rise_mm':rise,
                      'panel':'B' if YSHIFT else 'A',
                      'bbox_mm':[x,cy+YSHIFT-front/2-rise,x+dx+back,cy+YSHIFT+front/2]})

def panel(letter,title,y,letter_color='#302B32'):
    txt(3,y,letter,10.5,letter_color,True)
    txt(10.5,y,title,10.0,INK,True)
def axes(x,y,w,h):
    return fig.add_axes([x/W,1-(y+h)/H,w/W,h/H])
def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def rel(path):
    try:return str(Path(path).resolve().relative_to(ROOT))
    except Exception:return str(Path(path).resolve())

# ----------------------------- Pinned inputs -----------------------------
A_POINTS=INP/'A/display_points.tsv'; A_QA=INP/'A/search_breadth_qa.json'
B_CELLS=INP/'B/oncoprint_cells.tsv'; B_ORDER=INP/'B/oncoprint_order.tsv'
B_PROFILES=INP/'B/profile_ring_data.tsv'; B_LINK=INP/'B/hierarchy_linkage.tsv'
B_MARGINS_PIN=INP/'B/panel_b_margins.tsv'; B_TRACKS_PIN=INP/'B/panel_b_tracks.tsv'
C_PROFILES=INP/'C/mycoplasma_profiles.tsv'; C_ASSERTIONS=INP/'C/tuple_assertions_with_provenance.tsv'
C_MEMBERS=INP/'C/tuple_record_membership.tsv'; C_VERIFY=INP/'C/source_file_verification.tsv'
STYLE_PATH=INP/'shared_style.json'
INPUTS=[A_POINTS,A_QA,B_CELLS,B_ORDER,B_PROFILES,B_LINK,B_MARGINS_PIN,B_TRACKS_PIN,
        INP/'B/hierarchy_matrix_long.tsv',INP/'B/hierarchy_feature_spec.tsv',
        C_PROFILES,C_ASSERTIONS,C_MEMBERS,C_VERIFY,STYLE_PATH]
assert all(p.exists() for p in INPUTS)
FONT_REG=Path(STYLE['font_regular_path']); FONT_BOLD=Path(STYLE['font_bold_path'])
assert FONT_REG.exists() and FONT_BOLD.exists()

# ---------------- Panel A: archive/search-space context ------------------
d=pd.read_csv(A_POINTS,sep='\t').fillna({'b65_record_ids':''})
mapqa=json.loads(A_QA.read_text()); counts=mapqa['counts']
member_rows=int(counts['source_membership_rows']); union_ids=int(counts['saved_union_ids'])
positioned=int(counts['positioned_union_ids']); unpositioned=int(counts['without_coordinates'])
assert (member_rows,union_ids,positioned,unpositioned)==(16690,13147,12883,264)
assert len(d)==positioned and d.union_id.nunique()==positioned and int(d.b65_strict.sum())==63
assert (counts['B65_records_denominator'],counts['targeted_records_denominator'],counts['source_context_records_denominator'])==(65,1103,173)
locators={}
for rid in ['P008','P024']:
    hit=d[d.b65_record_ids.astype(str).str.split(';').apply(lambda xs:rid in xs)]
    assert len(hit)==1, (rid,len(hit))
    locators[rid]=hit.iloc[0]
p8,p24=locators['P008'],locators['P024']
center_x=(float(p8.x)+float(p24.x))/2; center_y=(float(p8.y)+float(p24.y))/2
half=1.5; bounds=(center_x-half,center_x+half,center_y-half,center_y+half)
sub=d[d.x.between(bounds[0],bounds[1])&d.y.between(bounds[2],bounds[3])]
assert (len(sub),int(sub.b65_strict.sum()))==(1116,7)
panel('A','Literature retrieval and source statements',5.7,letter_color='#302B32')
# Map title-only fitting and locator semantics are defined in the caption.
# Main map remains in the original coordinate system, enlarged at equal aspect.
map_ax=axes(0.0,11.0,164.0,100.0)
lims=(float(d.x.min()-.6),float(d.x.max()+.6),float(d.y.min()-.6),float(d.y.max()+.6))
# Audited record classes are an independent categorical overlay, not clusters.
map_features=pd.read_csv(INP/'B/hierarchy_feature_spec.tsv',sep='\t',dtype=str).fillna('').set_index('record_id')
class_lookup=map_features.external_evidence_category.to_dict()
map_records=[]
for row in d.itertuples():
    if not bool(row.b65_strict): continue
    for rid in str(row.b65_record_ids).split(';'):
        assert rid in class_lookup
        map_records.append({'record_id':rid,'union_id':row.union_id,'x':row.x,'y':row.y,'record_class':class_lookup[rid]})
map_records=pd.DataFrame(map_records)
assert len(map_records)==63 and map_records.record_id.nunique()==63
mapped_classes=map_records.record_class.value_counts().to_dict()
map_records.to_csv(OUT/'MAP_RECORD_CLASS_OVERLAY.tsv',sep='\t',index=False)
CLOUD='#D3D5D8'; TARGET='#AAAEB5'; REVIEW='#7F8B95'; EDGE='#72747C'
def draw_points(ax,df,mult=1.,local=False):
    ax.scatter(df.x,df.y,s=(4.1 if local else 1.0)*mult,c=CLOUD,alpha=.70,lw=0,rasterized=True,zorder=1)
    for field,col,size,z in [('targeted_strict',TARGET,6.6 if local else 1.5,2),('review_strict',REVIEW,10.0 if local else 2.5,3)]:
        q=df[df[field].astype(bool)]
        ax.scatter(q.x,q.y,s=size*mult,c=col,alpha=.86,lw=0,rasterized=True,zorder=z)
    rr=map_records[map_records.union_id.isin(df.union_id)]
    ordinary=rr[rr.record_class=='supplier_statement']
    ax.scatter(ordinary.x,ordinary.y,s=(17.0 if local else 5.0)*mult,facecolors=ROSE,
               edgecolors=WHITE,lw=.24,alpha=.97,zorder=5,rasterized=True)
    conflict=rr[rr.record_class=='direct_identifier_conflict']
    ax.scatter(conflict.x,conflict.y,s=(25.0 if local else 8.5)*mult,facecolors=DARK,
               edgecolors=INK,lw=.35,alpha=1.,zorder=7,rasterized=True)
    if not local:
        ax.scatter(conflict.x,conflict.y,s=24.0*mult,facecolors='none',edgecolors=DARK,lw=.55,alpha=.9,zorder=8)
    ambiguous=rr[rr.record_class=='semantic_ambiguity']
    ax.scatter(ambiguous.x,ambiguous.y,s=(29.0 if local else 11.5)*mult,c=GOLD,marker='^',
               edgecolors=WHITE,lw=.35,zorder=7,rasterized=True)
    excluded=rr[rr.record_class.str.startswith('excluded_')]
    ax.scatter(excluded.x,excluded.y,s=(25.0 if local else 13.0)*mult,c=INK,marker='x',
               lw=.7,zorder=7,rasterized=True)
draw_points(map_ax,d,1.35)
map_ax.set(xlim=lims[:2],ylim=lims[2:]); map_ax.set_aspect('equal'); map_ax.axis('off')
map_ax.add_patch(Rectangle((bounds[0],bounds[2]),3.,3.,fill=False,ec=EDGE,lw=.65,
                           linestyle=(0,(3,2)),zorder=8))
# Local coordinates remain unchanged; arrowheads point from source labels to record locators.
txt(142.0,13.0,'Source-statement contrast',7.3,INK,True)
inset_ax=axes(142.0,17.0,35.0,35.0)
draw_points(inset_ax,sub,local=True)
inset_ax.set(xlim=bounds[:2],ylim=bounds[2:]); inset_ax.set_aspect('equal'); inset_ax.axis('off')
inset_label_artists=[]
for rid,row,xytext,ha,desc in [
    ('P008',p8,(11.43,-1.82),'left','Ba/F3 with HB-283'),
    ('P024',p24,(12.5,.34),'right','Group-level ATCC claim')]:
    if rid=='P008':
        inset_ax.add_patch(Circle((row.x,row.y),.135,fill=False,ec=DARK,lw=.75,linestyle=(0,(2,1.5)),zorder=8))
    else:
        inset_ax.scatter([row.x],[row.y],s=40,facecolors='none',edgecolors=INK,lw=.55,zorder=8)
    label_artist=inset_ax.annotate(rid,(row.x,row.y),xytext=xytext,ha=ha,fontsize=7.4,
        fontproperties=BOLD,color=INK,arrowprops={'arrowstyle':'-|>','lw':.55,'color':INK,'shrinkA':3,'shrinkB':5,'mutation_scale':5},
        bbox={'facecolor':'white','edgecolor':'none','pad':.12},zorder=10)
    description_artist=inset_ax.text(xytext[0],xytext[1]-.225,desc,ha=ha,fontsize=6.2,fontproperties=REG,color=INK,
        bbox={'facecolor':'white','edgecolor':'none','pad':.12},zorder=10)
    inset_label_artists.extend([(rid+'_ID',label_artist),(rid+'_description',description_artist)])
# Frame and connectors follow the actual equal-aspect inset boundary, not its allocation box.
inset_ax.add_patch(Rectangle((0,0),1,1,transform=inset_ax.transAxes,fill=False,
                              ec=EDGE,lw=.55,zorder=10,clip_on=False))
zoom_leaders=[]
for xy_map,xy_inset in [((bounds[1],bounds[3]),(0,1)),((bounds[1],bounds[2]),(0,0))]:
    artist=ConnectionPatch(xyA=xy_map,coordsA=map_ax.transData,
        xyB=xy_inset,coordsB=inset_ax.transAxes,color=EDGE,lw=.55,alpha=.78,
        linestyle=(0,(3,2)),zorder=5,clip_on=False)
    fig.add_artist(artist); zoom_leaders.append(artist)
# The small ledger separates archival extent from scientific screening operations.
# Values are recomputed from the pinned record-level census, not interpreted as a funnel.
audit=pd.read_csv(INP/'audit/TARGETED_1103_RECORD_AUDIT.tsv',sep='\t',dtype=str).fillna('')
audit_counts={stage:int(audit.loc[audit.stage==stage,'candidate_id'].nunique()) for stage in ['L0','L1','L2','L3']}
assert audit_counts=={'L0':1103,'L1':793,'L2':94,'L3':94}
review_members=pd.read_csv(INP/'audit/SOURCE_CONTEXT_REVIEW_173_MEMBERS.tsv',sep='\t',dtype=str).fillna('')
audit_counts['context_reviewed']=int(review_members.review_object_id.nunique())
assert audit_counts['context_reviewed']==173
assert audit.loc[audit.stage=='L3','legacy_verdict'].ne('').all()
INPUTS.extend(sorted((INP/'audit').glob('*')))
assert all(p.exists() for p in INPUTS)

# Counts are a compact explanatory overlay, not a separate boxed dashboard.
# The archive extent and focused coding register are distinct products.
A_MUTED='#73767D'
# Column headings share the same baseline and align to their own content edges.
# Shared vertical rhythm for both unboxed information groups.
txt(3.5,13.0,'Cross-database search',7.3,INK,True)
count13147_artist=txt(3.5,19.6,'13,147',11.0,INK,True,va='baseline')
archive_unit_artist=txt(18,19.6,'retrieval IDs',7.2,INK,va='baseline')
A_COPY_ARTISTS=[]
for i,line in enumerate([
    'We mapped titles from Europe PMC and OpenAlex',
    'to show the wider context of the audited records.'
]):
    A_COPY_ARTISTS.append(txt(3.5,24.6+3.2*i,line,6.4,A_MUTED))
txt(3.5,34.5,'Source-statement review',7.3,INK,True)
# Shared baseline aligns the large count and its smaller unit.
count65_artist=txt(3.5,42.2,'65',11.0,INK,True,va='baseline')
records_unit_artist=txt(10.0,42.2,'coded records',7.2,INK,va='baseline')
for i,line in enumerate([
    'Full-text and web searches identified records',
    'with Ba/F3 source claims. We coded the retained',
    'passages by topic and material attribution.'
]):
    A_COPY_ARTISTS.append(txt(3.5,46.5+3.2*i,line,6.4,A_MUTED))
# Preserve the approved layered keys, with equal icon-to-copy clearance.
A_KEY_COPY_GAP=1.5
B_KEY_COPY_GAP=1.5
KEY_EXTENT=2.30
legend_label_artists=[]
txt(142.0,59.0,'Retrieval sets',6.8,INK,True)
for yy,label,col in [(64.0,'Archive IDs',CLOUD),(68.4,'Targeted set',TARGET),(72.8,'Context-reviewed',REVIEW)]:
    layered_key(142.0,yy,col)
    artist=txt(142.0+KEY_EXTENT+A_KEY_COPY_GAP,yy,label,6.4,A_MUTED)
    legend_label_artists.append(('A_retrieval',artist))
txt(142.0,79.0,'Mapped records (n=63)',6.4,INK,True)
# Use the same centres, row pitch and optical weights for all four samples.
for yy,label,kind in [(84.0,'Supplier statement (51)','supplier'),
                      (88.5,'Identifier conflict (7)','conflict'),
                      (93.0,'Ambiguous wording (3)','ambiguous'),
                      (97.5,'Excluded (2)','excluded')]:
    if kind=='supplier':
        base.scatter([143.0],[yy],s=19,facecolors=ROSE,edgecolors=WHITE,lw=.25,zorder=10)
    elif kind=='conflict':
        base.scatter([143.0],[yy],s=18,facecolors=DARK,edgecolors=INK,lw=.35,zorder=10)
        base.scatter([143.0],[yy],s=33,facecolors='none',edgecolors=DARK,lw=.55,zorder=10)
    elif kind=='ambiguous':
        base.scatter([143.0],[yy],s=24,c=GOLD,marker='^',edgecolors=WHITE,lw=.3,zorder=10)
    else:
        base.scatter([143.0],[yy],s=21,c=INK,marker='x',lw=.65,zorder=10)
    artist=txt(145.8,yy,label,6.4,INK)
    legend_label_artists.append(('A_mapped',artist))
# No inter-panel divider: panel letters, titles and whitespace separate A and B.
# Integration contract: keep the next marker and replace only the B body downstream.
# B retains its established title baseline; no divider occupies the whitespace.
B_BODY_RISE_MM=10.0
YSHIFT=A_HEIGHT_MM-56.0-B_BODY_RISE_MM

# ---------------- Panel B: 65-record attribution atlas ------------------
# Export-only handles: omit these two assignments when integrating B without its native export.
cells=pd.read_csv(B_CELLS,sep='\t',dtype=str)
order=pd.read_csv(B_ORDER,sep='\t')
profiles=pd.read_csv(B_PROFILES,sep='\t',dtype=str)
link=pd.read_csv(B_LINK,sep='\t')
assert len(cells)==1560 and cells.record_id.nunique()==65 and cells.topic.nunique()==8
assert len(order)==65 and order.record_id.nunique()==65
rules=['all_material','baf3_inclusive','baf3_explicit']; rule_labels=['A','I','E']
rule_full=['All material','Ba/F3-inclusive','Ba/F3-explicit']
order_ids=order.record_id.astype(str).tolist(); ids=sorted(order_ids)
Z=link[['child_a','child_b','merge_height','n_records']].to_numpy(float)
dd=dendrogram(Z,no_plot=True)
assert [ids[i] for i in dd['leaves']]==order_ids, 'Frozen hierarchy must reproduce column order.'
lookup={(r.record_id,r.topic,r.rule):str(r.state) for r in cells.itertuples()}
assert set(lookup.values())=={'0','1','?'} and len(lookup)==1560
# Record-level overlays must never inherit the union of profile-member classes.
feature_spec=pd.read_csv(INP/'B/hierarchy_feature_spec.tsv',sep='\t',dtype=str).set_index('record_id')
assert feature_spec.index.is_unique and set(feature_spec.index)==set(order_ids)
record_scopes={rid:set(json.loads(feature_spec.loc[rid,'source_scope_set_json'])) for rid in order_ids}
record_decisions={rid:{feature_spec.loc[rid,'external_evidence_category']} for rid in order_ids}
tuple_counts={rid:int(feature_spec.loc[rid,'n_unique_assertion_tuples']) for rid in order_ids}
assert all(record_scopes[rid] for rid in order_ids)
TOPICS=['mycoplasma_QC','identity_related_QC','model_genotype_or_target_validation','morphology_check',
        'functional_dependency','model_generation_selection','culture_duration_context','assay_control_event']
LABELS=['Mycoplasma','Identity-related','Genotype / target','Morphology','Dependency','Generation / selection','Culture / time','Assay control']
expected_counts=pd.read_csv(B_MARGINS_PIN,sep='\t')
# Recompute every right margin from the same per-record matrix and verify the pinned source-side summary.
MARGINS=[]
for topic,label in zip(TOPICS,LABELS):
  for rule in rules:
    values=[lookup[(rid,topic,rule)] for rid in order_ids]
    n1=values.count('1'); nq=values.count('?'); n0=values.count('0')
    MARGINS.append({'topic':topic,'rule':rule,'n_records':65,'qualifying_records':n1,'unresolved_records':nq,
                    'no_qualifying_statement_records':n0,'display_label':str(n1)+(f' + {nq}?' if nq else '')})
calc=pd.DataFrame(MARGINS)
cols=['topic','rule','n_records','qualifying_1','unresolved_question','no_statement_0','display_count']
assert len(expected_counts)==24
for r in calc.itertuples():
    pin=expected_counts[(expected_counts.topic==r.topic)&(expected_counts.rule==r.rule)]
    assert len(pin)==1
    q=pin.iloc[0]
    assert (int(q.n_records),int(q.qualifying_1),int(q.unresolved_question),int(q.no_statement_0))==(r.n_records,r.qualifying_records,r.unresolved_records,r.no_qualifying_statement_records)
myco_margins={rule:sum(lookup[(rid,'mycoplasma_QC',rule)]=='1' for rid in order_ids) for rule in rules}
assert myco_margins=={'all_material':10,'baf3_inclusive':10,'baf3_explicit':1}
# B-only layout: retain the unboxed matrix and the frozen hierarchy.
# Keep the title fixed; lift the hierarchy/IDs by 5mm relative to candidate38.
# Reserve0.8mm more clearance before the relocated matrix key; add a single A/I/E note below the matrix.
panel('B','Reporting and attribution across 65 records',60.0+B_BODY_RISE_MM)
# The matrix-state key is placed alongside Topic / Rule below the record IDs.

dec_order=[('direct_identifier_conflict',DARK,'Identifier conflict'),('supplier_statement','#CEC7D1','Supplier statement'),
           ('semantic_ambiguity',GOLD,'Ambiguous wording'),('excluded_atcc_scope_artifact',BLUE,'Scope exclusion'),
           ('excluded_journal_version_attribution',INK,'Version exclusion')]
# The class legend sits in the unused right-hand header gutter.
# Keep the tree and its record-class strip aligned as one header module;
# the state key and source-scope tracks encode different variables.
CLASS_KEY_X=151.4
CLASS_KEY_START_Y=77.0
CLASS_KEY_PITCH=4.25
CLASS_KEY_FONT=6.6
for idx,(key,col,label) in enumerate(dec_order):
    yy=CLASS_KEY_START_Y+idx*CLASS_KEY_PITCH
    layered_key(CLASS_KEY_X,yy,col)
    artist=txt(CLASS_KEY_X+KEY_EXTENT+B_KEY_COPY_GAP,yy,label,CLASS_KEY_FONT,MUTED)
    legend_label_artists.append(('B_class',artist))
x0=35.; gridw=113.; xend=x0+gridw; cw=gridw/65
# Only the vertical transform changes; dd and Z are the frozen baseline objects.
tree_top,tree_h=72.5,9.0; tree_bottom=tree_top+tree_h; maxh=float(Z[:,2].max())
txt(3,tree_top+tree_h*.5,'Hierarchy',7.0,MUTED)
upper_cut=tree_top+4.5
upper_shift=1.2
upper_power=.65
def prior_top_branch_display_y(y):
    y=np.asarray(y,dtype=float)
    is_upper=y<upper_cut
    q=np.clip((y-tree_top)/(upper_cut-tree_top),0,1)
    return np.where(is_upper,tree_top+upper_shift+(upper_cut-tree_top-upper_shift)*(q**upper_power),y)
# Move the crowded upper band down together; taper through spare middle space.
# Prior34 translation retained before the additional display-level spacing below.
UPPER_BAND_BOTTOM=75.8
LOWER_FIXED_FROM=79.5
ADDITIONAL_UPPER_SHIFT=.8
def previous34_display_y(y):
    prior=prior_top_branch_display_y(y)
    weight=np.clip((LOWER_FIXED_FROM-prior)/(LOWER_FIXED_FROM-UPPER_BAND_BOTTOM),0,1)
    return prior+ADDITIONAL_UPPER_SHIFT*weight
# Reallocate only the 12 highest unique display levels. A minimum separation
# opens near-overlapping upper branches, using the spare middle band; identical
# merge heights stay identical. No linkage, leaf order, x coordinate or metric changes.
merge_raw_y=tree_bottom-Z[:,2]/maxh*tree_h
merge34_y=previous34_display_y(merge_raw_y)
UPPER_LEVELS=12
UPPER_MIN_SEPARATION=.22
upper_knots=np.unique(merge34_y)[:UPPER_LEVELS]
upper_targets=upper_knots.copy()
for i in range(1,len(upper_targets)):
    upper_targets[i]=max(upper_targets[i],upper_targets[i-1]+UPPER_MIN_SEPARATION)
assert upper_targets[-1]<LOWER_FIXED_FROM
knots=np.r_[upper_knots,LOWER_FIXED_FROM,tree_bottom]
targets=np.r_[upper_targets,LOWER_FIXED_FROM,tree_bottom]
def top_branch_display_y(y):
    old=previous34_display_y(y)
    return np.interp(old,knots,targets)
merge35_y=top_branch_display_y(merge_raw_y)
pd.DataFrame({'merge_index':np.arange(len(Z)), 'merge_height':Z[:,2],
  'previous34_display_y_mm':merge34_y,'current35_display_y_mm':merge35_y,
  'downward_shift_mm':merge35_y-merge34_y}).to_csv(OUT/'HIERARCHY_DISPLAY_AUDIT.tsv',sep='\t',index=False)
original_tree_y=[]; displayed_tree_y=[]; previous_tree_y=[]
for xs,ys in zip(dd['icoord'],dd['dcoord']):
    xp=x0+((np.asarray(xs)-5)/10)*cw+cw/2; raw_y=tree_bottom-(np.asarray(ys)/maxh)*tree_h
    yp=top_branch_display_y(raw_y)
    original_tree_y.extend(raw_y.tolist());displayed_tree_y.extend(yp.tolist());previous_tree_y.extend(previous34_display_y(raw_y).tolist())
    base.plot(xp,yp+YSHIFT,color=TREE_GREY,lw=.43,zorder=1)
raw=np.array(original_tree_y); shown=np.array(displayed_tree_y)
previous=np.array(previous_tree_y)
assert np.allclose(previous[previous>=LOWER_FIXED_FROM],shown[previous>=LOWER_FIXED_FROM])
assert np.all(np.diff(upper_targets)>=UPPER_MIN_SEPARATION-1e-12)
assert np.all(shown>=previous-1e-12)
assert np.all(np.diff(top_branch_display_y(np.linspace(tree_top,tree_bottom,1000)))>0)

# Tree leaves, class strip, two-tier IDs and matrix share identical column centres.
dec_y=83.5
class_colours={key:col for key,col,_ in dec_order}
for j,rid in enumerate(order_ids):
    key=feature_spec.loc[rid,'external_evidence_category']
    rect(x0+j*cw,dec_y,cw*.88,1.6,class_colours[key],zorder=2)
id_y=(89.2,95.5)
# The P-number columns identify records directly; use the left gutter to define
# A/I/E next to the Rule column instead of repeating them at the page foot.
# A/I/E are decoded beside the all-zero Assay control group in the right margin.

for j,rid in enumerate(order_ids):
    txt(x0+(j+.5)*cw,id_y[j%2],rid,6.5,PLUM,ha='center',rotation=90)
header_y=104.5
txt(3.2,header_y,'Topic',6.8,INK,True); txt(32.8,header_y,'Rule',6.5,COUNT_SECONDARY,False,ha='center')
STATE_KEY_Y=header_y
STATE_KEY_ARTISTS=[]
UNRESOLVED_KEY_ARTIST=None
UNRESOLVED_KEY_ICON_START=None
for x,col,label in [(38,'#F3F0F4','0  no qualifying statement in retained text'),(93,ROSE,'1  qualifying statement'),(128,GOLD,'?  unresolved')]:
    icon_start=len(base.patches)
    layered_key(x,STATE_KEY_Y,col)
    artist=txt(x+3.4,STATE_KEY_Y,label,6.5,COUNT_SECONDARY)
    STATE_KEY_ARTISTS.append(artist)
    if label=='?  unresolved':
        UNRESOLVED_KEY_ARTIST=artist
        UNRESOLVED_KEY_ICON_START=icon_start

txt(151.4,header_y,'Records (n=65)',7.0,INK,True)
RECORD_LABELS=[]
AIE_KEY_ARTISTS=[]
AIE_KEY_ROWS=[]
rowh=2.45; gap=.65; mat_top=107.5; main_topics={'mycoplasma_QC','culture_duration_context'}
for ti,(topic,label) in enumerate(zip(TOPICS,LABELS)):
    ytop=mat_top+ti*(3*rowh+gap)
    # Three-row groups are separated by white gutters, without enclosing frames.
    txt(3.2,ytop+1.5*rowh,label,7.1,INK,topic in main_topics)
    for ri,rule in enumerate(rules):
        yy=ytop+ri*rowh
        txt(32.8,yy+rowh*.5,rule_labels[ri],6.5,PLUM,False,ha='center')
        for j,rid in enumerate(order_ids):
            state=lookup[(rid,topic,rule)]
            rect(x0+j*cw,yy+.09,cw*.88,rowh-.18,{'0':'#F3F0F4','1':ROSE,'?':GOLD}[state],ec=WHITE,lw=.1,zorder=2)
        n1=sum(lookup[(rid,topic,rule)]=='1' for rid in order_ids)
        nq=sum(lookup[(rid,topic,rule)]=='?' for rid in order_ids)
        # Screenshot-led Records margin: two aligned segments, then exact record count.
        bx=151.4; by=yy+.69; barw=9.2; scale=barw/21.0
        if n1: rect(bx,by,n1*scale,.98,ROSE,zorder=3)
        if nq: rect(bx+n1*scale,by,nq*scale,.98,GOLD,zorder=3)
        # Right-align primary integers; reserve fixed anchors for uncertainty.
        cy=yy+rowh*.5
        artists=[]
        if topic != 'assay_control_event':
            artists=[txt(164.5,cy,str(n1),6.7,INK,False,ha='right')]
        else:
            assert n1==0 and nq==0
            rule_text=['any material','Ba/F3-inclusive','Ba/F3-explicit'][ri]
            a=txt(152.1,cy,rule_labels[ri],6.3,PLUM,ha='center')
            b=txt(155.0,cy,rule_text,6.3,COUNT_SECONDARY)
            AIE_KEY_ARTISTS.extend([a,b])
            AIE_KEY_ROWS.append({'rule':rule_labels[ri],'definition':rule_text,'centre_y_mm':cy+YSHIFT,'letter_x_mm':152.1,'definition_x_mm':155.0})
        if nq:
            artists.extend([txt(166.6,cy,'+',6.7,COUNT_SECONDARY,False,ha='center'),
                            txt(169.0,cy,str(nq),6.7,COUNT_SECONDARY,False,ha='right'),
                            txt(169.4,cy,'?',6.7,COUNT_SECONDARY,False)])
        RECORD_LABELS.append({'topic':topic,'rule':rule,'qualifying':int(n1),'unresolved':int(nq),
            'centre_y_mm':float(cy+YSHIFT),'primary_right_mm':164.5,'plus_centre_mm':166.6,
            'unresolved_right_mm':169.0,'question_left_mm':169.4,'font_pt':6.7,
            'colour':INK,'secondary_colour':COUNT_SECONDARY,'bold':False,'display':'zero shown in matrix; caption defines counts' if topic=='assay_control_event' else 'numeric margin','artists':artists})
# Source wording tracks: categories are literal material-reference descriptions, not biological assignments.
mat_bottom=mat_top+len(TOPICS)*(3*rowh+gap)-gap
AIE_NOTE_Y=mat_bottom+2.3
# All-zero Assay control remains explicit in its matrix cells and caption; no extra figure note.
source_heading_y=mat_bottom+4.0
source_y=source_heading_y+2.8
scope_rows=[('named_BaF3','Named Ba/F3'),('enumerated_shared','Group with Ba/F3'),('other_material','Other material'),('enumerated_unallocated','Unspecified'),('unresolved','Unresolved')]
txt(3,source_heading_y,'Source scope',7.0,INK,True)
track_h=1.65; track_gap=.52
for si,(scope,label) in enumerate(scope_rows):
    yy=source_y+si*(track_h+track_gap); txt(3,yy+track_h*.5,label,6.6,PLUM)
    for j,rid in enumerate(order_ids):
        fill=GOLD if scope=='unresolved' and scope in record_scopes[rid] else (PLUM if scope in record_scopes[rid] else '#F3F0F4')
        rect(x0+j*cw,yy,cw*.88,track_h,fill,ec=WHITE,lw=.08)
# A local key decodes scope membership, separate from documentary record classes.
SCOPE_KEY_ROWS=[]
for cy,col,label in [(source_y+track_h*.5,PLUM,'Scope recorded'),
                     (source_y+track_h*.5+3.3,'#F3F0F4','Scope not recorded'),
                     (source_y+track_h*.5+6.6,GOLD,'Unresolved scope')]:
    layered_key(151.4,cy,col)
    artist=txt(151.4+KEY_EXTENT+B_KEY_COPY_GAP,cy,label,6.4,MUTED)
    legend_label_artists.append(('B_scope',artist))
    SCOPE_KEY_ROWS.append({'label':label,'colour':col,'centre_y_mm':cy+YSHIFT})
source_bottom=source_y+4*(track_h+track_gap)+track_h
bar_top=source_bottom+2.8; bar_bottom=bar_top+4.4; max_bar=4.4
ntype=[]
for j,rid in enumerate(order_ids):
    v=tuple_counts[rid]; ntype.append(v); hh=max_bar*v/7
    if hh: rect(x0+j*cw+.15,bar_bottom-hh,cw*.58,hh,PLUM)
txt(3,bar_top+1.0,'Statement configurations',6.8,INK,True)
txt(3,bar_top+4.0,'types per record',6.4,MUTED)
# A compact calibrated bracket shares the actual bars' zero and seven heights.
CONFIG_SCALE={'x_mm':150.0,'top_y_mm':bar_top+YSHIFT,'bottom_y_mm':bar_bottom+YSHIFT,
              'minimum':0,'maximum':7,'height_mm':max_bar,'tick_length_mm':.9}
ln(150.0,bar_top,150.0,bar_bottom,PLUM,.55)
ln(149.1,bar_top,150.0,bar_top,PLUM,.55)
ln(149.1,bar_bottom,150.0,bar_bottom,PLUM,.55)
txt(151.0,bar_top,'7',6.2,PLUM)
txt(151.0,bar_bottom,'0',6.2,PLUM)
configuration_label_artist=txt(155.2,bar_top+1.0,'With configurations',6.4,MUTED)
count36_artist=txt(155.2,bar_top+4.8,'36 / 65',7.0,PLUM,True,va='baseline')
configuration_unit_artist=txt(169,bar_top+4.8,'records',6.4,MUTED,va='baseline')
zero=[rid for rid in order_ids if all(lookup[(rid,t,r)]=='0' for t in TOPICS for r in rules)]
zero_sets=Counter(frozenset(record_scopes[rid]) for rid in zero)
assert len(zero)==28 and zero_sets==Counter({frozenset(['enumerated_shared']):14,frozenset(['named_BaF3']):11,
    frozenset(['enumerated_shared','named_BaF3']):1,frozenset(['enumerated_unallocated']):1,frozenset(['unresolved']):1})
zero_raw={'|'.join(sorted(k)):v for k,v in zero_sets.items()}
pd.DataFrame(MARGINS).to_csv(OUT/'PANEL_B_MARGINS.tsv',sep='\t',index=False)
tracks=[]
for j,rid in enumerate(order_ids):
    tracks.append({'column_1based':j+1,'record_id':rid,'source_scope_set':'|'.join(sorted(record_scopes[rid])),
      'external_review_flags':'|'.join(sorted(record_decisions[rid])),'intact_tuple_types':tuple_counts[rid]})
pd.DataFrame(tracks).to_csv(OUT/'PANEL_B_TRACKS.tsv',sep='\t',index=False)
order.to_csv(OUT/'RECORD_INDEX.tsv',sep='\t',index=False)
# All decoding keys sit near their corresponding visual variables.
B_END=bar_bottom+3.5
EXPORT_H=YSHIFT+B_END

# Only A/B are rendered. This is a working proof, not an adopted two-panel final figure.
fig.canvas.draw()
# Align the final visible letter with the final cell's geometric right edge.
renderer=fig.canvas.get_renderer()
CELL_RIGHT_MM=x0+(len(order_ids)-1+.88)*cw
cell_right_px=base.transData.transform((CELL_RIGHT_MM,STATE_KEY_Y+YSHIFT))[0]
key_box=UNRESOLVED_KEY_ARTIST.get_window_extent(renderer)
key_shift_mm=(cell_right_px-key_box.x1)*25.4/fig.dpi
UNRESOLVED_KEY_ARTIST.set_x(UNRESOLVED_KEY_ARTIST.get_position()[0]+key_shift_mm)
for patch in base.patches[UNRESOLVED_KEY_ICON_START:UNRESOLVED_KEY_ICON_START+2]:
    patch.set_x(patch.get_x()+key_shift_mm)
for icon in KEY_ICONS:
    if abs(icon['x_mm']-128)<1e-6 and abs(icon['centre_y_mm']-(STATE_KEY_Y+YSHIFT))<1e-6:
        icon['x_mm']+=key_shift_mm;icon['bbox_mm'][0]+=key_shift_mm;icon['bbox_mm'][2]+=key_shift_mm
fig.canvas.draw();renderer=fig.canvas.get_renderer()
mm_per_pixel=25.4/fig.dpi
count_box=count65_artist.get_window_extent(renderer)
records_unit_artist.set_x(3.5+count_box.width*mm_per_pixel+1.5)
archive_unit_artist.set_x(3.5+count13147_artist.get_window_extent(renderer).width*mm_per_pixel+1.5)
configuration_unit_artist.set_x(155.2+count36_artist.get_window_extent(renderer).width*mm_per_pixel+.8)
fig.canvas.draw();renderer=fig.canvas.get_renderer()
assert configuration_unit_artist.get_window_extent(renderer).x1*mm_per_pixel<178
assert configuration_label_artist.get_window_extent(renderer).x1*mm_per_pixel<178
legend_boxes=[]
for category,artist in legend_label_artists:
    bb=artist.get_window_extent(renderer)
    legend_boxes.append({'category':category,'text':artist.get_text(),
      'bbox_mm':[bb.x0*mm_per_pixel,H-bb.y1*mm_per_pixel,bb.x1*mm_per_pixel,H-bb.y0*mm_per_pixel]})
class_boxes=[b for b in legend_boxes if b['category']=='B_class']
assert all(b['bbox_mm'][2]<178.0 for b in class_boxes), class_boxes
assert all(a['bbox_mm'][3]+.5<b['bbox_mm'][1] for a,b in zip(class_boxes,class_boxes[1:])), class_boxes
assert min(b['bbox_mm'][0] for b in class_boxes)>151.4
assert max(b['bbox_mm'][3] for b in class_boxes)<header_y+YSHIFT-2.0
unresolved_box=UNRESOLVED_KEY_ARTIST.get_window_extent(renderer)
UNRESOLVED_ALIGNMENT={'cell_right_mm':CELL_RIGHT_MM,'text_right_mm':unresolved_box.x1*mm_per_pixel,'shift_mm':key_shift_mm,'error_mm':unresolved_box.x1*mm_per_pixel-CELL_RIGHT_MM}
assert abs(UNRESOLVED_ALIGNMENT['error_mm'])<.001
assert all(a.get_window_extent(renderer).x1*mm_per_pixel<178 for a in AIE_KEY_ARTISTS)
record_label_qa=[]
for label in RECORD_LABELS:
    artists=label.pop('artists')
    boxes=[a.get_window_extent(renderer) for a in artists]
    assert all(a.x1 < b.x0 for a,b in zip(boxes,boxes[1:])),label
    label['bboxes_mm']=[[bb.x0*mm_per_pixel,H-bb.y1*mm_per_pixel,bb.x1*mm_per_pixel,H-bb.y0*mm_per_pixel] for bb in boxes]
    record_label_qa.append(label)
# Measure geometric box occupation from the actual renderer, not nominal axes sizes.
xy_px=map_ax.transData.transform(d[['x','y']].to_numpy())
xy_mm=fig.transFigure.inverted().transform(xy_px)*np.array([W,H])
xy_mm[:,1]=H-xy_mm[:,1]
overlay_boxes={'inset_frame':[142.0,17.0,177.0,52.0],
 'upper_left_copy':[3.0,10.5,44.0,64.0], 'right_key':[141.5,56.0,178.5,107.0]}
overlay_occupancy={}
for key,(x1,y1,x2,y2) in overlay_boxes.items():
    occupied=(xy_mm[:,0]>=x1)&(xy_mm[:,0]<=x2)&(xy_mm[:,1]>=y1)&(xy_mm[:,1]<=y2)
    overlay_occupancy[key]=int(occupied.sum())
assert all(n==0 for n in overlay_occupancy.values()), overlay_occupancy
# Paragraphs are actual full sentences, visually wrapped into connected lines.
A_PARAGRAPH_BOXES=[]
for artist in A_COPY_ARTISTS:
    bb=artist.get_window_extent(renderer)
    x1,y1,x2,y2=bb.x0*mm_per_pixel,H-bb.y1*mm_per_pixel,bb.x1*mm_per_pixel,H-bb.y0*mm_per_pixel
    hits=(xy_mm[:,0]>=x1-.2)&(xy_mm[:,0]<=x2+.2)&(xy_mm[:,1]>=y1-.2)&(xy_mm[:,1]<=y2+.2)
    assert int(hits.sum())==0,(artist.get_text(),int(hits.sum()))
    assert x2<64
    A_PARAGRAPH_BOXES.append({'text':artist.get_text(),'bbox_mm':[x1,y1,x2,y2],'map_centres_overlapped':int(hits.sum())})
# Selected coded records must remain visible under both inset label boxes.
inset_record_points=map_records[map_records.union_id.isin(sub.union_id)]
inset_record_xy_px=inset_ax.transData.transform(inset_record_points[['x','y']].to_numpy())
inset_label_coded_hits={}
for label,artist in inset_label_artists:
    box=artist.get_bbox_patch().get_window_extent(fig.canvas.get_renderer())
    covered=[rid for rid,xy in zip(inset_record_points.record_id,inset_record_xy_px) if box.contains(*xy)]
    inset_label_coded_hits[label]=covered
assert all(len(v)==0 for v in inset_label_coded_hits.values()),inset_label_coded_hits

def export_artwork():
    for ext in ['pdf','png','svg']:
        fig.savefig(OUT/f'Figure3_AB_refined.{ext}',dpi=350,bbox_inches=matplotlib.transforms.Bbox.from_bounds(0,(H-EXPORT_H)/25.4,W/25.4,EXPORT_H/25.4),pad_inches=0)
    for name,top,bottom in [('Panel_A_refined',0,A_HEIGHT_MM),('Panel_B_refined',A_HEIGHT_MM,EXPORT_H)]:
        bbox=matplotlib.transforms.Bbox.from_bounds(0,(H-bottom)/25.4,W/25.4,(bottom-top)/25.4)
        for ext in ['pdf','png','svg']:
            fig.savefig(OUT/f'{name}.{ext}',dpi=350,bbox_inches=bbox,pad_inches=0)
    # Verification-only render on the identical prior B canvas, avoiding subpixel
    # changes caused solely by the shortened final export crop.
    fig.savefig(OUT/'B_COMPARISON_RENDER.png',dpi=350,
        bbox_inches=matplotlib.transforms.Bbox.from_bounds(0,0,W/25.4,(H-A_HEIGHT_MM)/25.4),pad_inches=0)

export_artwork()
# Final typography check uses the exported vector PDF, whose font metrics differ
# slightly from the interactive Agg renderer. Translate the complete key only.
import pdfplumber
pdf_mm=25.4/72

def unresolved_pdf_right():
    with pdfplumber.open(OUT/'Figure3_AB_refined.pdf') as proof:
        matches=[w for w in proof.pages[0].extract_words(x_tolerance=1.0)
                 if w['text']=='unresolved' and abs((w['top']+w['bottom'])*pdf_mm/2-(STATE_KEY_Y+YSHIFT))<2]
        assert len(matches)==1
        return matches[0]['x1']*pdf_mm

def configuration_pdf_baselines():
    with pdfplumber.open(OUT/'Figure3_AB_refined.pdf') as proof:
        pg=proof.pages[0]
        def baseline(letter,x,lo,hi):
            hits=[c for c in pg.chars if c['text']==letter and abs(c['x0']*pdf_mm-x)<.05
                  and lo<c['top']*pdf_mm<hi]
            assert len(hits)==1,(letter,x,len(hits))
            return (pg.height-hits[0]['matrix'][5])*pdf_mm
        y=bar_top+YSHIFT
        return {'left_title':baseline('S',3,y-1,y+3),
                'right_title':baseline('W',155.2,y-1,y+3),
                'left_subtitle':baseline('t',3,y+2,y+6),
                'right_count':baseline('3',155.2,y+2,y+6)}

# Align semantic rows, rather than aligning prose to the numeric scale tick.
config_before=configuration_pdf_baselines()
config_title_shift=config_before['left_title']-config_before['right_title']
config_count_shift=config_before['left_subtitle']-config_before['right_count']
configuration_label_artist.set_y(configuration_label_artist.get_position()[1]+config_title_shift)
for artist in [count36_artist,configuration_unit_artist]:
    artist.set_y(artist.get_position()[1]+config_count_shift)
CONFIGURATION_TEXT_ALIGNMENT={'title_reference':'left Statement configurations baseline',
    'count_reference':'left types per record baseline',
    'native_pdf_title_correction_mm':config_title_shift,
    'native_pdf_count_correction_mm':config_count_shift}

pdf_correction=CELL_RIGHT_MM-unresolved_pdf_right()
if abs(pdf_correction)>.0001:
    UNRESOLVED_KEY_ARTIST.set_x(UNRESOLVED_KEY_ARTIST.get_position()[0]+pdf_correction)
    for patch in base.patches[UNRESOLVED_KEY_ICON_START:UNRESOLVED_KEY_ICON_START+2]:
        patch.set_x(patch.get_x()+pdf_correction)
    for icon in KEY_ICONS:
        if abs(icon['centre_y_mm']-(STATE_KEY_Y+YSHIFT))<1e-6 and icon['x_mm']>128:
            icon['x_mm']+=pdf_correction
            icon['bbox_mm'][0]+=pdf_correction;icon['bbox_mm'][2]+=pdf_correction
# Write both native-font key corrections and the two configuration text rows.
fig.canvas.draw()
export_artwork()
config_after=configuration_pdf_baselines()
CONFIGURATION_TEXT_ALIGNMENT.update(config_after)
assert abs(config_after['left_title']-config_after['right_title'])<.001
assert abs(config_after['left_subtitle']-config_after['right_count'])<.001
UNRESOLVED_ALIGNMENT['pdf_metric_correction_mm']=pdf_correction
UNRESOLVED_ALIGNMENT['native_pdf_text_right_mm']=unresolved_pdf_right()
UNRESOLVED_ALIGNMENT['native_pdf_error_mm']=unresolved_pdf_right()-CELL_RIGHT_MM
assert abs(UNRESOLVED_ALIGNMENT['native_pdf_error_mm'])<.001

qa={'status':'BUILT_CANDIDATE_NOT_ADOPTED','figure_id':'Figure 3','panel_ids':['A','B','C'],'rendered_panels':['A','B'],
    'C_status':'NOT_RENDERED_NOT_MODIFIED_NOT_APPROVED','page_mm':[W,EXPORT_H],'drawing_canvas_mm':[W,H],
    'A':{'height_mm':A_HEIGHT_MM,'archived_ids':union_ids,'positioned_ids':positioned,'off_map':unpositioned,'membership_rows':member_rows,
        'strict_B65':int(d.b65_strict.sum()),'local_points':len(sub),'fit_recomputed':False,
        'connector_count':len(zoom_leaders),'connector_semantics':'coordinate magnification only',
        'actual_map_width_height_mm':[map_ax.get_position().width*W,map_ax.get_position().height*H],
        'archive_counts_restored':True,'annotation_polish':{'panel_A_letter':'#302B32','subhead_baseline_mm':13.0,'right_header_and_inset_left_mm':142.0,'retrieval_key_square_layers':2,'count_numerals_same_size_pt':11.0,'count_units':['retrieval IDs','coded records'],'number_to_unit_gap_mm':1.5,'A_secondary_text_colour':A_MUTED},'audit_counts':audit_counts,'shown_research_counts':{'coded_register_records':65,'reporting_topics':8,'attribution_rules':3,'strictly_positioned_register_records':63},'computed_in_B_not_headline_A':{'nested_coded_states':1560,'source_context_review_objects':173,'historical_screen_decisions':94},'unoccluded_overlay_boxes_mm':overlay_boxes,'original_points_inside_overlay_boxes':overlay_occupancy,'inset_label_boxes_cover_coded_record_ids':inset_label_coded_hits,'main_map_frame':'none; only local magnifier has a coordinate frame','class_overlay_mapped_counts':mapped_classes,'coordinate_movement':False,'local_callouts':{'P008':'Ba/F3 with HB-283','P024':'Group-level ATCC claim'},'original_coordinates_and_equal_aspect_preserved':True},
    'B':{'records':len(order_ids),'cells':len(cells),'margins':len(MARGINS),'outer_topic_frames':False,
         'rule_alignment':'centered in fixed gutter','record_class_title_shown':False,'record_class_legend_layout':{'placement':'right of hierarchy and record-ID header','x_mm':CLASS_KEY_X,'title_shown':False,'first_row_aligned_to_hierarchy_label':True,'first_row_y_mm':CLASS_KEY_START_Y,'pitch_mm':CLASS_KEY_PITCH,'font_pt':CLASS_KEY_FONT,'record_strip_unchanged':True,'hierarchy_and_strip_are_distinct_encodings':True},
         'rule_definitions_in_caption':True,'AIE_key_rows':AIE_KEY_ROWS,'assay_control_zero_note':None,'assay_control_zero_note_local_y_mm':None,'unresolved_alignment':UNRESOLVED_ALIGNMENT,'extra_gap_from_candidate39_mm':2.0,'header_and_matrix_rise_from41_mm':1.0,'source_and_configuration_additional_rise_mm':2.3,'body_rise_mm':B_BODY_RISE_MM,'additional_body_rise_from_candidate38_mm':5.0,'state_key_local_y_mm':STATE_KEY_Y,'scope_key':SCOPE_KEY_ROWS,'configuration_summary_x_mm':155.2,'configuration_text_alignment':CONFIGURATION_TEXT_ALIGNMENT,'tree_local_top_mm':tree_top,'upper_branch_only_reflow':{'cut_local_y_mm':upper_cut,'root_shift_down_mm':upper_shift,'power':upper_power,'additional_upper_shift_mm':ADDITIONAL_UPPER_SHIFT,'upper_band_display_y_max_mm':UPPER_BAND_BOTTOM,'lower_fixed_display_y_min_mm':LOWER_FIXED_FROM,'lower_branches_unchanged':True,'unchanged_reference':'candidate34 display below79.5mm','upper_unique_levels':UPPER_LEVELS,'minimum_upper_level_separation_mm':UPPER_MIN_SEPARATION,'max_additional_shift_mm':float((merge35_y-merge34_y).max()),'stroke_colour':TREE_GREY,'stroke_width_pt':.43,'merge_order_and_ties_preserved':True,'height_scale':'nonlinear display spacing; no distance axis'},'tree_height_mm':tree_h,
         'strip_local_top_mm':dec_y,'record_ID_tier_centres':list(id_y),'matrix_local_top_mm':mat_top,
         'zero_topic_source_scope_counts':zero_raw,'B_local_end_mm':B_END,'B_global_end_mm':B_END+YSHIFT,
         'record_class_source':'inputs/B/hierarchy_feature_spec.tsv','annotation_polish':{'scope_heading':'Source scope','scope_labels':[x[1] for x in scope_rows],'record_count_colour':INK,'record_count_secondary_colour':COUNT_SECONDARY,'record_count_bold':False,'zero_topic_result':'all-zero matrix visible; explicit count in caption/source data; extra zero note removed','state_key':'on Topic/Rule header row, after Rule; retained text defined in caption','AIE_definitions':'three lines replace redundant Assay control zero labels; zero states retained in matrix and caption; no extra figure note','panel_B_letter':'#302B32','configuration_scale':CONFIG_SCALE}},
    'spacing_refinement':{'A_paragraph_boxes':A_PARAGRAPH_BOXES,'A_count_unit_gap_mm':1.5,'A_retrieval_copy_lines':2,'A_source_copy_lines':3,'AB_separator_shown':False,'A_retrieval_row_pitch_mm':4.4,'A_mapped_row_pitch_mm':4.5,
        'A_key_to_text_gap_mm':A_KEY_COPY_GAP,'B_key_to_text_gap_mm':B_KEY_COPY_GAP,
        'A_left_information_block_positions_mm':{'retrieval_heading':13.0,'archive_count':19.6,
            'archive_paragraph_first_line':24.6,'archive_paragraph_last_line':27.8,'register_heading':34.5,
            'register_count_baseline':42.2,'source_paragraph_first_line':46.5,'source_paragraph_last_line':52.9},
        'legend_label_boxes':legend_boxes,'record_labels':record_label_qa},
    'legend_icon_geometry':KEY_ICONS,
    'output_sha256':{f'{stem}.{ext}':sha(OUT/f'{stem}.{ext}') for stem in ['Figure3_AB_refined','Panel_A_refined','Panel_B_refined'] for ext in ['pdf','png','svg']}}
(OUT/'BUILD_QA.json').write_text(json.dumps(qa,indent=2)+'\n')
print(json.dumps(qa,indent=2))
