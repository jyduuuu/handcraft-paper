from pathlib import Path
import json, csv, hashlib, itertools, collections, argparse
from matplotlib.patches import FancyBboxPatch
from matplotlib.ft2font import FT2Font
from matplotlib.textpath import TextPath
from matplotlib.transforms import Bbox
from fontTools.ttLib import TTCollection

# Use a pinned local module; do not execute a prefix of a historical draft.
import os
os.environ['SOURCE_DATE_EPOCH']='1796083200'
import figure_support as support
from figure_support import *
# Fail before rendering if any frozen data, source text, code or font input has changed.
INPUT_MANIFEST=Path(__file__).resolve().parent/'INPUT_MANIFEST.json'
manifest=json.loads(INPUT_MANIFEST.read_text())
for entry in manifest['inputs']:
    path=ROOT/entry['path']
    if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest()!=entry['sha256']:
        raise RuntimeError('Pinned figure input changed or is missing: '+entry['path'])
parser = argparse.ArgumentParser()
parser.add_argument('--code-font', choices=['futura'], default='futura')
CODE_CHOICE = parser.parse_args().code_font
VARIANT = 'A'  # Author selected the original polygon scope family.
FONT_DIRS = {'benton':'control_benton_italic','times':'times_italic','stix':'stix_two_text_italic','benton_regular':'control_benton_regular','din_alt':'din_alternate','din_cond':'din_condensed','futura':'futura_medium'}
OUT = Path(__file__).resolve().parent / FONT_DIRS[CODE_CHOICE]
OUT.mkdir(exist_ok=True)
support.OUT = OUT
NAME = 'Figure3C_source_statements_v17'
plt.rcParams['svg.hashsalt']=NAME
C.update({'ink':'#302B32','note':'#73767D'})  # Match A's auxiliary prose gray; four prose blocks only.
FONT_DIR = Path(C['font_regular_path']).parent
# Font collections are materialized into a local temporary face, not distributed.
FUTURA_SOURCE=Path('/System/Library/Fonts/Supplemental/Futura.ttc')
FONT_CACHE=Path('/tmp/baf3-figure3-font-proofs')
FONT_CACHE.mkdir(exist_ok=True)
futura_digest=hashlib.sha256(FUTURA_SOURCE.read_bytes()).hexdigest()
FUTURA_FACE=FONT_CACHE/f'Futura-Medium-{futura_digest[:12]}.ttf'
if not FUTURA_FACE.exists():
    collection=TTCollection(str(FUTURA_SOURCE))
    face=collection.fonts[0]
    assert face['name'].getDebugName(6)=='Futura-Medium'
    face.save(FUTURA_FACE)
CODE_FONTS = {
 'benton': FONT_DIR/'benton-sans-regular-italic.ttf',
 'times': Path('/System/Library/Fonts/Supplemental/Times New Roman Italic.ttf'),
 'stix': Path('/System/Library/Fonts/Supplemental/STIXTwoText-Italic.ttf'),
 'benton_regular': FONT_DIR/'benton-sans-regular.ttf',
 'din_alt': Path('/System/Library/Fonts/Supplemental/DIN Alternate Bold.ttf'),
 'din_cond': Path('/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf'),
 'futura': FUTURA_FACE}
CODE_FONT_PATH = CODE_FONTS[CODE_CHOICE]
CODE_SIZE_PT = 7.0  # Compact matrix codes.
LEGEND_CODE_SIZE_PT = 8.0  # Slightly larger decoding keys, aligned on the prose baseline.
LEGEND_BASELINE_OFFSET_MM = 1.016  # One repeated baseline grid for all three legend columns.
def code_font_properties(path):
    face=FT2Font(str(path))
    style='italic' if 'italic' in face.style_name.lower() else 'normal'
    weight='bold' if 'bold' in face.style_name.lower() else (500 if 'medium' in face.style_name.lower() else 'normal')
    # Bind both the exact face and SVG-readable family/style metadata.
    return FontProperties(fname=str(path),family=[face.family_name],style=style,weight=weight,size=CODE_SIZE_PT)
CODE_FP = code_font_properties(CODE_FONT_PATH)
assert all(ord(c) in FT2Font(str(CODE_FONT_PATH)).get_charmap() for c in 'MPR')
code_artists = []
code_optical_centres = []
status_key_geometry = []
BASE_SHAPE = shape
_last_scope_key = None

support.figtag = NAME
textlog.clear()

RECORDS = [f'R{i:02d}' for i in range(1, 16)]
TARGETS = [f'T{i:02d}' for i in range(1, 13)]
STATUSES = ['reported', 'ambiguous', 'explicitly_not_performed', 'no_claim_located_in_reviewed_scope']
STATUS_LABELS = ['Reported', 'Ambiguous', 'Not performed', 'Not located']
STATUS_COLORS = ['rose', 'gold', 'plum', 'light']
LABELS = ['Catalogue ID', 'RRID', 'Source', 'Origin stage', 'Derivation', 'IL-3 culture',
          'Identity test', 'Morphology', 'IL-3 test', 'Mycoplasma', 'Readout', 'Time bound']
# Main panel: all four provenance targets, IL-3 culture, and all four cell-line check targets.
# Derivation and experimental readout/time metadata remain in the complete source snapshot.
DISPLAY_TARGETS = ['T01','T02','T03','T04','T06','T07','T08','T09','T10']
LABEL_LOOKUP = dict(zip(TARGETS, LABELS))
CHECKS = {'T07', 'T08', 'T09', 'T10', 'T11'}
LETTERS = {'method_only': 'M', 'purpose_only': 'P', 'result_stated': 'R'}
counts = {}
for tid in TARGETS:
    rows = [lookup[(rid, tid)] for rid in RECORDS]
    cc = collections.Counter(r['observation_status'] for r in rows)
    assert not (set(cc) - set(STATUSES)), cc
    counts[tid] = {s: cc[s] for s in STATUSES}
    assert sum(counts[tid].values()) == 15


prose_artists = []

def txt(a, x, y, s, *args, **kw):
    artist = text(a, x, y, s, *args, **kw)
    if '\n' in s:
        # Normalize to 10.5 pt baseline spacing, following F1's compact prose rhythm.
        # This font's ascender/descender metrics otherwise vary with the line content.
        renderer = a.figure.canvas.get_renderer()
        factor = 1.1
        for _ in range(4):
            artist.set_linespacing(factor)
            offsets = [item[2][1] for item in artist._get_layout(renderer)[1]]
            step = abs(offsets[1]-offsets[0])/a.figure.dpi*72
            factor *= 10.5/step
        artist.set_linespacing(factor)
        prose_artists.append(artist)
    return artist


def shape(a, x, y, scope, r=2.05, fill=True):
    global _last_scope_key
    if VARIANT == 'A':
        ok = BASE_SHAPE(a,x,y,scope,r=r,fill=fill)
        if ok: _last_scope_key=a.patches[-1]
        return ok
    kw = dict(facecolor=C['rose'] if fill else 'white',edgecolor=C['plum'],linewidth=.80,zorder=2)
    inner = None
    if scope == 'named_cell_line':
        patch = Circle((x,y),r,**kw)
    elif scope == 'group_or_panel':
        if VARIANT == 'B':
            patch = FancyBboxPatch((x-r,y-r),2*r,2*r,boxstyle='round,pad=0,rounding_size=.40',**{**kw,'facecolor':'white'})
        else:
            patch = Rectangle((x-r,y-r),2*r,2*r,**{**kw,'facecolor':'white'})
            inner = Rectangle((x-r*.75,y-r*.75),1.5*r,1.5*r,fill=False,edgecolor=C['plum'],linewidth=.55,zorder=3)
    elif scope == 'test_or_assay':
        if VARIANT == 'B':
            patch = RegularPolygon((x,y),4,radius=r*1.22,orientation=0,**{**kw,'facecolor':'white'})
        else:
            patch = FancyBboxPatch((x-r*1.28,y-r),2.56*r,2*r,boxstyle=f'round,pad=0,rounding_size={r}',**{**kw,'facecolor':'white'})
    elif scope == 'mixed_scope':
        patch = RegularPolygon((x,y),6,radius=r*1.1,orientation=math.pi/2,**kw)
        if VARIANT == 'C':
            inner = Circle((x,y),r*.70,fill=False,edgecolor=C['plum'],linewidth=.55,zorder=3)
    else:
        return False
    a.add_patch(patch)
    if inner is not None:a.add_patch(inner)
    if scope == 'mixed_scope' and VARIANT == 'B':
        a.plot([x-.5,x+.5],[y+1.1,y-1.1],color=C['plum'],lw=.8,zorder=3)
    _last_scope_key=patch
    return True


legend_baseline_geometry=[]
footnote_artists=[]

def baseline_mm(a,artist,renderer_override=None):
    renderer=renderer_override if renderer_override is not None else a.figure.canvas.get_renderer()
    anchor=artist.get_transform().transform(artist.get_position())
    offset=artist._get_layout(renderer)[1][0][2]
    return float(a.transData.inverted().transform((anchor[0]+offset[0],anchor[1]+offset[1]))[1])


def code_mark(a,x,y,letter,role,shared_baseline_y=None):
    size=LEGEND_CODE_SIZE_PT if role=='legend' else CODE_SIZE_PT
    prop=CODE_FP.copy(); prop.set_size(size)
    box=TextPath((0,0),letter,prop=prop).get_extents()
    point_to_mm=25.4/72
    baseline_x=x-(box.x0+box.x1)/2*point_to_mm
    baseline_y=y+(box.y0+box.y1)/2*point_to_mm if shared_baseline_y is None else shared_baseline_y
    visible_centre_y=baseline_y-(box.y0+box.y1)/2*point_to_mm
    artist=txt(a,baseline_x,baseline_y,letter,size,ha='left',va='baseline')
    artist.set_fontproperties(prop)
    artist.set_fontsize(size)
    code_artists.append((role,letter,artist))
    code_optical_centres.append({'role':role,'code':letter,'font_size_pt':size,'centre_mm':[x,visible_centre_y],
       'baseline_y_mm':baseline_y,
       'ink_bounds_mm':[x-box.width/2*point_to_mm,visible_centre_y-box.height/2*point_to_mm,
                        x+box.width/2*point_to_mm,visible_centre_y+box.height/2*point_to_mm]})
    return artist


def layered_status_key(a,x,cy,col):
    # Exact native-mm construction from Figure3 A/B candidate34 layered_key().
    front=1.95; back=1.48; dx=.82; rise=.42
    rear=Rectangle((x+dx,cy-front/2-rise),back,back,
                   facecolor='white',edgecolor=col,linewidth=.42)
    foreground=Rectangle((x,cy-front/2),front,front,
                         facecolor=col,edgecolor='white',linewidth=.28)
    a.add_patch(rear)
    a.add_patch(foreground)
    status_key_geometry.append({'colour':col,'front_side_mm':front,'rear_side_mm':back,
       'rear_offset_x_mm':dx,'rear_rise_mm':rise,'rear_line_pt':.42,'front_separator_pt':.28,
       'label_clearance_mm':1.5,'union_bbox_mm':[x,cy-front/2-rise,x+dx+back,cy+front/2]})
    return (rear,foreground)


def scope_symbol(a, x, y, rid, tid, radius=1.48):
    row = lookup[(rid, tid)]
    status = row['observation_status']
    scope = display_lookup[(rid, tid)]['display_scope']
    if status == 'no_claim_located_in_reviewed_scope':
        line(a, x - .65, y, x + .65, y, color='muted', lw=.70, alpha=.48)
        return
    if status == 'explicitly_not_performed':
        nonperformance(a, x, y)
        return
    exists = shape(a, x, y, scope, r=radius, fill=status != 'ambiguous')
    if not exists:
        txt(a, x, y, '?', 8.3, bold=True, color='gold', ha='center')
    elif status == 'ambiguous':
        txt(a, x + radius + .77, y - radius - .10, '?', 7.5, bold=True, color='gold', ha='center')
    if tid in CHECKS:
        letter = LETTERS.get(row['result_reporting_state'], '')
        if letter:
            code_mark(a, x, y + .02, letter, 'matrix')


def nonperformance(a, x, y, radius=1.20):
    line(a, x-radius, y-radius, x+radius, y+radius, color='plum', lw=1.05)
    line(a, x-radius, y+radius, x+radius, y-radius, color='plum', lw=1.05)


def left_cases(a):
    txt(a, 4, 7.25, 'Reading source statements', 8.3, bold=True, va='baseline')
    txt(a, 4, 13.2, 'Two examples illustrate conflicting names\nand distinct origin and acquisition roles.', 7.5, color='note')

    # P008 retains the paired rows; complete prose explains the shared identifier.
    txt(a, 4, 22.2, 'P008  Names linked to one identifier', 7.7, bold=True)
    for y, src, name in [(28.6, 'Article', 'BaF3'), (35.6, 'ATCC archive', 'BF-F3')]:
        txt(a, 4, y, src, 7.5, color='ink')  # Source-row labels stay distinct from auxiliary prose.
        shape(a, 23.4, y, 'named_cell_line', r=1.48)
        txt(a, 27.0, y, name, 7.7, bold=True)
        line(a, 38.0, y, 41.3, y, lw=.65)
        txt(a, 43.0, y, 'HB-283', 7.5, color='plum')
    # A non-directional bracket connects the repeated key, not the cell lines.
    line(a, 53.4, 28.6, 54.8, 28.6, lw=.65)
    line(a, 54.8, 28.6, 54.8, 35.6, lw=.65)
    line(a, 53.4, 35.6, 54.8, 35.6, lw=.65)
    txt(a, 4, 43.4, 'The article and archived ATCC entry link\nHB-283 to different cell-line names.', 7.5, color='note')

    # P024 keeps the single group subject and the two exact source predicates.
    txt(a, 4, 52.9, 'P024  Origin and acquisition roles', 7.7, bold=True)
    for x, direction in [(4.0, 1), (23.5, -1)]:
        line(a, x, 60.2, x, 77.2, lw=.65)
        line(a, x, 60.2, x+direction*1.8, 60.2, lw=.65)
        line(a, x, 77.2, x+direction*1.8, 77.2, lw=.65)
    for yy, label in [(63.2, 'BaF3'), (68.7, 'HDMYZ'), (74.2, '293T')]:
        txt(a, 13.75, yy, label, 7.5, ha='center')
    line(a, 23.5, 68.7, 29.0, 68.7, lw=.65)
    line(a, 29.0, 63.7, 29.0, 73.7, lw=.65)
    for yy, predicate, provider in [(63.7, 'Originated from', 'ATCC'),
                                    (73.7, 'Obtained from', 'Golub lab')]:
        line(a, 29.0, yy, 31.0, yy, lw=.65)
        provider_artist=txt(a, 33, yy+.2, provider, 7.7, bold=True)
        provider_baseline=baseline_mm(a,provider_artist)
        provider_artist.set_position((33,provider_baseline)); provider_artist.set_verticalalignment('baseline')
        txt(a, 33, provider_baseline-3.7, predicate, 7.5, color='muted', va='baseline')
    txt(a, 4, 83.0, 'Both source roles apply to the whole group\nof cell lines named in the statement.', 7.5, color='note')


bar_labels = []

def right_matrix(a):
    txt(a, 64, 7.25, 'Scope and reporting across excerpts', 8.3, bold=True, va='baseline')
    txt(a, 64, 11.4, 'A historical pilot illustrates reporting across nine targets in 15 retained excerpts.', 7.5, color='note')
    xs = [85.5 + i*4.45 for i in range(15)]
    ys = [31.0, 37.0, 43.0, 49.0, 57.0, 65.0, 71.0, 77.0, 83.0]
    txt(a, (xs[0]+xs[-1])/2, 17.2, 'Record ID', 7.5, color='muted', ha='center')
    txt(a, 152.9, 17.2, 'Reported', 7.5, color='muted', ha='center')
    txt(a, 152.9, 25.6, 'n', 7.5, color='muted', ha='center')
    txt(a, 166.75, 17.2, 'Status', 7.5, color='muted', ha='center')
    txt(a, 82.0, 25.6, 'Review target', 7.5, color='muted', ha='right')
    for rid, x in zip(RECORDS, xs):
        suffix = '*' if rid == 'R05' else ('†' if rid == 'R08' else '')
        pid = txt(a, x, 28.5, meta[rid]['record_id_restricted']+suffix, 7.5, ha='left', rotation=90)
        pid.set_rotation_mode('anchor')
    # Header rules bind the three titles to their own columns; the count has a separate gutter.
    for x0,x1 in [(xs[0]-2.225,xs[-1]+2.225),(151.0,154.8),(157.5,176.0)]:
        line(a,x0,19.9,x1,19.9,color='light',lw=.55)
    # Place guides between columns: a guide through an absence dash resembles a plus sign.
    pitch = xs[1]-xs[0]
    for x in [xs[0]-pitch/2] + [xx+pitch/2 for xx in xs]:
        line(a, x, 30.0, x, 86.2, color='light', lw=.35)
    for y in [53.0, 61.0]:
        line(a, 64, y, 176, y, color='light', lw=.5)
    # Explicit row-domain labels make the provenance/culture/check blocks legible.
    for y0, y1, label in [(29.2, 50.8, 'Provenance'), (55.2, 58.8, 'Culture'), (63.2, 84.8, 'Checks')]:
        line(a, 64.5, (53.6 if label=='Culture' else y0), 64.5, (60.4 if label=='Culture' else y1), color='light', lw=.65)
        txt(a, 62.2, (y0+y1)/2, label, 7.5, color='muted', ha='center', rotation=90)
    # All status bars share a zero-based count axis and denominator, not a score.
    bx, bw = 157.5, 18.5
    for n in [0, 5, 10, 15]:
        xx = bx + n*bw/15
        txt(a, xx, 25.6, str(n), 7.5, color='muted', ha='center')
        line(a, xx, 27.8, xx, 29.0, color='muted', lw=.45)
    line(a, bx, 28.4, bx+bw, 28.4, color='muted', lw=.45)
    for tid, y in zip(DISPLAY_TARGETS, ys):
        label = LABEL_LOOKUP[tid]
        txt(a, 82.0, y, label, 7.5, ha='right')
        for rid, x in zip(RECORDS, xs):
            scope_symbol(a, x, y, rid, tid)
        txt(a, 152.9, y, str(counts[tid]['reported']), 7.5, ha='center')
        pos = bx
        for status, color in zip(STATUSES, STATUS_COLORS):
            n = counts[tid][status]
            if not n:
                continue
            width = n*bw/15
            a.add_patch(Rectangle((pos, y-1.45), width, 2.90,
                                  facecolor=C[color], edgecolor='white', linewidth=.35, zorder=1))
            # Exact reported counts are aligned outside the bars; singleton segments stay clear.
            pos += width
        assert abs(pos-(bx+bw)) < 1e-8
    return xs, ys


legend_pairs=[]

def legends(a):
    # Three semantically distinct keys, each read vertically with a fixed small symbol–label gap.
    line(a, 4, 90.0, 176, 90.0, color='light', lw=.6)
    txt(a, 4, 96.016, 'Statement scope', 7.5, bold=True, va='baseline')
    txt(a, 70, 96.016, 'Information about checks', 7.5, bold=True, va='baseline')
    txt(a, 126, 96.016, 'Status within the excerpt', 7.5, bold=True, va='baseline')
    yy = [101.0, 106.3, 111.6, 116.9]
    for y, scope, label in zip(yy,
             ['named_cell_line','group_or_panel','test_or_assay','mixed_scope'],
             ['Named cell line','Cell-line group','Test or assay','Multiple scopes']):
        shape(a, 5.5, y, scope, r=1.5)
        key=_last_scope_key
        desc=txt(a, 8.2, y+LEGEND_BASELINE_OFFSET_MM, label, 7.5, va='baseline')
        legend_pairs.append(('scope',label,key,desc))
    for y, letter, label in zip(yy, ['M','P','R'],
             ['Method described','Purpose stated','Result reported']):
        desc=txt(a, 74.35, y+LEGEND_BASELINE_OFFSET_MM, label, 7.5, va='baseline')
        shared_baseline=baseline_mm(a,desc)
        key=code_mark(a, 70.9, y, letter, 'legend',shared_baseline_y=shared_baseline)
        legend_baseline_geometry.append({'code':letter,'description':label,'code_size_pt':LEGEND_CODE_SIZE_PT,
            'description_size_pt':7.5,'baseline_y_mm':shared_baseline,
            'baseline_error_mm':abs(baseline_mm(a,key)-baseline_mm(a,desc))})
        legend_pairs.append(('reporting',label,key,desc))
    for y, color, label in zip(yy, STATUS_COLORS,
             ['Reported','Ambiguous (?)','Not performed (×)','Not located (–)']):
        key=layered_status_key(a,126.0,y,C[color])
        desc=txt(a,129.8,y+LEGEND_BASELINE_OFFSET_MM,label,7.5,va='baseline')
        legend_pairs.append(('status',label,key,desc))
    first=txt(a,4,123.5,'*P056: author manuscript',7.5,color='muted')
    renderer=a.figure.canvas.get_renderer()
    first_width=first.get_window_extent(renderer).width/a.figure.dpi*25.4
    second=txt(a,4+first_width+6.0,123.5,'†P050: main Methods only',7.5,color='muted')
    footnote_artists.extend([first,second])


# Reserve a native 8-mm panel-title band. Body data coordinates and scale stay intact.
BODY_OFFSET_MM=8.0
PANEL_HEIGHT_MM=136.0
f, a = setup(180, PANEL_HEIGHT_MM)
a.set_position([0,0,1,128/PANEL_HEIGHT_MM])
a.set_xlim(0,180); a.set_ylim(128,0)
header=f.add_axes([0,0,1,1]); header.set_xlim(0,180); header.set_ylim(PANEL_HEIGHT_MM,0); header.axis('off')
# Match the A/B panel-letter x coordinate, size, font and colour; use a shared baseline.
txt(header,3,6.99229838054,'C',10.5,bold=True,va='baseline')
txt(header,10.5,6.99229838054,'Source-statement interpretation and reporting scope',10,bold=True,va='baseline')
left_cases(a)
xs, ys = right_matrix(a)
legends(a)
f.canvas.draw()
renderer = f.canvas.get_renderer()
texts = [(artist, s) for tag, artist, s in textlog if tag == NAME]
collisions=[]
for (aa, sa), (bb, sb) in itertools.combinations(texts, 2):
    ba=aa.get_window_extent(renderer); b=bb.get_window_extent(renderer)
    ix=min(ba.x1,b.x1)-max(ba.x0,b.x0)
    iy=min(ba.y1,b.y1)-max(ba.y0,b.y0)
    if ix > .25 and iy > .25:
        # Adjacent lines in the two compact source-role pairs have large font line boxes.
        # Verify their actual printed outlines rather than treating leading as ink.
        if {sa,sb} in [{'Originated from','ATCC'},{'Obtained from','Golub lab'}]:
            def inkbox(artist):
                box=TextPath((0,0),artist.get_text(),prop=artist.get_fontproperties()).get_extents()
                ybase=baseline_mm(a,artist)
                return [ybase-box.y1*25.4/72,ybase-box.y0*25.4/72]
            ia,ib=inkbox(aa),inkbox(bb)
            if min(ia[1],ib[1])-max(ia[0],ib[0]) <= 0:
                continue
        collisions.append([sa, sb])
# Track bar digit fit independently of global text overlap.
bar_fit=[]
for artist, width, tid, status, n in bar_labels:
    actual=artist.get_window_extent(renderer).width / f.dpi * 25.4
    if actual > width + .02:
        bar_fit.append([tid, status, n, actual, width])
legend_geometry=[]
for group,label,key,desc in legend_pairs:
    kb=Bbox.union([p.get_window_extent(renderer) for p in key]) if isinstance(key,tuple) else key.get_window_extent(renderer)
    db=desc.get_window_extent(renderer)
    gap=(db.x0-kb.x1)/f.dpi*25.4
    offset=abs((db.y0+db.y1-kb.y0-kb.y1)/2)/f.dpi*25.4
    # Code glyph widths vary; preserve one common centre and label start.
    assert .6 <= gap <= (3.0 if group=='reporting' else 1.9), (group,label,gap)
    # Text shares a baseline grid; shape keys are centred on capital height,
    # rather than on logical line boxes that change with descenders.
    cap=TextPath((0,0),'H',prop=desc.get_fontproperties()).get_extents()
    cap_centre=baseline_mm(a,desc)-(cap.y0+cap.y1)/2*25.4/72
    key_centre=128-(kb.y0+kb.y1)/2/f.dpi*25.4
    cap_offset=abs(key_centre-cap_centre)
    if group=='reporting':
        assert abs(baseline_mm(a,key)-baseline_mm(a,desc)) < .01
    else:
        assert cap_offset < .4, (group,label,cap_offset)
    legend_geometry.append({'group':group,'label':label,'key_label_gap_mm':round(gap,3),
        'logical_textbox_center_offset_mm':round(offset,3),'key_to_capital_height_centre_mm':round(cap_offset,3)})
qa=export(f, NAME, 180, PANEL_HEIGHT_MM)
qa['legend_geometry']=legend_geometry
qa['legend_baselines_mm']=legend_baseline_geometry
qa['legend_code_size_pt']=LEGEND_CODE_SIZE_PT
qa['legend_text_baseline_pitch_mm']=5.3
qa['legend_all_columns_use_shared_baseline_grid']=True
qa['panel_id']='Figure 3C'
qa['frozen_input_manifest_sha256']=hashlib.sha256(INPUT_MANIFEST.read_bytes()).hexdigest()
qa['deterministic_export_epoch']=os.environ['SOURCE_DATE_EPOCH']
qa['coordinate_system']='Text geometry uses original body-local coordinates; add 8 mm to y for physical page coordinates. Header elements have negative body-local y.'
qa['body_offset_y_mm']=BODY_OFFSET_MM
qa['panel_header']={'letter':'C','letter_x_mm':3,'title_x_mm':10.5,'baseline_y_mm':6.99229838054,
 'letter_size_pt':10.5,'title_size_pt':10,'title':'Source-statement interpretation and reporting scope',
 'A_B_style_matched':True,'subheading_size_pt':8.3}

qa['preserved_layout_v14']={'panel_marker_x_mm':3,'subheading_body_baseline_y_mm':7.25,
    'left_title':'Reading source statements','left_bracket_right_mm':54.8,
    'right_domain_centre_x_mm':62.2,'between_bracket_and_domain_text_mm':5.189,
    'source_role_to_provider_baseline_pitch_mm':3.7,
    'middle_legend_shift_mm':4,'additional_code_description_gap_mm':1.3}
qa['min_font_pt']=CODE_SIZE_PT
qa['min_ordinary_text_pt']=7.5
qa['header_geometry_mm']={'excerpt_centres':xs,'excerpt_span':[xs[0]-2.225,xs[-1]+2.225],'reported_count_centre':152.9,'reported_rule':[151.0,154.8],'status_span':[157.5,176.0],'status_centre':166.75,'titles_y':17.2,'rules_y':19.9,'secondary_labels_y':25.6}
prose_geometry = []
for artist in prose_artists:
    layout = artist._get_layout(renderer)
    baselines = [item[2][1] for item in layout[1]]
    steps = [abs(b-a)/f.dpi*72 for a,b in zip(baselines,baselines[1:])]
    box=artist.get_window_extent(renderer)
    prose_geometry.append({'text':artist.get_text(),'font_size_pt':artist.get_fontsize(),
        'target_baseline_step_pt':10.5,'native_preview_baseline_step_pt':[round(x,3) for x in steps],
        'native_preview_baseline_step_mm':[round(x*25.4/72,3) for x in steps],
        'text_block_height_mm':round(box.height/f.dpi*25.4,3)})
qa['explanatory_prose_geometry']=prose_geometry
def textbox_mm(artist):
    box=artist.get_window_extent(renderer)
    return {'left':box.x0/f.dpi*25.4,'right':box.x1/f.dpi*25.4,
            'top':128-box.y1/f.dpi*25.4,'bottom':128-box.y0/f.dpi*25.4}
qa['text_geometry_mm']=[{'text':s,'font_size_pt':artist.get_fontsize(),**textbox_mm(artist)} for artist,s in texts]
footboxes=[textbox_mm(artist) for artist in footnote_artists]
qa['source_note_geometry']={'notes':[artist.get_text() for artist in footnote_artists],'gap_mm':round(footboxes[1]['left']-footboxes[0]['right'],3),'baseline_error_mm':abs(baseline_mm(a,footnote_artists[0],renderer)-baseline_mm(a,footnote_artists[1],renderer)),'text_boxes_mm':footboxes}
assert qa['source_note_geometry']['gap_mm']==6.0
assert qa['source_note_geometry']['baseline_error_mm']<.01
left_text={s:artist for artist,s in texts if artist.get_position()[0]<60}
def gap_between(before,after):
    return round(textbox_mm(left_text[after])['top']-textbox_mm(left_text[before])['bottom'],3)
qa['left_spacing_mm']={
 'title_to_intro':gap_between('Reading source statements','Two examples illustrate conflicting names\nand distinct origin and acquisition roles.'),
 'intro_to_case1':gap_between('Two examples illustrate conflicting names\nand distinct origin and acquisition roles.','P008  Names linked to one identifier'),
 'case1_rows_to_explanation':gap_between('ATCC archive','The article and archived ATCC entry link\nHB-283 to different cell-line names.'),
 'case1_explanation_to_case2':gap_between('The article and archived ATCC entry link\nHB-283 to different cell-line names.','P024  Origin and acquisition roles'),
 'case2_header_to_first_predicate':gap_between('P024  Origin and acquisition roles','Originated from'),
 'group_bracket_to_explanation':round(textbox_mm(prose_artists[2])['top']-77.2,3),
 'last_explanation_to_legend_rule':round(90-textbox_mm(prose_artists[2])['bottom'],3)}
qa['code_glyphs']=[{'role':role,'code':letter,'font_file':artist.get_fontproperties().get_file(),
 'font_size_pt':artist.get_fontsize(),'color':artist.get_color()} for role,letter,artist in code_artists]
assert len({(r['font_file'],r['color']) for r in qa['code_glyphs']})==1
assert all(r['font_size_pt']==(8.0 if r['role']=='legend' else 7.0) for r in qa['code_glyphs'])
qa['scope_variant']=VARIANT
qa['code_font_choice']=CODE_CHOICE
qa['code_font_metadata_bound_to_family']=True
qa['code_font_family']=FT2Font(str(CODE_FONT_PATH)).family_name
qa['code_font_style']=FT2Font(str(CODE_FONT_PATH)).style_name
qa['code_optical_centres']=code_optical_centres
qa['status_key_geometry']=status_key_geometry
qa['palette']={k:C[k] for k in ['rose','plum','gold','ink','note','muted','light']}
qa['status_color_roles']=dict(zip(STATUSES,[C[k] for k in STATUS_COLORS]))



qa['text_overlap_pairs']=collisions
qa['bar_count_labels']='Reported-status counts aligned outside stacked bars; no internal labels.'
assert not collisions, collisions
assert not bar_fit, bar_fit

# A faithful 180-cell display snapshot, separately retaining display-layer scope.
cells=[]; sources=[]
for rid in RECORDS:
    source=ROOT/meta[rid]['source_path_restricted']
    digest=hashlib.sha256(source.read_bytes()).hexdigest()
    assert digest == meta[rid]['expected_source_sha256'], rid
    sources.append({'pilot_id':rid,'paper_id':meta[rid]['record_id_restricted'],
                    'source_path':str(source.relative_to(ROOT)),'sha256':digest,
                    'version':meta[rid]['source_version_label_recorded']})
    for tid in TARGETS:
        row=dict(lookup[(rid,tid)])
        q=row['quote_text']
        quotes=json.loads(q) if q.startswith('[') else [q] if q else []
        assert all(norm(quote) in norm(packet[rid]['source_excerpt_for_coding']) for quote in quotes), (rid,tid)
        row.update(paper_id=meta[rid]['record_id_restricted'],
                   display_scope=display_lookup[(rid,tid)]['display_scope'],
                   quote_whitespace_normalized_match=True)
        cells.append(row)
assert len(cells)==180
prior=json.loads((OUT.parent.parent/'v4_source_comparisons/DISPLAY_CELLS_75.json').read_text())
new_lookup={(r['record_id'],r['target_id']):r for r in cells}
assert all(new_lookup[(r['record_id'],r['target_id'])]==r for r in prior)
assert len({(r['record_id'],r['target_id']) for r in cells})==180
(OUT/'DISPLAY_CELLS_180.json').write_text(json.dumps(cells,ensure_ascii=False,indent=2)+'\n')
main_cells = [r for r in cells if r['target_id'] in DISPLAY_TARGETS]
assert len(main_cells) == 135
previous_cells = json.loads((OUT.parent.parent/'v5_cases_and_reporting/DISPLAY_CELLS_135.json').read_text())
assert main_cells == previous_cells
assert cells == json.loads((OUT.parent.parent/'v5_cases_and_reporting/DISPLAY_CELLS_180.json').read_text())
assert main_cells == json.loads((OUT.parent.parent/'v6_relations_and_keys/DISPLAY_CELLS_135.json').read_text())
assert cells == json.loads((OUT.parent.parent/'v6_relations_and_keys/DISPLAY_CELLS_180.json').read_text())
assert main_cells == json.loads((OUT.parent.parent/'v7_text_and_detail_polish/DISPLAY_CELLS_135.json').read_text())
assert cells == json.loads((OUT.parent.parent/'v7_text_and_detail_polish/DISPLAY_CELLS_180.json').read_text())
assert main_cells == json.loads((OUT.parent.parent/'v8_symbols_spacing_palette/A_polygon_family/DISPLAY_CELLS_135.json').read_text())
assert cells == json.loads((OUT.parent.parent/'v8_symbols_spacing_palette/A_polygon_family/DISPLAY_CELLS_180.json').read_text())
(OUT/'DISPLAY_CELLS_135.json').write_text(json.dumps(main_cells,ensure_ascii=False,indent=2)+'\n')

analysis=[]
for tid, label in zip(TARGETS,LABELS):
    rows=[new_lookup[(rid,tid)] for rid in RECORDS]
    analysis.append({'target_id':tid,'display_label':label,'denominator':15,**counts[tid],
                     'display_scope_counts':dict(collections.Counter(r['display_scope'] for r in rows)),
                     'report_state_counts':dict(collections.Counter(r['result_reporting_state'] for r in rows))})
(OUT/'DESCRIPTIVE_COUNTS.json').write_text(json.dumps(analysis,ensure_ascii=False,indent=2)+'\n')
with (OUT/'DESCRIPTIVE_COUNTS.tsv').open('w') as fh:
    fields=['target_id','display_label','denominator']+STATUSES
    writer=csv.DictWriter(fh,fields,delimiter='\t',extrasaction='ignore')
    writer.writeheader();writer.writerows(analysis)

# Reverify the additional archived catalogue comparator used by the P008 diagram.
comparison=next(r for r in tsv(ROOT/'00_project/figure3_drafts_2026-11-29_v2/C_relations/documentary_comparisons.tsv')
                if r['comparison_id']=='08_name_conflict')
comparison_sources=json.loads(comparison['provenance_json'])
for row in comparison_sources:
    assert hashlib.sha256((ROOT/row['source_path']).read_bytes()).hexdigest()==row['source_sha256']
cat_path=ROOT/comparison_sources[1]['source_path']
cat=json.loads(cat_path.read_text())['attributes']['atcc_metadata']
assert cat['catalog_number']=='HB-283' and cat['cell_line_name'].strip()=='BF-F3'
assert 'HB-283' in lookup[('R14','T03')]['quote_text'] and 'BaF3' in lookup[('R14','T03')]['quote_text']
assert "originated from ATCC and obtained from Dr Todd Golub's lab" in lookup[('R15','T03')]['quote_text']
assert 'BaF3 cells were tested to confirm their dependence on IL-3.' == lookup[('R15','T09')]['quote_text']
assert 'Cells were not tested for mycoplasma.' == lookup[('R15','T10')]['quote_text']

checks_rows=[r for r in cells if r['target_id'] in ['T07','T08','T09','T10']]
result_cells=[r for r in checks_rows if r['result_reporting_state']=='result_stated']
assert len(result_cells)==1 and result_cells[0]['paper_id']=='P008'
assert result_cells[0]['display_scope']=='group_or_panel'
identity=[r for r in cells if r['target_id']=='T07' and r['observation_status']=='reported']
assert len(identity)==2 and all(r['display_scope']=='group_or_panel' and r['result_reporting_state']=='method_only' for r in identity)

verification={'status':'VISUAL_COMPONENT_CLOSEOUT_PENDING_ASSEMBLY','figure':qa,
  'unit':'Fixed retained source excerpt; not independent study or full article',
  'denominator':15,'original_targets':12,'display_targets':9,'display_target_ids':DISPLAY_TARGETS,'selection':'All provenance targets, IL-3 culture, and all four check targets; a post-hoc selection of the historical pilot.', 'display_cells':135,'retained_pilot_cells':180,'new_semantic_coding':False,
  'v8_all_135_display_cells_preserved_exactly':True,'v8_complete_180_cell_snapshot_preserved_exactly':True,'prior_75_display_cells_preserved_exactly':True,'v7_all_135_display_cells_preserved_exactly':True,'v7_complete_180_cell_snapshot_preserved_exactly':True,'v6_all_135_display_cells_preserved_exactly':True,'v6_complete_180_cell_snapshot_preserved_exactly':True,'v5_all_135_display_cells_preserved_exactly':True,'v5_complete_180_cell_snapshot_preserved_exactly':True,'removed_left_stubs':['R15/T09','R15/T10'],'legend_layout':'Original scope polygons; one shared check-code font in matrix and legend; exact A/B layered status keys with 1.5 mm label clearance.','raw_source_hashes_checked':sources,
  'all_nonempty_quotes_found_in_retained_excerpt':True,
  'bar_counts_recomputed_from_original_observation_status':True,
  'counts_are_post_hoc_descriptive_summaries_not_prevalence':True,
  'left_cases':[
    {'paper_id':'P008','cells':['R14/T03'],'additional_comparator':str(cat_path.relative_to(ROOT)),
     'comparator_sha256':hashlib.sha256(cat_path.read_bytes()).hexdigest(),
     'meaning':'Same catalogue key attached to different documentary cell-line names; no stock-identity conclusion.'},
    {'paper_id':'P024','cells':['R15/T03'],
     'meaning':'A single grouped cell-line subject carries distinct origin/acquisition predicates. Both links join the group midpoint; no physical transfer inferred.'}],
  'style_authority':str(STYLE.relative_to(ROOT)),
  'scope_limitations':['Historical exploratory pilot; independent human semantic reliability not established.',
    'Not harmonized with current B65 W0.','P050 is restricted to retained published main Methods.',
    'P056 uses retained author manuscript.','No inferred assay results, quality scores, prevalence, or material authentication.'],
  'source_input_sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in
      [STYLE,ATLAS/'data/ATLAS_REVIEWED_GRID_V1.tsv',ATLAS/'data/ATLAS_DISPLAY_CELLS_V1.json']}}
(OUT/'QA_AND_PROVENANCE.json').write_text(json.dumps(verification,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'out':str(OUT),'qa':qa,'counts':counts,'cells':len(cells),'raw_sources_checked':len(sources)},ensure_ascii=False))
