"""Render one controlled manuscript into reading and authoring formats. No application imports."""
from pathlib import Path
import json, re, html, zipfile, os, sys, textwrap
from xml.sax.saxutils import escape as xe
OUT=Path(__file__).resolve().parent
sys.dont_write_bytecode=True
os.environ['MPLCONFIGDIR']=str(OUT/'render-cache')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from PIL import Image
from matplotlib.textpath import TextToPath
from matplotlib.font_manager import FontProperties
D=json.loads((OUT/'manuscript_blocks.json').read_text(encoding='utf-8'))
B=D['blocks']; title=D['title']
# Markdown and self-contained-by-relative-assets HTML reading versions.
md=['# '+title,'','Draft for author review. Evidence audit: 12 November 2026. Author details and target venue pending.','']
ht=['<!doctype html><html><head><meta charset="utf-8"><title>SpeechAI manuscript</title><style>body{font:11pt Georgia,serif;line-height:1.45;max-width:175mm;margin:20mm auto;color:#111}h1{font-size:20pt}h2{font-size:14pt}h3{font-size:12pt}table{width:100%;border-collapse:collapse;font-size:9pt}td,th{border-bottom:1px solid #bbb;text-align:left;padding:6px;vertical-align:top}img{max-width:100%;max-height:150mm}figure{margin:16px 0}figcaption,.caption{font-size:9pt}.equation{font:10pt Consolas,monospace;overflow-wrap:anywhere;padding:10px 0}@media print{body{margin:0;max-width:none}h2,h3{break-after:avoid}tr,figure{break-inside:avoid}}</style></head><body><h1>'+html.escape(title)+'</h1><p><em>Author-review draft; author details and target venue pending.</em></p>']
for b in B:
 k=b['kind'];s=b.get('text','')
 if k=='heading':
  lev=3 if re.match(r'\d+\.\d+',s) else 2;md+=['#'*lev+' '+s,''];ht+=['<h%d>%s</h%d>'%(lev,html.escape(s),lev)]
 elif k=='paragraph':md+=[s,''];ht+=['<p>'+html.escape(s)+'</p>']
 elif k=='equation':md+=['$$',b['tex']+r'\tag{'+str(b['number'])+'}','$$','',b['text'],''];ht+=['<div class="equation">('+str(b['number'])+') '+html.escape(s)+'</div>']
 elif k=='table':
  md +=[b['caption'],'','| '+' | '.join(b['headers'])+' |','| '+' | '.join(['---']*len(b['headers']))+' |']+['| '+' | '.join(r)+' |' for r in b['rows']]+['']
  ht+=['<p class="caption">'+html.escape(b['caption'])+'</p><table><thead><tr>'+''.join('<th>'+html.escape(c)+'</th>' for c in b['headers'])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+html.escape(c)+'</td>' for c in r)+'</tr>' for r in b['rows'])+'</tbody></table>']
 elif k=='figure':md+=['!['+b['caption']+']('+b['file']+'.png)','','*'+b['caption']+'*',''];ht+=['<figure><img src="'+b['file']+'.png" alt="'+html.escape(b['caption'])+'"><figcaption>'+html.escape(b['caption'])+'</figcaption></figure>']
 elif k=='reference':md+=[f"[{b['number']}] {s}",''];ht+=['<p>['+str(b['number'])+'] '+html.escape(s)+'</p>']
(OUT/'SpeechAI_Manuscript.md').write_text('\n'.join(md),encoding='utf-8')
(OUT/'SpeechAI_Manuscript.html').write_text('\n'.join(ht)+ '</body></html>',encoding='utf-8')
# Native Springer Nature single-column LaTeX; bibliography is embedded for stable numbered cross-references.
def esc(s):
 for a,z in [('\\',r'\textbackslash{}'),('&',r'\&'),('%',r'\%'),('$',r'\$'),('#',r'\#'),('_',r'\_')]:s=s.replace(a,z)
 return s
keys={r['number']:r['key'] for r in D['references']}
def latex(s):
 s=esc(s)
 return re.sub(r'\[(\d+(?:,\d+)*)\]',lambda m:(r'\cite{'+','.join(keys[int(v)] for v in m[1].split(','))+'}') if all(int(v) in keys for v in m[1].split(',')) else m[0],s)
abstract=next(B[i+1]['text'] for i,b in enumerate(B) if b['kind']=='heading' and b['text']=='Abstract')
keywords=next(B[i+1]['text'] for i,b in enumerate(B) if b['kind']=='heading' and b['text']=='Keywords')
tex=[r'\documentclass[pdflatex,sn-mathphys-num]{sn-jnl}',r'\usepackage{graphicx}',r'\usepackage{amsmath,amssymb}',r'\usepackage{booktabs,tabularx}',r'\usepackage{url}',r'\begin{document}',r'\title{'+esc(title)+'}',r'\author{\fnm{Author details} \sur{pending}}',r'\affil{\orgname{Affiliation pending author confirmation}}',r'\abstract{'+latex(abstract)+'}',r'\keywords{'+esc(keywords)+'}',r'\maketitle']
active=False;inrefs=False
for b in B:
 k=b['kind'];s=b.get('text','')
 if k=='heading':
  if s.startswith('1 Introduction'):active=True
  if not active:continue
  if s=='References':tex +=[r'\begin{thebibliography}{25}'];inrefs=True;continue
  m=re.match(r'\d+\.\d+\s+(.*)',s)
  tex +=[(r'\subsection{' if m else r'\section{')+esc(m[1] if m else re.sub(r'^\d+\s+','',s))+'}'];continue
 if not active:continue
 if k=='paragraph':tex +=[latex(s),'']
 elif k=='equation':tex +=[r'\begin{equation}',b['tex'],r'\label{eq:'+str(b['number'])+'}',r'\end{equation}']
 elif k=='figure':tex +=[r'\begin{figure}[htbp]',r'\centering',r'\includegraphics[width=0.92\textwidth,height=0.49\textheight,keepaspectratio]{'+b['file']+'.pdf}',r'\caption{'+esc(re.sub(r'^Figure \d+\. ','',b['caption']))+'}',r'\label{fig:'+str(b['number'])+'}',r'\end{figure}']
 elif k=='table':
  tex +=[r'\begin{table}[htbp]',r'\caption{'+esc(re.sub(r'^Table \d+\. ','',b['caption']))+'}',r'\small',r'\begin{tabularx}{\textwidth}{@{}'+('X'*len(b['headers']))+r'@{}}',r'\toprule',' & '.join(esc(c) for c in b['headers'])+r' \\',r'\midrule']
  tex +=[' & '.join(latex(c) for c in row)+r' \\' for row in b['rows']];tex +=[r'\bottomrule',r'\end{tabularx}',r'\end{table}']
 elif k=='reference':
  # Protect URLs as URLs rather than applying text underscore escaping.
  parts=re.split(r'(https?://\S+)',s);value=''.join(r'\url{'+v+'}' if v.startswith('http') else esc(v) for v in parts)
  tex +=[r'\bibitem{'+b['key']+'} '+value]
if inrefs:tex +=[r'\end{thebibliography}']
tex +=[r'\end{document}'];(OUT/'SpeechAI_Manuscript.tex').write_text('\n'.join(tex),encoding='utf-8')
# WordprocessingML package: editable single-column paragraphs/tables, native math objects and embedded figures.
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
def run(s,bold=False):return '<w:r>'+('<w:rPr><w:b/></w:rPr>' if bold else '')+'<w:t xml:space="preserve">'+xe(s)+'</w:t></w:r>'
def para(s,style='Normal'):return '<w:p><w:pPr><w:pStyle w:val="'+style+'"/></w:pPr>'+run(s)+'</w:p>'
body=[para(title,'Title'),para('Author-review draft. Author details and target venue pending.','Subtitle')];media={};rels=[]
for b in B:
 k=b['kind'];s=b.get('text','')
 if k=='heading':body.append(para(s,'Heading2' if re.match(r'\d+\.\d+',s) else 'Heading1'))
 elif k=='paragraph':body.append(para(s))
 elif k=='equation':body.append('<w:p><w:pPr><w:jc w:val="center"/></w:pPr><m:oMathPara><m:oMath><m:r><m:t>'+xe('('+str(b['number'])+') '+s)+'</m:t></m:r></m:oMath></m:oMathPara></w:p>')
 elif k=='reference':body.append(para('['+str(b['number'])+'] '+s,'Reference'))
 elif k=='table':
  body.append(para(b['caption'],'Caption'));rows=[b['headers']]+b['rows'];tab=['<w:tbl><w:tblPr><w:tblW w:w="0" w:type="auto"/><w:tblBorders><w:top w:val="single" w:sz="4"/><w:bottom w:val="single" w:sz="4"/><w:insideH w:val="single" w:sz="2"/></w:tblBorders></w:tblPr><w:tblGrid>'+''.join('<w:gridCol w:w="3100"/>' for c in b['headers'])+'</w:tblGrid>']
  for j,row in enumerate(rows):tab.append('<w:tr>'+('<w:trPr><w:tblHeader/></w:trPr>' if j==0 else '')+''.join('<w:tc><w:tcPr><w:tcW w:w="3100" w:type="dxa"/></w:tcPr><w:p>'+run(c,j==0)+'</w:p></w:tc>' for c in row)+'</w:tr>')
  body.append(''.join(tab)+'</w:tbl>')
 elif k=='figure':
  rid='rIdImage'+str(b['number']);fname=b['file']+'.png';media[fname]=(OUT/fname).read_bytes();rels.append('<Relationship Id="'+rid+'" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/'+fname+'"/>')
  im=Image.open(OUT/fname);cx=5600000;cy=int(cx*im.height/im.width);n=b['number']
  body.append(f'<w:p><w:r><w:drawing><wp:inline><wp:extent cx="{cx}" cy="{cy}"/><wp:docPr id="{n}" name="Figure {n}"/><a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic><pic:nvPicPr><pic:cNvPr id="{n}" name="{fname}"/><pic:cNvPicPr/></pic:nvPicPr><pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill><pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>');body.append(para(b['caption'],'Caption'))
body.append('<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134"/><w:cols w:num="1"/></w:sectPr>')
ns='xmlns:w="'+W+'" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"'
docxml='<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document '+ns+'><w:body>'+''.join(body)+'</w:body></w:document>'
styles='<w:styles xmlns:w="'+W+'"><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="22"/></w:rPr></w:rPrDefault><w:pPrDefault><w:pPr><w:spacing w:after="120" w:line="276" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>'
for name,size in [('Normal',22),('Title',34),('Subtitle',20),('Heading1',28),('Heading2',24),('Caption',19),('Reference',20)]:styles+='<w:style w:type="paragraph" w:styleId="'+name+'"><w:name w:val="'+name+'"/><w:pPr>'+('<w:keepNext/>' if name.startswith('Heading') else '')+'</w:pPr><w:rPr><w:sz w:val="'+str(size)+'"/>'+('<w:b/>' if name.startswith('Heading') or name=='Title' else '')+'</w:rPr></w:style>'
styles+='</w:styles>'
with zipfile.ZipFile(OUT/'SpeechAI_Manuscript.docx','w',zipfile.ZIP_DEFLATED) as z:
 z.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Default Extension="png" ContentType="image/png"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/><Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/></Types>')
 z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>')
 z.writestr('word/document.xml',docxml);z.writestr('word/styles.xml',styles)
 z.writestr('word/_rels/document.xml.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rIdStyles" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'+''.join(rels)+'</Relationships>')
 for n,v in media.items():z.writestr('word/media/'+n,v)
# Single-column PDF reading preview, generated directly from identical structured content.
# This is not claimed to be a compiled Springer class PDF.
P=PdfPages(OUT/'SpeechAI_Manuscript_PREVIEW.pdf');fig=None;ax=None;y=0;page=0
plt.rcParams.update({'font.family':'DejaVu Serif'})
def newpage():
 global fig,ax,y,page
 if fig is not None:
  P.savefig(fig)
  if page in [1,6,9]:fig.savefig(OUT/('preview_page_'+str(page)+'.png'),dpi=130)
  plt.close(fig)
 page+=1;fig=plt.figure(figsize=(8.2677,11.6929));ax=fig.add_axes([0,0,1,1]);ax.set(xlim=(0,595),ylim=(842,0));ax.axis('off');y=48
 ax.text(48,816,'SpeechAI | author-review reading preview',fontsize=7,color='#555');ax.text(547,816,str(page),ha='right',fontsize=7,color='#555')
def ensure(height):
 if y+height>792:newpage()
def paragraph(s,size=10.2,bold=False,after=7,width=98):
 global y
 prop=FontProperties(family='DejaVu Serif',size=size,weight='bold' if bold else 'normal')
 lines=[];line=''
 for word in s.split():
  candidate=(line+' '+word).strip()
  if line and TextToPath().get_text_width_height_descent(candidate,prop,False)[0]>499:
   lines.append(line);line=word
  else:line=candidate
 if line:lines.append(line)
 if not lines:lines=['']
 lineheight=size*1.35
 for line in lines:
  ensure(lineheight);ax.text(48,y,line,fontsize=size,fontweight='bold' if bold else 'normal',va='top');y+=lineheight
 y+=after
newpage();paragraph(title,16,True,12,62);paragraph('Author-review draft. Author details and target venue pending.',9,False,12,100)
for b in B:
 k=b['kind'];s=b.get('text','')
 if k=='heading':ensure(52);paragraph(s,11.5 if re.match(r'\d+\.\d+',s) else 13,True,9,80)
 elif k=='paragraph':paragraph(s)
 elif k=='reference':paragraph('['+str(b['number'])+'] '+s,8.8,False,6,112)
 elif k=='equation':paragraph('('+str(b['number'])+') '+s,9.3,False,10,103)
 elif k=='figure':
  im=Image.open(OUT/(b['file']+'.png'));w=460;hh=min(330,w*im.height/im.width);w=hh*im.width/im.height;ensure(hh+55);ax.imshow(im,extent=(297.5-w/2,297.5+w/2,y+hh,y),aspect='auto');y+=hh+5;paragraph(b['caption'],8.5,False,12,116)
 elif k=='table':
  paragraph(b['caption'],8.8,True,5,110);widths=[155,125,219];xpos=[48,203,328];font=8.1;lh=11
  def tabrow(row,header=False):
   global y
   lines=[textwrap.wrap(c,width=max(10,int(widths[i]/4.2)),break_long_words=True) or [''] for i,c in enumerate(row)];height=max(map(len,lines))*lh+10;ensure(height)
   for i,col in enumerate(lines):
    for j,line in enumerate(col):ax.text(xpos[i]+3,y+4+j*lh,line,fontsize=font,fontweight='bold' if header else 'normal',va='top')
   ax.plot([48,547],[y+height,y+height],color='#999',linewidth=.4);y+=height
  ensure(65);tabrow(b['headers'],True)
  for row in b['rows']:
   if y+max(len(textwrap.wrap(c,width=max(10,int(widths[i]/4.2)))) for i,c in enumerate(row))*lh+10>792:newpage();tabrow(b['headers'],True)
   tabrow(row)
  y+=10
if fig is not None:
  P.savefig(fig)
  if page in [1,6,9]:fig.savefig(OUT/('preview_page_'+str(page)+'.png'),dpi=130)
  plt.close(fig)
P.close()
(OUT/'render_results.json').write_text(json.dumps({'pdf_preview_pages':page,'latex_compilation':'NOT RUN: no local LaTeX engine','docx_layout':'A4, single column, 11-point Times New Roman; visual rendering in Word NOT VERIFIED','pdf_preview':'Matplotlib reading preview, not compiled Springer template output'},indent=2))
print('Rendered Markdown, HTML, DOCX, Springer LaTeX and PDF reading preview:',page,'pages')
