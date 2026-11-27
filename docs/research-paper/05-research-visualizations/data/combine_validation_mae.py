"""Combine figures 02-07 by replotting their exact source values as vector panels."""
from pathlib import Path
import os,sys,json
sys.dont_write_bytecode=True
OUT=Path(__file__).resolve().parents[1]
os.environ['MPLCONFIGDIR']=str(OUT/'data/render-cache')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
H=json.loads((OUT/'data/training_history_raw.json').read_text())
original=json.loads((OUT.parents[1]/'checkpoints/training_history.json').read_text())
assert H==original
C=json.loads((OUT/'data/plot_coordinates.json').read_text())
params=['wpm','filler_count','stammer_count','pause_count','clarity','wer']
titles=['Speech rate','Filler target','Stammer target','Pause target','Clarity proxy','WER proxy']
units=['words/min','count-like units','count-like units','count-like units','score units (0-10)','fraction units']
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':9,'axes.titlesize':10,'axes.labelsize':8.5,'xtick.labelsize':8,'ytick.labelsize':8,'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.7,'pdf.fonttype':42,'svg.fonttype':'none','figure.facecolor':'white','axes.facecolor':'white'})
fig,axes=plt.subplots(2,3,figsize=(180/25.4,118/25.4),layout='constrained')
epoch=list(range(1,len(H['val_loss'])+1));best=min(range(len(epoch)),key=H['val_loss'].__getitem__)+1
for i,(ax,k,title,unit) in enumerate(zip(axes.flat,params,titles,units)):
 values=[r[k] for r in H['maes']]
 assert values==C[f'F{i+2:02d}']['validation_mae']
 ax.plot(epoch,values,color='#0072B2',linewidth=1.4,marker='o',markersize=3,markevery=4,label='Recorded validation MAE')
 ax.axvline(best,color='#555555',linestyle=':',linewidth=.9,label='Selected epoch 10')
 ax.scatter([best],[values[best-1]],color='#D55E00',s=24,zorder=4,label='MAE at selected epoch')
 ax.set(title=f'({chr(97+i)}) {title}',xlabel='Epoch',ylabel='MAE ('+unit+')',xticks=[1,5,10,15,20,25]);ax.set_ylim(bottom=0);ax.grid(axis='y',color='#e4e4e4',linewidth=.5);ax.set_axisbelow(True)
fig.suptitle('Recorded validation MAE across six regression targets',fontsize=12)
# A shared legend avoids repeated labels obscuring small panels.
handles,labels=axes.flat[0].get_legend_handles_labels()
fig.legend(handles,labels,loc='outside lower center',ncol=3,frameon=False,fontsize=8)
stem=OUT/'01-training-results/15_combined_validation_mae_02_to_07'
for ext in ['png','pdf','svg']:fig.savefig(stem.with_suffix('.'+ext),dpi=300,facecolor='white')
plt.close(fig)
caption='Combined figures 02-07: recorded validation MAE over 25 epochs for speech rate, filler, stammer and pause targets, clarity proxy and proxy WER. Panels retain independent native-unit axes. The dotted line and orange points mark epoch 10 selected by minimum aggregate validation loss, not necessarily minimum error for each target. These are historical proxy-target validation errors, not independent test accuracy or measured ASR WER. Layout: two rows by three columns, 180 mm wide; PNG 300 DPI, vector PDF/SVG.'
stem.with_name(stem.name+'_CAPTION.md').write_text('# Combined validation MAE panels (02-07)\n\n'+caption+'\n',encoding='utf-8')
(OUT/'data/combined_validation_mae_validation.json').write_text(json.dumps({'source':'checkpoints/training_history.json','panels':params,'layout':'2 rows x 3 columns','each_series_matches_original':True,'each_series_matches_figures_02_to_07':True,'epochs':len(epoch),'selected_epoch':best,'width_mm':180,'png_dpi':300},indent=2))
print(stem.with_suffix('.png'))
