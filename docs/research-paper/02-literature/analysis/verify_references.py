from pathlib import Path
import json,re,urllib.request,urllib.parse,time
B=Path(__file__).resolve().parent
manifest=json.loads((B/'extraction_manifest.json').read_text(encoding='utf-8'))
records=[]
for r in manifest['records']:
 subj=r['metadata'].get('/Subject','')
 text=json.loads((B/'extracted_text'/f"{r['id']}.json").read_text(encoding='utf-8'))[0]['text']
 ds=re.findall(r'10\.\d{4,9}/[^\s;]+',subj+' '+text)
 doi=ds[0].rstrip('.,') if ds else None
 if r['id']=='PAPER_02':doi='10.1109/ICISE-IE64355.2024.11025451'
 if r['id']=='PAPER_21':doi='10.1109/ACCESS.2024.3429343'
 rec={'id':r['id'],'doi_candidate':doi,'checked_date':'2026-11-12'}
 if doi:
  url='https://api.crossref.org/works/'+urllib.parse.quote(doi,safe='')
  rec['query_url']=url
  try:
   req=urllib.request.Request(url,headers={'User-Agent':'SpeechAI-local-literature-audit/1.0'})
   with urllib.request.urlopen(req,timeout=25) as response:data=json.load(response)['message']
   keys=['DOI','title','author','published','published-print','published-online','container-title','publisher','volume','issue','page','type','URL','link']
   rec['status']='CROSSREF_RETRIEVED';rec['metadata']={k:data[k] for k in keys if k in data}
  except Exception as e:rec['status']='EXTERNAL_LOOKUP_FAILED';rec['error']=str(e)
 else:rec['status']='DOI_NOT_IDENTIFIED'
 records.append(rec)
 (B/'reference_verification.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
 print(rec['id'],rec['status'],doi,flush=True)
