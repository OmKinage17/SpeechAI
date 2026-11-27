"""Simple actual SpeechAI architecture, explicitly showing the optional trained model."""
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
fig,ax=plt.subplots(figsize=(13,6.15));fig.subplots_adjust(left=.01,right=.995,bottom=.035,top=.99);ax.set(xlim=(-.5,125),ylim=(-3.5,57));ax.axis('off');N={}
def box(key,x,y,w,h,label,bold=False):
 ax.add_patch(Rectangle((x,y),w,h,fill=False,edgecolor='black',linewidth=1.7 if bold else .85,zorder=3))
 if bold:
  lines=label.split('\n');ax.text(x+w/2,y+h-1.2,lines[0],ha='center',va='top',fontsize=9,fontweight='bold',zorder=4);ax.text(x+w/2,y+(h-2.4)/2,'\n'.join(lines[1:]),ha='center',va='center',fontsize=8,linespacing=1.25,zorder=4)
 else:ax.text(x+w/2,y+h/2,label,ha='center',va='center',fontsize=8,linespacing=1.2,zorder=4)
 N[key]=(x,y,w,h)
def pt(k,side):
 x,y,w,h=N[k];return {'l':(x,y+h/2),'r':(x+w,y+h/2),'t':(x+w/2,y+h),'b':(x+w/2,y)}[side]
def arrow(points,dashed=False):
 for a,b in zip(points[:-2],points[1:-1]):ax.plot([a[0],b[0]],[a[1],b[1]],color='black',lw=.8,ls='--' if dashed else '-',zorder=2)
 ax.add_patch(FancyArrowPatch(points[-2],points[-1],arrowstyle='-|>',mutation_scale=9,lw=.8,linestyle='--' if dashed else '-',color='black',zorder=2))
def panel(x,y,w,h,label,tagw):
 ax.add_patch(Rectangle((x,y),w,h,fill=False,lw=.9));ax.add_patch(Polygon([(x,y+h),(x+tagw,y+h),(x+tagw,y+h-2),(x+tagw-1.2,y+h-4),(x,y+h-4)],closed=True,fill=False,lw=.8));ax.text(x+tagw/2-.3,y+h-1.8,label,ha='center',va='center',fontsize=9)
panel(0,0,18,56,'Client',7);panel(21,0,103,56,'Actual FastAPI backend',26)
box('react',2,41.5,14,6,'React.js frontend\n(Practice interface)')
box('capture',2,30,14,6,'Browser recording\n(Audio / video)')
box('http',2,18.5,14,6,'HTTP upload\n(Multipart request)')
box('ui',2,6,14,6,'Dashboard\n(Scores + history)')
for a,b in [('react','capture'),('capture','http'),('http','ui')]:arrow([pt(a,'b'),pt(b,'t')])
box('api',24,19,11,17,'FastAPI routes\n\n/analyze/speech\n/video/analyze\nStatus / reports')
arrow([pt('http','r'),(20,21.5),(20,26),(24,26)])
box('audio',40,42,11,6,'Audio preparation\nFFmpeg\n16 kHz mono')
box('whisper',55,47,21,6,'Whisper base ASR\nTranscript + timestamps')
box('ml',55,32,21,11,'Trained ML model\nWav2Vec2-base backbone\nAttentive pooling + regression\nHead: 256 -> 128 -> 6\nWPM; filler/stammer/pause\nClarity; proxy WER')
box('checkpoint',55,25,21,4,'Saved model artifacts\nbest_model.pt + scaler.json')
box('audio_score',82,40,14,8,'Audio scoring\nTranscript / gap rules\nOptional ML override')
arrow([(29.5,36),(29.5,45),pt('audio','l')]);arrow([(45.5,48),(45.5,50),pt('whisper','l')]);arrow([(45.5,42),(45.5,37.5),pt('ml','l')]);arrow([pt('checkpoint','t'),pt('ml','b')]);arrow([pt('whisper','r'),(80,50),(80,46),(82,46)]);arrow([pt('ml','r'),(79,37.5),(79,42),(82,42)],True)
box('job',40,11,11,7,'Video worker\nBackground task\nStatus cache')
box('video_speech',55,17,21,6,'Whisper + speech rules\nRate / fillers / repeats / pauses')
box('vision',55,6,21,6,'FFmpeg + OpenCV + MediaPipe\nSampled face / pose geometry')
box('video_score',82,10,14,9,'Video scoring\nSpeech + geometry\nWindow summaries\nWeighted fusion')
arrow([(29.5,19),(29.5,14.5),pt('job','l')]);arrow([(45.5,18),(45.5,20),pt('video_speech','l')]);arrow([(45.5,11),(45.5,9),pt('vision','l')]);arrow([pt('video_speech','r'),(79,20),(79,17),(82,17)]);arrow([pt('vision','r'),(79,9),(79,12),(82,12)])
box('feedback',103,31,16,7,'Scores + feedback\nRules / model advice\nOptional AI generation')
box('db',103,16,16,6,'MongoDB\nUsers / sessions / reports\nPractice history')
arrow([pt('audio_score','r'),(100,44),(100,36),(103,36)]);arrow([pt('video_score','r'),(100,14.5),(100,33),(103,33)]);arrow([pt('feedback','b'),pt('db','t')])
arrow([pt('db','l'),(98,19),(98,24),(35,24)])
ax.text(86,24.6,'History read',fontsize=7,ha='center')
arrow([pt('feedback','r'),(122,34.5),(122,3),(9,3),pt('ui','b')])
ax.text(66,3.6,'JSON response / video status polling (every 1.5 s)',ha='center',fontsize=7.5)
ax.text(62,-1.3,'Dashed arrow: conditional local ML score replacement. The video pipeline does not invoke this scorer.',ha='center',fontsize=8)
ax.text(62,-2.9,'Transport: HTTP upload and polling. MongoDB hosting is unspecified; language/emotion inference remains incomplete.',ha='center',fontsize=7.5)
stem=DEST/'19_actual_project_architecture_with_ml'
for ext in ['png','pdf','svg']:fig.savefig(stem.with_suffix('.'+ext),dpi=300,facecolor='white')
plt.close(fig)
caption='Actual source-backed SpeechAI architecture. Browser recordings are submitted by multipart HTTP to a single FastAPI application. The audio path converts media, runs pretrained Whisper base, calculates transcript/timing heuristics and conditionally uses the local trained Wav2Vec2-base attentive-pooling regression scorer. Existing best_model.pt and scaler.json are loaded through backend/ml_model/service.py and inference.py. Its six outputs are proxy targets, including a proxy wer field, and local inference is explicitly configured for CPU by the service adapter. The separate video coroutine uses Whisper speech features and sampled MediaPipe/OpenCV geometry, then existing window/fusion rules; it does not call the local acoustic regressor. Scores, advice and history use MongoDB-backed paths, with HTTP responses and video polling. External text generation is optional. Placeholder emotion and missing grammar/vocabulary producers are not presented as implemented models. The diagram establishes source relationships, not verified deployment execution or performance. Earlier proposed diagrams are retained separately.'
stem.with_name(stem.name+'_CAPTION.md').write_text('# Actual project architecture with explicit ML model\n\n'+caption+'\n\nSources: backend/main.py::analyze_speech; backend/ml_model/service.py::get_scorer_instance and evaluate_speech_with_inhouse_model_result; backend/ml_model/inference.py::SpeechScorerInference; backend/ml_model/model.py; speech_scoring_model/model.py; backend/video_module/router.py; jobs.py::process_video_job; scoring.py; frontend/src/modules/video/VideoAnalysisModule.tsx.\n',encoding='utf-8')
print(stem.with_suffix('.png'))
