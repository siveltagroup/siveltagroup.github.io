{const D=window.SIVELTA,ok=u=>/^https:\/\//.test(u||'');
document.querySelectorAll('[data-e]').forEach(a=>{const u=a.dataset.e==='descarga'?D.descarga:D.enlaces[a.dataset.e];if(ok(u)){a.href=u;a.removeAttribute('aria-disabled');a.textContent=a.dataset.t}});
if(ok(D.descarga))document.querySelectorAll('[data-cerrado]').forEach(x=>x.remove());
if(/^[^\s@<>]+@[^\s@<>]+$/.test(D.contacto))document.querySelectorAll('[data-contacto]').forEach(a=>{a.href='mailto:'+D.contacto;a.textContent=D.contacto});
const v=document.querySelector('video'),b=document.querySelector('.pausa');if(v){const s=()=>b.textContent=v.paused?b.dataset.r:b.dataset.p;v.onplay=v.onpause=s;b.onclick=()=>v.paused?v.play():v.pause();if(matchMedia('(prefers-reduced-motion:reduce)').matches)v.pause();else v.play().catch(()=>{});s()}}
