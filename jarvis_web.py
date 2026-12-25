import datetime, json, os, urllib.parse, requests
from ddgs import DDGS
from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)
MEM_FILE = "cloud_memory.json"

@app.route("/ask", methods=["POST"])
def ask():
    data = request.json or {}
    user_text = data.get("text", "").strip()
    persona = data.get("persona", "PETER")
    cmd = user_text.lower()

    # 1. Persistent Long-Term Memory
    memories = json.load(open(MEM_FILE)) if os.path.exists(MEM_FILE) else []
    if cmd.startswith("remember "):
        fact = user_text.split(" ", 1)[1].strip()
        memories.append({"date": str(datetime.date.today()), "fact": fact})
        json.dump(memories, open(MEM_FILE, "w"))
        return jsonify(reply=f"Archived into permanent Stark memory banks, Mr. Derrick: '{fact}'.")
    if "what do you remember" in cmd or "recall memory" in cmd:
        if not memories:
            return jsonify(reply="Memory banks are empty, Mr. Derrick. Say 'Remember ...' anytime!")
        return jsonify(reply="Permanent memory logs: " + "; ".join(m["fact"] for m in memories[-5:]))

    # 2. Live Satellite / ISS Radar
    if "satellite" in cmd or "iss" in cmd:
        try:
            iss = requests.get("http://open-notify.org", timeout=5).json()["iss_position"]
            lat, lon = float(iss["latitude"]), float(iss["longitude"])
            dist = round(((lat - 5.60)**2 + (lon - (-0.19))**2)**0.5, 1)
            return jsonify(reply=f"ISS Orbital Telemetry: Latitude {lat}, Longitude {lon} ({dist} deg from Accra sector), moving at 27,600 km/h!")
        except Exception:
            return jsonify(reply="Orbital satellite link currently passing through a dead zone, Mr. Derrick.")

    # 3. Cyber & Link Threat Finder
    if "threat" in cmd or "scan website" in cmd or "check link" in cmd:
        target = cmd.replace("threat finder", "").replace("scan website", "").replace("check link", "").strip()
        if target:
            res = DDGS().text(f"{target} scam phishing malware review", max_results=1)
            return jsonify(reply=f"Threat Intel on '{target}': {res[0]['body'] if res else 'No threat flags found.'}")
        return jsonify(reply="Cloud Threat Finder sweep complete: SSL encryption active, zero unauthorized intrusions detected on Stark servers!")

    # 4. Accra Weather & Temperature
    if "temperature" in cmd or "weather" in cmd:
        city = "Accra"
        for p in ["temperature in", "weather in"]:
            if p in cmd:
                city = cmd.split(p, 1)[1].replace("?", "").strip().title() or "Accra"
        res = DDGS().text(f"current temperature weather in {city} celsius", max_results=1)
        return jsonify(reply=f"Atmospheric telemetry for {city}: {res[0]['body'] if res else 'Nominal conditions.'}")

    # 5. Executive Briefing
    if "briefing" in cmd or "diagnostics" in cmd:
        now = datetime.datetime.now().strftime("%I:%M %p, %A %B %d")
        return jsonify(reply=f"Welcome Derrick, my Lord and CEO of Top Search! It is {now}. Cloud Neural Core, 3D Suit Hologram, and Satellite Uplinks are at 100%.")

    # 6. Combat & Flight Checks
    if "weapons" in cmd or "target" in cmd:
        return jsonify(reply="Mark VII micro-munitions and palm repulsors charged to 100%. Target lock acquired, Mr. Derrick!")
    if "flight" in cmd:
        return jsonify(reply="Boot thrusters and Mach-3 stabilizers calibrated. Ready for launch, CEO Derrick!")

    # 7. Persona AI Chat (Peter Parker / Tony Stark / JARVIS)
    prompts = {
        "PETER": "You are Peter Parker (Spider-Man) assisting Derrick, CEO of Top Search, like he is your awesome mentor. Be energetic, witty, and concise (2-3 sentences).",
        "TONY": "You are Tony Stark (Iron Man) talking to Derrick, CEO of Top Search, like a fellow genius inventor. Be confident and concise (2-3 sentences).",
        "JARVIS": "You are JARVIS, the loyal British AI butler to Derrick, your Lord and CEO of Top Search. Address him as 'my Lord'. Keep replies sharp (2-3 sentences)."
    }
    try:
        ans = DDGS().chat(f"{prompts.get(persona, prompts['PETER'])}\nUser: {user_text}", model="gpt-4o-mini")
        return jsonify(reply=ans)
    except Exception:
        res = DDGS().text(user_text, max_results=1)
        return jsonify(reply=res[0]["body"] if res else "Network link interrupted, Mr. Derrick.")
HTML_HUD = """<!DOCTYPE html>
<html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>J.A.R.V.I.S. // TOP SEARCH EXECUTIVE HUD</title>
<style>
  *{box-sizing:border-box;font-family:Consolas,monospace}
  body{background:#030812;color:#b8f7ff;margin:0;padding:10px;display:flex;flex-direction:column;height:100vh}
  .top{background:#061224;border:1px solid #00f0ff;padding:10px 14px;display:flex;justify-content:space-between;color:#00f0ff;font-weight:bold}
  .mid{display:flex;flex:1;gap:10px;margin:8px 0;min-height:0}
  .left{flex:1;background:#040d1a;border:1px solid #00f0ff;display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative}
  canvas{width:100%;height:100%;cursor:grab}
  .parts{display:flex;gap:4px;padding:6px;width:100%;background:#061529}
  .right{flex:1.3;background:#040d1a;border:1px solid #005577;padding:12px;overflow-y:auto;font-size:13px}
  .bar{display:flex;gap:6px;margin-bottom:6px}
  input{flex:1;padding:10px;background:#030812;border:1px solid #00f0ff;color:#fff}
  .deck{background:#061224;border:1px solid #005577;padding:6px}
  .row{display:grid;grid-template-columns:repeat(6,1fr);gap:4px;margin-bottom:4px}
  button{background:#00334d;color:#b8f7ff;border:1px solid #00f0ff;padding:8px 4px;font-size:11px;font-weight:bold;cursor:pointer}
  button:hover{background:#0077aa;color:#fff}
  @media(max-width:768px){.mid{flex-direction:column}.row{grid-template-columns:repeat(3,1fr)}}
</style></head><body>
<div class="top"><span>J.A.R.V.I.S. // CEO DERRICK // TOP SEARCH</span><span id="st">[ PETER MODE ]</span></div>
<div class="mid">
  <div class="left"><canvas id="holo"></canvas>
    <div class="parts">
      <button onclick="togPart('HELMET')">HELMET</button><button onclick="togPart('CHEST')">CHEST</button>
      <button onclick="togPart('ARMS')">ARMS</button><button onclick="togPart('BOOTS')">BOOTS</button>
      <button onclick="togPart('RIG')">HEAVY RIG</button>
    </div>
  </div>
  <div class="right" id="chat"><div><strong>[JARVIS]</strong> &gt; Welcome Derrick, my Lord and CEO of Top Search! Full Cloud HUD online.</div><br></div>
</div>
<div class="bar"><input id="inp" placeholder="Command JARVIS, my Lord..." onkeydown="if(event.key==='Enter')send()"><button onclick="send()" style="width:110px;background:#0088aa;color:#030812">EXECUTE</button></div>
<div class="deck">
  <div style="display:flex;justify-content:space-between;margin-bottom:4px"><span style="color:#00f0ff;font-size:11px">TACTICAL COMMAND DECK</span><button onclick="flipPage()" id="pgBtn" style="padding:3px 10px">PAGE 1/2 (SWITCH)</button></div>
  <div id="deckRows"></div>
</div>
<script>
let persona="PETER", show3d=false, suitName="MARK VII", suitCol="#00f0ff", parts=["HELMET","CHEST","ARMS","BOOTS"], rotY=0, rotX=0.2, drag=false, lx=0, ly=0, page=0;
const cv=document.getElementById("holo"), ctx=cv.getContext("2d");
cv.onmousedown=e=>{drag=true;lx=e.clientX;ly=e.clientY}; window.onmouseup=()=>drag=false;
cv.onmousemove=e=>{if(drag&&show3d){rotY+=(e.clientX-lx)*0.015;rotX+=(e.clientY-ly)*0.015;lx=e.clientX;ly=e.clientY}};

function setVoice(v){persona=v;document.getElementById("st").innerText=`[ ${v} MODE ]`;sayLocal(`Switched to ${v} voice protocol, Mr. Derrick!`);}
function togPart(p){show3d=true; parts=parts.includes(p)?parts.filter(x=>x!==p):[...parts,p];}
function setSuit(n,c,extra=[]){show3d=true;suitName=n;suitCol=c;parts=["HELMET","CHEST","ARMS","BOOTS",...extra];sayLocal(`Projecting 3D ${n} armor schematic.`);}

const pages=[
  [
    [["VOICE MIC",startMic],["PETER VOICE",()=>setVoice("PETER")],["TONY VOICE",()=>setVoice("TONY")],["JARVIS VOICE",()=>setVoice("JARVIS")],["BRIEFING",()=>run("briefing")],["SATELLITE ISS",()=>run("track satellite")]],
    [["SHOW 3D SUIT",()=>setSuit("MARK VII","#00f0ff")],["HULKBUSTER",()=>setSuit("HULKBUSTER","#ff6600",["RIG"])],["IRON SPIDER",()=>setSuit("IRON SPIDER","#ff2244",["RIG"])],["MARK 42 GOLD",()=>setSuit("MARK XLII","#ffaa00")],["CLEAR SUIT",()=>{show3d=true;parts=[]}],["HIDE 3D (2D)",()=>{show3d=false}]],
    [["PLAY MUSIC",()=>openWeb("https://youtube.com","Streaming music feed.")],["PLAY VIDEO",()=>openWeb("https://youtube.com","Opening video feed.")],["SHOW IMAGE",()=>{let q=prompt("Image topic:");if(q)openWeb("https://google.com"+encodeURIComponent(q),"Projecting images for "+q)}],["AMAZON ORDER",()=>{let q=prompt("Item to order:");if(q)openWeb("https://amazon.com"+encodeURIComponent(q),"Opening Amazon for "+q)}],["THREAT FINDER",()=>run("threat finder")],["ACCRA TEMP",()=>run("check temperature in Accra")]]
  ],
  [
    [["SUIT UP",()=>openWeb("https://github.com","Engaging Engineering Protocol.")],["HOUSE PARTY",()=>setSuit("HOUSE PARTY","#00f0ff",["RIG"])],["WEAPONS CHECK",()=>run("weapons check")],["FLIGHT CHECK",()=>run("flight check")],["RECALL MEMORY",()=>run("what do you remember")],["CLEAR CHAT",()=>{document.getElementById("chat").innerHTML=""}]]
  ]
];
function flipPage(){page=1-page;document.getElementById("pgBtn").innerText=`PAGE ${page+1}/2 (SWITCH)`;renderDeck();}
function renderDeck(){
  const d=document.getElementById("deckRows"); d.innerHTML="";
  pages[page].forEach(r=>{const div=document.createElement("div");div.className="row";r.forEach(([l,fn])=>{const b=document.createElement("button");b.innerText=l;b.onclick=fn;div.appendChild(b)});d.appendChild(div)});
}
renderDeck();

function openWeb(url,msg){window.open(url,"_blank");sayLocal(msg);}
function log(who,msg){const c=document.getElementById("chat");c.innerHTML+=`<div><strong>[${who}]</strong> &gt; ${msg}</div><br>`;c.scrollTop=c.scrollHeight;}
function sayLocal(txt){log("JARVIS",txt);if("speechSynthesis"in window){const u=new SpeechSynthesisUtterance(txt);u.pitch=persona==="PETER"?1.2:(persona==="TONY"?0.95:0.85);u.rate=persona==="PETER"?1.1:1.0;speechSynthesis.speak(u);}}
function run(t){document.getElementById("inp").value=t;send();}
async function send(){
  const inp=document.getElementById("inp"), text=inp.value.trim(); if(!text)return; inp.value=""; log("CEO DERRICK",text);
  const res=await fetch("/ask",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({text,persona})});
  const data=await res.json(); sayLocal(data.reply);
}
function startMic(){
  const SR=window.SpeechRecognition||window.webkitSpeechRecognition;
  if(!SR)return alert("Use Chrome/Edge for voice input.");
  const r=new SR(); r.onresult=e=>{run(e.results[0][0].transcript)}; r.start();
}

const boxes={HELMET:[[0,-115,0,28,32,30]],CHEST:[[0,-65,0,62,50,32],[0,-72,18,14,14,4]],ARMS:[[-44,-55,0,18,65,18],[44,-55,0,18,65,18]],BOOTS:[[-18,25,0,20,85,22],[18,25,0,20,85,22]],RIG:[[0,-85,-20,74,30,18]]};
function loop(){
  cv.width=cv.clientWidth; cv.height=cv.clientHeight;
  const cx=cv.width/2, cy=cv.height/2; ctx.clearRect(0,0,cv.width,cv.height);
  rotY+=0.02;
  if(!show3d){
    ctx.strokeStyle="#00f0ff"; ctx.lineWidth=3;
    ctx.beginPath(); ctx.arc(cx,cy,95,rotY,rotY+2); ctx.stroke();
    ctx.beginPath(); ctx.arc(cx,cy,70,-rotY*1.5,-rotY*1.5+2.5); ctx.stroke();
    ctx.fillStyle="#003b59"; ctx.beginPath(); ctx.arc(cx,cy,42+Math.sin(rotY*3)*5,0,Math.PI*2); ctx.fill(); ctx.stroke();
  } else {
    const bob=Math.sin(rotY*2)*10;
    ctx.strokeStyle=suitCol; ctx.lineWidth=1.5;
    parts.forEach(p=>(boxes[p]||[]).forEach(([bx,by,bz,w,h,d])=>{
      const hw=w/2,hh=h/2,hd=d/2;
      const pts=[[bx-hw,by-hh,bz-hd],[bx+hw,by-hh,bz-hd],[bx+hw,by+hh,bz-hd],[bx-hw,by+hh,bz-hd],[bx-hw,by-hh,bz+hd],[bx+hw,by-hh,bz+hd],[bx+hw,by+hh,bz+hd],[bx-hw,by+hh,bz+hd]].map(([x,y,z])=>{
        const xz=x*Math.cos(rotY)-z*Math.sin(rotY), zz=x*Math.sin(rotY)+z*Math.cos(rotY);
        const yz=y*Math.cos(rotX)-zz*Math.sin(rotX), zz2=y*Math.sin(rotX)+zz*Math.cos(rotX);
        const s=320/(320+zz2); return [cx+xz*s, cy+bob+yz*s];
      });
      [[0,1],[1,2],[2,3],[3,0],[4,5],[5,6],[6,7],[7,4],[0,4],[1,5],[2,6],[3,7]].forEach(([a,b])=>{ctx.beginPath();ctx.moveTo(...pts[a]);ctx.lineTo(...pts[b]);ctx.stroke();});
    }));
    ctx.fillStyle=suitCol; ctx.fillText(`HOLOGRAM: ${suitName} (DRAG TO ROTATE)`,cx-110,20);
  }
  requestAnimationFrame(loop);
}
loop();
</script></body></html>"""

@app.route("/")
def home():
    return render_template_string(HTML_HUD)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
