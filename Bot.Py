<!DOCTYPE html>
<html lang="bn">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>আমার এজেন্ট</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:system-ui,'Noto Sans Bengali',sans-serif;background:#0f1117;color:#eee;height:100dvh;display:flex;flex-direction:column}
header{display:flex;justify-content:space-between;align-items:center;padding:12px 16px;border-bottom:1px solid #262a36}
button{background:#6c5ce7;color:#fff;border:0;border-radius:10px;padding:9px 14px;font:inherit;cursor:pointer}
.ghost{background:#262a36}
#tasks{max-height:34vh;overflow:auto;padding:8px 16px}
.task{display:flex;gap:10px;align-items:center;background:#1a1d27;border-radius:10px;padding:9px 12px;margin-bottom:6px}
.task span{flex:1}.task small{display:block;color:#9aa}
.done span{text-decoration:line-through;opacity:.5}
#chat{flex:1;overflow:auto;padding:12px 16px;border-top:1px solid #262a36}
.msg{max-width:85%;width:fit-content;padding:10px 13px;border-radius:14px;margin-bottom:8px;white-space:pre-wrap;background:#1a1d27}
.me{margin-left:auto;background:#6c5ce7}
form.bar{display:flex;gap:8px;padding:10px 16px}
select{width:100%;background:#1a1d27;border:1px solid #333848;color:#eee;border-radius:10px;padding:11px;font:inherit}
input{width:100%;background:#1a1d27;border:1px solid #333848;color:#eee;border-radius:10px;padding:11px;font:inherit}
dialog{margin:auto;width:92%;max-width:420px;background:#161922;color:#eee;border:1px solid #333848;border-radius:14px;padding:16px}
dialog label{display:block;margin:10px 0 4px;font-size:14px;color:#aab}

body{background:radial-gradient(120% 60% at 50% 0,#1d1a3a 0,#0b0c12 60%) fixed #0b0c12}
header{flex-wrap:wrap;gap:8px;background:#ffffff08;border-color:#ffffff12}
header b{font-size:18px}header button{padding:7px 11px;font-size:14px}
button{background:linear-gradient(135deg,#7c6cf0,#5a4bd1);transition:transform .12s}
button:active{transform:scale(.95)}button:disabled{opacity:.45}
.ghost{background:#ffffff12}
.task,.msg{background:#ffffff0d;border:1px solid #ffffff12;line-height:1.6}
.msg{border-radius:18px 18px 18px 4px;overflow-wrap:anywhere;animation:up .25s ease}
.me{background:linear-gradient(135deg,#7c6cf0,#5a4bd1);border-radius:18px 18px 4px 18px}
#chat,#tasks{border-color:#ffffff12}
#chips{display:flex;gap:8px;overflow-x:auto;padding:6px 16px 0;flex-shrink:0}
#chips button{background:#ffffff12;white-space:nowrap;font-size:13px;border-radius:20px}
.think{display:flex;align-items:center;gap:5px;color:#b9b3f5}
.think i{width:7px;height:7px;border-radius:50%;background:#a29bfe;animation:dot 1s infinite}
.think i:nth-of-type(2){animation-delay:.15s}.think i:nth-of-type(3){animation-delay:.3s}
@keyframes dot{0%,60%,100%{opacity:.3;transform:none}30%{opacity:1;transform:translateY(-5px)}}
@keyframes up{from{opacity:0;transform:translateY(8px)}}
</style>
</head>
<body>
<header><b>🤖 আমার এজেন্ট</b><div><button id="findBtn">🔍 খুঁজুন</button> <button id="mintBtn">🪙 মিন্ট</button> <button class="ghost" id="setBtn">⚙️ কানেক্ট</button></div></header>
<div id="tasks"></div>
<div id="chat"></div>
<div id="chips"><button>আজকের কাজ সাজিয়ে দাও</button><button>ফ্রি মিন্ট খুঁজে দাও</button><button>ভিডিওর আইডিয়া দাও</button></div>
<form class="bar" id="form">
  <input id="text" placeholder="যেমন: বিকাল ৫টায় ভিডিও আপলোড মনে করিয়ে দিও" autocomplete="off">
  <button type="button" class="ghost" id="mic">🎤</button>
  <button>➤</button>
</form>

<dialog id="dlg">
  <b>কানেক্ট করুন</b>
  <label>Gemini API Key (aistudio.google.com থেকে)</label><input id="key" type="password">
  <label>আমার চেইন</label>
  <select id="chain"><option value="0x2105">Base</option><option value="0x1">Ethereum</option><option value="0x38">BNB Chain</option><option value="0x89">Polygon</option><option value="0xaa36a7">Sepolia (টেস্ট)</option></select>
  <label>উত্তরের ধরন</label><select id="model"><option value="gemini-flash-latest">ভেবে-চিন্তে উত্তর</option><option value="gemini-flash-lite-latest">দ্রুত উত্তর</option></select>
  <label>Telegram Bot Token (@BotFather থেকে, ঐচ্ছিক)</label><input id="tg" type="password">
  <label>Telegram Chat ID (ঐচ্ছিক)</label><input id="cid">
  <div style="display:flex;gap:8px;margin-top:14px"><button id="save">সেভ</button><button class="ghost" id="test">Telegram টেস্ট</button></div>
</dialog>

<dialog id="mintDlg">
  <b>NFT মিন্ট</b>
  <label>কনট্র্যাক্ট অ্যাড্রেস (প্রজেক্টের অফিসিয়াল জায়গা থেকে)</label><input id="addr" placeholder="0x...">
  <label>মিন্ট ফাংশন</label>
  <select id="fn"><option>mint(uint256)</option><option>mint()</option><option>publicMint(uint256)</option><option>publicMint()</option><option>claim()</option></select>
  <label>কয়টা</label><input id="qty" type="number" min="1" value="1">
  <label>প্রতিটার দাম (ETH/BNB, ফ্রি হলে 0)</label><input id="price" inputmode="decimal" value="0">
  <div style="display:flex;gap:8px;margin-top:14px"><button id="go">ওয়ালেট দিয়ে মিন্ট</button><button class="ghost" id="close">বন্ধ</button></div>
</dialog>

<script src="https://cdnjs.cloudflare.com/ajax/libs/ethers/6.13.4/ethers.umd.min.js"></script>
<script>
const NONET='এখান থেকে Gemini-তে পৌঁছানো যাচ্ছে না। ফাইলটা চ্যাটের ভেতরে না খুলে অনলাইন লিংক (https://) থেকে Chrome-এ খুলুন, আর ইন্টারনেট চালু আছে কি না দেখুন।';
const $=id=>document.getElementById(id);
const load=(k,d)=>{try{return JSON.parse(localStorage.getItem(k))??d}catch{return d}};
const store=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch{}};
let tasks=load('tasks',[]), cfg=load('cfg',{model:'gemini-flash-latest'}), history=[];

function say(t,me){
  const d=document.createElement('div');d.className='msg'+(me?' me':'');$('chat').append(d);
  const down=()=>$('chat').scrollTop=1e9;
  if(me){d.textContent=t;down();return}
  const chars=Array.from(String(t)), step=Math.max(1,Math.ceil(chars.length/120));let i=0;
  (function type(){i+=step;d.textContent=chars.slice(0,i).join('');down();if(i<chars.length)setTimeout(type,18)})();
}
async function think(label,work){
  const d=document.createElement('div');d.className='msg think';d.append(label);
  for(let i=0;i<3;i++)d.append(document.createElement('i'));
  $('chat').append(d);$('chat').scrollTop=1e9;
  const lock=v=>document.querySelectorAll('#form button,#chips button,#findBtn').forEach(x=>x.disabled=v);
  lock(true);
  try{const [r]=await Promise.all([work(),new Promise(ok=>setTimeout(ok,1200))]);return r}
  finally{d.remove();lock(false)}
}
async function gemini(body){
  const call=m=>fetch(`https://generativelanguage.googleapis.com/v1beta/models/${m}:generateContent`,{method:'POST',headers:{'Content-Type':'application/json','x-goog-api-key':cfg.key},body:JSON.stringify(body)});
  let r=await call(cfg.model);
  if(r.status===429||r.status===503) r=await call('gemini-flash-lite-latest');
  return r;
}

function render(){
  store('tasks',tasks);
  $('tasks').textContent='';
  if(!tasks.length){$('tasks').textContent='এখনো কোনো কাজ নেই।';return}
  tasks.forEach(t=>{
    const row=document.createElement('div');row.className='task'+(t.done?' done':'');
    const c=document.createElement('input');c.type='checkbox';c.checked=t.done;c.style.width='auto';
    c.onchange=()=>{t.done=c.checked;render()};
    const s=document.createElement('span');s.textContent=t.title;
    if(t.due){const m=document.createElement('small');m.textContent='⏰ '+new Date(t.due).toLocaleString('bn-BD');s.append(m)}
    const x=document.createElement('button');x.className='ghost';x.textContent='✕';
    x.onclick=()=>{tasks=tasks.filter(y=>y!==t);render()};
    row.append(c,s,x);$('tasks').append(row);
  });
}

async function telegram(text){
  if(!cfg.tg||!cfg.cid) return false;
  try{
    const r=await fetch(`https://api.telegram.org/bot${cfg.tg}/sendMessage`,{method:'POST',body:new URLSearchParams({chat_id:cfg.cid,text})});
    return r.ok;
  }catch{return false}
}

function addTask(title,due){
  tasks.push({id:Date.now()+Math.floor(Math.random()*1000),title,due:due||null,done:false,notified:false});
}

async function ask(userText){
  const system=`তুমি ব্যবহারকারীর ব্যক্তিগত এজেন্ট। সহজ বাংলায় ছোট উত্তর দাও।
এখনকার স্থানীয় সময়: ${new Date().toString()}
কাজের তালিকা: ${JSON.stringify(tasks)}
শুধু JSON দাও: {"reply":"...","actions":[{"type":"add","title":"...","due":"YYYY-MM-DDTHH:mm অথবা null"},{"type":"done","id":0},{"type":"delete","id":0},{"type":"telegram","text":"..."},{"type":"find"},{"type":"mint","address":"0x...","qty":1,"price":"0"}]}
মিন্ট করতে বললে mint action দাও। অ্যাড্রেস বা দাম কখনো বানিয়ে লিখবে না; না থাকলে ফাঁকা রাখো। তুমি নিজে মিন্ট করো না, শুধু ফর্ম খুলে দাও।
পোস্ট, ভিডিও স্ক্রিপ্ট বা ক্যাপশন লিখতে বললে পুরো লেখাটা reply-তে দাও। যা করতে পারো না তা করেছ বলে দাবি করবে না।`;
  history.push({role:'user',parts:[{text:userText}]});
  const r=await gemini({systemInstruction:{parts:[{text:system}]},contents:history.slice(-11),generationConfig:{responseMimeType:'application/json'}});
  const data=await r.json();
  if(!r.ok){history.pop();throw new Error(data.error?.message||r.status)}
  const raw=data.candidates[0].content.parts.map(p=>p.text||'').join('');
  history.push({role:'model',parts:[{text:raw}]});
  return JSON.parse(raw);
}

async function handle(text){
  say(text,true);
  if(!cfg.key){await think('ভাবছি',async()=>{});addTask(text);render();say('কাজটা তালিকায় রাখলাম। বুঝে কাজ করার জন্য ⚙️ কানেক্ট থেকে Gemini API Key দিন।');return}
  try{
    const out=await think('ভাবছি',()=>ask(text));
    for(const a of out.actions||[]){
      if(a.type==='add'&&a.title) addTask(a.title,a.due);
      if(a.type==='done') tasks.forEach(t=>{if(t.id==a.id)t.done=true});
      if(a.type==='delete') tasks=tasks.filter(t=>t.id!=a.id);
      if(a.type==='telegram') say(await telegram(a.text)?'✅ Telegram-এ পাঠানো হয়েছে':'❌ Telegram-এ পাঠানো যায়নি');
      if(a.type==='find') await findMints();
      if(a.type==='mint') openMint(text.includes(a.address)?a.address:'',a.qty,a.price);
    }
    render();say(out.reply||'ঠিক আছে।');
  }catch(e){say(e instanceof TypeError&&/fetch|network|load failed/i.test(e.message)?NONET:'সমস্যা হয়েছে: '+e.message)}
}

$('form').onsubmit=e=>{e.preventDefault();const v=$('text').value.trim();if(v){$('text').value='';handle(v)}};

document.querySelectorAll('#chips button').forEach(x=>x.onclick=()=>handle(x.textContent));
$('mic').onclick=()=>{
  const SR=window.SpeechRecognition||window.webkitSpeechRecognition;
  if(!SR) return say('এই ব্রাউজারে ভয়েস চলে না। Chrome ব্যবহার করুন।');
  const rec=new SR();rec.lang='bn-BD';
  rec.onresult=e=>handle(e.results[0][0].transcript);
  rec.onerror=()=>say('ভয়েস শোনা যায়নি, আবার চেষ্টা করুন।');
  rec.start();
};

$('setBtn').onclick=()=>{['key','model','tg','cid','chain'].forEach(k=>$(k).value=cfg[k]||{chain:'0x2105',model:'gemini-flash-latest'}[k]||'');$('dlg').showModal()};
function saveCfg(){['key','model','tg','cid','chain'].forEach(k=>cfg[k]=$(k).value.trim());cfg.model||='gemini-flash-latest';store('cfg',cfg)}
$('save').onclick=()=>{saveCfg();$('dlg').close();say('সেভ হয়েছে।')};
$('test').onclick=async()=>{saveCfg();alert(await telegram('আমার এজেন্ট কানেক্ট হয়েছে ✅')?'কাজ করছে':'হয়নি। Token, Chat ID দেখুন এবং বটে /start দিন।')};

async function findMints(){
  if(!cfg.key) return say('খোঁজার জন্য আগে ⚙️ কানেক্টে Gemini API Key দিন।');
  const id=cfg.chain||'0x2105', name={'0x2105':'Base','0x1':'Ethereum','0x38':'BNB Chain','0x89':'Polygon','0xaa36a7':'Sepolia testnet'}[id];
  say(name+'-এ মিন্ট খুঁজছি।');
  const q=`আজ ${new Date().toDateString()}। ওয়েবে খুঁজে ${name} চেইনে এখন চলছে বা সামনে আসছে এমন ফ্রি ও কম দামের NFT মিন্টের তালিকা বাংলায় দাও। প্রতিটার জন্য: নাম, দাম, শুরু ও শেষের তারিখ, কিভাবে মিন্ট করতে হয়, কেন করা যেতে পারে, ঝুঁকি, অফিসিয়াল লিংক। যা নিশ্চিত নও তা "জানা নেই" লেখো। কনট্র্যাক্ট অ্যাড্রেস বানিয়ে লিখবে না।`;
  try{
    const [r,data]=await think('ওয়েবে খুঁজছি',async()=>{const r=await gemini({contents:[{parts:[{text:q}]}],tools:[{google_search:{}}]});return [r,await r.json()]});
    if(!r.ok) throw new Error(data.error?.message||r.status);
    const c=data.candidates[0], links=c.groundingMetadata?.groundingChunks||[];
    if(!links.length) return say('যাচাই করার মতো কোনো সূত্র পাওয়া যায়নি, তাই তালিকা দেখালাম না। আবার চেষ্টা করুন।');
    say(c.content.parts.map(p=>p.text||'').join(''));
    const box=document.createElement('div');box.className='msg';box.textContent='সূত্র (নিজে যাচাই করুন):';
    links.slice(0,8).forEach(l=>{
      if(!l.web?.uri?.startsWith('https://')) return;
      const a=document.createElement('a');a.href=l.web.uri;a.textContent=l.web.title||l.web.uri;a.target='_blank';a.rel='noopener';a.style.cssText='display:block;color:#a29bfe';box.append(a);
    });
    $('chat').append(box);
  }catch(e){say(e instanceof TypeError&&/fetch|network|load failed/i.test(e.message)?NONET:'খোঁজা যায়নি: '+e.message)}
}
$('findBtn').onclick=findMints;
function openMint(address,qty,price){
  if(address) $('addr').value=address;
  if(qty) $('qty').value=qty;
  if(price!==undefined&&price!=='') $('price').value=price;
  if(!$('mintDlg').open) $('mintDlg').showModal();
}
const TESTNETS=[11155111n,97n,84532n,80002n];
async function mint(){
  if(!window.ethers) return say('লাইব্রেরি লোড হয়নি। ইন্টারনেট দেখে পেজ রিফ্রেশ করুন।');
  if(!window.ethereum) return say('ওয়ালেট পাওয়া যায়নি। পেজটা MetaMask অ্যাপের ভেতরের ব্রাউজারে খুলুন।');
  const address=$('addr').value.trim(), sig=$('fn').value, qty=Number($('qty').value);
  if(!ethers.isAddress(address)) return say('কনট্র্যাক্ট অ্যাড্রেসটা ঠিক নয়।');
  if(!Number.isInteger(qty)||qty<1) return say('সংখ্যাটা ঠিক নয়।');
  const hasQty=sig.includes('uint256'), count=hasQty?qty:1, args=hasQty?[qty]:[];
  try{
    const provider=new ethers.BrowserProvider(window.ethereum);
    await provider.send('eth_requestAccounts',[]);
    await window.ethereum.request?.({method:'wallet_switchEthereumChain',params:[{chainId:cfg.chain||'0x2105'}]});
    const fresh=new ethers.BrowserProvider(window.ethereum);
    const signer=await fresh.getSigner(), net=await fresh.getNetwork();
    if(await fresh.getCode(address)==='0x') return say('এই নেটওয়ার্কে ওই অ্যাড্রেসে কোনো কনট্র্যাক্ট নেই।');
    const value=ethers.parseEther($('price').value.trim()||'0')*BigInt(count);
    const fn=new ethers.Contract(address,['function '+sig+' payable'],signer).getFunction(sig);
    say('পরীক্ষা করছি…');
    await fn.staticCall(...args,{value});
    const real=!TESTNETS.includes(net.chainId);
    if(!confirm(`${real?'⚠️ আসল টাকার নেটওয়ার্ক!':'টেস্ট নেটওয়ার্ক'} (chain ${net.chainId})\nকনট্র্যাক্ট: ${address}\nসংখ্যা: ${count}\nদাম: ${ethers.formatEther(value)} + গ্যাস ফি\n\nমিন্ট করবেন?`)) return say('বাতিল করা হলো।');
    const tx=await fn(...args,{value});
    say('পাঠানো হয়েছে, অপেক্ষা করুন…\n'+tx.hash);
    await tx.wait();
    say('✅ মিন্ট সফল');
    telegram('✅ NFT মিন্ট সফল: '+tx.hash);
  }catch(e){say('মিন্ট হয়নি: '+(e.shortMessage||e.message))}
}
$('mintBtn').onclick=()=>openMint();
$('close').onclick=()=>$('mintDlg').close();
$('go').onclick=()=>{$('mintDlg').close();mint()};

setInterval(()=>{
  let changed=false;
  tasks.forEach(t=>{
    if(t.due&&!t.done&&!t.notified&&new Date(t.due)<=new Date()){
      t.notified=true;changed=true;
      say('⏰ রিমাইন্ডার: '+t.title);
      navigator.vibrate?.([300,150,300]);
      telegram('⏰ রিমাইন্ডার: '+t.title);
    }
  });
  if(changed) render();
},15000);

render();
think('ভাবছি',async()=>{}).then(()=>say('আসসালামু আলাইকুম! আজ কী কী করতে হবে বলুন।'));
</script>
</body>
</html>
