# Genera las páginas en español e inglés: cd studio && python3 armar.py
import json,html
N=['Venta directa','Influencer a cámara','Recap de viaje','Moda','Comida','Propiedades','Deporte','Premium','Cinta retro','Fiesta','Paso a paso','Documental']
REPO='https://github.com/siveltagroup/siveltagroup.github.io/issues'
T={
'es':dict(gen='../',genn='Todos los programas de Sivelta',lang='es',base='',otra='en/',on='English',leg='condiciones.html',legn='Condiciones y privacidad',
 title='Sivelta Studio: editor de video para anuncios y redes',desc='Editor de video para Windows pensado para anuncios, recaps e influencers. Corta al ritmo de tu música y tiene 300 transiciones, 300 filtros y subtítulos automáticos.',
 nav=['Cómo funciona','Plantillas','Precios','Preguntas'],
 h1='Anuncios, recaps y videos para redes',lead='Sivelta Studio es un editor de video para vender, contar y publicar. Elegís una plantilla, cargás tus videos y los cortes caen en el ritmo de la música.',
 dl='La descarga abre pronto',dl2='Descargar para Windows',ver='Ver las plantillas',req='Windows de 64 bits. Podés usarlo gratis, con marca de agua.',cerr='Las compras abren pronto.',
 pausa='Pausar video',repr='Reproducir video',vid='Tres videos verticales editados con Sivelta Studio: un anuncio, un video de comida y uno de fiesta',
 ed='Todo a la vista, con vista previa antes de elegir',app='Editor de Sivelta Studio: transiciones animadas, vista previa del video, animaciones de texto y línea de tiempo',
 pasos=[('Se edita con tu música','Subís una canción y los cortes caen en el pulso. También trae 300 temas y 300 efectos de sonido.'),('Cambia el look en un toque','300 transiciones, 300 filtros y puntos clave para animar los ajustes.'),('Habla por vos','Subtítulos automáticos que se animan palabra por palabra, y un asistente que hace lo que le escribís.'),('Sale listo para publicar','Vertical, cuadrado u horizontal, en 720p, 1080p o 4K, con tu marca al comienzo o al final.')],
 muro='12 plantillas para empezar',murop='Cambian el color, las transiciones, los movimientos y las letras de una vez. También podés guardar las tuyas. Estos cuadros salieron del programa.',
 pre='Probalo gratis. Pagá cuando quieras sacar la marca de agua',
 planes=[('Gratis','US$ 0','sin vencimiento','Todas las funciones. Tus videos llevan la marca de Sivelta Studio.','descarga'),('Mensual','US$ 9,99','por mes','Videos sin marca de agua. Cancelás cuando quieras.','mensual'),('Anual','US$ 69,99','por año','Videos sin marca de agua. Cuesta 41 % menos que pagar mes a mes.','anual'),('De por vida','US$ 149,99','un solo pago','Videos sin marca de agua en todas las versiones 1.x.','vida')],
 comprar='Comprar',pronto='Disponible pronto',nota='Cada clave sirve para dos computadoras. Precios en dólares estadounidenses; según tu país se pueden sumar impuestos. Los planes de Sivelta Lyrics se compran aparte.',
 faqt='Preguntas frecuentes',
 faq=[('¿Mis videos se suben a internet?','No. Se editan y se exportan en tu computadora. Solo si conectás el asistente con tu propia clave de Claude se envían tu pedido, los textos y nombres de archivos del proyecto y, a veces, algún cuadro del video.'),
 ('¿Hace falta internet?','La primera vez que usás los subtítulos automáticos, para descargar el lector de voz, y para activar tu plan. Las suscripciones se comprueban cada tanto, con una semana de margen sin conexión.'),
 ('¿Puedo usar la música en anuncios?','Los temas y efectos incluidos los crea el programa y podés usarlos en videos y anuncios. Si subís una canción tuya o de otra persona, vos te ocupás de tener los derechos.'),
 ('¿Puede bajar música de YouTube?','No. Podés subir tu música, usar el sonido de tus videos o abrir bibliotecas gratuitas desde el programa.'),
 ('¿Puedo cambiar el fondo de un video?','Sí, detrás de una persona o en una toma fija. El resultado depende de la luz y del movimiento: con buena luz y un fondo simple sale mejor.'),
 ('Windows me avisa que no conoce el programa. ¿Qué hago?','El instalador todavía no tiene firma digital, por eso aparece el aviso. Descargalo solo desde esta página, tocá «Más información» y después «Ejecutar de todas formas».'),
 ('¿Funciona en Mac o en el celular?','Por ahora solo en Windows de 64 bits. Hacen falta unos 700 MB libres para instalarlo.')],
 sop='Soporte',sopl='Escribinos en GitHub'),
'en':dict(gen='../../en/',genn='All Sivelta apps',lang='en',base='../',otra='../',on='Español',leg='terms.html',legn='Terms and privacy',
 title='Sivelta Studio: video editor for ads and social media',desc='Windows video editor made for ads, recaps and creators. Cuts to the beat of your music, with 300 transitions, 300 filters and automatic captions.',
 nav=['How it works','Templates','Pricing','Questions'],
 h1='Ads, recaps and videos for social media',lead='Sivelta Studio is a video editor for selling, telling and posting. Pick a template, load your clips and the cuts land on the beat of the music.',
 dl='Download opens soon',dl2='Download for Windows',ver='See the templates',req='64-bit Windows. Free to use, with a watermark. The app itself is in Spanish.',cerr='Purchases open soon.',
 pausa='Pause video',repr='Play video',vid='Three vertical videos edited with Sivelta Studio: an ad, a food video and a party video',
 ed='Everything in sight, with a preview before you choose',app='Sivelta Studio editor: animated transitions, video preview, text animations and timeline',
 pasos=[('It edits to your music','Upload a song and the cuts land on the beat. It also comes with 300 tracks and 300 sound effects.'),('New look in one tap','300 transitions, 300 filters and keyframes to animate the settings.'),('It speaks for you','Automatic captions animated word by word, and an assistant that does what you type (in Spanish).'),('Ready to post','Vertical, square or horizontal, in 720p, 1080p or 4K, with your brand at the start or the end.')],
 muro='12 templates to start from',murop='They change color, transitions, motion and lettering at once. You can save your own too. These frames came straight from the app.',
 pre='Try it free. Pay when you want the watermark gone',
 planes=[('Free','US$0','no time limit','Every feature. Your videos carry the Sivelta Studio mark.','descarga'),('Monthly','US$9.99','per month','Videos with no watermark. Cancel any time.','mensual'),('Yearly','US$69.99','per year','Videos with no watermark. Costs 41% less than paying monthly.','anual'),('Lifetime','US$149.99','one payment','Videos with no watermark in every 1.x version.','vida')],
 comprar='Buy',pronto='Available soon',nota='Each license key works on two computers. Prices in US dollars; taxes may be added depending on your country. Sivelta Lyrics plans are sold separately.',
 faqt='Frequently asked questions',
 faq=[('Are my videos uploaded anywhere?','No. They are edited and exported on your computer. Only if you connect the assistant with your own Claude key are your request, the texts and file names in the project and, sometimes, a frame of the video sent.'),
 ('Do I need an internet connection?','The first time you use automatic captions, to download the speech reader, and to activate your plan. Subscriptions are checked from time to time, with one week of offline use.'),
 ('Can I use the music in ads?','The included tracks and effects are created by the app and you can use them in videos and ads. If you upload a song, yours or someone else\'s, you are responsible for having the rights.'),
 ('Can it download music from YouTube?','No. You can upload your music, use the sound of your own videos or open free music libraries from the app.'),
 ('Can I change the background of a video?','Yes, behind a person or in a fixed shot. The result depends on light and movement: good light and a simple background work best.'),
 ('Windows says it does not recognize the app. What do I do?','The installer is not digitally signed yet, which is why the warning appears. Download it only from this page, click “More info” and then “Run anyway”.'),
 ('Does it run on Mac or phones?','For now it only runs on 64-bit Windows. You need about 700 MB free to install it.')],
 sop='Support',sopl='Write to us on GitHub')}
LEG={
'es':[('Qué comprás','Una licencia para usar Sivelta Studio sin marca de agua en hasta dos computadoras. El plan mensual y el anual se renuevan solos hasta que los canceles. El plan de por vida se paga una vez e incluye todas las versiones 1.x. No incluye Sivelta Lyrics.'),
('Pagos','Los pagos los procesa Polar, que figura como vendedor en tu factura y calcula los impuestos. Sivelta no ve ni guarda los datos de tu tarjeta.'),
('Cancelaciones y reembolsos','Podés cancelar la suscripción cuando quieras: sigue activa hasta el final del período pagado. Si el programa no funciona en tu computadora, escribinos dentro de los 14 días de la compra y te devolvemos el dinero.'),
('Tus videos','Los videos que creás son tuyos. Tenés que contar con los derechos de los videos, las fotos, la música y las tipografías que uses. Los temas y efectos de sonido incluidos podés usarlos en tus videos y anuncios, pero no venderlos ni distribuirlos por separado.'),
('Uso del programa','No está permitido revender las claves ni distribuir copias modificadas del programa. El programa se entrega como está: los subtítulos automáticos y el cambio de fondo pueden tener errores, así que revisá el video antes de publicarlo.'),
('Privacidad','Tus videos, fotos, música y proyectos quedan en tu computadora. El programa se conecta a internet para tres cosas: descargar el lector de voz desde Hugging Face, comprobar tu clave con Polar y, solo si conectás el asistente con tu propia clave, enviar a Claude, de Anthropic, tu pedido, los textos y nombres de archivos del proyecto y algún cuadro del video. Anthropic puede conservar esos datos hasta 30 días. El programa no incluye publicidad ni estadísticas de uso.'),
('Esta página','No usa cookies ni herramientas de seguimiento. Le consulta a Polar si las compras están abiertas. Está alojada en GitHub Pages, que puede registrar la dirección IP de las visitas por seguridad.')],
'en':[('What you buy','A license to use Sivelta Studio without a watermark on up to two computers. The monthly and yearly plans renew automatically until you cancel. The lifetime plan is paid once and includes every 1.x version. Sivelta Lyrics is not included.'),
('Payments','Payments are processed by Polar, which appears as the seller on your invoice and calculates taxes. Sivelta never sees or stores your card details.'),
('Cancellations and refunds','You can cancel your subscription at any time; it stays active until the end of the period you paid for. If the app does not work on your computer, write to us within 14 days of purchase and we will refund you.'),
('Your videos','The videos you make are yours. You must have the rights to the videos, photos, music and fonts you use. You may use the included tracks and sound effects in your videos and ads, but not sell or distribute them separately.'),
('Using the app','You may not resell license keys or distribute modified copies of the app. The app is provided as is: automatic captions and background replacement can make mistakes, so check your video before publishing it.'),
('Privacy','Your videos, photos, music and projects stay on your computer. The app goes online for three things: to download the speech reader from Hugging Face, to check your key with Polar and, only if you connect the assistant with your own key, to send Claude, by Anthropic, your request, the texts and file names in the project and an occasional frame of the video. Anthropic may keep that data for up to 30 days. The app has no ads and no usage tracking.'),
('This website','It uses no cookies or tracking tools. It asks Polar whether purchases are open. It is hosted on GitHub Pages, which may log visitor IP addresses for security.')]}
e=html.escape
def cab(t,titulo,desc):
    b=t['base'];return f'''<!DOCTYPE html>
<html lang="{t['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titulo)}</title><meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:image" content="https://siveltagroup.github.io/studio/img/compartir.jpg"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#141111"><link rel="icon" href="{b}img/icono.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{b}img/icono-180.png"><link rel="stylesheet" href="{b}estilo.css"></head><body>
'''
def pie(t):
    b=t['base'];return f'''<footer><div class="an"><img src="{b}img/logo.svg" alt="Sivelta Studio" width="142" height="34"><a href="{t['gen']}">{t['genn']}</a><a href="{t['leg']}">{t['legn']}</a><span>{t['sop']}: <a data-contacto href="{REPO}">{t['sopl']}</a></span></div></footer>
<script src="{b}datos.js"></script><script src="{b}pagina.js"></script></body></html>
'''
for k,t in T.items():
    b=t['base'];ids=['como','plantillas','precios','preguntas']
    o=cab(t,t['title'],t['desc'])+f'''<header class="an top"><a href="./"><img src="{b}img/logo.svg" alt="Sivelta Studio" width="192" height="46"></a><nav>{''.join(f'<a href="#{i}">{n}</a>' for i,n in zip(ids,t['nav']))}<a href="{t['otra']}" lang="{'en' if k=='es' else 'es'}">{t['on']}</a></nav></header>
<main><section class="hero"><div><h1>{t['h1']}</h1><p>{t['lead']}</p><div class="fila"><a class="bot p" href="#plantillas">{t['ver']}</a><a class="bot" data-e="descarga" data-t="{t['dl2']}" aria-disabled="true">{t['dl']}</a></div><p class="chico">{t['req']}</p></div>
<div style="gap:0"><video src="{b}img/demo.mp4" poster="{b}img/demo.jpg" muted loop playsinline preload="metadata" width="1120" height="630" aria-label="{t['vid']}"></video><button class="pausa" data-p="{t['pausa']}" data-r="{t['repr']}">{t['pausa']}</button></div></section>
<section class="ed" id="como"><div class="an"><h2>{t['ed']}</h2><div class="marco"><img src="{b}img/app.webp" width="2000" height="1257" alt="{t['app']}" loading="lazy"></div><div class="pasos">{''.join(f'<div><h3>{a}</h3><p>{c}</p></div>' for a,c in t['pasos'])}</div></div></section>
<section class="muro" id="plantillas"><div class="an"><h2>{t['muro']}</h2><p>{t['murop']}</p></div><div class="rej">{''.join(f'<figure><img src="{b}img/plantillas/{i:02}.webp" alt="" width="360" height="480" loading="lazy"><figcaption lang="es">{e(n)}</figcaption></figure>' for i,n in enumerate(N))}</div></section>
<section class="pr" id="precios"><div class="an"><h2>{t['pre']}</h2><div class="planes">{''.join(f'<div{" class=m" if d=="anual" else ""}><h3>{n}</h3><b>{p}<small>{c}</small></b><p>{x}</p><a class="bot{" p" if d=="anual" else ""}" data-e="{d}" data-t="{t["dl2"] if d=="descarga" else t["comprar"]}" aria-disabled="true">{t["pronto"]}</a></div>' for n,p,c,x,d in t['planes'])}</div><p class="chico" data-cerrado>{t['cerr']}</p><p class="chico">{t['nota']}</p></div></section>
<section class="faq" id="preguntas"><div class="an"><h2>{t['faqt']}</h2><div>{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in t['faq'])}</div></div></section></main>
'''+pie(t)
    d='' if k=='es' else 'en/'
    open(d+'index.html','w').write(o)
    open(d+t['leg'],'w').write(cab(t,t['legn']+' - Sivelta Studio',t['legn'])+f'''<header class="an top"><a href="./"><img src="{b}img/logo.svg" alt="Sivelta Studio" width="192" height="46"></a></header><main class="leg"><h1>{t['legn']}</h1>'''+''.join(f'<h2>{a}</h2><p>{c}</p>' for a,c in LEG[k])+'</main>'+pie(t))
