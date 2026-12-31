"""Bag-fill display: live 2 s average pressure, target line, fill timer, resistance at the end.
Reads the running pressure.py (port 8810). Run: uv run --no-project python fill.py, then http://127.0.0.1:8811
Fills are appended to logs/fills.csv. Resistance = mean pressure x area / flow; area 43.0 cm2 is the 74 mm cup."""
import csv, json, time, urllib.request
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
LOG = Path(__file__).parent / "logs" / "fills.csv"
PAGE = """<!doctype html><meta charset=utf-8><title>Bag fill</title><style>
*{box-sizing:border-box}body{font:18px system-ui;margin:0;padding:2vh 2vw;min-height:100vh;display:flex;flex-direction:column;color:#111;background:#fff}
#row{display:flex;gap:6vw;align-items:flex-end}.big{font-size:min(20vh,13vw);white-space:nowrap;font-weight:600;line-height:1.05;font-variant-numeric:tabular-nums}
.lab{color:#555}#msg{color:#b00020;min-height:26px}svg{width:100%;flex:1 1 0;min-height:140px;margin:8px 0 16px}
button{font:inherit;font-size:22px;padding:14px 28px;border:0;border-radius:6px;background:#2a78d6;color:#fff;cursor:pointer}
button.on{background:#b00020}label{margin-right:28px}input{font:inherit;width:76px;padding:8px;border:1px solid #888;border-radius:6px}
#ctl{display:flex;align-items:center;flex-wrap:wrap;gap:8px}table{border-collapse:collapse;margin-top:20px;font-variant-numeric:tabular-nums}
td,th{padding:6px 28px 6px 0;text-align:left;border-bottom:1px solid #ddd}th{font-weight:500;color:#555}</style>
<div id=row><div><div class=lab>Pressure</div><div class=big id=p>--</div></div><div><div class=lab>Fill time</div><div class=big id=t>0:00</div></div></div>
<div id=msg></div><svg id=c role=img aria-label="Pressure over the last 60 seconds"></svg>
<div id=ctl><label>Target <input id=g type=number value=80> Pa</label><label>Bag <input id=v type=number value=100> L</label><button id=b>Start fill</button></div>
<table id=r hidden><thead><tr><th>Started<th>Time<th>Average pressure<th>Flow<th>Air speed<th>Resistance</thead><tbody></tbody></table>
<script>
const $=i=>document.getElementById(i),A=43.0;let t0=null,sum=0,n=0
const clock=s=>Math.floor(s/60)+':'+String(Math.floor(s%60)).padStart(2,'0')
function smooth(p){let o=[],j=0,s=0;for(let i=0;i<p.length;i++){s+=p[i][1];while(p[i][0]-p[j][0]>2)s-=p[j++][1];o.push([p[i][0],Math.abs(s/(i-j+1))])}return o.filter(a=>a[0]-p[0][0]>=2||p.length<25)}
function draw(q){const g=+$('g').value||0,W=$('c').clientWidth,H=$('c').clientHeight,v=q.map(a=>a[1]);let lo=Math.min(...v),hi=Math.max(...v)
 const pad=Math.max((hi-lo)*.12,(4-(hi-lo))/2,.5);lo=Math.max(0,lo-pad);hi+=pad
 const x=t=>64+(t+60)/60*(W-76),y=a=>12+(hi-a)/(hi-lo)*(H-44),step=[.5,1,2,5,10,20,50,100].find(k=>(hi-lo)/k<=7)||200;let s=''
 for(let i=Math.ceil(lo/step);i*step<=hi;i++){const a=i*step;s+=`<line x1=64 x2=${W-12} y1=${y(a)} y2=${y(a)} stroke="#e6e6e6"/><text x=54 y=${y(a)+5} text-anchor=end font-size=15 fill="#555">${step<1?a.toFixed(1):a}</text>`}
 for(const t of[-60,-45,-30,-15,0])s+=`<text x=${x(t)} y=${H-6} text-anchor=${t?'middle':'end'} font-size=15 fill="#555">${t} s</text>`
 if(g>=lo&&g<=hi)s+=`<line x1=64 x2=${W-12} y1=${y(g)} y2=${y(g)} stroke="#555" stroke-width=1.5 stroke-dasharray="7 6"/>`
 $('c').innerHTML=s+`<polyline fill=none stroke="#2a78d6" stroke-width=3 stroke-linejoin=round points="${q.map(a=>x(a[0]).toFixed(1)+','+y(a[1]).toFixed(1)).join(' ')}"/>`}
async function tick(){let s;try{s=await(await fetch('/state')).json()}catch(e){s={}}
 if(s.live&&s.points.length){const q=smooth(s.points),now=q[q.length-1][1];$('p').textContent=now.toFixed(1)+' Pa';$('msg').textContent='';draw(q);if(t0){sum+=now;n++}}
 else{$('p').textContent='--';$('msg').textContent='No reading from the sensor'}
 if(t0)$('t').textContent=clock((Date.now()-t0)/1000)}
$('b').onclick=async()=>{if(!t0){t0=Date.now();sum=n=0;$('b').textContent='Bag full';$('b').className='on';return}
 const s=(Date.now()-t0)/1000,L=+$('v').value,p=sum/n,q=L/s*60,u=L*1000/s/A,d=new Date(t0);t0=null;$('b').textContent='Start fill';$('b').className='';$('t').textContent=clock(s)
 $('r').hidden=false;$('r').tBodies[0].insertAdjacentHTML('beforeend',`<tr><td>${d.toLocaleTimeString()}<td>${s.toFixed(1)} s<td>${p.toFixed(1)} Pa<td>${q.toFixed(1)} L/min<td>${u.toFixed(1)} cm/s<td><b>${(p/u).toFixed(2)} Pa per cm/s</b>`)
 await fetch('/fill',{method:'POST',body:JSON.stringify([d.toISOString(),s.toFixed(1),L,p.toFixed(2),A,(p/u).toFixed(3)])})}
setInterval(tick,400);tick()
</script>"""
class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def send(self, b, k):
        self.send_response(200); self.send_header("Content-Type", k); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path == "/state":
            try: b = urllib.request.urlopen("http://127.0.0.1:8810/state", timeout=2).read()
            except OSError: b = b"{}"
            self.send(b, "application/json")
        else: self.send(PAGE.encode(), "text/html; charset=utf-8")
    def do_POST(self):
        row = json.loads(self.rfile.read(int(self.headers["Content-Length"]))); new = not LOG.exists()
        with open(LOG, "a", newline="") as f:
            w = csv.writer(f)
            if new: w.writerow(["start_utc", "seconds", "litres", "mean_pa", "area_cm2", "pa_per_cm_s"])
            w.writerow(row)
        self.send(b"{}", "application/json")
if __name__ == "__main__": ThreadingHTTPServer(("127.0.0.1", 8811), H).serve_forever()
