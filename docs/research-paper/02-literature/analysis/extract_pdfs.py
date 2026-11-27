from pathlib import Path
import sys,json,hashlib,re
BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(BASE/'_tools'))
import pypdf
ROOT=BASE.parent/'pdfs'
OUT=BASE/'extracted_text'
OUT.mkdir(exist_ok=True)
records=[]
for i,p in enumerate(sorted(ROOT.rglob('*.pdf'),key=lambda p:p.relative_to(ROOT).as_posix().lower()),1):
 record={'id':f'PAPER_{i:02d}','filename':p.name,'relative_path':p.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'pages':[]}
 try:
  doc=pypdf.PdfReader(p)
  record['metadata']=dict(doc.metadata or {})
  record['page_count']=len(doc.pages)
  texts=[]
  for n,page in enumerate(doc.pages,1):
   text=page.extract_text(extraction_mode="layout") or ""
   images=len(page.images)
   flags=[]
   if len(re.sub(r'\s','',text))<80:flags.append('LOW_TEXT_SCAN_OR_GRAPHICS_CHECK')
   if '\ufffd' in text:flags.append('REPLACEMENT_CHARACTERS')
   if re.search(r'\b(table|TABLE)\s*[IVX0-9]',text):flags.append('TABLE_VISUAL_CHECK')
   record['pages'].append({'page':n,'characters':len(text),'images':images,'flags':flags})
   texts.append({'page':n,'text':text})
  record['status']='EXTRACTED'
  (OUT/f"{record['id']}.json").write_text(json.dumps(texts,ensure_ascii=False,indent=2),encoding='utf-8')
  (OUT/f"{record['id']}.txt").write_text('\n\n'.join(f"===== PDF PAGE {x['page']} =====\n{x['text']}" for x in texts),encoding='utf-8')
 except Exception as e:record['status']='FAILED';record['error']=str(e)
 records.append(record)
 print(record['id'],record.get('page_count'),record['status'],p.name)
(BASE/'extraction_manifest.json').write_text(json.dumps({'parser':'pypdf','parser_version':pypdf.__version__,'records':records},ensure_ascii=False,indent=2),encoding='utf-8')
