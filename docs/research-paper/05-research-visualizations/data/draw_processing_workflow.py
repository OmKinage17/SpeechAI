"""Source-backed six-stage SpeechAI workflow in monochrome."""
from pathlib import Path
import sys,os
sys.dont_write_bytecode=True
OUT=Path(__file__).resolve().parents[1];DEST=OUT/'05-deployment-architecture';DEST.mkdir(exist_ok=True)
os.environ['MPLCONFIGDIR']=str(OUT/'data/render-cache')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,FancyArrowPatch
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':9,'pdf.fonttype':42,'svg.fonttype':'none','figure.facecolor':'white'})
fig,ax=plt.subplots(figsize=(13.8,3.15));fig.subplots_adjust(left=.015,right=.985,bottom=.06,top=.96);ax.set(xlim=(0,135),ylim=(0,29));ax.axis('off')
ax.text(67.5,26.4,'SpeechAI: End-to-End Processing Workflow',ha='center',va='center',fontweight='bold',fontsize=14)
steps=[('1. Capture / Upload','Browser audio / video\nMultipart HTTP upload'),('2. Preprocess','FFmpeg: 16 kHz mono\nVideo frame sampling'),('3. Analyze','Whisper + speech rules\nOptional Wav2Vec2 scorer\nMediaPipe visual geometry'),('4. Score','Audio rules / ML override\nVideo feature fusion\nComponent + total scores'),('5. Feedback','Rule / model-based advice\nOptional AI generation\nPractice recommendations'),('6. Persist / Display','MongoDB session records\nScores + practice history\nDashboard results')]
width=20.2;height=10.1;bottom=9.7;gap=2.35;left=1.05
for i,(title,body) in enumerate(steps):
 x=left+i*(width+gap)
 ax.add_patch(Rectangle((x,bottom),width,height,fill=False,edgecolor='black',linewidth=.85))
 ax.text(x+width/2,bottom+height-1.8,title,ha='center',va='center',fontweight='bold',fontsize=9)
 ax.text(x+width/2,bottom+4.2,body,ha='center',va='center',fontsize=8.5,linespacing=1.25)
 if i<5:ax.add_patch(FancyArrowPatch((x+width,bottom+height/2),(x+width+gap,bottom+height/2),arrowstyle='->',mutation_scale=11,linewidth=.9,color='black'))
ax.text(67.5,5.9,'Audio and video use separate scoring paths; the local Wav2Vec2 model is optional on the audio path.',ha='center',va='center',fontsize=8.6)
ax.text(67.5,3.2,'Recorded sessions are processed in batches; video job status is retrieved by HTTP polling.',ha='center',va='center',fontsize=8.6)
stem=DEST/'20_actual_end_to_end_processing_workflow'
for ext in ['png','pdf','svg']:fig.savefig(stem.with_suffix('.'+ext),dpi=300,facecolor='white')
plt.close(fig)
print(stem.with_suffix('.png'))
