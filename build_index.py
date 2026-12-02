import json
data = open('site-data.json').read()
html = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>CET-CAW · 六级音频工作台</title>
<style>
:root{
  --blue:#1E3A5F; --blue2:#2B5B9E; --red:#C02626; --gray:#555555;
  --bg:#F4F6F9; --card:#FFFFFF; --ink:#1B2430; --muted:#6B7686; --line:#E4E9F0;
  --r-out:16px; --r-in:10px;
  --shadow:0 1px 2px rgba(27,36,48,.06),0 4px 14px rgba(27,36,48,.06);
}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:"Microsoft YaHei",-apple-system,"PingFang SC",sans-serif;background:var(--bg);color:var(--ink);line-height:1.65}
.wrap{max-width:760px;margin:0 auto;padding:0 14px 48px}
header{background:var(--blue);color:#fff;padding:22px 18px 18px;border-radius:0 0 var(--r-out) var(--r-out);margin:0 -14px 16px}
header h1{font-size:26px;letter-spacing:.5px}
header .sub{opacity:.85;font-size:14px;margin-top:2px}
.countdown{margin-top:12px;background:rgba(255,255,255,.12);border-radius:var(--r-in);padding:8px 12px;font-size:14px;display:inline-block}
nav{display:flex;gap:8px;margin:14px 0;flex-wrap:wrap}
nav button,.chip{border:1px solid var(--line);background:var(--card);color:var(--ink);padding:9px 14px;border-radius:999px;font-size:14px;cursor:pointer;min-height:40px;transition:transform .15s}
nav button:active,.chip:active{transform:scale(.96)}
nav button.on{background:var(--blue);color:#fff;border-color:var(--blue)}
.chip.on{background:var(--blue2);color:#fff;border-color:var(--blue2)}
.card{background:var(--card);border-radius:var(--r-out);box-shadow:var(--shadow);padding:16px;margin-bottom:14px}
.card h2{font-size:18px;color:var(--blue);margin-bottom:6px}
.card h3{font-size:15px;color:var(--blue);margin:14px 0 6px}
.muted{color:var(--muted);font-size:13px}
.row{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0}
.seg-red{color:var(--red);font-weight:700}
.seg-blue{color:var(--blue2);font-weight:700}
.seg-gray{color:var(--gray)}
.en{font-family:Georgia,"Times New Roman",serif;font-size:16px}
.zh{font-size:15px}
.para-title{font-size:13px;color:var(--blue2);font-weight:700;margin:12px 0 4px}
.fillnote{background:#EEF3FA;border-radius:var(--r-in);padding:10px 12px;font-size:13px;margin-top:10px}
.player{background:#EEF3FA;border-radius:var(--r-in);padding:12px;margin:12px 0}
.player .ctrl{display:flex;align-items:center;gap:10px}
.playbtn{width:44px;height:44px;border-radius:50%;border:none;background:var(--blue);color:#fff;font-size:16px;cursor:pointer;flex:none}
.playbtn:active{transform:scale(.96)}
.player input[type=range]{flex:1;accent-color:var(--blue2);height:28px}
.player .time{font-size:12px;color:var(--muted);min-width:76px;text-align:right}
.player .opts{display:flex;gap:6px;margin-top:8px;flex-wrap:wrap}
.player .opts button{border:1px solid var(--line);background:#fff;border-radius:8px;padding:5px 10px;font-size:12px;cursor:pointer;min-height:32px}
.player .opts button.on{background:var(--blue2);color:#fff}
table{width:100%;border-collapse:collapse;font-size:14px}
th,td{border-bottom:1px solid var(--line);padding:8px 6px;text-align:left;vertical-align:top}
th{color:var(--blue);font-size:13px}
.sent-card{border:1px solid var(--line);border-radius:var(--r-in);padding:12px;margin-bottom:10px}
.sent-card .no{display:inline-block;background:var(--blue);color:#fff;border-radius:50%;width:22px;height:22px;text-align:center;line-height:22px;font-size:12px;margin-right:6px}
.ex-block{background:#FAFBFC;border-left:3px solid var(--blue2);padding:8px 10px;margin-top:6px;border-radius:0 8px 8px 0;font-size:14px}
.word-row{display:flex;justify-content:space-between;gap:12px;border-bottom:1px solid var(--line);padding:9px 2px}
.word-row .w{font-weight:700;font-size:16px}
.word-row .ph{color:var(--muted);font-style:italic;font-size:13px}
.word-row .m{font-size:14px;text-align:right}
.hide-cn .m,.hide-cn .cn-cell{visibility:hidden}
.hide-en .en-part{display:none}
ul.plain{list-style:none}
ul.plain li{padding:4px 0;border-bottom:1px solid var(--line);font-size:14px}
footer{text-align:center;color:var(--muted);font-size:12px;margin-top:24px}
@media (max-width:480px){.en{font-size:15px}header h1{font-size:22px}}
</style>
</head>
<body>
<div class="wrap">
<header>
  <h1>CET-CAW</h1>
  <div class="sub">六级音频工作台 · CET-4/6 复习</div>
  <div class="countdown" id="countdown"></div>
</header>
<nav id="mainnav">
  <button data-page="templates" class="on">作文模板</button>
  <button data-page="translation">翻译</button>
  <button data-page="synonyms">同义替换</button>
  <button data-page="vocab">单词</button>
</nav>
<main id="app"></main>
<footer>CET-CAW · 作文模板 / 翻译句型 / 同义替换 / 单词朗读</footer>
</div>
<script>
const DATA = __DATA__;
const TAUDIO=[["01-template1-slow-v2","01-template1-helio-v2"],["02-template2-slow","02-template2-helio"],["12-universal-template-slow","12-universal-template"],["03-template3-slow","03-template3-helio"]];
const app=document.getElementById('app');
function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;')}
function segsHTML(segs){return segs.map(s=>s.c==='plain'?esc(s.t):`<span class="seg-${s.c}">${esc(s.t)}</span>`).join('')}
let players=[];
function playerHTML(src,label){
  const id='p'+players.length; players.push(id);
  return `<div class="player" data-player="${id}"><div class="muted">${label}</div>
  <div class="ctrl"><button class="playbtn" aria-label="播放">▶</button>
  <input type="range" min="0" max="100" value="0" step="0.1"><span class="time">0:00 / 0:00</span></div>
  <div class="opts"><button data-speed="0.75">0.75x</button><button data-speed="1" class="on">1x</button><button data-speed="1.25">1.25x</button><button data-loop>循环</button></div>
  <audio src="audio/${src}.mp3" preload="metadata"></audio></div>`;
}
function fmt(t){if(!isFinite(t))return '0:00';const m=Math.floor(t/60),s=Math.floor(t%60);return m+':'+String(s).padStart(2,'0')}
function bindPlayers(root){
  root.querySelectorAll('[data-player]').forEach(box=>{
    const au=box.querySelector('audio'),btn=box.querySelector('.playbtn'),rg=box.querySelector('input'),tm=box.querySelector('.time');
    btn.onclick=()=>{document.querySelectorAll('audio').forEach(a=>{if(a!==au){a.pause()}});document.querySelectorAll('.playbtn').forEach(b=>{if(b!==btn)b.textContent='▶'});if(au.paused){au.play();btn.textContent='⏸'}else{au.pause();btn.textContent='▶'}};
    au.ontimeupdate=()=>{if(au.duration)rg.value=au.currentTime/au.duration*100;tm.textContent=fmt(au.currentTime)+' / '+fmt(au.duration)};
    au.onloadedmetadata=()=>{tm.textContent='0:00 / '+fmt(au.duration)};
    au.onended=()=>{btn.textContent='▶'};
    rg.oninput=()=>{if(au.duration)au.currentTime=rg.value/100*au.duration};
    box.querySelectorAll('[data-speed]').forEach(b=>b.onclick=()=>{au.playbackRate=parseFloat(b.dataset.speed);box.querySelectorAll('[data-speed]').forEach(x=>x.classList.remove('on'));b.classList.add('on')});
    const lp=box.querySelector('[data-loop]');lp.onclick=()=>{au.loop=!au.loop;lp.classList.toggle('on',au.loop)};
  });
}
function setSrc(boxId,src,label){
  const box=document.querySelector(`[data-player="${boxId}"]`);if(!box)return;
  const au=box.querySelector('audio');const wasPlaying=!au.paused;au.src='audio/'+src+'.mp3';box.querySelector('.muted').textContent=label;box.querySelector('.playbtn').textContent='▶';if(wasPlaying){au.play();box.querySelector('.playbtn').textContent='⏸'}
}
function countdown(){
  const exam=new Date('2026-12-12T00:00:00+08:00');const now=new Date();
  const days=Math.ceil((exam-now)/86400000);
  document.getElementById('countdown').textContent=days>0?`距 2026 年 12 月 12 日考试还有 ${days} 天`:'考试日已到，加油';
}
function renderTemplates(){
  let ti=0,mode='both',speed='slow';
  function draw(){
    const t=DATA.templates[ti];
    app.innerHTML=`<div class="card"><h2>作文模板</h2>
    <div class="row">${DATA.templates.map((x,i)=>`<button class="chip ${i===ti?'on':''}" data-t="${i}">${x.name}</button>`).join('')}</div>
    <div class="row"><button class="chip ${speed==='slow'?'on':''}" data-sp="slow">慢速跟读</button><button class="chip ${speed==='normal'?'on':''}" data-sp="normal">正常语速</button>
    <button class="chip ${mode==='en'?'on':''}" data-m="en">只英文</button><button class="chip ${mode==='both'?'on':''}" data-m="both">中英对照</button><button class="chip ${mode==='zh'?'on':''}" data-m="zh">只中文</button></div>
    <p class="muted">适用题目：${esc(t.appliesTo||'')}</p>
    ${playerHTML(TAUDIO[ti][speed==='slow'?0:1],t.name+(speed==='slow'?' 慢速跟读':' 正常语速'))}
    ${t.paras.map(p=>`<div class="para-title">${esc(p.title||'')}</div>${mode!=='zh'?`<p class="en">${segsHTML(p.en)}</p>`:''}${mode!=='en'?`<p class="zh">${segsHTML(p.zh)}</p>`:''}`).join('')}
    <div class="fillnote"><b>填空说明：</b>${esc(t.fillNote)}</div></div>`;
    bindPlayers(app);
    app.querySelectorAll('[data-t]').forEach(b=>b.onclick=()=>{ti=+b.dataset.t;draw()});
    app.querySelectorAll('[data-sp]').forEach(b=>b.onclick=()=>{speed=b.dataset.sp;draw()});
    app.querySelectorAll('[data-m]').forEach(b=>b.onclick=()=>{mode=b.dataset.m;draw()});
  }
  draw();
}
function sentCard(s,i){
  return `<div class="sent-card"><span class="no">${i+1}</span><span class="zh">${s.cnSegs?segsHTML(s.cnSegs):esc(s.cn)}</span><p class="en en-part">${segsHTML(s.enSegs)}</p></div>`;
}
function renderTranslation(){
  const ch6=DATA.supplement[5],ch7=DATA.supplement[6];
  const themeCh=[DATA.supplement[1],DATA.supplement[2],DATA.supplement[4],DATA.supplement[3],DATA.supplement[0]];
  const themeNames=['主题一：传统文化与非遗','主题二：经济科技与发展','主题三：生态与绿色生活','主题四：民生与乡村振兴','主题五：传统美德与精神品质'];
  app.innerHTML=`
  <div class="card"><h2>八大翻译句型</h2>${playerHTML('04-translation-patterns','八大句型朗读')}
  <div class="row"><button class="chip" id="hideEn">隐藏英文自测</button></div>
  <div id="patList">${DATA.patterns.map(p=>`<div class="sent-card"><div class="muted">${esc(p.scene)}</div>
    <p class="en en-part">${segsHTML(p.en)}</p><p class="zh">中文骨架：${esc(p.cn)}</p>
    <div class="ex-block"><div class="zh">${segsHTML(p.exCnSegs)}</div><div class="en en-part">${segsHTML(p.exEnSegs)}</div></div></div>`).join('')}</div></div>
  <div class="card"><h2>通用高分句型</h2>${playerHTML('18-supplement-ch6','通用高分句型朗读')}
  <h3>功能表达</h3><table><tr><th>中文功能</th><th>英文表达</th></tr>
  ${ch6.exprs.map(e=>`<tr><td>${esc(e.cn)}</td><td class="en"><span class="seg-red">${esc(e.en)}</span><div class="ex-block"><div class="zh">${segsHTML(e.exCnSegs)}</div><div class="en">${segsHTML(e.exEnSegs)}</div></div></td></tr>`).join('')}</table>
  <h3>通用句子</h3>${ch6.sents.map(sentCard).join('')}</div>
  <div class="card"><h2>主题短语速记</h2>
  ${DATA.themes.map(t=>`<h3>${esc(t.theme)}</h3>${playerHTML(t.audio,t.theme+'短语朗读')}<ul class="plain">${t.phrases.split('｜').map(x=>`<li>${esc(x.trim())}</li>`).join('')}</ul>`).join('')}</div>
  ${themeCh.map((c,i)=>`<div class="card"><h2>${themeNames[i]}</h2>${playerHTML(c.audio,themeNames[i]+'朗读')}
  <h3>核心词汇</h3><div class="row"><button class="chip hidecn-btn">隐藏中文自测</button></div>
  <table class="vocab-table"><tr><th>英文</th><th>中文</th></tr>${c.vocab.map(v=>`<tr><td class="en"><b>${esc(v.en)}</b></td><td class="cn-cell">${esc(v.cn)}</td></tr>`).join('')}</table>
  <h3>动词搭配</h3><ul class="plain">${c.colloc.map(x=>`<li><b class="en">${esc(x.en)}</b>　<span class="cn-cell">${esc(x.cn)}</span></li>`).join('')}</ul>
  <h3>高频句子</h3>${c.sents.map(sentCard).join('')}</div>`).join('')}
  <div class="card"><h2>考前重点记忆清单</h2>${playerHTML('19-supplement-ch7','重点清单朗读')}
  ${ch7.secs.map(s=>`<h3>${esc(s.name)}</h3><ul class="plain">${s.items.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>`).join('')}
  <h3>复习方法</h3><p>${esc(ch7.reviewMethod.intro)}</p><ul class="plain">${ch7.reviewMethod.items.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>${ch7.reviewMethod.principles.map(x=>`<p>${esc(x)}</p>`).join('')}</div>`;
  bindPlayers(app);
  const hb=document.getElementById('hideEn');hb.onclick=()=>{const l=document.getElementById('patList');l.classList.toggle('hide-en');hb.classList.toggle('on')};
  app.querySelectorAll('.hidecn-btn').forEach(b=>b.onclick=()=>{b.closest('.card').classList.toggle('hide-cn');b.classList.toggle('on')});
}
function renderSynonyms(){
  app.innerHTML=`<div class="card"><h2>同义替换</h2>${playerHTML('06-synonyms','同义替换朗读')}
  <table><tr><th>中文含义</th><th>基础词</th><th>高频替换词</th></tr>
  ${DATA.synonyms.map(s=>`<tr><td>${esc(s.cn)}</td><td class="en">${esc(s.basic)}</td><td class="en">${esc(s.adv)}</td></tr>`).join('')}</table></div>`;
  bindPlayers(app);
}
function renderVocab(){
  let di=0,hide=false;
  function draw(){
    const day=DATA.vocab[di];
    app.innerHTML=`<div class="card"><h2>单词</h2>
    <div class="row">${DATA.vocab.map((x,i)=>`<button class="chip ${i===di?'on':''}" data-d="${i}">${x.day}</button>`).join('')}</div>
    ${playerHTML('0'+(7+di)+'-vocab-day'+(di+1),day.day+'朗读')}
    <div class="row"><button class="chip ${hide?'on':''}" id="hideM">隐藏释义自测</button></div>
    <div class="${hide?'hide-cn':''}">${day.words.map(w=>`<div class="word-row"><div><div class="w en">${esc(w.w)}</div><div class="ph en">${esc(w.phrase||'')}</div></div><div class="m">${esc(w.m)}</div></div>`).join('')}</div></div>`;
    bindPlayers(app);
    app.querySelectorAll('[data-d]').forEach(b=>b.onclick=()=>{di=+b.dataset.d;draw()});
    document.getElementById('hideM').onclick=()=>{hide=!hide;draw()};
  }
  draw();
}
const pages={templates:renderTemplates,translation:renderTranslation,synonyms:renderSynonyms,vocab:renderVocab};
document.querySelectorAll('#mainnav button').forEach(b=>b.onclick=()=>{
  document.querySelectorAll('#mainnav button').forEach(x=>x.classList.remove('on'));b.classList.add('on');
  document.querySelectorAll('audio').forEach(a=>a.pause());players=[];pages[b.dataset.page]();window.scrollTo(0,0);
});
countdown();renderTemplates();
</script>
</body>
</html>
"""
html = html.replace('__DATA__', data)
open('index.html','w').write(html)
print('written', len(html))
