# Genera la página general en español e inglés: python3 armar.py
# Para sumar un programa, agregá otro bloque en programas.json y volvé a ejecutar esto.
import json,html
P=json.load(open('programas.json'));e=html.escape
WEB='https://siveltagroup.github.io/';REPO='https://github.com/siveltagroup/siveltagroup.github.io/issues'
T={
'es':dict(b='',otra='en/',on='English',ol='en',title='Sivelta: programas para tu computadora',desc='Sivelta crea programas para tu computadora. Conocé Sivelta Lyrics, que convierte tu canción en un lyric video.',
 nav=['Programas','Contacto'],h1='Programas para crear desde tu computadora',lead='En Sivelta hacemos programas que se encargan de la parte lenta y te dejan a vos las decisiones.',ir='Ver los programas',
 pausa='Pausar video',repr='Reproducir video',mas='Vienen más programas',masp='Sivelta Lyrics es el primero. Los próximos van a aparecer en esta página.',
 con='¿Tenés una pregunta o una idea?',conp='Contanos qué necesitás o qué programa te gustaría usar.',escr='Escribinos en GitHub',leg=('lyrics/condiciones.html','Condiciones y privacidad de Sivelta Lyrics')),
'en':dict(b='../',otra='../',on='Español',ol='es',title='Sivelta: apps for your computer',desc='Sivelta makes apps for your computer. Meet Sivelta Lyrics, which turns your song into a lyric video.',
 nav=['Apps','Contact'],h1='Apps for making things on your computer',lead='At Sivelta we make apps that handle the slow part and leave the decisions to you.',ir='See the apps',
 pausa='Pause video',repr='Play video',mas='More apps are on the way',masp='Sivelta Lyrics is the first. The next ones will appear on this page.',
 con='Do you have a question or an idea?',conp='Tell us what you need, or which app you would like to use.',escr='Write to us on GitHub',leg=('lyrics/en/terms.html','Sivelta Lyrics terms and privacy'))}
def prog(p,k,t):
    b,x=t['b'],p[k];url=b+p['carpeta']+('/' if k=='es' else '/en/')
    datos=''.join(f'<li><b>{e(a)}</b> {e(c)}</li>' for a,c in x['datos'])
    return f'''<article style="--f:{p['fondo']};--b:{p['boton']}"><div class="an"><div class="info"><img src="{b}{p['logo']}" alt="{e(p['nombre'])}" width="1590" height="380"><h2>{e(x['titulo'])}</h2><p>{e(x['texto'])}</p>
<div class="fila"><a class="bot" href="{url}">{e(x['ver'])}</a><a class="bot l" data-e="descarga" data-t="{e(x['descargar'])}" aria-disabled="true">{e(x['descarga'])}</a></div><p class="chico">{e(x['nota'])}</p></div>
<div class="vid"><video src="{b}{p['video']}" poster="{b}{p['imagen']}" muted loop playsinline preload="metadata" width="1120" height="630" aria-label="{e(x['video'])}"></video><button class="pausa" data-p="{t['pausa']}" data-r="{t['repr']}">{t['pausa']}</button></div>
<ul>{datos}</ul></div></article>
'''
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
<main><section id="programas">{''.join(prog(p,k,t) for p in P)}</section>
<section class="mas"><div class="an"><h2>{t['mas']}</h2><p>{t['masp']}</p></div></section>
<section class="con" id="contacto"><div class="an"><div><h2>{t['con']}</h2><p>{t['conp']}</p></div><a class="bot" data-contacto href="{REPO}">{t['escr']}</a></div></section></main>
<footer><div class="an"><img src="{b}marca/logo-horizontal-fondo-claro.svg" alt="Sivelta" width="1554" height="380"><a href="{b}{t['leg'][0]}">{t['leg'][1]}</a></div></footer>
<script src="{b}lyrics/datos.js"></script><script src="{b}lyrics/pagina.js"></script></body></html>
'''
    open(('' if k=='es' else 'en/')+'index.html','w').write(o)
# Direcciones viejas de las condiciones de Lyrics
for f,d in(('condiciones.html','lyrics/condiciones.html'),('en/terms.html','../lyrics/en/terms.html')):
    open(f,'w').write(f'<!DOCTYPE html><meta charset="utf-8"><title>Sivelta Lyrics</title><meta http-equiv="refresh" content="0;url={d}"><a href="{d}">Sivelta Lyrics</a>\n')
