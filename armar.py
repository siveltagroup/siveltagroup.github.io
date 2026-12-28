# Genera la página general en español e inglés: python3 armar.py
# Los programas salen de programas.json: con "carpeta" ya tienen página propia; sin ella aparecen como próximos.
import json,html
P=json.load(open('programas.json'));e=html.escape
WEB='https://siveltagroup.github.io/';REPO='https://github.com/siveltagroup/siveltagroup.github.io/issues'
T={
'es':dict(b='',otra='en/',on='English',ol='en',title='Sivelta: programas para creación audiovisual',desc='Programas para crear lyric videos, visuales para shows y contenido para redes. Conocé Sivelta Lyrics, Sivelta Studio y lo que viene.',
 nav=['Programas','Contacto'],h1='Programas para creación audiovisual',lead='Lyric videos, visuales para shows y contenido para redes. Ya están Sivelta Lyrics y Sivelta Studio; Motion viene en camino.',ir='Ver los programas',
 pausa='Pausar video',repr='Reproducir video',mas='Próximo programa',
 con='¿Tenés una pregunta o una idea?',conp='Contanos qué necesitás o qué programa te gustaría usar.',escr='Escribinos en GitHub',leg=[('lyrics/condiciones.html','Condiciones y privacidad de Sivelta Lyrics'),('studio/condiciones.html','Condiciones y privacidad de Sivelta Studio')]),
'en':dict(b='../',otra='../',on='Español',ol='es',title='Sivelta: apps for audiovisual creation',desc='Apps for making lyric videos, live show visuals and social media content. Meet Sivelta Lyrics, Sivelta Studio and see what is next.',
 nav=['Apps','Contact'],h1='Apps for audiovisual creation',lead='Lyric videos, live show visuals and social media content. Sivelta Lyrics and Sivelta Studio are here; Motion is on the way.',ir='See the apps',
 pausa='Pause video',repr='Play video',mas='Coming next',
 con='Do you have a question or an idea?',conp='Tell us what you need, or which app you would like to use.',escr='Write to us on GitHub',leg=[('lyrics/en/terms.html','Sivelta Lyrics terms and privacy'),('studio/en/terms.html','Sivelta Studio terms and privacy')])}
def prog(p,k,t):
    b,x=t['b'],p[k];url=b+p['carpeta']+('/' if k=='es' else '/en/')
    datos=''.join(f'<li><b>{e(a)}</b> {e(c)}</li>' for a,c in x['datos'])
    return f'''<article style="--f:{p['fondo']};--b:{p['boton']}"><div class="an"><div class="info"><img src="{b}{p['logo']}" alt="{e(p['nombre'])}" width="1590" height="380"><h2>{e(x['titulo'])}</h2><p>{e(x['texto'])}</p>
<div class="fila"><a class="bot" href="{url}">{e(x['ver'])}</a><a class="bot l" data-e="descarga{"" if p["carpeta"]=="lyrics" else "-"+p["carpeta"]}" data-t="{e(x['descargar'])}" aria-disabled="true">{e(x['descarga'])}</a></div><p class="chico">{e(x['nota'])}</p></div>
<div class="vid"><video src="{b}{p['video']}" poster="{b}{p['imagen']}" muted loop playsinline preload="metadata" width="1120" height="630" aria-label="{e(x['video'])}"></video><button class="pausa" data-p="{t['pausa']}" data-r="{t['repr']}">{t['pausa']}</button></div>
<ul>{datos}</ul></div></article>
'''
def prox(p,k,t):
    x=p[k];b=t['b']
    arte=f'''<div class="clip"><video src="{b}{p['video']}" poster="{b}{p['imagen']}" muted loop playsinline preload="metadata" width="960" height="600" aria-label="{e(x['video'])}"></video><button class="pausa" data-p="{t['pausa']}" data-r="{t['repr']}">{t['pausa']}</button></div>''' if 'video' in p else f'<img src="{b}{p["dibujo"]}" alt="" width="640" height="400">'
    nom=f'<img src="{b}{p["logo"]}" alt="{e(p["nombre"])}" width="1590" height="380">' if 'logo' in p else e(p['nombre'])
    return f'''<div class="prox" style="background:{p['fondo']};color:{p['tinta']}">{arte}<h3>{nom}</h3><p><b>{e(x['titulo'])}.</b> {e(x['texto'])}</p><span>{e(x['estado'])}</span></div>'''
for k,t in T.items():
    b=t['b']
    o=f'''<!DOCTYPE html>
<html lang="{k}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t['title']}</title><meta name="description" content="{t['desc']}">
<meta property="og:title" content="{t['title']}"><meta property="og:description" content="{t['desc']}"><meta property="og:type" content="website"><meta property="og:image" content="{WEB}img/compartir.png"><meta name="twitter:card" content="summary_large_image">
<link rel="alternate" hreflang="es" href="{WEB}"><link rel="alternate" hreflang="en" href="{WEB}en/">
<meta name="theme-color" content="#ffffff"><link rel="icon" href="{b}marca/icono-chico.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{b}img/icono-180.png"><link rel="stylesheet" href="{b}sivelta.css">
<script>/* enlaces viejos a secciones de Sivelta Lyrics */if(/^#(como|estilos|precios|preguntas)$/.test(location.hash))location.replace('{b}lyrics/{"" if k=="es" else "en/"}'+location.hash)</script></head><body>
<div class="hero"><header class="an"><a href="./"><img src="{b}marca/logo-horizontal-fondo-claro.svg" alt="Sivelta" width="1554" height="380"></a><nav><a href="#programas">{t['nav'][0]}</a><a href="#contacto">{t['nav'][1]}</a><a href="{t['otra']}" lang="{t['ol']}">{t['on']}</a></nav></header>
<div class="an cuerpo"><h1>{t['h1']}</h1><p>{t['lead']}</p><a class="bot" href="#programas">{t['ir']}</a></div><img class="ese" src="{b}marca/isotipo.svg" alt="" width="753" height="852"></div>
<main><section id="programas">{''.join(prog(p,k,t) for p in P if 'carpeta' in p)}</section>
<section class="mas"><h2 class="an">{t['mas']}</h2><div>{''.join(prox(p,k,t) for p in P if 'carpeta' not in p)}</div></section>
<section class="con" id="contacto"><div class="an"><div><h2>{t['con']}</h2><p>{t['conp']}</p></div><a class="bot" data-contacto href="{REPO}">{t['escr']}</a></div></section></main>
<footer><div class="an"><img src="{b}marca/logo-horizontal-fondo-claro.svg" alt="Sivelta" width="1554" height="380">{''.join(f'<a href="{b}{u}">{n}</a>' for u,n in t['leg'])}</div></footer>
<script src="{b}lyrics/datos.js"></script><script src="{b}lyrics/pagina.js"></script><script src="{b}studio/datos.js"></script><script>/* la descarga de Studio sale de sus propios datos */{{const u=window.SIVELTA.descarga;if(/^https:\\/\\//.test(u))document.querySelectorAll('[data-e="descarga-studio"]').forEach(a=>{{a.href=u;a.removeAttribute('aria-disabled');a.textContent=a.dataset.t}})}}</script><script src="{b}sivelta.js"></script></body></html>
'''
    open(('' if k=='es' else 'en/')+'index.html','w').write(o)
# Direcciones viejas de las condiciones de Lyrics
for f,d in(('condiciones.html','lyrics/condiciones.html'),('en/terms.html','../lyrics/en/terms.html')):
    open(f,'w').write(f'<!DOCTYPE html><meta charset="utf-8"><title>Sivelta Lyrics</title><meta http-equiv="refresh" content="0;url={d}"><a href="{d}">Sivelta Lyrics</a>\n')
