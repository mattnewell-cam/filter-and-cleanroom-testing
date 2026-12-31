# /// script
# requires-python = ">=3.10"
# dependencies = ["pyserial"]
# ///
"""Live readout and CSV logger for the SDP810 on an Uno. Run: uv run pressure.py  (--demo for fake data)"""
import csv, json, math, random, sys, threading, time, webbrowser
from collections import deque
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

DEMO = "--demo" in sys.argv
LOGS = Path(__file__).parent / "logs"
PORT = 8810
lock = threading.Lock()
S = {"status": "Looking for the board", "zero": 0.0, "file": None, "n": 0}
data = deque(maxlen=6000)  # (time, raw Pa, deg C)
out = None


def add(raw, temp):
    now = time.time()
    with lock:
        data.append((now, raw, temp))
        S["status"], S["n"] = "ok", S["n"] + 1
        if out:
            out[1].writerow([datetime.fromtimestamp(now).isoformat(timespec="milliseconds"),
                             f"{raw - S['zero']:.3f}", f"{raw:.3f}", f"{S['zero']:.3f}", temp])
            out[0].flush()


def set_status(s):
    with lock:
        S["status"] = s


def find_port():
    from serial.tools import list_ports
    ports = [p for p in list_ports.comports() if p.vid]
    known = [p for p in ports if p.vid in (0x2341, 0x2A03, 0x1A86)]
    return (known or ports or [None])[0]


def reader():
    if DEMO:
        while True:
            add(0.4 + 16 + math.sin(time.time() / 5) + random.gauss(0, 0.1), 21.0)
            time.sleep(0.1)
    import serial
    while True:
        p = find_port()
        if not p:
            set_status("Board not found: plug in the USB cable")
            time.sleep(1)
            continue
        try:
            with serial.Serial(p.device, 115200, timeout=3) as ser:
                while True:
                    line = ser.readline().decode("ascii", "ignore").strip()
                    f = line.split(",")
                    if f[0] == "P" and len(f) == 3:
                        try:
                            add(float(f[1]), float(f[2]))
                        except ValueError:
                            pass
                    elif f[0] == "E":
                        set_status("Sensor not responding: check the four wires")
                    elif not line:
                        set_status("Board connected, but no data")
        except (serial.SerialException, OSError):
            set_status("Can't open the board: unplug it and plug it back in")
            time.sleep(1)


def mean_raw(seconds):
    t = time.time() - seconds
    v = [r for (x, r, _) in data if x >= t]
    return sum(v) / len(v) if v else None


def do(action):
    global out
    with lock:
        if action == "zero":
            m = mean_raw(5)
            if m is not None:
                S["zero"] = m
        elif action == "clear":
            S["zero"] = 0.0
        elif action == "start" and not out:
            LOGS.mkdir(exist_ok=True)
            path = LOGS / f"pressure_{datetime.now():%Y-%m-%d_%H%M%S}.csv"
            fh = open(path, "w", newline="", encoding="utf-8")
            w = csv.writer(fh)
            w.writerow(["time", "pressure_pa", "raw_pa", "zero_pa", "sensor_temp_c"])
            out, S["file"] = (fh, w), path.name
        elif action == "stop" and out:
            out[0].close()
            out = None


def state():
    with lock:
        now, z = time.time(), S["zero"]
        live = bool(data) and now - data[-1][0] < 2
        m1, m10 = mean_raw(1), mean_raw(10)
        return {"status": S["status"], "live": live, "zero": z, "recording": bool(out), "file": S["file"],
                "now": m1 - z if live and m1 is not None else None,
                "avg": m10 - z if live and m10 is not None else None,
                "points": [[round(t - now, 2), round(r - z, 3)] for t, r, _ in data if now - t < 60]}


PAGE = """<!doctype html><meta charset=utf-8><title>Room pressure</title>
<style>
body{font:16px system-ui;margin:0;padding:32px;max-width:900px;margin:auto;color:#111;background:#fff}
#now{font-size:112px;font-weight:600;font-variant-numeric:tabular-nums;line-height:1.1}
#avg{font-size:24px;color:#555;font-variant-numeric:tabular-nums}
#msg{color:#b00020;min-height:24px;margin:8px 0}
button{font:inherit;padding:12px 20px;margin:0 8px 8px 0;border:1px solid #888;border-radius:6px;background:#f4f4f4;cursor:pointer}
button.on{background:#b00020;color:#fff;border-color:#b00020}
svg{width:100%;height:260px;margin-top:16px}#file{color:#555}
</style>
<div id=now>--</div><div id=avg></div><div id=msg></div>
<button id=zero>Zero</button><button id=clear>Clear zero</button><button id=rec>Start recording</button> <span id=file></span>
<svg id=c viewBox="0 0 900 260" role=img aria-label="Pressure over the last 60 seconds"></svg>
<script>
const $=i=>document.getElementById(i),post=a=>fetch('/'+a,{method:'POST'}).then(tick);let recording=false
$('zero').onclick=()=>post('zero');$('clear').onclick=()=>post('clear');$('rec').onclick=()=>post(recording?'stop':'start')
function draw(p){if(p.length<2){$('c').innerHTML='';return}
 let v=p.map(q=>q[1]),lo=Math.min(...v),hi=Math.max(...v),pad=Math.max((hi-lo)*.1,.5);lo-=pad;hi+=pad
 const x=t=>60+(t+60)/60*830,y=a=>10+(hi-a)/(hi-lo)*215;let s=''
 for(let i=0;i<5;i++){const a=lo+(hi-lo)*i/4;s+=`<line x1=60 x2=890 y1=${y(a)} y2=${y(a)} stroke="#ddd"/><text x=52 y=${y(a)+4} text-anchor=end font-size=13 fill="#555">${a.toFixed(1)}</text>`}
 for(const t of [-60,-40,-20,0])s+=`<text x=${x(t)} y=248 text-anchor=${t?'middle':'end'} font-size=13 fill="#555">${t} s</text>`
 $('c').innerHTML=s+`<polyline fill=none stroke="#1f5fbf" stroke-width=2 points="${p.map(q=>x(q[0]).toFixed(1)+','+y(q[1]).toFixed(1)).join(' ')}"/>`}
async function tick(){try{const s=await(await fetch('/state')).json();recording=s.recording
 $('now').textContent=s.now==null?'--':s.now.toFixed(1)+' Pa'
 $('avg').textContent=s.avg==null?'':'10 s average: '+s.avg.toFixed(2)+' Pa'
 $('msg').textContent=s.live?'':(s.status==='ok'?'No data':s.status)
 $('rec').textContent=recording?'Stop recording':'Start recording';$('rec').className=recording?'on':''
 $('file').textContent=s.file?(recording?'Recording to ':'Saved ')+s.file:'';draw(s.points)
}catch(e){$('now').textContent='--';$('avg').textContent='';$('msg').textContent='The logger has stopped'}}
setInterval(tick,300);tick()
</script>"""


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def reply(self, body, kind):
        body = body.encode()
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/state":
            self.reply(json.dumps(state()), "application/json")
        else:
            self.reply(PAGE, "text/html; charset=utf-8")

    def do_POST(self):
        do(self.path.strip("/"))
        self.reply("{}", "application/json")


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", PORT), H)
    threading.Thread(target=reader, daemon=True).start()
    print(f"Room pressure: http://127.0.0.1:{PORT}")
    if not DEMO:
        webbrowser.open(f"http://127.0.0.1:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        do("stop")
