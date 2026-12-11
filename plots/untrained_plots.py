import glob,statistics as st,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
G="gapy_saves"
def tags(folder,prefix,skip_seed=None):
    f=glob.glob(f"{G}/{folder}*/{prefix}_*iAntTagData.txt")[0]
    rows=[l.split(",") for l in open(f).readlines()[1:] if l.strip()]
    return [float(r[0]) for r in rows if not (skip_seed and r[3].strip()==skip_seed)]
T={"Random":tags("EVAL_CPFA_random_10by10_1794772922","random"),"Powerlaw":tags("EVAL_CPFA_powerlaw_10by10_1796005131","powerlaw"),"Clustered":tags("EVAL_CPFA_clustered_10by10_1795912426","cluster")}
U={"Random":tags("EVAL_CPFA_random_10by10_1796104585","random","156507"),"Powerlaw":tags("EVAL_CPFA_powerlaw_10by10_1796104902","powerlaw"),"Clustered":tags("EVAL_CPFA_clustered_10by10_1796105201","cluster")}
for k in T: print(k,"untrained n=%d mean %.2f sd %.2f min %d max %d"%(len(U[k]),st.mean(U[k]),st.stdev(U[k]),min(U[k]),max(U[k])),"| trained n=%d mean %.2f"%(len(T[k]),st.mean(T[k])))
C={"Random":"#2a6fdb","Powerlaw":"#e07b1a","Clustered":"#2a9d6f"}
plt.rcParams.update({"font.family":"serif","font.serif":["Times New Roman","DejaVu Serif"],"font.size":11,"axes.spines.top":False,"axes.spines.right":False})
fig,ax=plt.subplots(figsize=(9,5))
pos=[];data=[];cols=[]
for i,k in enumerate(T):
    pos+= [i*3+1,i*3+2]; data+=[U[k],T[k]]; cols+=["0.75",C[k]]
bp=ax.boxplot(data,positions=pos,widths=.7,patch_artist=True,showmeans=True,medianprops=dict(color="black",lw=1.4),meanprops=dict(marker="D",markerfacecolor="white",markeredgecolor="black",markersize=5))
for p,c in zip(bp["boxes"],cols): p.set_facecolor(c); p.set_alpha(.8)
for x,d in zip(pos,data): ax.text(x,max(d)+4,f"{st.mean(d):.1f}",ha="center",fontsize=9)
ax.set_xticks([1.5,4.5,7.5]); ax.set_xticklabels(list(T))
ax.set_ylabel("Resources collected in 12 min (50 runs each)")
ax.set_title("Untrained (gray) vs. Trained (color) CPFA Parameters, 50-Run Tests")
ax.grid(axis="y",alpha=.25); ax.set_ylim(0,190)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(facecolor="0.75",label="Untrained (one random parameter set)"),Patch(facecolor="#888",label="Trained (best of 10 GA runs)")],frameon=False,loc="upper left")
fig.tight_layout(); fig.savefig("fig6_untrained_vs_trained_boxplot.png",dpi=200)
