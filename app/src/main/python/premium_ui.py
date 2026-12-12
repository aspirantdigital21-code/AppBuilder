"""Android-only workspace presentation. Original generated project HTML is not modified."""
PREMIUM_UI = r'''<style id="twPhaseOne">
html,body{height:100%!important;width:100%!important;margin:0!important;padding:0!important;overflow:hidden!important}
body>main.tw-main{height:100%!important;max-height:100%!important;min-height:0!important;width:100%;padding:0 10px!important;gap:0!important}
main.tw-main>header{display:flex;align-items:center;justify-content:space-between;gap:8px!important;min-height:48px!important;padding:6px 0!important;border:0;background:var(--bg)}
main.tw-main>header .mark{flex:1;min-width:0;gap:8px!important}
main.tw-main>header .grow,main.tw-main>header .mark>div:last-child{flex:1;min-width:0}
main.tw-main>header .logo{flex:0 0 32px;width:32px!important;height:32px!important;border-radius:10px!important;font-size:14px!important;box-shadow:0 0 15px #69e5d319}
main.tw-main>header h1{font-size:clamp(15px,4.6vw,19px)!important;white-space:nowrap;line-height:1.15;letter-spacing:-.4px}
main.tw-main>header .eyebrow{font-size:8px!important;line-height:1.2;letter-spacing:1px!important;white-space:nowrap}
main.tw-main>header :is(.tag,.pill){flex:none;white-space:nowrap;font-size:10px!important;padding:5px 8px!important;border:1px solid var(--edge);color:var(--gold,#e6bb70);border-radius:20px}
#twNativeTools{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px;flex:0 0 auto;margin:0!important;padding:0 0 5px!important}
#twNativeTools button{display:flex;align-items:center;justify-content:center;gap:6px;background:var(--panel)!important;color:var(--ink)!important;border:1px solid var(--edge)!important;border-radius:11px!important;min-height:40px!important;width:100%;padding:5px 7px!important;font-size:12px!important;font-weight:650;white-space:nowrap;line-height:1.15}
#twNativeTools .tw-action-icon{font-size:15px;color:var(--accent);line-height:1}#twNativeTools .tw-action-icon:empty{display:none}
main.tw-main>.tw-shellbar{padding:4px 0 5px!important;gap:6px!important;margin:0!important;background:var(--bg);border-bottom:1px solid var(--edge)}
main.tw-main>.tw-shellbar select{margin:0!important;min-height:38px!important;border-radius:11px!important;padding:6px 9px!important;font-size:13px!important}
main.tw-main>.tw-shellbar a{min-height:38px!important;display:flex;align-items:center;justify-content:center;padding:5px 8px!important;border-radius:10px!important}
main.tw-main>.tw-viewport{flex:1 1 0;min-height:0!important;padding:6px 0!important;scroll-padding:8px;overflow-y:auto!important}
main.tw-main>.tw-viewport>section.panel{border-radius:15px!important;padding:11px!important;margin:0!important;box-shadow:0 5px 18px #00000014}
main.tw-main>.tw-viewport>section.panel>.line{gap:6px}
main.tw-main>.tw-viewport h2{font-size:17px;line-height:1.25}
main.tw-main .tw-compact-hero{padding:11px 12px!important;margin:0 0 7px!important;border-radius:15px!important}
main.tw-main .tw-compact-hero h2{font-size:clamp(20px,5vw,30px)!important;line-height:1.15!important;margin:4px 0!important;letter-spacing:-.5px}
main.tw-main .tw-compact-hero p{font-size:12px!important;line-height:1.45!important;margin:3px 0!important}
main.tw-main .tw-compact-hero .eyebrow{font-size:9px;letter-spacing:1.2px}
#homePanel .dashstats{margin:8px 0!important;gap:6px!important}
#homePanel .dashstats .stat{padding:8px!important;border-radius:11px!important}
#homePanel .dashstats small{font-size:11px}
#homePanel .dashstats strong{font-size:20px!important;margin-top:2px!important}
#homePanel .navgrid{gap:7px!important;margin:8px 0 0!important}
#homePanel .navtile{display:flex;align-items:center;gap:8px;min-height:54px!important;padding:9px!important;font-size:12px!important;line-height:1.25;border-radius:12px!important;text-align:left}
#homePanel .navtile span{display:grid;place-items:center;width:22px;flex:none;font-size:17px!important;margin:0!important;color:var(--accent)}
#homeRefresh{min-width:40px;width:40px;min-height:40px!important;padding:4px!important;font-size:21px!important;line-height:1}
main.tw-main .tw-viewport>.tabs{gap:6px;margin:0 0 7px!important}
main.tw-main .tw-viewport>.tabs button{min-width:0;min-height:42px!important;padding:7px 4px!important;font-size:13px!important}
main.tw-main .tw-viewport .tw-panel-tools{gap:5px!important;margin:0 0 8px!important;align-items:center}
main.tw-main .tw-viewport .tw-panel-tools button{min-height:38px!important;font-size:12px!important;padding:6px 8px!important}
#workspace .line h2{flex:1;min-width:0}
#workspace #creator{font-size:12px;min-height:38px;padding:6px 9px}
#workspace #editHelp{font-size:12px;line-height:1.45;margin:5px 0}
#workspace #idea{min-height:105px!important;margin:6px 0!important;padding:10px!important;font-size:14px;line-height:1.45}
#workspace .samples{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;gap:5px;margin:4px 0 8px}
#workspace .samples button{flex:0 0 auto;min-height:36px!important;padding:5px 9px!important;font-size:11px!important}
#workspace #settings select{margin:4px 0!important;padding:9px!important;min-height:42px}
#workspace #settings .check{padding:5px 0!important;font-size:12px}
#workspace .actions,#codePanel .actions{gap:7px!important;margin:7px 0!important}
#workspace .actions button,#codePanel .actions button{min-height:44px!important;padding:9px 6px!important;font-size:13px!important}
#workspace #build,#codePanel #preview{box-shadow:0 4px 14px #69e5d319}
#workspace #monitor{margin-top:8px}
#workspace .timer{font-size:27px;letter-spacing:-1px}
#workspace .stats{margin:7px 0!important;gap:5px}
#workspace .stat{padding:7px}
#codePanel #revision{flex:1;text-align:right;font-size:11px;overflow-wrap:anywhere}
#codePanel #codeDetails summary{padding:6px 0;font-size:13px}
#codePanel #code{max-height:clamp(125px,24vh,210px);margin:6px 0!important;padding:10px!important;font-size:11px}
#codePanel .themebar{gap:7px;margin:5px 0}
#codePanel .themebar label{font-size:11px}
#codePanel .themebar select{min-height:40px;margin:4px 0!important;padding:6px!important;font-size:12px}
#codePanel .muted{font-size:11px;line-height:1.45}
main.tw-main>.tw-bottom{flex:0 0 auto;align-items:stretch;padding:4px 0!important;gap:3px!important;border-top:1px solid var(--edge)!important;background:var(--bg);box-shadow:0 -3px 14px #00000018!important}
main.tw-main>.tw-bottom button{min-height:48px!important;padding:4px 2px!important;gap:2px!important;font-size:10px!important;border-radius:12px!important}
main.tw-main>.tw-bottom button span:first-child{display:grid;place-items:center;width:22px;height:22px;font-size:17px!important}
main.tw-main>.tw-bottom button[aria-current=true]{background:var(--panel)!important;border-color:var(--accent)!important;color:var(--accent)!important}
main.tw-main>.tw-bottom button svg{width:19px;height:19px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
button.tw-pressed,a.tw-pressed,[role=button].tw-pressed{transform:scale(.97);filter:brightness(1.13);transition:transform 90ms ease,filter 90ms ease}
.tw-motion-off .tw-pressed{transform:none;filter:none;transition:none}
@media(prefers-reduced-motion:reduce){.tw-pressed{transform:none!important;filter:none!important;transition:none!important}}
@media(min-width:780px){body>main.tw-main{padding:0 20px!important}#twNativeTools{grid-template-columns:repeat(2,minmax(0,200px));justify-content:start}#homePanel .navgrid{grid-template-columns:repeat(4,minmax(0,1fr))}}

/* V14.0.4: fixed workspace chrome; only the workspace content scrolls. */
main.tw-main>header{background:linear-gradient(110deg,var(--panel),var(--bg))!important;border-radius:0 0 13px 13px;padding-inline:7px!important}
#twNativeTools{grid-template-columns:minmax(0,1fr) minmax(0,1fr) 44px 44px!important;gap:5px!important;padding-top:4px!important}
#twNativeTools button{min-height:44px!important;padding:4px!important;white-space:normal;line-height:1.12;gap:4px}
#twNativeTools button[data-action="compact"],#twNativeTools button[data-action="fullscreen"]{font-size:18px!important;min-width:44px}
#twNativeTools button[aria-pressed="true"]{border-color:var(--accent)!important;color:var(--accent)!important;background:var(--panel)!important}
main.tw-main>.tw-bottom{background:linear-gradient(180deg,var(--panel),var(--bg))!important;border-radius:14px 14px 0 0!important;padding:4px 2px!important}
main.tw-main>.tw-bottom button[aria-current="true"]{box-shadow:inset 0 0 12px #69e5d31a,0 2px 9px #0003}
main.tw-main .tw-viewport>section.panel,#homePanel .navtile,#homePanel .stat{background-image:linear-gradient(145deg,#ffffff06,transparent 65%);box-shadow:inset 0 1px 0 #ffffff08,0 3px 12px #0002}
main.tw-main .tw-viewport .tw-panel-tools{border-radius:10px}
main.tw-main>.tw-shellbar{box-shadow:0 4px 12px #0001;z-index:24}
main.tw-main button,main.tw-main a.button{transition:transform 120ms ease,filter 120ms ease,background-color 160ms ease,border-color 160ms ease,box-shadow 160ms ease}
main.tw-main button.tw-pressed,main.tw-main a.tw-pressed{transform:scale(.965);filter:brightness(1.12)}
.tw-motion-off main.tw-main button,.tw-motion-off main.tw-main a.button{transition:none!important}
.tw-motion-off main.tw-main .tw-pressed{transform:none!important;filter:none!important}
@media(prefers-reduced-motion:reduce){main.tw-main button,main.tw-main a.button{transition:none!important}main.tw-main .tw-pressed{transform:none!important;filter:none!important}}
html.tw-density-compact body>main.tw-main{padding-inline:7px!important}
html.tw-density-compact main.tw-main>header{min-height:44px!important;padding-block:4px!important}
html.tw-density-compact main.tw-main>.tw-viewport{padding-block:4px!important}
html.tw-density-compact main.tw-main>.tw-viewport>section.panel{padding:8px!important;border-radius:12px!important}
html.tw-density-compact main.tw-main .tw-compact-hero{padding:8px 10px!important;margin-bottom:5px!important}
html.tw-density-compact #homePanel .navgrid{gap:5px!important;margin-top:5px!important}
html.tw-density-compact #homePanel .navtile{min-height:46px!important;padding:6px!important;gap:5px}
html.tw-density-compact #homePanel .dashstats{gap:5px!important;margin:5px 0!important}
html.tw-density-compact #homePanel .stat{padding:6px!important}
html.tw-density-compact #workspace #idea{min-height:88px!important}
html.tw-density-compact main.tw-main>.tw-bottom button{min-height:44px!important}
html.tw-focus main.tw-main>.tw-bottom{display:none!important}
html.tw-focus #twNativeTools{grid-template-columns:minmax(0,1fr) 44px!important}
html.tw-focus #twNativeTools button:not([data-action="fullscreen"]){display:none!important}
html.tw-focus #twNativeTools button[data-action="fullscreen"]{grid-column:1/-1;justify-content:center;font-size:12px!important}
html.tw-focus main.tw-main>.tw-viewport{padding-bottom:3px!important}
@media(min-width:780px){#twNativeTools{grid-template-columns:160px 160px 44px 44px!important;justify-content:start}html.tw-focus #twNativeTools{grid-template-columns:minmax(0,220px)!important}}


/* Phase 3: local workspace navigation and project shortcuts. */
#twSearchOpen{flex:0 0 40px;width:40px!important;min-height:40px!important;padding:4px!important;background:var(--panel);color:var(--accent);border:1px solid var(--edge);font-size:19px}
#twSearchDialog{box-sizing:border-box;max-width:min(94vw,520px);width:100%;max-height:80%;padding:14px;border:1px solid var(--edge);border-radius:18px;background:var(--bg);color:var(--ink);box-shadow:0 14px 55px #0009;overflow:auto}
#twSearchDialog::backdrop{background:#0009}
#twSearchDialog header{display:flex;align-items:center;justify-content:space-between;margin:0 0 8px;gap:8px}
#twSearchDialog h2{font-size:17px;margin:0}
#twSearchDialog input{width:100%;min-height:44px;padding:10px;margin:0 0 6px;background:var(--panel);color:var(--ink);border:1px solid var(--edge);border-radius:10px;font:inherit}
#twSearchDialog button,#twPowerHome button,#twReviewTools button{min-height:44px!important;font-size:12px;padding:7px 10px!important}
#twSearchDialog .tw-search-result{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:6px;margin:5px 0}
#twSearchDialog .tw-search-result button:first-child{text-align:left;overflow-wrap:anywhere}
#twPowerHome{margin:0 0 7px!important;padding:11px!important;border-radius:14px;border:1px solid var(--edge);background:var(--panel)}
#twPowerHome h3{font-size:14px;margin:0 0 5px;color:var(--ink)}
#twPowerHome p{font-size:12px;line-height:1.4;margin:4px 0;color:var(--muted)}
#twPowerHome .tw-pinned-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:5px;margin-bottom:8px}
#twPowerHome .tw-recent-row{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:6px;margin:5px 0}
#twPowerHome .tw-recent-row button:first-child{text-align:left;overflow-wrap:anywhere;min-width:0}
#twReviewTools{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}
#twReviewTools button{flex:1 1 40%;min-width:0}
#twCompareOutput{border:1px solid var(--edge);border-radius:12px;padding:9px;margin:6px 0;overflow-wrap:anywhere}
#twCompareOutput h3{font-size:13px;margin:6px 0}
#twCompareOutput pre{max-height:180px;overflow:auto;white-space:pre-wrap;margin:5px 0}
#twCompareOutput[hidden]{display:none!important}

</style><script>(()=>{'use strict';
const main=document.querySelector('body>main'),header=main?.querySelector(':scope>header');
if(!main||!header)return;
const send=x=>{if(window.TWPremium)TWPremium.postMessage(x)};
const target=e=>e.target.closest?.('button,a,summary,[role=button],input[type=button],input[type=submit],input[type=checkbox]');
let pressed=null;
const release=()=>{if(pressed){pressed.classList.remove('tw-pressed');pressed=null}};
document.addEventListener('pointerdown',e=>{const b=target(e);if(!e.isTrusted||!e.isPrimary||!b||b.disabled)return;release();pressed=b;b.classList.add('tw-pressed')},true);
for(const name of ['pointerup','pointercancel','lostpointercapture'])document.addEventListener(name,release,true);
window.addEventListener('blur',release);
document.addEventListener('click',e=>{const b=target(e);if(!e.isTrusted||!b||b.disabled)return;send('click');if(e.detail===0){b.classList.add('tw-pressed');setTimeout(()=>b.classList.remove('tw-pressed'),110)}},true);
const tag=header.querySelector('.tag,.pill');if(tag){tag.textContent='V14.0.4';tag.setAttribute('aria-label','V14.0.4 Premium')}
main.querySelectorAll('.tw-compact-hero h2 br').forEach(b=>b.replaceWith(document.createTextNode(' ')));
const refresh=document.getElementById('homeRefresh');if(refresh){refresh.textContent='↻';refresh.setAttribute('aria-label','Refresh command center');refresh.title='Refresh'}
const icons={Tools:'M3 10l9-7 9 7v10h-6v-6H9v6H3z',Build:'M12 4v16M4 12h16',Apps:'M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h6v6h-6z',Review:'M12 3l9 9-9 9-9-9zM9 12l2 2 4-4',Preview:'M8 4l12 8-12 8z'};
const ns='http://www.w3.org/2000/svg';
main.querySelectorAll('.tw-bottom button').forEach(b=>{const a=b.children[0],label=b.children[1]?.textContent;if(!a||!icons[label])return;const svg=document.createElementNS(ns,'svg'),p=document.createElementNS(ns,'path');svg.setAttribute('viewBox','0 0 24 24');svg.setAttribute('aria-hidden','true');p.setAttribute('d',icons[label]);svg.append(p);a.replaceChildren(svg);a.setAttribute('aria-hidden','true')});
if(window.TWPremium&&!document.getElementById('twNativeTools')){
const row=document.createElement('div');row.id='twNativeTools';row.setAttribute('role','group');row.setAttribute('aria-label','Native quick actions');
for(const [label,action,icon,short] of [['Touch feedback','settings','◉','Touch feedback'],['Android Lab','hardware','⌘','Android Lab'],['Compact layout','compact','▤',''],['Fullscreen','fullscreen','⛶','']]){
const b=document.createElement('button');b.type='button';b.dataset.action=action;b.setAttribute('aria-label',label);b.title=label;
const mark=document.createElement('span');mark.className='tw-action-icon';mark.setAttribute('aria-hidden','true');mark.textContent=short?'':icon;
const text=document.createElement('span');text.className='tw-action-text';text.textContent=short;b.append(mark,text);b.onclick=e=>{if(e.isTrusted)send(action)};row.append(b);
}
header.after(row);
window.twDisplaySync=(focus,compact)=>{
document.documentElement.classList.toggle('tw-focus',focus);
document.documentElement.classList.toggle('tw-density-compact',compact);
const full=row.querySelector('[data-action="fullscreen"]'),density=row.querySelector('[data-action="compact"]');
full.setAttribute('aria-pressed',String(focus));full.setAttribute('aria-label',focus?'Exit fullscreen':'Fullscreen');full.title=full.getAttribute('aria-label');full.querySelector('.tw-action-icon').textContent=focus?'↙':'⛶';full.querySelector('.tw-action-text').textContent=focus?'Exit fullscreen':'';
density.setAttribute('aria-pressed',String(compact));density.setAttribute('aria-label',compact?'Comfort layout':'Compact layout');density.title=density.getAttribute('aria-label');density.querySelector('.tw-action-icon').textContent=compact?'▥':'▤';
};
window.twDisplaySync(false,false);
}

/* Power tools use existing local route and project APIs; never execute saved HTML. */
const bar=main.querySelector(':scope>.tw-shellbar'),routeSelect=bar?.querySelector('select');
const legacy=!!window.twLegacyShell, shell=window.twLegacyShell||window.twStudioShell;
if(bar&&routeSelect&&shell&&typeof HTMLDialogElement!=='undefined'){
const mk=(tag,text,cls)=>{const el=document.createElement(tag);if(text!==undefined)el.textContent=text;if(cls)el.className=cls;return el};
const btn=(text,fn)=>{const el=mk('button',text,'secondary');el.type='button';el.addEventListener('click',fn);return el};
const routes=Array.from(routeSelect.options,o=>({id:o.value,title:o.textContent}));
const valid=new Set(routes.map(r=>r.id));
const storageKey='tw-power-pins-v1:'+location.pathname;
let pins=[];
try{const parsed=JSON.parse(localStorage.getItem(storageKey)||'[]');if(Array.isArray(parsed))pins=[...new Set(parsed.filter(x=>valid.has(x)))].slice(0,8)}catch(_){}
const dialog=mk('dialog');dialog.id='twSearchDialog';dialog.setAttribute('aria-labelledby','twSearchTitle');
const dh=mk('header'),dt=mk('h2','Search workspace');dt.id='twSearchTitle';const close=btn('Close',()=>dialog.close());close.autofocus=true;dh.append(dt,close);
const input=mk('input');input.type='search';input.placeholder='Find a tool or workspace';input.setAttribute('aria-label','Find a tool or workspace');input.maxLength=100;
const list=mk('div'),note=mk('p','','muted');note.setAttribute('role','status');
dialog.append(dh,input,note,list);document.body.append(dialog);
const home=document.getElementById(legacy?'homePanel':'home');
const power=mk('section');power.id='twPowerHome';
const pinTitle=mk('h3','Pinned tools'),pinGrid=mk('div',undefined,'tw-pinned-grid');
const recentTitle=mk('h3','Recent projects'),recent=mk('div');
const msg=mk('p','','muted');msg.setAttribute('role','status');
power.append(pinTitle,pinGrid);
if(legacy)power.append(recentTitle,recent,msg);else power.append(btn('Open saved projects',()=>shell.go('projects')));
if(home)home.prepend(power);
const openRoute=id=>{if(valid.has(id)){if(dialog.open)dialog.close();shell.go(id)}};
function drawPins(){pinGrid.replaceChildren();if(!pins.length){pinGrid.append(mk('p','Star a tool in Search to pin it here.'));return}for(const id of pins){const r=routes.find(x=>x.id===id);if(r)pinGrid.append(btn(r.title,()=>openRoute(id)))}}
function persistPins(){try{localStorage.setItem(storageKey,JSON.stringify(pins));return true}catch(_){return false}}
function drawSearch(){const q=input.value.trim().toLocaleLowerCase();list.replaceChildren();const matches=routes.filter(r=>r.title.toLocaleLowerCase().includes(q));note.textContent=matches.length+' tools · '+pins.length+'/8 pinned';if(!matches.length)list.append(mk('p','No matching tools.'));for(const r of matches){const row=mk('div',undefined,'tw-search-result'),pinned=pins.includes(r.id);const star=btn(pinned?'★ Unpin':'☆ Pin',()=>{if(pins.includes(r.id))pins=pins.filter(x=>x!==r.id);else if(pins.length<8)pins.push(r.id);else{note.textContent='Pin limit reached (8). Unpin a tool first.';return}const saved=persistPins();drawPins();drawSearch();if(!saved)note.textContent='Pin changed for this session; storage unavailable.'});star.setAttribute('aria-label',(pinned?'Unpin ':'Pin ')+r.title);star.setAttribute('aria-pressed',String(pinned));row.append(btn(r.title,()=>openRoute(r.id)),star);list.append(row)}}
const search=btn('⌕',()=>{input.value='';drawSearch();dialog.showModal()});search.id='twSearchOpen';search.setAttribute('aria-label','Search workspace');search.title='Search workspace';bar.append(search);input.addEventListener('input',drawSearch);drawPins();
if(legacy&&typeof call==='function'){
let seq=0;
async function openRecent(id,action){
if(busy){msg.textContent='Finish the current build first.';return}
lock(true);
try{const p=await call('/project/'+encodeURIComponent(id));setProject(p);setMode('edit');status('Opened saved revision '+p.revision);if(action==='preview')runPreview();else shell.go('codePanel')}
catch(e){msg.textContent=e.message||'Could not open saved revision'}
finally{lock(false)}
}
async function refreshRecent(){
const stamp=++seq;
try{const rows=latestApps(await call('/history')).slice(0,4);if(stamp!==seq)return;recent.replaceChildren();msg.textContent='';if(!rows.length)recent.append(mk('p','No saved projects yet.'));for(const p of rows){const row=mk('div',undefined,'tw-recent-row');row.append(btn(p.title+' · R'+p.revision,()=>openRecent(p.id,'review')),btn('Preview',()=>openRecent(p.id,'preview')));recent.append(row)}}
catch(e){if(stamp===seq)msg.textContent='Recent projects unavailable: '+e.message}
}
if(home){new MutationObserver(()=>{if(!home.classList.contains('tw-off'))refreshRecent()}).observe(home,{attributes:true,attributeFilter:['class']});document.getElementById('homeRefresh')?.addEventListener('click',refreshRecent);refreshRecent()}
const review=document.getElementById('codePanel'),exportBtn=document.getElementById('export');
if(review&&exportBtn){
const actions=mk('div');actions.id='twReviewTools';
const output=mk('div');output.id='twCompareOutput';output.hidden=true;output.setAttribute('role','region');output.setAttribute('aria-label','Revision comparison');
const zip=btn('Export project ZIP',async()=>{if(busy||!project){status('Open a project first.');return}const p=project;zip.disabled=true;try{const r=await fetch('/creator/bundle/'+encodeURIComponent(p.id),{headers,cache:'no-store'});if(!r.ok)throw Error('ZIP export failed');const blob=await r.blob();const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='TECHWADH-project-r'+p.revision+'.zip';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),10000)}catch(e){status(e.message,true)}finally{zip.disabled=false}});
const compare=btn('Compare previous revision',async()=>{
output.hidden=false;output.replaceChildren(mk('p','Loading previous revision…'));
if(busy||!project){output.replaceChildren(mk('p','Open a saved project first.'));return}
const p=project;if(!p.parent){output.replaceChildren(mk('p','First revision — no previous revision to compare.'));return}
compare.disabled=true;
try{const prev=await call('/project/'+encodeURIComponent(p.parent));if(!project||project.id!==p.id){output.hidden=true;return}
const a=String(prev.code).split('\n'),b=String(p.code).split('\n');let first=0,end=0;
while(first<Math.min(a.length,b.length)&&a[first]===b[first])first++;
while(end<Math.min(a.length,b.length)-first&&a[a.length-1-end]===b[b.length-1-end])end++;
const old=a.slice(first,a.length-end),now=b.slice(first,b.length-end);
output.replaceChildren(mk('h3','Revision '+prev.revision+' → '+p.revision),mk('p',old.length||now.length?'Changed span from line '+(first+1)+' · '+old.length+' old / '+now.length+' new lines (not a minimal diff).':'Source is identical.'));
for(const [label,lines] of [['Before',old],['After',now]]){output.append(mk('h3',label));const text=lines.join('\n');output.append(mk('pre',text.slice(0,16000)+(text.length>16000?'\n[Preview truncated]':'')))}
output.append(btn('Close comparison',()=>{output.hidden=true;output.replaceChildren()}))
}catch(e){output.replaceChildren(mk('p','Previous revision unavailable: '+e.message))}
finally{compare.disabled=false}
});
actions.append(zip,compare);exportBtn.closest('.actions')?.after(actions,output);
new MutationObserver(()=>{output.hidden=true;output.replaceChildren()}).observe(document.getElementById('revision'),{childList:true,subtree:true,characterData:true});
}
}
}

})();</script>'''
