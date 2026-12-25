"""Reproducible computational companion. See README.md for scope and provenance."""
import json
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent if '__file__' in globals() else Path.cwd()
data = json.loads((HERE / 'data.json').read_text())
origin = data.pop('_provenance')
plt.rcParams.update({'font.family':'DejaVu Sans','figure.facecolor':'#f8f5ed',
 'axes.facecolor':'#f8f5ed','axes.spines.top':False,'axes.spines.right':False,
 'font.size':10,'axes.labelcolor':'#19372c','text.color':'#19372c'})
GREEN='#28785b'; GOLD='#bd854b'; BLUE='#4e78a7'

def save(fig, header, rows):
    with (HERE / 'results.csv').open('w', newline='') as f:
        writer=csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)
    fig.tight_layout(rect=(0,0.06,1,1))
    fig.text(.5,.015,origin,ha='center',fontsize=8,color='#526359',wrap=True)
    fig.savefig(HERE / 'chart.png',dpi=175,bbox_inches='tight')
    plt.close(fig)

y=np.array(data['labels'],int); scores=np.array(data['scores'],float)
assert len(y)==len(scores) and 0<y.sum()<len(y)
order=np.argsort(-scores);y=y[order];scores=scores[order]
k=np.arange(1,len(y)+1);tp=np.cumsum(y);precision=tp/k;recall=tp/y.sum()
ap=float(precision[y==1].mean())
pos=scores[y==1];neg=scores[y==0]
auc=float(((pos[:,None]>neg).sum()+.5*(pos[:,None]==neg).sum())/(len(pos)*len(neg)))
assert 0<=ap<=1 and 0<=auc<=1
fig,ax=plt.subplots(figsize=(7,4))
ax.plot(k,precision,'o-',color=GREEN,label='Precision at rank k')
ax.plot(k,recall,'s--',color=GOLD,label='Recall at rank k')
ax.set(xlabel='Rank cutoff k',ylabel='Fraction',ylim=(0,1.05),title=f'Toy ranked labels: AP={ap:.2f}, AUC={auc:.2f}')
ax.legend(frameon=False)
save(fig,['rank','score','label','precision_at_k','recall_at_k','average_precision','roc_auc'],[(i,s,z,p,r,ap,auc) for i,s,z,p,r in zip(k,scores,y,precision,recall)])
