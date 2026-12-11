import csv,glob,os,statistics as st
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.family":"serif","font.serif":["Times New Roman","DejaVu Serif"],"font.size":10,"axes.spines.top":False,"axes.spines.right":False})
def g(folders):
    d={}
    for f in folders:
        for p in glob.glob(f+"/gen_*.gapy"): d[int(os.path.basename(p)[4:-5])]=st.mean(float(r["fitness"]) for r in csv.DictReader(open(p)))
    return d
A="gapy_saves"
R=[[A+"/CPFA_random_10by10_1794531353_e_1_p_30_r_24_tag_256_t_720_k_5",A+"/CPFA_random_10by10_1794751231_e_1_p_30_r_24_tag_256_t_720_k_5"]]+[[f] for f in sorted(glob.glob(A+"/CPFA_random_10by10_1795*"))+sorted(glob.glob(A+"/CPFA_random_10by10_1796*"))]
P=[[f] for f in sorted(glob.glob("gapy_saves/CPFA_powerlaw*")+glob.glob("octavio/gapy_saves/CPFA_powerlaw*")+glob.glob("jared/gapy_saves/CPFA_powerlaw*"))]
C=[[f] for f in sorted(glob.glob(A+"/CPFA_clustered*"))]
fig,ax=plt.subplots(1,3,figsize=(15,4.3),sharey=True)
for a,(n,runs,c) in zip(ax,[("Random",R,"#2a6fdb"),("Powerlaw",P,"#e07b1a"),("Clustered",C,"#2a9d6f")]):
    for i,r in enumerate(runs):
        d=g(r); x=sorted(d); a.plot(x,[d[k] for k in x],color=c,alpha=.75,lw=1.1)
    a.set_title(f"{n}: {len(runs)} training runs"); a.set_xlabel("Generation"); a.grid(alpha=.25); a.set_xlim(0,60)
    print(n,len(runs))
ax[0].set_ylabel("Mean population fitness (resources in 12 min)")
fig.suptitle("Mean Fitness per Generation for All 30 GA Training Runs (first 60 generations shown)",y=1.0)
fig.tight_layout(); fig.savefig("fig4_all_30_runs.png",dpi=200)
