from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import csv,hashlib,json,sys,platform,zipfile
P=Path(__file__).resolve().parent
ROOT=P.parents[2]
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def dump(n,d):(P/n).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
v=json.loads((P/'VERIFICATION.json').read_text());q=json.loads((P/'BUILD_QA.json').read_text())
assert v['status']=='TECHNICALLY_VERIFIED_CANDIDATE_NOT_ADOPTED' and all(v['checks'].values())
h=sha(P/'Figure3_AB_refined.pdf');assert h==v['PDF_sha256']
assert h in (P/'INDEPENDENT_AI_REVIEW.md').read_text()
for n,x in q['output_sha256'].items():assert sha(P/n)==x,n
rows=list(csv.DictReader((P/'SOURCE_DATA_MAPPING.tsv').open(),delimiter='\t'))
for row in rows:assert sha(P/row['input_path'])==row['input_sha256'],row['input_path']
style=json.loads((P/'inputs/shared_style.json').read_text())
dump('ENVIRONMENT.json',{'python':sys.version,'executable':sys.executable,'platform':platform.platform(),'fonts':{k:{'path':style[k],'sha256':sha(style[k])} for k in ['font_regular_path','font_bold_path']}})
closure={'MANIFEST.json','MANIFEST_SHA256.txt','SHA256SUMS.txt','STABILITY.json'}
def members():return [f for f in sorted(P.rglob('*')) if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.') and f.relative_to(P).as_posix() not in closure]
zname='SOURCE_DATA_AND_CODE.zip'
zfiles=[f for f in members() if f.name!=zname and (f.suffix in ['.py','.md','.json','.tsv','.csv','.txt'] or f.is_relative_to(P/'inputs') or f.is_relative_to(P/'annotation_audit'))]
with zipfile.ZipFile(P/zname,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for f in zfiles:z.write(f,f.relative_to(P).as_posix())
with zipfile.ZipFile(P/zname) as z:
 assert z.testzip() is None
 for f in zfiles:assert hashlib.sha256(z.read(f.relative_to(P).as_posix())).hexdigest()==sha(f)
files={f.relative_to(P).as_posix():{'sha256':sha(f),'bytes':f.stat().st_size} for f in members()}
manifest={'figure_id':'Figure 3','panel_ids':['A','B','C'],'rendered_panels':['A','B'],'candidate':P.name,'status':'TECHNICAL_AND_INDEPENDENT_AI_READBACK_COMPLETE_NOT_AUTHOR_ADOPTED','C_status':'NOT_RENDERED_NOT_MODIFIED_NOT_APPROVED','created_at':datetime.now(ZoneInfo('Asia/Shanghai')).isoformat(),'baseline':'../41_AB_unresolved_edge_rule_key_v1','composite_pdf_sha256':h,'native_dimensions_mm':{'AB':q['page_mm'],'A':[180,112],'B':[180,q['page_mm'][1]-112]},'complete_ABC_geometry_locked':False,'source_mapping_rows':len(rows),'caption':'CAPTION_AB_EN.md','reproduction':'REPRODUCTION.md','technical_checks':len(v['checks']),'review':'INDEPENDENT_AI_REVIEW.md','metrics':v['metrics'],'data_counts':{'archive_ids':13147,'positioned_ids':12883,'unplaced_ids':264,'source_coded_records':65,'strict_map_matches':63,'matrix_states':1560},'files':files,'closure_exclusions':sorted(closure)}
dump('MANIFEST.json',manifest)
(P/'MANIFEST_SHA256.txt').write_text(sha(P/'MANIFEST.json')+'  MANIFEST.json\n')
fs=[f for f in sorted(P.rglob('*')) if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.') and f.relative_to(P).as_posix() not in {'SHA256SUMS.txt','STABILITY.json'}]
(P/'SHA256SUMS.txt').write_text(''.join(sha(f)+'  '+f.relative_to(P).as_posix()+'\n' for f in fs))
fs.append(P/'SHA256SUMS.txt');one={f.relative_to(P).as_posix():sha(f) for f in fs}
for n,m in files.items():assert sha(P/n)==m['sha256'],n
two={f.relative_to(P).as_posix():sha(f) for f in fs};assert one==two
dump('STABILITY.json',{'status':'PASS_STABLE_CANDIDATE_NOT_ADOPTED','pdf_sha256':h,'manifest_sha256':sha(P/'MANIFEST.json'),'file_count':len(two),'source_zip_members':len(zfiles),'two_reads_identical':True,'C_modified':False,'manuscript_modified':False,'snapshot_sha256':two})
print(json.dumps({'pdf_sha256':h,'manifest_sha256':sha(P/'MANIFEST.json'),'files':len(two),'zip_members':len(zfiles),'checks':len(v['checks']),'status':'PASS_STABLE_CANDIDATE_NOT_ADOPTED'},indent=2))
