(()=>{const dB=document.getElementById('dB');if(!dB)return;
/* cartões entram subindo, um por um, quando a tela muda */
let pend=0,ult='';const anima=()=>{pend=0;const t=(document.getElementById('dT')||{}).textContent||'';const its=[...dB.querySelectorAll(':scope>*, :scope>*>.sv, :scope>*>.card')].slice(0,14);if(t===ult)return;ult=t;its.forEach((e,i)=>{e.classList.remove('rv');void e.offsetWidth;e.style.animationDelay=(i*45)+'ms';e.classList.add('rv')})};
new MutationObserver(()=>{if(!pend)pend=requestAnimationFrame(anima)}).observe(dB,{childList:true});
/* números grandes contando */
const conta=el=>{const t=el.textContent.trim();if(el.dataset.c===t)return;el.dataset.c=t;const m=/^(R\$\s?)([\d.]+)(,\d\d)?$/.exec(t);if(!m)return;const fim=+m[2].replace(/\./g,'');if(fim<3)return;const t0=performance.now();const f=n=>{const k=Math.min(1,(n-t0)/900),v=Math.round(fim*(1-Math.pow(1-k,3)));el.textContent=m[1]+v.toLocaleString('pt-BR')+(k<1?',00':(m[3]||''));el.dataset.c=el.textContent;if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f)};
new MutationObserver(()=>dB.querySelectorAll('.lucro>b,.agora .big').forEach(conta)).observe(dB,{childList:true,subtree:true});
/* atalhos no computador: 1 Serviços, 2 Dinheiro, 3 Parceiros, N novo, Esc fecha */
const K={'1':'pOs','2':'pPag','3':'pParc',n:'pNovo',N:'pNovo'};
[['pOs','1'],['pPag','2'],['pParc','3'],['pNovo','N']].forEach(([id,k])=>{const b=document.getElementById(id);if(b&&!b.querySelector('kbd')){const e=document.createElement('kbd');e.textContent=k;e.setAttribute('aria-hidden','true');b.append(e)}});
addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey||e.altKey||innerWidth<900)return;const a=document.activeElement;if(a&&/INPUT|TEXTAREA|SELECT/.test(a.tagName)){if(e.key==='Escape')a.blur();return}if(document.getElementById('login').style.display!=='none')return;
 if(e.key==='Escape'){const x=document.getElementById('dX');if(x)x.click();return}const id=K[e.key];if(id){const b=document.getElementById(id);if(b){b.click();e.preventDefault()}}});
})();
