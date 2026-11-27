"""One-axis six-target progression chart; normalize each recorded MAE to epoch 1."""
from pathlib import Path
import os,sys,json,csv,math
sys.dont_write_bytecode=True
OUT=Path(__file__).resolve().parents[1]
os.environ['MPLCONFIGDIR']=str(OUT/'data/render-cache')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
H=json.loads((OUT/'data/training_history_raw.json').read_text())
source=OUT.parents[1]/'checkpoints/training_history.json'
assert H==json.loads(source.read_text())
params=['wpm','filler_count','stammer_count','pause_count','clarity','wer']
names=['Speech rate','Filler target','Stammer target','Pause target','Clarity proxy','WER proxy']
colors=['#0072B2','#D55E00','#009E73','#CC79A7','#E69F00','#222222']
markers=['o','s','^','D','v','P']
styles=['-','--','-.',':','--','-']
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':9,'axes.titlesize':11,'axes.labelsize':10,'xtick.labelsize':9,'ytick.labelsize':9,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'svg.fonttype':'none','figure.facecolor':'white','axes.facecolor':'white'})
fig,ax=plt.subplots(figsize=(6.8,4.3),layout='constrained')
epoch=list(range(1,len(H['maes'])+1));rows=[];series={}
for k,label,color,marker,style in zip(params,names,colors,markers,styles):
 raw=[r[k] for r in H['maes']];base=raw[0];assert base>0
 normalized=[100*v/base for v in raw]
 ax.plot(epoch,normalized,label=label,color=color,marker=marker,linestyle=style,linewidth=1.6,markersize=4,markevery=3)
 series[k]={'epoch_1_mae':base,'original_mae':raw,'normalized_percent':normalized}
 for e,r,n in zip(epoch,raw,normalized):rows.append({'epoch':e,'parameter':k,'recorded_mae':r,'epoch_1_mae':base,'relative_mae_percent':n})
 assert normalized[0]==100 and all(math.isclose(n,100*r/base) for n,r in zip(normalized,raw))
ax.set(title='Validation MAE progression across all six parameters',xlabel='Epoch',ylabel='MAE relative to epoch 1 (%)',xticks=[1,5,10,15,20,25],ylim=(0,115))
ax.grid(axis='y',color='#e0e0e0',linewidth=.6);ax.set_axisbelow(True)
ax.legend(frameon=False,ncol=3,loc='upper right',fontsize=8)
stem=OUT/'01-training-results/16_all_six_parameters_one_graph'
for ext in ['png','pdf','svg']:fig.savefig(stem.with_suffix('.'+ext),dpi=300,facecolor='white')
plt.close(fig)
with (OUT/'data/all_six_parameters_normalized_mae.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
(OUT/'data/all_six_parameters_validation.json').write_text(json.dumps({'source':'checkpoints/training_history.json','normalization':'100 * recorded MAE(epoch) / recorded MAE(epoch 1), separately per target','all_six_series_verified':True,'new_model_evaluation':False,'series':series},indent=2))
caption='All six recorded validation-MAE trajectories on one axis. Each curve is normalized independently as 100 * MAE(epoch) / MAE(epoch 1), so every target begins at 100%. Lower values indicate lower error relative to the initial error for that target; they are not accuracy percentages or cross-target absolute-error comparisons. Original units differ. The wer field is a metadata proxy, not measured ASR WER. Source: checkpoints/training_history.json; no retraining or new evaluation.'
stem.with_name(stem.name+'_CAPTION.md').write_text('# Six parameters on one graph\n\n'+caption+'\n',encoding='utf-8')
print(stem.with_suffix('.png'))
