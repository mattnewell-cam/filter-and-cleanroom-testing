import csv, math, io, contextlib
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
with contextlib.redirect_stdout(io.StringIO()):
    import analyse as A
hm=lambda s:s/3600
fig,(a1,a2)=plt.subplots(2,1,figsize=(12,8),sharex=True,gridspec_kw=dict(height_ratios=[3,2]))
blue,orange,grey="#2a6fb0","#d9822b","#8a8a8a"
# shade where the inlet counter is off its normal branch
for a,b in zip(A.I,A.I[1:]):
    if not a["ok"] and not b["ok"] and b["t"]-a["t"]<=60: 
        for ax in (a1,a2): ax.axvspan(hm(a["t"]),hm(b["t"]),color="#eeeeee",lw=0)
sat=[r for r in A.I if not r["ok"]]; ok=[r for r in A.I if r["ok"]]
for a,b in zip(A.I,A.I[1:]):
    if b["t"]-a["t"]<=120: a1.plot([hm(a["t"]),hm(b["t"])],[a["n03"],b["n03"]],color=grey,lw=.8,zorder=1)
a1.scatter([hm(r["t"]) for r in sat],[r["n03"] for r in sat],facecolors="white",edgecolors=grey,s=26,zorder=3,label="inlet, as displayed, off the normal branch (counter saturated)")
a1.scatter([hm(r["t"]) for r in ok],[r["n03"] for r in ok],color=grey,s=22,zorder=3,label="inlet, as displayed, normal branch")
a1.scatter([hm(r["t"]) for r in ok],[A.true(r["n03"]) for r in ok],color=blue,s=22,zorder=4,label="inlet, undercount-corrected, normal branch")
oo=[r for r in A.O if not r.get("photo")]; ph=[r for r in A.O if r.get("photo")]
a1.plot([hm(r["t"]) for r in oo],[0.947*r["n03"] for r in oo],color=orange,lw=1.2,marker="o",ms=4,zorder=5,label="outlet, USB log (x 0.947)")
a1.scatter([hm(r["t"]) for r in ph],[0.947*r["n03"] for r in ph],color=orange,marker="s",s=26,zorder=5,label="outlet, screen photos (x 0.947)")
a1.set_yscale("log"); a1.set_ylabel("0.3 µm particles per litre"); a1.legend(fontsize=8,loc="upper left",frameon=False,ncol=2)
a1.set_ylim(100,3e7)
# penetration
pts=[(r["t"],A.P(r,20)) for r in oo if A.P(r,20)]
a2.scatter([hm(t) for t,p in pts],[100*p for t,p in pts],color=orange,s=26,zorder=3,label="outlet reading ÷ inlet 20 s earlier (inlet on its normal branch)")
for (n,a,b),c in zip(A.W[:3],(blue,blue,blue)):
    p=A.res[n[0]]; a2.hlines(100*p,hm(a),hm(b),color=blue,lw=2.5,zorder=4)
a2.hlines([],0,0,color=blue,lw=2.5,label="window mean (A: 17:57-17:59, B: 18:23-18:26, C: 18:42-18:51)")
a2.set_yscale("log"); a2.set_ylim(0.03,0.3); a2.set_yticks([0.03,0.05,0.1,0.2,0.3]); a2.set_yticklabels(["0.03","0.05","0.1","0.2","0.3"]); a2.minorticks_off(); a2.set_ylabel("0.3 µm through, %"); a2.legend(fontsize=8,loc="upper left",frameon=False)
a2.set_xlabel("clock time, 26 Dec"); a2.set_xlim(hm(A.hms("17:52:30")),hm(A.hms("18:55:30")))
tk=[hm(A.hms(f"{h}:{m:02d}:00")) for h,m in [(17,55),(18,0),(18,5),(18,10),(18,15),(18,20),(18,25),(18,30),(18,35),(18,40),(18,45),(18,50),(18,55)]]
a2.set_xticks(tk); a2.set_xticklabels([f"{int(t)}:{round((t%1)*60):02d}" for t in tk],fontsize=8)
for ax in (a1,a2): ax.grid(alpha=.25,lw=.5); [ax.spines[s].set_visible(False) for s in ("top","right")]
plt.tight_layout(); plt.savefig("salt_run.png",dpi=130)
