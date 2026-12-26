// Videos de los próximos programas: se reproducen solo cuando están a la vista
{const quieto=matchMedia('(prefers-reduced-motion:reduce)').matches;
document.querySelectorAll('.clip').forEach(d=>{const v=d.querySelector('video'),b=d.querySelector('button');let frenado=quieto;
const s=()=>b.textContent=v.paused?b.dataset.r:b.dataset.p;v.onplay=v.onpause=s;s();
b.onclick=()=>{frenado=!v.paused;frenado?v.pause():v.play()};
new IntersectionObserver(([e])=>{e.isIntersecting&&!frenado?v.play().catch(()=>{}):v.pause()},{threshold:.3}).observe(d)})}
