"""Dose with the penetration following the measured values: ln P linear in dose between the windows (same as ../2026-12-26-sample8-teda-p3/loading.py).
dx = outlet dt / P(x) with P = P0 exp(s x)  =>  x(t) = ln(1 + s A(t)/P0)/s, s = (P1 - P0)/A_end, A = integral of the outlet count."""
import io, contextlib, math, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()): import analyse as A
t0=A.hms('17:57:47'); tend=A.hms('18:54:48')
tB=A.hms('18:24:47'); tC=A.hms('18:47:17')
ts=[(r["t"],A.out_real(r)) for r in A.O]
def integ(a,b):
    s=0
    for (t0_,c0),(t1,c1) in zip(ts,ts[1:]):
        lo,hi=max(t0_,a),min(t1,b)
        if hi<=lo: continue
        f=lambda t:c0+(c1-c0)*(t-t0_)/(t1-t0_); s+=(f(lo)+f(hi))/2*(hi-lo)
    return s
conv=lambda x:x/1e6*A.K*A.v/1e3      # inlet count x time (count/L x s) -> mg/m2
def make(PA,PB,PC,mode="log"):
    """returns D(t) in mg/m2 and the knot doses"""
    segs=[(t0,tB,PA,PB),(tB,tC,PB,PC),(tC,tend,PC,PC)]
    base=0; table=[]
    for a,b,p0,p1 in segs:
        Aend=integ(a,b)
        s=(p1-p0)/Aend if Aend else 0
        table.append((a,b,p0,p1,Aend,s,base))
        if abs(p1-p0)<1e-12: xend=Aend/p0
        elif mode=="log": xend=math.log(p1/p0)/s
        else: xend=2*Aend/(p0+p1)               # P linear in x: P0 + (P1-P0) x/xend, A = xend (P0+P1)/2
        table[-1]=table[-1]+(xend,); base+=xend
    def D(t):
        for a,b,p0,p1,Aend,s,b0,xend in table:
            if a<=t<=b:
                At=integ(a,t)
                if abs(p1-p0)<1e-12: return conv(b0+At/p0)
                if mode=="log": return conv(b0+math.log(1+s*At/p0)/s)
                # linear P: solve (P0 x + (P1-P0) x^2/(2 xend)) = At
                k=(p1-p0)/(2*xend); x=(-p0+math.sqrt(p0*p0+4*k*At))/(2*k); return conv(b0+x)
        return conv(base) if t>tend else 0.0
    return D
PA,PB,PC=A.res['A'],A.res['B'],A.res['C']
D=make(PA,PB,PC)
if __name__=="__main__":
    print(f"P  A {100*PA:.3f}%  B {100*PB:.3f}%  C {100*PC:.3f}%   K {A.K:.0f}  v {A.v}")
    for n,t in (("B",tB),("C",tC),("end",tend)): print(f"{n}: central {D(t):.0f} mg/m2   P linear in dose {make(PA,PB,PC,'lin')(t):.0f}")
    print("1-sigma on P (A 14%, B 11%, C 5%), all moving together:")
    for f in (+1,-1):
        Dx=make(PA*(1+f*.14),PB*(1+f*.11),PC*(1+f*.05))
        print("  P",'+' if f>0 else '-',[round(Dx(t)) for t in (tB,tC,tend)])
    # step alternatives for burst 4: P stays at P_B until its end, or jumps at its start
    print("segment doses central: A->B",round(D(tB)),"B->C",round(D(tC)-D(tB)),"after C",round(D(tend)-D(tC)))
