from pathlib import Path
from urllib.parse import unquote
import json,csv,re,hashlib,sys
B=Path(__file__).resolve().parent
ROOT=B.parents[2]
M=json.loads((B/'extraction_manifest.json').read_text(encoding='utf-8'))
C=json.loads((B/'curated_paper_records.json').read_text(encoding='utf-8'))
V=json.loads((B/'reference_verification.json').read_text(encoding='utf-8'))
checks={};errors=[]
def record(name,ok,details=None):
 checks[name]={'passed':bool(ok),'details':details}
 if not ok:errors.append(name)
required=['00_PDF_INVENTORY_AND_EXTRACTION_STATUS.md','02_MASTER_LITERATURE_MATRIX.csv','03_DETAILED_LITERATURE_SURVEY.md','04_THEMATIC_RESEARCH_COMPARISON.md','05_AI_MODELS_AND_ALGORITHMS_COMPARISON.md','06_DATASETS_AND_EVALUATION_METRICS.md','07_RESEARCH_GAPS_AND_LIMITATIONS.md','08_SPEECHAI_VS_EXISTING_RESEARCH.md','09_POTENTIAL_BASELINES_AND_EXPERIMENTS.md','10_VERIFIED_REFERENCES.bib','11_REFERENCE_AND_CITATION_AUDIT.md','12_MASTER_LITERATURE_SUMMARY.md','13_LITERATURE_REVIEW_READINESS.md']
record('required_root_outputs',all((B/x).is_file() for x in required),required)
ids=[r['id'] for r in M['records']]
record('pdf_inventory_23',len(ids)==23 and len(set(ids))==23,{'papers':len(ids),'pages':sum(r['page_count'] for r in M['records'])})
missing=[];bad_pages=[]
for r in M['records']:
 p=B/'01_INDIVIDUAL_PAPER_SUMMARIES'/f"{r['id']}_ANALYSIS.md"
 s=p.read_text(encoding='utf-8') if p.exists() else ''
 if not all(x in s for x in ['## A.','## B.','## C.','## D.',r['filename']]):missing.append(r['id'])
 for item in C[r['id']]['results']:
  # Page fields contain numbers, comma-separated pages and ranges.
  nums=[int(n) for n in re.findall(r'\d+',item[2])]
  if not nums or any(n<1 or n>r['page_count'] for n in nums):bad_pages.append([r['id'],item])
record('individual_coverage_and_original_filenames',not missing,missing)
record('numerical_result_page_bounds',not bad_pages,{'selected_findings':sum(len(c['results']) for c in C.values()),'invalid':bad_pages})
rows=list(csv.DictReader((B/'02_MASTER_LITERATURE_MATRIX.csv').open(encoding='utf-8-sig',newline='')))
record('matrix_23_unique_papers',len(rows)==23 and {x['paper_id'] for x in rows}==set(ids),len(rows))
record('matrix_no_empty_fields',all(all(value is not None and value!='' for value in row.values()) for row in rows))
record('matrix_filenames_and_dois_match',all(row['original_filename']==C[row['paper_id']]['filename'] and row['doi']==C[row['paper_id']]['doi'] for row in rows))
record('saved_crossref_23',len(V)==23 and all(x['status']=='CROSSREF_RETRIEVED' for x in V),{'requests_repeated_in_continuation':False})
bib=(B/'10_VERIFIED_REFERENCES.bib').read_text(encoding='utf-8')
keys=re.findall(r'^@\w+\{([^,]+),',bib,re.M)
dois=re.findall(r'^\s*doi\s*=\s*\{([^}]+)\}',bib,re.M)
record('bib_23_unique_entries',len(keys)==23 and len(set(keys))==23,keys)
record('bib_dois_match_verified_records',len(dois)==23 and {x.lower() for x in dois}=={x['doi_candidate'].lower() for x in V})
level=0;balanced=True
for ch in re.sub(r'^%.*$','',bib,flags=re.M):
 if ch=='{':level+=1
 elif ch=='}':level-=1
 if level<0:balanced=False
record('bib_braces_balanced',balanced and level==0,'Structural check; no venue style rendering was performed')
blocks=re.split(r'(?=^@)',bib,flags=re.M)
p03=next(x for x in blocks if x.startswith('@') and '{speechai_paper_03,' in x)
p19=next(x for x in blocks if x.startswith('@') and '{speechai_paper_19,' in x)
record('disputed_paper03_pagination_omitted',not re.search(r'^\s*pages\s*=',p03,re.M) and 'five pages' in p03)
record('paper19_final_issue_preserved',all(t in p19 for t in ['year = {2024}','volume = {30}','number = {1}','pages = {606--616}']))
missing_links=[];fence_errors=[]
mds=list(B.glob('*.md'))+list((B/'01_INDIVIDUAL_PAPER_SUMMARIES').glob('*.md'))
for p in mds:
 s=p.read_text(encoding='utf-8')
 if s.count('```')%2:fence_errors.append(p.name)
 for target in re.findall(r'\]\(([^)]+)\)',s):
  if re.match(r'^[A-Za-z]+:',target) or target.startswith('#'):continue
  path=unquote(target.split('#')[0])
  if not (p.parent/path).resolve().exists():missing_links.append([str(p.relative_to(B)),target])
record('markdown_local_links',not missing_links,missing_links)
record('markdown_fences',not fence_errors,fence_errors)
source_changes=[]
for r in M['records']:
 p=B.parent/'pdfs'/r['relative_path']
 if hashlib.sha256(p.read_bytes()).hexdigest()!=r['sha256']:source_changes.append(r['filename'])
record('original_pdf_hashes_unchanged',not source_changes,source_changes)
project_changes=[]
for r in json.loads((B/'project_context_snapshot.json').read_text(encoding='utf-8')):
 p=ROOT/r['path']
 if hashlib.sha256(p.read_bytes()).hexdigest()!=r['sha256']:project_changes.append(r['path'])
record('project_analysis_20_hashes_unchanged',not project_changes,project_changes)
# Existing source audit fingerprints cover 77 application/config files.
source_matrix=(ROOT/'research-paper/01-project-analysis/16_SOURCE_CODE_EVIDENCE_MATRIX.md').read_text(encoding='utf-8')
source_rows=re.findall(r'\| \[([^\]]+)\]\(\.\./\.\./[^)]+\) \| \d+ \| .*? \| `([0-9a-f]{64})` \|',source_matrix)
application_changes=[]
for name,digest in source_rows:
 p=ROOT/name
 if hashlib.sha256(p.read_bytes()).hexdigest()!=digest:application_changes.append(name)
record('application_source_snapshot_hashes',len(source_rows)==77 and not application_changes,{'checked':len(source_rows),'differences':application_changes,'basis':'Saved earlier project audit, including pre-existing uncommitted changes'})
# Preserve the documented scientific and citation caveats rather than marking them solved.
audit=(B/'11_REFERENCE_AND_CITATION_AUDIT.md').read_text(encoding='utf-8')
record('material_caveat_ids_preserved',all(f'PAPER_{i:02d}' in audit for i in [3,5,10,11,14,19,21]))
result={'review_date':'2026-11-12','scope':'Read-only structural/source-preservation QA plus analysis-directory report write','python_version':sys.version.split()[0],'checks':checks,'all_passed':not errors,'failures':errors,'limitations':['Does not verify scientific correctness or replicate experiments','Source table/plot visual verification remains incomplete','No PDF extraction or Crossref lookup repeated for continuation','BibTeX syntax checked structurally, not rendered by a venue bibliography style'],'counts':{'pdfs':len(ids),'local_pages':sum(r['page_count'] for r in M['records']),'individual_analyses':len(list((B/'01_INDIVIDUAL_PAPER_SUMMARIES').glob('PAPER_*_ANALYSIS.md'))),'matrix_rows':len(rows),'bib_entries':len(keys),'selected_numerical_findings':sum(len(c['results']) for c in C.values()),'markdown_files':len(mds)}}
(B/'QA_VALIDATION.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps({'all_passed':not errors,'failures':errors,'counts':result['counts']},indent=2))
