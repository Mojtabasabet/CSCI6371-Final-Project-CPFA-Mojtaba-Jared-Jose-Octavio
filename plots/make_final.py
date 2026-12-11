import csv,glob,os,statistics as st
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
G="gapy_saves"
C={"Random":"#2a6fdb","Powerlaw":"#e07b1a","Clustered":"#2a9d6f"}
plt.rcParams.update({"font.family":"serif","font.serif":["Times New Roman","DejaVu Serif"],"font.size":11,"axes.spines.top":False,"axes.spines.right":False})
def gens(folders):
    d={}
    for f in folders:
        for p in glob.glob(f+"/gen_*.gapy"): d[int(os.path.basename(p)[4:-5])]=[float(r["fitness"]) for r in csv.DictReader(open(p))]
    return d
# Task 1: Random Run 1 (two folders, resumed at gen 99)
g=gens(sorted(glob.glob(G+"/CPFA_random_10by10_17945*"))+sorted(glob.glob(G+"/CPFA_random_10by10_179475*")))
x=sorted(g); m=[st.mean(g[i]) for i in x]; s=[st.pstdev(g[i]) for i in x]; b=[max(g[i]) for i in x]
fig,ax=plt.subplots(figsize=(8,4.5))
ax.fill_between(x,[a-c for a,c in zip(m,s)],[a+c for a,c in zip(m,s)],color=C["Random"],alpha=.2,label="Mean ± SD")
ax.plot(x,m,color=C["Random"],lw=1.8,label="Mean fitness"); ax.plot(x,b,color="0.35",lw=1,ls="--",label="Best individual")
ax.set(xlabel="Generation",ylabel="Fitness (resources collected in 12 min)",title=f"Task 1: First GA Training Run (Random, {len(x)} generations)")
ax.legend(frameon=False,loc="lower right"); ax.grid(alpha=.25); fig.tight_layout(); fig.savefig("fig1_task1_fitness_curve.png",dpi=200)
print("Task1 gens",x[0],x[-1],"first %.1f last %.1f"%(m[0],m[-1]))
# Final tests
E={"Random":"EVAL_CPFA_random_10by10_1794772922","Powerlaw":"EVAL_CPFA_powerlaw_10by10_1796005131","Clustered":"EVAL_CPFA_clustered_10by10_1795912426"}
D={}
P={"Random":"random","Powerlaw":"powerlaw","Clustered":"cluster"}
for k,v in E.items():
    f=glob.glob(f"{G}/{v}*")[0]
    tot=[float(l.split(",")[0]) for l in open(glob.glob(f+f"/{P[k]}_*iAntTagData.txt")[0]).readlines()[1:] if l.strip()]
    pm=[[int(t) for t in l.split(":")[1].split(",")] for l in open(glob.glob(f+f"/{P[k]}_*ForageData.txt")[0]) if l.startswith("Forage")]
    D[k]=(tot,np.array(pm)); print(k,len(tot),"mean %.2f median %.1f sd %.2f min %d max %d"%(st.mean(tot),st.median(tot),st.stdev(tot),min(tot),max(tot)),"pm rows",len(pm))
fig,ax=plt.subplots(figsize=(7,4.8))
bp=ax.boxplot([D[k][0] for k in D],tick_labels=[f"{k}\n(n = 50)" for k in D],patch_artist=True,widths=.5,showmeans=True,medianprops=dict(color="black",lw=1.5),meanprops=dict(marker="D",markerfacecolor="white",markeredgecolor="black"))
for p,k in zip(bp["boxes"],D): p.set_facecolor(C[k]); p.set_alpha(.6)
for i,k in enumerate(D,1): ax.text(i+.3,st.mean(D[k][0]),"M = %.2f"%st.mean(D[k][0]),va="center",fontsize=10)
ax.set(ylabel="Resources collected in 12 min",title="Task 2: 50-Run Test of the Best Parameters (Best of 10 Runs)"); ax.grid(axis="y",alpha=.25)
fig.tight_layout(); fig.savefig("fig2_task2_boxplot.png",dpi=200)
fig,ax=plt.subplots(figsize=(10,4.8)); w=.27; xx=np.arange(1,13)
for j,k in enumerate(D):
    pm=D[k][1]; mu=pm.mean(0); sd=pm.std(0,ddof=1)
    ax.bar(xx+(j-1)*w,mu,w,yerr=sd,capsize=2,color=C[k],alpha=.85,label=k,error_kw=dict(lw=.7)); print(k,"per-min",np.round(mu,1).tolist())
ax.set_xticks(xx); ax.set(xlabel="Minute",ylabel="Resources collected (mean ± SD, 50 runs)",title="Task 3: Resources Collected in Each Minute"); ax.set_ylim(0,22)
ax.legend(frameon=False,ncol=3,loc="upper center"); ax.grid(axis="y",alpha=.25); fig.tight_layout(); fig.savefig("fig3_task3_per_minute.png",dpi=200)
