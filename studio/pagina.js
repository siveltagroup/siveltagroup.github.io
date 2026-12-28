{const D=window.SIVELTA,ok=u=>/^https:\/\//.test(u||'');
const abrir=(q,u)=>{if(ok(u))document.querySelectorAll(`[data-e="${q}"]`).forEach(a=>{a.href=u;a.removeAttribute('aria-disabled');a.textContent=a.dataset.t})};
abrir('descarga',D.descarga);
if(D.organizacion)fetch(`https://api.polar.sh/v1/organizations/${D.organizacion}/payment-status`).then(r=>r.json()).then(e=>{if(e.payment_ready!==true)return;
if(!Object.values(D.enlaces).every(ok))return;for(const q in D.enlaces)abrir(q,D.enlaces[q]);document.querySelectorAll('[data-cerrado]').forEach(x=>x.remove())}).catch(()=>{});
if(/^[^\s@<>]+@[^\s@<>]+$/.test(D.contacto))document.querySelectorAll('[data-contacto]').forEach(a=>{a.href='mailto:'+D.contacto;a.textContent=D.contacto});
const v=document.querySelector('video'),b=document.querySelector('.pausa');if(v){const s=()=>b.textContent=v.paused?b.dataset.r:b.dataset.p;v.onplay=v.onpause=s;b.onclick=()=>v.paused?v.play():v.pause();if(matchMedia('(prefers-reduced-motion:reduce)').matches)v.pause();else v.play().catch(()=>{});s()}}
