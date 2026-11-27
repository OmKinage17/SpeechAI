"""Detailed vector architecture, with implemented versus proposed components explicit."""
from pathlib import Path
import sys,os,json
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[1];DEST=ROOT/'05-deployment-architecture';DEST.mkdir(exist_ok=True)
os.environ['MPLCONFIGDIR']=str(ROOT/'data/render-cache')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch,FancyArrowPatch
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':6.7,'pdf.fonttype':42,'svg.fonttype':'none','figure.facecolor':'white'})
fig,ax=plt.subplots(figsize=(180/25.4,250/25.4));fig.subplots_adjust(left=.015,right=.995,bottom=.015,top=.995);ax.set(xlim=(-4,171),ylim=(-4,221));ax.axis('off')
BLUE='#215A7A';ORANGE='#A55A16';GRAY='#61717E';TEAL='#226C68'
nodes={};node_texts={}
def group(x,y,w,h,label):
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.25,rounding_size=1.1',facecolor='#F5F7F9',edgecolor='#9DAAB4',linewidth=.65,zorder=0))
 ax.text(x+2,y+h-2,label,ha='left',va='top',fontweight='bold',fontsize=8.2,color='#273B48')
def node(key,x,y,w,h,text,status='I',size=6.7):
 color={'I':BLUE,'P':ORANGE,'M':TEAL}[status];fill={'I':'#EAF2F8','P':'#FFF5E9','M':'#EDF6F3'}[status]
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.2,rounding_size=.7',facecolor=fill,edgecolor=color,linewidth=.85,linestyle='--' if status=='P' else '-',zorder=3))
 node_texts[key]=ax.text(x+w/2,y+h/2,text,ha='center',va='center',fontsize=size,linespacing=1.25,color='#152C39',zorder=4)
 nodes[key]={'x':x,'y':y,'w':w,'h':h,'status':status,'text':text}
def port(k,where):
 n=nodes[k];x,y,w,h=[n[z] for z in ['x','y','w','h']]
 return {'top':(x+w/2,y+h),'bottom':(x+w/2,y),'left':(x,y+h/2),'right':(x+w,y+h/2)}[where]
def path(points,color=GRAY,style='-',both=False,lw=.75):
 for a,b in zip(points[:-2],points[1:-1]):ax.plot([a[0],b[0]],[a[1],b[1]],color=color,lw=lw,ls=style,zorder=2)
 ax.add_patch(FancyArrowPatch(points[-2],points[-1],arrowstyle='<->' if both and len(points)==2 else '-|>',mutation_scale=6.8,color=color,linewidth=lw,linestyle=style,zorder=2))
def down(a,b,proposed=False):path([port(a,'bottom'),port(b,'top')],color=ORANGE if proposed else GRAY,style='--' if proposed else '-')
ax.text(80,218,'Detailed proposed deployment architecture',ha='center',va='top',fontweight='bold',fontsize=12,color='#18394D')
ax.text(80,212.7,'SpeechAI | future streaming deployment with source-backed components',ha='center',va='top',fontsize=7.6,color=GRAY)
group(3,186,152,23,'CLIENT / PRESENTATION LAYER')
node('capture',7,190,44,11,'React browser client [I]\nMicrophone / camera capture\nPractice input and recording')
node('session',56,190,46,11,'Session protocol [P]\nSession ID, timestamps, sequence\nChunk buffers and reconnect','P')
node('dashboard',107,190,44,11,'Feedback dashboard [I/P]\nReports and practice history [I]\nLive incremental updates [P]','M')
group(3,157,152,23,'EDGE / TRANSPORT LAYER')
node('ingress',7,162,32,11,'HTTPS / WSS ingress [P]\nTLS termination\nRequest limits','P',6.35)
node('gateway',44,162,65,11,'WebSocket gateway [P]\nIdentity / ownership checks; session routing\nMultiplex audio, video and status events','P')
node('rest',114,162,37,11,'REST API [I/P]\nUploads / report access [I]\nStreaming fallback [P]','M',6.2)
path([port('capture','bottom'),(29,183),(23,183),port('ingress','top')],ORANGE,'--')
path([port('ingress','right'),port('gateway','left')],ORANGE,'--')
path([port('session','bottom'),port('gateway','top')],ORANGE,'--')
path([(100,173),(100,183),(129,183),port('dashboard','bottom')],ORANGE,'--')
path([port('dashboard','bottom'),port('rest','top')],GRAY,both=True)
group(3,33,152,121,'FASTAPI AI SERVER / PROPOSED WORKER DEPLOYMENT')
node('api',7,137,144,10,'FastAPI orchestration [I/P]\nExisting validation, session APIs and model adapters [I]\nStream synchronization, input-quality checks and worker dispatch [P]','M',6.8)
path([port('gateway','bottom'),(76.5,153),(79,153),port('api','top')],ORANGE,'--')
path([port('rest','bottom'),(132.5,151),(130,151),(130,147)],GRAY)
node('queue',7,123,144,9,'Bounded job queue + independent CPU/GPU workers [P]\nOrdering, backpressure, timeout / retry policy and resource limits\nCurrent implementation instead uses process-local background coroutine tasks','P',6.5)
down('api','queue',True)
for x,label in [(7,'SPEECH / AUDIO'),(44,'LOCAL ML SCORER'),(81,'VISUAL SIGNALS'),(118,'LANGUAGE [P]')]:
 group(x,78,33,42,label)
 path([(x+16.5,123),(x+16.5,120)],ORANGE,'--')
node('audio_pre',9,106.5,29,8,'Audio preparation [I]\nFFmpeg; 16 kHz mono','I',6.2)
node('asr',9,95,29,8,'Whisper base [I]\nASR text + timestamps','I',6.2)
node('audio_rules',9,83.5,29,8,'Event / timing rules [I]\nRate, fillers, repeats\nLong-pause features','I',6.1)
down('audio_pre','asr');down('asr','audio_rules')
node('ml_pre',46,106.5,29,8,'Waveform input [I]\nNormalize; <=15 s','I',6.2)
node('model',46,95,29,8,'ML model [I: optional]\nWav2Vec2-base backbone\nAttn pool; 256-128-6 head','I',6.05)
node('ml_output',46,83.5,29,8,'Six proxy predictions [I]\nWPM; filler/repeat/pause\nClarity; proxy WER','I',6.05)
down('ml_pre','model');down('model','ml_output')
node('video_pre',83,106.5,29,8,'Video frames [I]\nOpenCV sampling','I',6.15)
node('landmarks',83,95,29,8,'MediaPipe landmarks [I]\nFace, head and posture','I',6.05)
node('expression',83,83.5,29,8,'Expression model [P]\nDeepFace candidate\nReplace fixed E values','P',6.05)
down('video_pre','landmarks')
# Expression inference consumes frames, not landmark vectors.
path([port('video_pre','right'),(114.2,110.5),(114.2,87.5),port('expression','right')],ORANGE,'--')
# Landmark-derived geometry reaches fusion independently of expression inference.
path([port('landmarks','left'),(81.7,99),(81.7,77)],GRAY)
node('text_pre',120,106.5,29,8,'Aligned ASR text [P]\nShared session clock','P',6.2)
node('language',120,95,29,8,'Language encoder [P]\nBERT / RoBERTa candidate','P',6.05)
node('text_output',120,83.5,29,8,'Task-specific heads [P]\nGrammar G; vocabulary V\nCalibration required','P',6.05)
down('text_pre','language',True);down('language','text_output',True)
# Proposed ASR-text routing is explicit; the encoder needs a transcript, not raw video.
path([port('asr','right'),(41,99),(41,121.2),(115.8,121.2),(115.8,110.5),port('text_pre','left')],color='#765184',style='--',lw=.65)
ax.text(40.1,110,'ASR text [P]',rotation=90,ha='center',va='center',fontsize=5.5,color='#765184')
ax.text(80,75.4,'Session/window features, timestamps, quality and availability',ha='center',va='center',fontsize=6.1,color=GRAY)
for k in ['audio_rules','ml_output','expression','text_output']:
 x,y=port(k,'bottom');path([(x,y),(x,77)],ORANGE,'--')
ax.plot([23.5,134.5],[77,77],color=ORANGE,lw=.7,ls='--',zorder=2)
node('fusion',7,61,144,10,'Multimodal alignment + feature fusion [I/P]\nExisting batch feature summaries and partial fusion [I]\nSynchronized streaming windows and genuine missing-signal masks [P]','M',6.7)
path([(80,74),(80,71)],ORANGE,'--')
node('scores',7,47,144,10,'Scoring service [I/P]\nExisting heuristic scores / optional regression / available-weight fusion [I]\nUnified calibration; valid G/V/E producers; quality-gated weighting [P]','M',6.6)
down('fusion','scores')
node('feedback',7,35,144,9,'Feedback and recommendation service [I/P]\nRule advice and optional provider-generated practice content [I]\nIncremental evidence-linked feedback and stream delivery [P]','M',6.5)
down('scores','feedback')
# Results return through the gateway, never directly from the database to the browser.
path([port('feedback','right'),(165,39.5),(165,167.5),port('gateway','right')],ORANGE,'--')
ax.text(167,102,'Incremental feedback / status [P]',rotation=90,ha='center',va='center',fontsize=6.2,color=ORANGE)
group(3,5,152,23,'PERSISTENCE / MODEL ARTIFACTS')
node('atlas',7,9,101,12,'MongoDB Atlas persistence [P hosting]\nMongoDB-backed users, sessions, reports and history [I data paths]\nProposed: transcripts, feature provenance, availability masks and job state\nAPI-owned reads/writes; retention and access controls require verification','M',6.3)
node('artifacts',114,9,37,12,'Model artifact store [P]\nVersioned weights + scaler\nExisting local .pt / JSON [I]\nHash/config validation','P',6.0)
path([port('feedback','bottom'),(79,30),(57.5,30),port('atlas','top')],ORANGE,'--')
ax.text(35,31,'Persist session results [P Atlas]',fontsize=6,color=GRAY,ha='center')
path([port('atlas','left'),(0,15),(0,142),port('api','left')],GRAY,':')
ax.text(-1.8,73,'History queries via API',rotation=90,fontsize=6.1,color=GRAY,ha='center')
path([port('artifacts','right'),(158,15),(158,142),port('api','right')],ORANGE,'--')
ax.text(159.8,91,'Load approved artifacts [P]',rotation=90,fontsize=5.9,color=ORANGE,ha='center')
# Explicitly identify the proposal boundary and preserve current implementation facts.
ax.text(80,1.7,'[I] source-backed component   [P] proposed deployment / extension   [I/P] implemented core with planned changes',ha='center',fontsize=6.1,color='#18394D')
ax.text(80,-1.3,'Existing app: HTTP upload + polling. WebSocket streaming and Atlas deployment are not verified.',ha='center',fontsize=6.4,fontweight='bold',color=ORANGE)
fig.canvas.draw();renderer=fig.canvas.get_renderer();issues=[]
for key,text in node_texts.items():
 n=nodes[key];a=ax.transData.transform((n['x'],n['y']));b=ax.transData.transform((n['x']+n['w'],n['y']+n['h']));bb=text.get_window_extent(renderer)
 if bb.x0<a[0]-.5 or bb.x1>b[0]+.5 or bb.y0<a[1]-.5 or bb.y1>b[1]+.5:issues.append(key)
(ROOT/'data/deployment_layout_validation.json').write_text(json.dumps({'nodes_checked':len(nodes),'text_overflow_nodes':issues,'proposal_labels_explicit':True},indent=2))
stem=DEST/'17_proposed_deployment_architecture'
for ext in ['png','pdf','svg']:fig.savefig(stem.with_suffix('.'+ext),dpi=300,facecolor='white')
plt.close(fig)
(ROOT/'data/proposed_deployment_nodes.json').write_text(json.dumps(nodes,indent=2),encoding='utf-8')
print(stem.with_suffix('.png'))
