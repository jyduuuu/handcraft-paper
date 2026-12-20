from pathlib import Path
from copy import deepcopy
from pypdf import PdfReader,PdfWriter,PageObject,Transformation
from pypdf.generic import RectangleObject
import json,hashlib,subprocess,re,xml.etree.ElementTree as ET
HERE=Path(__file__).resolve().parent;BASE=HERE.parent;PT=72/25.4
OLD=BASE/'v16_auxiliary_copy_gray_match_A/futura_medium';NEW=HERE/'futura_medium'
oldstem='Figure3C_source_statements_v16';newstem='Figure3C_source_statements_v17'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
# These two groups are the only intended rendered changes.
allowed={'text_4','text_7'};ns={'s':'http://www.w3.org/2000/svg'}
def groups(path):
 root=ET.parse(path).getroot()
 return {g.get('id'):g for g in root.findall('.//s:g',ns) if g.get('id','').startswith(('text_','patch_','line2d_'))}
a,b=groups(OLD/(oldstem+'.svg')),groups(NEW/(newstem+'.svg'));assert a.keys()==b.keys()
changed=[]
for k in a:
 sa,sb=[re.sub(rb'url\(#[^)]*\)',b'url(#CLIP)',ET.tostring(g)) for g in [a[k],b[k]]]
 if sa!=sb:
  assert k in allowed,k
  assert sa.replace(b'#7d7280',b'#302b32')==sb,k
  changed.append(k)
assert set(changed)==allowed
for name in ['DISPLAY_CELLS_135.json','DISPLAY_CELLS_180.json','DESCRIPTIVE_COUNTS.json','DESCRIPTIVE_COUNTS.tsv']:
 assert (OLD/name).read_bytes()==(NEW/name).read_bytes(),name
qa=json.loads((NEW/'QA_AND_PROVENANCE.json').read_text())['figure'];assert qa['text_bounds_check']=='passed' and not qa['text_overlap_pairs']
prior=json.loads((OLD/'QA_AND_PROVENANCE.json').read_text())['figure']
for key in ['text_geometry_mm','explanatory_prose_geometry','legend_geometry','legend_baselines_mm','header_geometry_mm','source_note_geometry','code_optical_centres']:
 assert qa[key]==prior[key],key
# Use precisely the accepted local assembly input, unaffected by other ongoing work.
AB_SOURCE=BASE/'v15_AB43_C14_reassembly/inputs/AB43.pdf'
assert sha(AB_SOURCE)=='285c9723a4e58ad4548a17b79c0509800a27a0ac0fecd01cea1ef0ad4f735302'
ab=PdfReader(AB_SOURCE).pages[0];c=PdfReader(NEW/(newstem+'.pdf')).pages[0]
p=PageObject.create_blank_page(width=180*PT,height=377.68*PT)
def merge_region(dest,source,bottom,top,dest_bottom):
 s=deepcopy(source);s.cropbox=RectangleObject([0,bottom*PT,180*PT,top*PT]);s.trimbox=deepcopy(s.cropbox)
 dest.merge_transformed_page(s,Transformation().translate(ty=(dest_bottom-bottom)*PT))
merge_region(p,ab,134.18,244.68,267.18)
merge_region(p,ab,1.5,132.68,136)
merge_region(p,c,0,136,0)
w=PdfWriter();w.add_page(p);w.add_metadata({'/Title':'Figure 3 ABC: source-row labels differentiated from auxiliary prose','/Subject':'Stable native-scale assembly candidate; final journal placement remains open.'})
full=HERE/'Figure3_ABC_source_labels_candidate.pdf'
with full.open('wb') as f:w.write(f)
# Render actual PDFs, not only the plotting-library PNG export.
for pdf,out,width in [(full,HERE/'Figure3_ABC_source_labels_candidate',1800),(NEW/(newstem+'.pdf'),HERE/'Figure3C_source_labels_PDF_preview',1800)]:
 subprocess.run(['pdftoppm','-scale-to-x',str(width),'-scale-to-y','-1','-singlefile','-png',str(pdf),str(out)],check=True)
receipt={'status':'TECHNICAL_CHECKS_PASS_PENDING_VISUAL_READBACK','only_rendered_changes':changed,'source_row_label_gray':'#302B32','previous_source_row_label_gray':'#7D7280','auxiliary_prose_gray_unchanged':'#73767D',
 'all_other_SVG_text_shapes_and_lines_unchanged':True,'all_text_geometry_identical_to_C16':True,'source_data_and_counts_byte_identical':True,'new_text_bounds_or_overlap_errors':False,
 'AB_source_sha256':sha(AB_SOURCE),'AB_unchanged':True,'C_pdf_sha256':sha(NEW/(newstem+'.pdf')),'assembled_pdf_sha256':sha(full),'spacing_and_scale_unchanged':True,'native_mm':[180,377.68],'journal_placement_final':False}
(HERE/'CHANGE_AND_QA.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(receipt,ensure_ascii=False,indent=2))
