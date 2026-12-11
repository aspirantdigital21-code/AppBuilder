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
#twNativeTools .tw-action-icon{font-size:15px;color:var(--accent);line-height:1}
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
</style><script>(()=>{'use strict';
const main=document.querySelector('body>main'),header=main?.querySelector(':scope>header');
if(!main||!header)return;
const send=x=>{if(window.TWPremium)TWPremium.postMessage(x)};
document.addEventListener('click',e=>{const b=e.target.closest?.('button,a,summary,[role=button],input[type=button],input[type=submit],input[type=checkbox]');if(!e.isTrusted||!b||b.disabled)return;send('click');b.classList.add('tw-pressed');setTimeout(()=>b.classList.remove('tw-pressed'),120)},true);
const tag=header.querySelector('.tag,.pill');if(tag){tag.textContent='V14.0.2';tag.setAttribute('aria-label','V14.0.2 Premium')}
main.querySelectorAll('.tw-compact-hero h2 br').forEach(b=>b.replaceWith(document.createTextNode(' ')));
const refresh=document.getElementById('homeRefresh');if(refresh){refresh.textContent='↻';refresh.setAttribute('aria-label','Refresh command center');refresh.title='Refresh'}
const icons={Tools:'M3 10l9-7 9 7v10h-6v-6H9v6H3z',Build:'M12 4v16M4 12h16',Apps:'M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h6v6h-6z',Review:'M12 3l9 9-9 9-9-9zM9 12l2 2 4-4',Preview:'M8 4l12 8-12 8z'};
const ns='http://www.w3.org/2000/svg';
main.querySelectorAll('.tw-bottom button').forEach(b=>{const a=b.children[0],label=b.children[1]?.textContent;if(!a||!icons[label])return;const svg=document.createElementNS(ns,'svg'),p=document.createElementNS(ns,'path');svg.setAttribute('viewBox','0 0 24 24');svg.setAttribute('aria-hidden','true');p.setAttribute('d',icons[label]);svg.append(p);a.replaceChildren(svg);a.setAttribute('aria-hidden','true')});
if(window.TWPremium&&!document.getElementById('twNativeTools')){const row=document.createElement('div');row.id='twNativeTools';row.setAttribute('role','group');row.setAttribute('aria-label','Native quick actions');for(const [label,action,icon] of [['Touch feedback','settings','◉'],['Android Lab','hardware','⌘']]){const b=document.createElement('button');b.type='button';b.setAttribute('aria-label',label);const mark=document.createElement('span');mark.className='tw-action-icon';mark.setAttribute('aria-hidden','true');mark.textContent=icon;b.append(mark,document.createTextNode(label));b.onclick=e=>{if(e.isTrusted)send(action)};row.append(b)}header.after(row)}
})();</script>'''
