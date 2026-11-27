"""Simple reference-style proposed architecture: clean monochrome vector boxes."""
from pathlib import Path
import sys,os,json
sys.dont_write_bytecode=True
OUT=Path(__file__).resolve().parents[1];DEST=OUT/'05-deployment-architecture';DEST.mkdir(exist_ok=True)
os.environ['MPLCONFIGDIR']=str(OUT/'data/render-cache')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,FancyArrowPatch,Polygon
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':8,'pdf.fonttype':42,'svg.fonttype':'none','figure.facecolor':'white'})
fig,ax=plt.subplots(figsize=(12,5.55));fig.subplots_adjust(left=.01,right=.995,bottom=.05,top=.99);ax.set(xlim=(-.5,111),ylim=(-3,51));ax.axis('off');N={}
def box(key,x,y,w,h,label):
 ax.add_patch(Rectangle((x,y),w,h,fill=False,edgecolor='black',linewidth=.85,zorder=3));ax.text(x+w/2,y+h/2,label,ha='center',va='center',fontsize=8,linespacing=1.2,zorder=4);N[key]=(x,y,w,h)
def point(key,side):
 x,y,w,h=N[key];return {'l':(x,y+h/2),'r':(x+w,y+h/2),'t':(x+w/2,y+h),'b':(x+w/2,y)}[side]
def arrow(points):
 for a,b in zip(points[:-2],points[1:-1]):ax.plot([a[0],b[0]],[a[1],b[1]],color='black',lw=.75,zorder=2)
 ax.add_patch(FancyArrowPatch(points[-2],points[-1],arrowstyle='-|>',mutation_scale=9,linewidth=.75,color='black',zorder=2))
def container(x,y,w,h,label,tagw):
 ax.add_patch(Rectangle((x,y),w,h,fill=False,lw=.9));tag=[(x,y+h),(x+tagw,y+h),(x+tagw,y+h-2),(x+tagw-1.2,y+h-4),(x,y+h-4)];ax.add_patch(Polygon(tag,closed=True,fill=False,lw=.8));ax.text(x+tagw/2-.3,y+h-1.8,label,ha='center',va='center',fontsize=8.5)
container(0,0,18,50,'Client side',7.3);container(20.5,0,90,50,'Backend / FastAPI AI server',23)
box('react',2.2,35.8,13.6,6,'React.js frontend\n(Web interface)')
box('capture',2.2,25.7,13.6,6,'Media capture\n(Audio + video)')
box('ws',2.2,15.6,13.6,6,'WebSocket client\n(Streaming I/O)')
box('ui',2.2,5.5,13.6,6,'Dashboard\n(Scores + history)')
for a,b in [('react','capture'),('capture','ws'),('ws','ui')]:arrow([point(a,'b'),point(b,'t')])
box('gateway',23,18,9.5,15,'Gateway / router\n(FastAPI +\nWebSocket)')
arrow([point('ws','r'),(19,18.6),(19,22.2),(23,22.2)])
box('audio',37,38,10.5,5,'Audio pipeline\n(Raw audio)')
box('lang',37,24,10.5,5,'Language pipeline\n(Transcript)')
box('video',37,9,10.5,5,'Video pipeline\n(Frames)')
arrow([(27.75,33),(27.75,40.5),point('audio','l')]);arrow([point('gateway','r'),point('lang','l')]);arrow([(27.75,18),(27.75,11.5),point('video','l')])
box('asr',53,43,18.5,5,'Whisper ASR\n(Transcript + timestamps)')
box('ml',53,33,18.5,5,'Wav2Vec2 + ML head\n(Fluency proxies)')
box('nlp',53,24,18.5,5,'BERT / RoBERTa\n(Grammar / vocabulary)')
box('vision',53,14,18.5,5,'MediaPipe\n(Landmarks / head / pose)')
box('emotion',53,4,18.5,5,'OpenCV + expression model\n(DeepFace candidate)')
arrow([(42.25,43),(42.25,45.5),point('asr','l')]);arrow([(42.25,38),(42.25,35.5),point('ml','l')]);arrow([point('lang','r'),point('nlp','l')]);arrow([(42.25,14),(42.25,16.5),point('vision','l')]);arrow([(42.25,9),(42.25,6.5),point('emotion','l')])
box('fusion',78,19,11,15,'Fusion + scoring\nengine\n\nNormalized\nmultimodal score')
arrow([point('asr','r'),(80,45.5),(80,34)]);arrow([point('ml','r'),(79,35.5),(79,34)]);arrow([point('nlp','r'),point('fusion','l')]);arrow([point('vision','r'),(74.8,16.5),(74.8,22),(78,22)]);arrow([point('emotion','r'),(80,6.5),(80,19)])
box('scores',93.5,44,14,4,'Scores\n(Subscores + total)')
box('feedback',98,34,9.5,4,'Feedback')
box('db',93.5,23.5,14,4,'MongoDB Atlas\n(Session history)')
arrow([(84,34),(84,46),point('scores','l')]);arrow([point('fusion','r'),(91.5,26.5),(91.5,36),point('feedback','l')]);arrow([(96,44),(96,27.5)]);arrow([point('feedback','b'),(102.75,27.5)])
arrow([point('db','b'),(100.5,3.6),(9,3.6),point('ui','b')])
ax.text(55,-1.6,'Proposed architecture. WebSocket streaming, language/expression models and Atlas deployment require implementation or verification.',ha='center',va='center',fontsize=7.2)
# A single router-to-transcript pipeline denotes logical dispatch; its transcript input is produced by ASR.
stem=DEST/'18_simple_proposed_architecture'
fig.canvas.draw()
for ext in ['png','pdf','svg']:fig.savefig(stem.with_suffix('.'+ext),dpi=300,facecolor='white')
plt.close(fig)
caption='Simplified proposed SpeechAI architecture in the supplied reference style. A React client captures media and communicates through a FastAPI/WebSocket gateway. Audio, language and visual pipelines feed a fusion/scoring engine, feedback and MongoDB Atlas session persistence. Wav2Vec2 with the project regression head represents the optional local ML scorer. Language and expression models are proposed candidates; WebSocket streaming and Atlas deployment are unverified. The current implementation uses HTTP upload/polling. Logical history delivery is through the backend, not direct browser database access. Pipeline arrows show conceptual routing, not independently deployed current workers. No MFCC inference branch or clinical/real-time performance is claimed.'
stem.with_name(stem.name+'_CAPTION.md').write_text('# Simple proposed architecture\n\n'+caption+'\n',encoding='utf-8')
print(stem.with_suffix('.png'))
