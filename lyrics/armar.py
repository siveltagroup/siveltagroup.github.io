# Genera las páginas en español e inglés: cd lyrics && python3 armar.py
import json,html
N=json.load(open('estilos.json'))
REPO='https://github.com/siveltagroup/siveltagroup.github.io/issues'
T={
'es':dict(gen='../',genn='Todos los programas de Sivelta',lang='es',base='',otra='en/',on='English',leg='condiciones.html',legn='Condiciones y privacidad',
 title='Sivelta Lyrics: hacé lyric videos con tu canción',desc='Programa para Windows que detecta los tiempos de la letra, la anima con 50 estilos y crea un MP4 listo para publicar.',
 nav=['Cómo funciona','Estilos','Precios','Preguntas'],
 h1='Tu canción, convertida en lyric video',lead='Sivelta Lyrics escucha la canción, ubica cada palabra en su momento y la anima. Vos corregís el texto, elegís un estilo y creás el video.',
 dl='La descarga abre pronto',dl2='Descargar para Windows',ver='Ver los 50 estilos',req='Windows de 64 bits. Podés usarlo gratis, con marca de agua.',cerr='Las compras abren pronto.',
 pausa='Pausar video',repr='Reproducir video',vid='Muestra de ocho estilos de video creados con Sivelta Lyrics',
 ed='Corregís el texto sin volver a marcar los tiempos',app='Editor de Sivelta Lyrics: vista previa, línea de tiempo con cada palabra y lista de frases',
 pasos=[('Cargás la canción','MP3, WAV, M4A o un video con sonido.'),('Detecta la letra','En español, inglés, portugués, italiano o francés. Si una palabra salió mal, cambiás solo el texto.'),('Ajustás las notas largas','Estirá una palabra en la línea de tiempo hasta donde la sostenés cantando.'),('Creás el MP4','En 720p o 1080p, para YouTube, Reels, TikTok o un post cuadrado.')],
 muro='50 estilos para empezar',murop='Cambiá tipografía, colores, fondo y animación, o usá tus propias fotos y videos. Estos cuadros salieron del programa.',
 pre='Probalo gratis. Pagá cuando quieras sacar la marca de agua',
 planes=[('Gratis','US$ 0','sin vencimiento','Todas las funciones. Tus videos llevan la marca de Sivelta.','descarga'),('Mensual','US$ 6,99','por mes','Videos sin marca de agua. Cancelás cuando quieras.','mensual'),('Anual','US$ 49,99','por año','Videos sin marca de agua. Cuesta 40 % menos que pagar mes a mes.','anual'),('De por vida','US$ 99,90','un solo pago','Videos sin marca de agua en todas las versiones 1.x.','vida')],
 comprar='Comprar',pronto='Disponible pronto',nota='Cada clave sirve para dos computadoras. Precios en dólares estadounidenses; según tu país se pueden sumar impuestos.',
 faqt='Preguntas frecuentes',
 faq=[('¿Mis canciones se suben a internet?','No. La canción, las fotos y los videos quedan en tu computadora. Solo si activás los dibujos con inteligencia artificial, con tu propia clave de Claude, se envía el texto de la letra.'),
 ('¿Hace falta internet?','La primera vez que detectás una letra, para descargar el lector de voz (entre 80 MB y 1,6 GB según la precisión), y para activar tu plan. Las suscripciones se comprueban cada tanto, con una semana de margen sin conexión.'),
 ('¿La detección de la letra es perfecta?','No siempre. Con música muy fuerte, coros o voces procesadas puede equivocarse. Por eso podés corregir el texto, mover cada palabra o marcar los tiempos con la barra espaciadora.'),
 ('¿Puedo seguir un proyecto otro día o en otra computadora?','Sí. El proyecto se guarda en un archivo .sivelta con la canción, la letra, las fotos y la tipografía.'),
 ('¿Puedo publicar y monetizar mis videos?','Los videos que creás son tuyos. Vos te ocupás de tener los derechos de la canción, la letra y las imágenes que uses.'),
 ('Windows me avisa que no conoce el programa. ¿Qué hago?','El instalador todavía no tiene firma digital, por eso aparece el aviso. Descargalo solo desde esta página, tocá «Más información» y después «Ejecutar de todas formas».'),
 ('¿Funciona en Mac o en el celular?','Por ahora solo en Windows de 64 bits.')],
 sop='Soporte',sopl='Escribinos en GitHub'),
'en':dict(gen='../../en/',genn='All Sivelta apps',lang='en',base='../',otra='../',on='Español',leg='terms.html',legn='Terms and privacy',
 title='Sivelta Lyrics: make lyric videos from your song',desc='Windows app that detects the timing of your lyrics, animates them in 50 styles and exports an MP4 ready to post.',
 nav=['How it works','Styles','Pricing','Questions'],
 h1='Your song, turned into a lyric video',lead='Sivelta Lyrics listens to the song, places every word at the right moment and animates it. You correct the text, pick a style and export the video.',
 dl='Download opens soon',dl2='Download for Windows',ver='See the 50 styles',req='64-bit Windows. Free to use, with a watermark. The app itself is in Spanish.',cerr='Purchases open soon.',
 pausa='Pause video',repr='Play video',vid='Sample of eight video styles made with Sivelta Lyrics',
 ed='Fix the text without timing it all again',app='Sivelta Lyrics editor: preview, a timeline with every word, and the list of lines',
 pasos=[('Load your song','MP3, WAV, M4A or a video with sound.'),('It detects the lyrics','In Spanish, English, Portuguese, Italian or French. If a word is wrong, you only change the text.'),('Adjust the long notes','Stretch a word on the timeline for as long as you hold it.'),('Export the MP4','In 720p or 1080p, for YouTube, Reels, TikTok or a square post.')],
 muro='50 styles to start from',murop='Change the font, colors, background and animation, or use your own photos and videos. These frames came straight from the app.',
 pre='Try it free. Pay when you want the watermark gone',
 planes=[('Free','US$0','no time limit','Every feature. Your videos carry the Sivelta mark.','descarga'),('Monthly','US$6.99','per month','Videos with no watermark. Cancel any time.','mensual'),('Yearly','US$49.99','per year','Videos with no watermark. Costs 40% less than paying monthly.','anual'),('Lifetime','US$99.90','one payment','Videos with no watermark in every 1.x version.','vida')],
 comprar='Buy',pronto='Available soon',nota='Each license key works on two computers. Prices in US dollars; taxes may be added depending on your country.',
 faqt='Frequently asked questions',
 faq=[('Are my songs uploaded anywhere?','No. Your song, photos and videos stay on your computer. Only if you turn on AI drawings, with your own Claude key, is the text of the lyrics sent.'),
 ('Do I need an internet connection?','The first time you detect lyrics, to download the speech reader (80 MB to 1.6 GB depending on accuracy), and to activate your plan. Subscriptions are checked from time to time, with one week of offline use.'),
 ('Is lyric detection perfect?','Not always. Loud music, backing vocals or processed voices can confuse it. That is why you can correct the text, move each word or tap the timing with the space bar.'),
 ('Can I continue a project later or on another computer?','Yes. The project is saved as a .sivelta file with the song, lyrics, photos and font.'),
 ('Can I publish and monetize my videos?','The videos you make are yours. You are responsible for having the rights to the song, lyrics and images you use.'),
 ('Windows says it does not recognize the app. What do I do?','The installer is not digitally signed yet, which is why the warning appears. Download it only from this page, click “More info” and then “Run anyway”.'),
 ('Does it run on Mac or phones?','For now it only runs on 64-bit Windows.')],
 sop='Support',sopl='Write to us on GitHub')}
LEG={
'es':[('Qué comprás','Una licencia para usar Sivelta Lyrics sin marca de agua en hasta dos computadoras. El plan mensual y el anual se renuevan solos hasta que los canceles. El plan de por vida se paga una vez e incluye todas las versiones 1.x.'),
('Pagos','Los pagos los procesa Polar, que figura como vendedor en tu factura y calcula los impuestos. Sivelta no ve ni guarda los datos de tu tarjeta.'),
('Cancelaciones y reembolsos','Podés cancelar la suscripción cuando quieras: sigue activa hasta el final del período pagado. Si el programa no funciona en tu computadora, escribinos dentro de los 14 días de la compra y te devolvemos el dinero.'),
('Tus videos','Los videos que creás son tuyos. Tenés que contar con los derechos de la música, la letra, las fotos y las tipografías que uses.'),
('Uso del programa','No está permitido revender las claves ni distribuir copias modificadas del programa. El programa se entrega como está: la detección de la letra puede tener errores, así que revisá el video antes de publicarlo.'),
('Privacidad','Tus canciones, fotos, videos y proyectos quedan en tu computadora. El programa se conecta a internet para tres cosas: descargar el lector de voz desde Hugging Face, comprobar tu clave con Polar y, solo si lo activás con tu propia clave, enviar el texto de la letra a Claude, de Anthropic, para crear dibujos. El programa no incluye publicidad ni estadísticas de uso.'),
('Esta página','No usa cookies ni herramientas de seguimiento. Le consulta a Polar si las compras están abiertas. Está alojada en GitHub Pages, que puede registrar la dirección IP de las visitas por seguridad.')],
'en':[('What you buy','A license to use Sivelta Lyrics without a watermark on up to two computers. The monthly and yearly plans renew automatically until you cancel. The lifetime plan is paid once and includes every 1.x version.'),
('Payments','Payments are processed by Polar, which appears as the seller on your invoice and calculates taxes. Sivelta never sees or stores your card details.'),
('Cancellations and refunds','You can cancel your subscription at any time; it stays active until the end of the period you paid for. If the app does not work on your computer, write to us within 14 days of purchase and we will refund you.'),
('Your videos','The videos you make are yours. You must have the rights to the music, lyrics, photos and fonts you use.'),
('Using the app','You may not resell license keys or distribute modified copies of the app. The app is provided as is: lyric detection can make mistakes, so check your video before publishing it.'),
('Privacy','Your songs, photos, videos and projects stay on your computer. The app goes online for three things: to download the speech reader from Hugging Face, to check your key with Polar and, only if you turn it on with your own key, to send the text of the lyrics to Claude, by Anthropic, to create drawings. The app has no ads and no usage tracking.'),
('This website','It uses no cookies or tracking tools. It asks Polar whether purchases are open. It is hosted on GitHub Pages, which may log visitor IP addresses for security.')]}
e=html.escape
def cab(t,titulo,desc):
    b=t['base'];return f'''<!DOCTYPE html>
<html lang="{t['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titulo)}</title><meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:image" content="https://siveltagroup.github.io/lyrics/img/compartir.jpg"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b0f1a"><link rel="icon" href="{b}img/icono.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{b}img/icono-180.png"><link rel="stylesheet" href="{b}estilo.css"></head><body>
'''
def pie(t):
    b=t['base'];return f'''<footer><div class="an"><img src="{b}img/logo.svg" alt="Sivelta Lyrics" width="142" height="34"><a href="{t['gen']}">{t['genn']}</a><a href="{t['leg']}">{t['legn']}</a><span>{t['sop']}: <a data-contacto href="{REPO}">{t['sopl']}</a></span></div></footer>
<script src="{b}datos.js"></script><script src="{b}pagina.js"></script></body></html>
'''
for k,t in T.items():
    b=t['base'];ids=['como','estilos','precios','preguntas']
    o=cab(t,t['title'],t['desc'])+f'''<header class="an top"><a href="./"><img src="{b}img/logo.svg" alt="Sivelta Lyrics" width="192" height="46"></a><nav>{''.join(f'<a href="#{i}">{n}</a>' for i,n in zip(ids,t['nav']))}<a href="{t['otra']}" lang="{'en' if k=='es' else 'es'}">{t['on']}</a></nav></header>
<main><section class="hero"><div><h1>{t['h1']}</h1><p>{t['lead']}</p><div class="fila"><a class="bot p" href="#estilos">{t['ver']}</a><a class="bot" data-e="descarga" data-t="{t['dl2']}" aria-disabled="true">{t['dl']}</a></div><p class="chico">{t['req']}</p></div>
<div style="gap:0"><video src="{b}img/demo.mp4" poster="{b}img/demo.jpg" muted loop playsinline preload="metadata" width="1120" height="630" aria-label="{t['vid']}"></video><button class="pausa" data-p="{t['pausa']}" data-r="{t['repr']}">{t['pausa']}</button></div></section>
<section class="ed" id="como"><div class="an"><h2>{t['ed']}</h2><div class="marco"><img src="{b}img/app.webp" width="2000" height="1257" alt="{t['app']}" loading="lazy"></div><div class="pasos">{''.join(f'<div><h3>{a}</h3><p>{c}</p></div>' for a,c in t['pasos'])}</div></div></section>
<section class="muro" id="estilos"><div class="an"><h2>{t['muro']}</h2><p>{t['murop']}</p></div><div class="rej">{''.join(f'<figure><img src="{b}img/estilos/{i:02}.webp" alt="" width="480" height="270" loading="lazy"><figcaption lang="es">{e(n)}</figcaption></figure>' for i,n in enumerate(N))}</div></section>
<section class="pr" id="precios"><div class="an"><h2>{t['pre']}</h2><div class="planes">{''.join(f'<div{" class=m" if d=="anual" else ""}><h3>{n}</h3><b>{p}<small>{c}</small></b><p>{x}</p><a class="bot{" p" if d=="anual" else ""}" data-e="{d}" data-t="{t["dl2"] if d=="descarga" else t["comprar"]}" aria-disabled="true">{t["pronto"]}</a></div>' for n,p,c,x,d in t['planes'])}</div><p class="chico" data-cerrado>{t['cerr']}</p><p class="chico">{t['nota']}</p></div></section>
<section class="faq" id="preguntas"><div class="an"><h2>{t['faqt']}</h2><div>{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in t['faq'])}</div></div></section></main>
'''+pie(t)
    d='' if k=='es' else 'en/'
    open(d+'index.html','w').write(o)
    open(d+t['leg'],'w').write(cab(t,t['legn']+' - Sivelta Lyrics',t['legn'])+f'''<header class="an top"><a href="./"><img src="{b}img/logo.svg" alt="Sivelta Lyrics" width="192" height="46"></a></header><main class="leg"><h1>{t['legn']}</h1>'''+''.join(f'<h2>{a}</h2><p>{c}</p>' for a,c in LEG[k])+'</main>'+pie(t))
