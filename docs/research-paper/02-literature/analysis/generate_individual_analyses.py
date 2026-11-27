from pathlib import Path
import json,csv,re,hashlib,collections,html
B=Path(__file__).resolve().parent
manifest=json.loads((B/'extraction_manifest.json').read_text(encoding='utf-8'))
verify={x['id']:x for x in json.loads((B/'reference_verification.json').read_text(encoding='utf-8'))}
curated=json.loads((B/'curated_paper_records.json').read_text(encoding='utf-8'))
S=B/'01_INDIVIDUAL_PAPER_SUMMARIES';S.mkdir(exist_ok=True)
header="""> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.\n\n"""
rows=[];bibs=[];audit=[]
for r in manifest['records']:
 ident=r['id'];c=curated[ident];v=verify[ident];m=v.get('metadata',{})
 title=r['metadata'].get('/Title') or (m.get('title') or ['NOT REPORTED'])[0]
 title=html.unescape(title)
 authors=[(' '.join([a.get('given',''),a.get('family','')])).strip() for a in m.get('author',[])]
 # Preserve printed name order/initials where Crossref splits them unusually.
 if ident=='PAPER_06':authors=['Suketha','Vrinda U N','Thejaswini K','Brundha Hegde','Khushi Rai']
 if ident=='PAPER_13':authors=['Kanagamalliga S','Vinayagam P','Sowmithra R','Reshma S']
 if ident=='PAPER_17':authors=['M. Sree Sai Bandhavi','Y. Gireesha','A. Navya Sree','Y. Bhavya Sree','Bala Gangadhara Gutam']
 if ident=='PAPER_23':authors=['Wang Xiaoyu']
 year=(m.get('published',{}).get('date-parts') or [['NOT REPORTED']])[0][0]
 venue=(m.get('container-title') or ['NOT REPORTED'])[0];volume=m.get('volume','NOT REPORTED');issue=m.get('issue','NOT REPORTED');pages=m.get('page','NOT REPORTED')
 note='PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED.'
 if ident=='PAPER_19':
  year=2024;volume='30';issue='1';pages='606-616';note+=' Final local journal version overrides early-access Crossref year/pagination. Primary author institutional record confirms 2024,30(1),606-616.'
 if ident=='PAPER_03':note+=' Crossref pagination 1-6 conflicts with the five-page local file; the file may be incomplete or pagination metadata may differ. Body content was extracted; completeness beyond local pages is NOT VERIFIED.'
 doi=v.get('doi_candidate');url='https://doi.org/'+doi if doi else 'NOT VERIFIED'
 c.update(title=title,authors=authors,year=year,venue=venue,volume=volume,issue=issue,published_pages=pages,doi=doi,url=url,filename=r['filename'],page_count=r['page_count'],metadata_note=note)
 body=header+f"# {ident}: {title}\n\n## A. Bibliographic information\n\n| Field | Verified value / qualification |\n|---|---|\n"
 fields={'Original PDF filename':f"`{r['filename']}`",'Local PDF':f"[Open original](../../pdfs/{r['relative_path'].replace(' ','%20')})",'Local page count':str(r['page_count']),'Authors, all as recorded':'; '.join(authors),'Title':title,'Year used for citation':str(year),'Journal / conference':venue,'Publisher':m.get('publisher','NOT REPORTED'),'Volume / issue':f'{volume} / {issue}','Published page range':pages,'DOI':doi or 'NOT VERIFIED','Verified DOI URL':f'[{doi}]({url})' if doi else 'NOT VERIFIED','External verification':f"[Crossref metadata]({v.get('query_url','')}) retrieved; identity cross-check against PDF",'Research domain':c['domain'],'Study type':c['kind'],'Metadata caveats':note}
 for key,value in fields.items():body+=f'| {key} | {value} |\n'
 body+='\n## B. Research content and critical analysis\n\n'
 for label,key in [('Research problem','problem'),('Motivation, objectives and research questions','questions'),('Proposed methodology / models','method'),('System architecture','architecture'),('Preprocessing and feature extraction','preprocess'),('Dataset names, sizes and characteristics','data'),('Training, validation and testing','training'),('Evaluation metrics','metrics')]:body+=f'### {label}\n\n{c[key]}\n\n'
 body+='### Author-reported numerical findings\n\n'
 if c['results']:
  body+='| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |\n|---|---|---|---|\n'
  for endpoint,value,evidence,limit in c['results']:body+=f'| {endpoint} | {value} | {evidence} | {limit} |\n'
 else:body+='No new numerical predictive benchmark was established. Dataset/model accuracy, cohort outcome and comparable effect sizes: **NOT REPORTED**.\n'
 body+='\nAll values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.\n\n'
 for label,key in [('Main findings / contribution claimed by authors','findings'),('Strengths - reviewer assessment','strengths'),('Limitations and reporting issues - reviewer assessment','limitations'),('Future work proposed by authors','future')]:body+=f'### {label}\n\n{c[key]}\n\n'
 body+='## C. Relationship to the implemented SpeechAI project\n\n'+c['relevance']+'\n\n**Potential baseline (proposed, not implemented here):** '+c['baseline']+'\n\n**Evidence needed before comparison:** '+c['needs']+'\n\n**Review relevance:** '+c['priority']+'.\n\n'
 body+='The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.\n\n'
 body+='## D. Extraction and evidence tracking\n\n'
 body+=f"Source identity: `{r['filename']}`; SHA-256 `{r['sha256']}`. [Page-numbered extraction](../extracted_text/{ident}.txt); [structured pages](../extracted_text/{ident}.json). pypdf layout and plain passes were compared.\n\n"
 body+='| PDF page | Retained text characters | Embedded images | Verification flags |\n|---|---:|---:|---|\n'
 for pg in r['pages']:
  flags=list(pg['flags'])
  if pg['images']:flags.append('FIGURE/IMAGE VISUAL CHECK; images are not OCR text')
  body+=f"| {pg['page']} | {pg['characters']} | {pg['images']} | {'; '.join(flags) or 'Text extracted; layout still requires checking before precise table reuse'} |\n"
 body+='\nNo page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.\n\n'
 body+='### Citation and evidence rule\n\nUse this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.\n'
 (S/f'{ident}_ANALYSIS.md').write_text(body,encoding='utf-8')
 resultstring='; '.join(f'{x[0]}: {x[1]} (PDF p.{x[2]}; {x[3]})' for x in c['results']) or 'NOT REPORTED - no new predictive result'
 rows.append({'paper_id':ident,'original_filename':r['filename'],'pdf_pages':r['page_count'],'title':title,'authors':'; '.join(authors),'year':year,'venue':venue,'publisher':m.get('publisher','NOT REPORTED'),'volume':volume,'issue':issue,'published_pages':pages,'doi':doi,'verified_url':url,'external_status':v['status'],'research_domain':c['domain'],'study_type':c['kind'],'research_problem':c['problem'],'models_and_method':c['method'],'preprocessing':c['preprocess'],'datasets':c['data'],'training_and_test':c['training'],'metrics':c['metrics'],'reported_results_with_pages':resultstring,'strengths':c['strengths'],'limitations':c['limitations'],'author_future_work':c['future'],'speechai_relevance':c['relevance'],'potential_baselines':c['baseline'],'comparison_evidence_needed':c['needs'],'metadata_caveats':note,'pdf_sha256':r['sha256'],'analysis_file':f'01_INDIVIDUAL_PAPER_SUMMARIES/{ident}_ANALYSIS.md'})
 # Literal full author strings retain printed order and avoid guessing surname expansions.
 authorbib=' and '.join('{'+a+'}' for a in authors)
 entrytype='article' if m.get('type')=='journal-article' else 'inproceedings'
 fields={'title':'{'+title+'}','author':authorbib,'year':str(year),'journal' if entrytype=='article' else 'booktitle':venue,'publisher':m.get('publisher','IEEE'),'doi':doi,'url':url}
 if pages!='NOT REPORTED':fields['pages']=pages.replace('-','--')
 if volume!='NOT REPORTED':fields['volume']=volume
 if issue!='NOT REPORTED':fields['number']=issue
 if ident=='PAPER_03':fields.pop('pages',None)
 if ident=='PAPER_03':fields['note']='Supplied PDF has five pages; Crossref lists pages 1-6. Pagination omitted pending reconciliation.'
 if ident=='PAPER_19':fields['note']='Final journal version: 2024, volume 30, issue 1, pages 606-616; DOI includes 2023 early-access year.'
 bib='% '+ident+'; verified against supplied PDF and Crossref; see citation audit for caveats.\n@'+entrytype+'{speechai_'+ident.lower()+',\n'
 for k,value in fields.items():
  if value:bib+=f'  {k} = '+'{'+str(value).replace('&',r'\&')+'},\n'
 bib+='}\n';bibs.append(bib)
 audit.append((ident,note))
with (B/'02_MASTER_LITERATURE_MATRIX.csv').open('w',newline='',encoding='utf-8-sig') as f:
 writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
(B/'10_VERIFIED_REFERENCES.bib').write_text('% Verified bibliographic identity does not imply validated scientific results.\n% Literal author strings preserve printed initials/name ordering.\n\n'+'\n'.join(bibs),encoding='utf-8')
(B/'curated_paper_records.json').write_text(json.dumps(curated,ensure_ascii=False,indent=2),encoding='utf-8')
print('Generated',len(rows),'individual analyses, matrix rows and BibTeX entries')
