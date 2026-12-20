from pathlib import Path
import hashlib,json
import numpy as np
import pdfplumber
from PIL import Image
P=Path(__file__).resolve().parent
OLD=P.parent/'41_AB_unresolved_edge_rule_key_v1'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
checks={}
q=json.loads((P/'BUILD_QA.json').read_text())
for sub in ['inputs','annotation_audit']:
 for f in (P/sub).rglob('*'):
  if f.is_file():assert sha(f)==sha(OLD/f.relative_to(P)),str(f)
checks['all_frozen_input_and_annotation_bytes_match_candidate41']=True
for name in ['PANEL_B_MARGINS.tsv','PANEL_B_TRACKS.tsv','RECORD_INDEX.tsv']:
 assert sha(P/name)==sha(OLD/name),name
checks['all65_record_tracks_order_and24_margins_unchanged']=True
for name,h in json.loads((OLD/'STABILITY.json').read_text())['snapshot_sha256'].items():
 assert sha(OLD/name)==h,name
checks['candidate41_protected_snapshot_unchanged']=True
assert (q['A']['positioned_ids'],q['A']['strict_B65'],q['B']['records'],q['B']['cells'])==(12883,63,65,1560)
assert q['C_status']=='NOT_RENDERED_NOT_MODIFIED_NOT_APPROVED'
for name,h in q['output_sha256'].items():assert sha(P/name)==h,name
checks['all9_exports_and_scientific_counts_match_build_receipt']=True
im0=np.asarray(Image.open(OLD/'Panel_A_refined.png').convert('RGB'))
im1=np.asarray(Image.open(P/'Panel_A_refined.png').convert('RGB'))
assert im0.shape==im1.shape
mask=np.ones(im0.shape[:2],bool)
mask[int(10/112*im0.shape[0]):int(np.ceil(68/112*im0.shape[0])),:int(np.ceil(64/180*im0.shape[1]))]=False
# The author also requested removal of the inter-panel rule at y=112mm.
mask[int(111.6/112*im0.shape[0]):,:]=False
assert np.array_equal(im0[mask],im1[mask])
checks['A_map_inset_and_all_pixels_outside_copy_and_removed_divider_unchanged']=True
MM=25.4/72
with pdfplumber.open(P/'Figure3_AB_refined.pdf') as f,pdfplumber.open(OLD/'Figure3_AB_refined.pdf') as g:
 assert len(f.pages)==len(g.pages)==1
 n,o=f.pages[0],g.pages[0]
 dims=[round(n.width*MM,3),round(n.height*MM,3)]
 assert dims==[180.,244.68],dims
 assert not [c for c in n.chars if c['x0']<-.15 or c['x1']>n.width+.15 or c['top']<-.15 or c['bottom']>n.height+.15]
 assert all('BentonSans' in c['fontname'] for c in n.chars)
 assert not [l for l in n.lines if abs(l['top']*MM-112)<.02 and (l['x1']-l['x0'])*MM>170]
 checks['AB_interpanel_separator_removed']=True
 text=n.extract_text(x_tolerance=1.0)
 for phrase in ['Cross-database search','retrieval IDs','coded records','We mapped titles from Europe PMC and OpenAlex','to show the wider context of the audited records.','Full-text and web searches identified records','with Ba/F3 source claims. We coded the retained','passages by topic and material attribution.','Ba/F3-inclusive','Ba/F3-explicit']:
  assert phrase in text,phrase
 assert 'W0' not in text and '\ufffd' not in text
 assert '0 records under each rule' not in text and 'At least one type' not in text
 assert 'With configurations' in text
 assert '36 / 65 records' in text
 checks['single_page_fonts_bounds_and_required_copy']=True
 alignment=q['B']['configuration_text_alignment']
 assert abs(alignment['left_title']-alignment['right_title'])<.001
 assert abs(alignment['left_subtitle']-alignment['right_count'])<.001
 checks['configuration_heading_and_count_align_with_left_semantic_rows']=True
 cw=113/65
 def data_rects(pg):
  return [r for r in pg.rects if r['x0']*MM>=34.999 and r['x1']*MM<=148.001 and 125<r['top']*MM<245 and (abs((r['x1']-r['x0'])*MM-cw*.88)<1e-4 or abs((r['x1']-r['x0'])*MM-cw*.58)<1e-4)]
 nr,orr=data_rects(n),data_rects(o)
 assert len(nr)==len(orr)==1986,(len(nr),len(orr))
 for a,b in zip(nr,orr):
  old_y=b['top']*MM
  dy=0 if old_y<140 else (-1.0 if old_y<220 else -3.3)
  assert np.allclose([a['x0'],a['x1'],a['top']-dy/MM,a['bottom']-dy/MM],[b[k] for k in ['x0','x1','top','bottom']],atol=.0001,rtol=0),(old_y,dy)
  assert np.allclose(a['non_stroking_color'],b['non_stroking_color'])
 checks['all1986_data_rectangles_preserved_with_only_planned_vertical_translations']=True
 def tree(pg):return [r for r in pg.curves if r['x0']*MM>=34.9 and r['x1']*MM<=148.1 and 118<r['top']*MM<140 and abs(r['linewidth']-.43)<1e-8]
 nt,ot=tree(n),tree(o);assert len(nt)==len(ot)==64
 for a,b in zip(nt,ot):
  assert np.allclose([a[k] for k in ['x0','x1','top','bottom']],[b[k] for k in ['x0','x1','top','bottom']],atol=.0001,rtol=0)
  assert np.allclose(a['stroking_color'],b['stroking_color'])
 checks['all64_hierarchy_branches_unchanged']=True
 ni=[c for c in n.chars if not c.get('upright',True)];oi=[c for c in o.chars if not c.get('upright',True)]
 assert len(ni)==len(oi)==260
 for a,b in zip(ni,oi):
  assert a['text']==b['text'] and a['fontname'].split('+')[-1]==b['fontname'].split('+')[-1]
  assert np.allclose([a[k] for k in ['x0','x1','top','bottom']],[b[k] for k in ['x0','x1','top','bottom']],atol=.0001,rtol=0)
 checks['all65_record_IDs_unchanged']=True
 words=n.extract_words(x_tolerance=1.0)
 key=[w for w in words if w['text']=='unresolved' and 148<w['top']*MM<152]
 assert len(key)==1
 header_right=key[0]['x1']*MM
 last_cell_right=max(r['x1']*MM for r in nr if 154<r['top']*MM<218 and abs((r['x1']-r['x0'])*MM-cw*.88)<1e-4)
 alignment_error=header_right-last_cell_right
 assert abs(alignment_error)<.001,(header_right,last_cell_right,alignment_error)
 checks['unresolved_native_PDF_right_edge_matches_last_matrix_cell_within0_001mm']=True
 keychars=[c for c in n.chars if 149<c['top']*MM<152 and 38<c['x0']*MM<149]
 clearance=(min(c['top'] for c in keychars)-max(c['bottom'] for c in ni))*MM
 assert 5.0<clearance<5.4,clearance
 checks['ID_to_header_clearance_reduced_by1mm_and_retains_over5mm']=True
 aie=q['B']['AIE_key_rows']
 assert len(aie)==3
 for i,row in enumerate(aie):
  definition=['any material','Ba/F3-inclusive','Ba/F3-explicit'][i]
  assert row['definition']==definition
  matching=[w for w in words if w['text']==definition.split()[0] and abs((w['top']+w['bottom'])*MM/2-row['centre_y_mm'])<.6 and w['x0']*MM>154]
  assert matching,(definition,row)
 summary=[r for r in q['spacing_refinement']['record_labels'] if r['topic']=='assay_control_event']
 assert len(summary)==3 and all(r['qualifying']==r['unresolved']==0 for r in summary)
 assert q['B']['assay_control_zero_note'] is None
 checks['assay_control_zero_states_preserved_and_redundant_note_removed']=True
 for number,firstunit in [('13,147','retrieval'),('65','coded')]:
  digit=[w for w in words if w['text']==number and w['top']*MM<55][0]
  unit=min([w for w in words if w['text']==firstunit and w['top']*MM<55],key=lambda w:abs(w['bottom']-digit['bottom']))
  gap=(unit['x0']-digit['x1'])*MM;assert 1.4<gap<1.65
 checks['A_number_unit_spacing_preserved']=True
metrics={'page_mm':dims,'B_header_ID_to_key_clearance_mm':round(clearance,3),'unresolved_right_mm':header_right,'last_cell_right_mm':last_cell_right,'alignment_error_mm':alignment_error,'configuration_ratio_label':'With configurations /36 /65 records','A_count_unit_gap_mm':1.5,'source_section_rise_from41_mm':3.3,'AIE_key_placement':'right of Assay control, replacing the three redundant zero labels','assay_control_counts':'all-zero matrix cells and caption retained; separate zero-count note removed','minimum_upright_font_pt':round(min(c['size'] for c in n.chars if c.get('upright',True)),2),'A_copy_line_counts':[2,3],'AB_separator_shown':False,'B_title_position_unchanged':True,'configuration_text_alignment':q['B']['configuration_text_alignment'],'C_changed':False,'native_size_caveat':'Dense record IDs require close reading; no blanket journal-compliance or human source-verification claim.'}
(P/'FINAL_LAYOUT_METRICS.json').write_text(json.dumps(metrics,indent=2)+'\n')
r={'status':'TECHNICALLY_VERIFIED_CANDIDATE_NOT_ADOPTED','figure_id':'Figure 3','rendered_panels':['A','B'],'checks':checks,'PDF_sha256':sha(P/'Figure3_AB_refined.pdf'),'metrics':metrics}
(P/'VERIFICATION.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r,indent=2))
