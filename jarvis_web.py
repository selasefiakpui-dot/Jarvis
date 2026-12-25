import datetime, os, urllib.parse, requests
from ddgs import DDGS
from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)

HTML_HUD = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>J.A.R.V.I.S. // TOP SEARCH 24/7 CLOUD HUD</title>
<style>
  body { background:#030812; color:#b8f7ff; font-family:Consolas,monospace; margin:0; padding:16px; }
  .header { border:1px solid #00f0ff; background:#061224; padding:14px; display:flex; justify-content:space-between; border-radius:6px; }
  .core { width:110px; height:110px; border-radius:50%; border:4px solid #00f0ff; box-shadow:0 0 25px #00f0ff; margin:20px auto; animation:pulse 2.5s infinite; }
  @keyframes pulse { 0%,100%{transform:scale(0.95);} 50%{transform:scale(1.06);} }
  #chat { height:320px; overflow-y:auto; border:1px solid #005577; background:#040d1a; padding:12px; border-radius:6px; margin-bottom:10px; }
  .bar { display:flex; gap:8px; margin-bottom:10px; }
  input { flex:1; padding:12px; background:#030812; border:1px solid #00f0ff; color:#fff; font-family:Consolas; }
  button { padding:12px 16px; background:#00334d; color:#00f0ff; border:1px solid #00f0ff; font-family:Consolas; font-weight:bold; cursor:pointer; }
  button:hover { background:#0077aa; color:#fff; }
  .grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(140px,1fr)); gap:8px; }
</style>
</head>
<body>
  <div class="header"><span><strong>J.A.R.V.I.S. // CEO DERRICK // TOP SEARCH</strong></span><span>[ 24/7 CLOUD ONLINE ]</span></div>
  <div class="core"></div>
  <div id="chat"><div>[JARVIS] &gt; Welcome Derrick, my Lord and CEO of Top Search! Cloud neural core is online 24/7.</div><br></div>
  <div class="bar"><input id="cmd" placeholder="Ask Peter/JARVIS anything..." onkeydown="if(event.key==='Enter')send()"><button onclick="send()">EXECUTE</button></div>
  <div class="grid">
    <button onclick="quick('briefing')">BRIEFING</button>
    <button onclick="quick('track satellite')">SATELLITE ISS</button>
    <button onclick="quick('check temperature in Accra')">ACCRA TEMP</button>
    <button onclick="quick('weapons check')">WEAPONS CHECK</button>
  </div>
<script>
function speak(txt){
  if('speechSynthesis' in window){
    const u = new SpeechSynthesisUtterance(txt);
    u.pitch = 1.15; u.rate = 1.08;
    speechSynthesis.speak(u);
  }
}
function addLog(who, msg){
  const c = document.getElementById('chat');
  c.innerHTML += `<div><strong>[${who}]</strong> &gt; ${msg}</div><br>`;
  c.scrollTop = c.scrollHeight;
}
function quick(t){ document.getElementById('cmd').value = t; send(); }
async function send(){
  const inp = document.getElementById('cmd');
  const text = inp.value.trim();
  if(!text) return;
  inp.value = '';
  addLog('CEO DERRICK', text);
  const res = await fetch('/ask', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({text})});
  const data = await res.json();
  addLog('JARVIS', data.reply);
  speak(data.reply);
}
</script>
</body></html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_HUD)

@app.route("/ask", methods=["POST"])
def ask():
    user_text = (request.json or {}).get("text", "").strip()
    cmd = user_text.lower()
    if "satellite" in cmd:
        try:
            iss = requests.get("http://open-notify.org", timeout=5).json()["iss_position"]
            return jsonify(reply=f"ISS Satellite live at Latitude {iss['latitude']}, Longitude {iss['longitude']}, Mr. Derrick!")
        except Exception:
            return jsonify(reply="Satellite telemetry currently out of range, Mr. Derrick.")
    if "briefing" in cmd:
        now = datetime.datetime.now().strftime("%I:%M %p, %B %d")
        return jsonify(reply=f"Welcome Derrick, my Lord and CEO of Top Search! Cloud systems nominal at {now}.")
    try:
        prompt = f"You are Peter Parker / JARVIS assisting Derrick, CEO of Top Search. Keep replies fun, sharp, and concise (2-3 sentences).\nUser: {user_text}"
        ans = DDGS().chat(prompt, model="gpt-4o-mini")
        return jsonify(reply=ans)
    except Exception:
        res = DDGS().text(user_text, max_results=1)
        return jsonify(reply=res[0]["body"] if res else "Network link interrupted, Mr. Derrick.")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
