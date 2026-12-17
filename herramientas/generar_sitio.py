# Genera las páginas de Patreemonial Growth con encabezado y pie comunes.
# Uso: python3 herramientas/generar_sitio.py  (desde la raíz del repositorio)
# Versiona CSS/JS por hash para que el navegador no muestre archivos viejos.
import hashlib, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
DOM = 'https://patreemonial.com'
def _v(f): return hashlib.md5(open(ROOT + f, 'rb').read()).hexdigest()[:8]

WA_NUM = '+52 55 8867 3288'
WA_LINK = 'https://wa.me/525588673288?text=Hola%2C%20me%20gustar%C3%ADa%20conocer%20c%C3%B3mo%20ser%20socio%20de%20Patreemonial.'
WA_ICON = '<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#25D366"/><path fill="#fff" d="M16.02 6.5c-5.24 0-9.5 4.25-9.5 9.48 0 1.67.44 3.3 1.27 4.74L6.44 25.6l5.02-1.32a9.5 9.5 0 0 0 4.55 1.16h.01c5.23 0 9.49-4.25 9.49-9.48 0-2.53-.99-4.91-2.78-6.7a9.42 9.42 0 0 0-6.71-2.76zm0 17.33h-.01a7.88 7.88 0 0 1-4.01-1.1l-.29-.17-2.98.78.8-2.9-.19-.3a7.85 7.85 0 0 1-1.2-4.18c0-4.35 3.54-7.88 7.89-7.88 2.1 0 4.08.82 5.57 2.31a7.83 7.83 0 0 1 2.3 5.58c0 4.35-3.54 7.86-7.88 7.86zm4.32-5.89c-.24-.12-1.4-.69-1.62-.77-.22-.08-.37-.12-.53.12-.16.24-.61.77-.75.93-.14.16-.28.18-.51.06-.24-.12-1-.37-1.91-1.18-.7-.63-1.18-1.41-1.32-1.64-.14-.24-.01-.37.1-.49.11-.11.24-.28.36-.42.12-.14.16-.24.24-.4.08-.16.04-.3-.02-.42-.06-.12-.53-1.28-.73-1.75-.19-.46-.39-.4-.53-.4h-.45c-.16 0-.42.06-.63.3-.22.24-.83.81-.83 1.97 0 1.16.85 2.29.97 2.45.12.16 1.67 2.55 4.05 3.57.57.24 1.01.39 1.35.5.57.18 1.09.15 1.5.09.46-.07 1.4-.57 1.6-1.12.2-.55.2-1.03.14-1.12-.06-.1-.22-.16-.46-.28z"/></svg>'

# Íconos de línea (trazo marino, un solo detalle en bronce), según el manual
I = {
 'llamada': '<path d="M8.2 4.5 6 4.6c-.9.1-1.6.9-1.5 1.8.6 6.9 6.2 12.5 13.1 13.1.9.1 1.7-.6 1.8-1.5l.1-2.2-3.4-1.5-1.6 1.6c-2.1-1-3.8-2.7-4.8-4.8L11.3 9.5 9.8 6z"/><path class="d" d="M14.5 4.8a5 5 0 0 1 4.7 4.7"/>',
 'mensaje': '<path d="M4.5 6.2c0-.9.7-1.7 1.7-1.7h11.6c.9 0 1.7.7 1.7 1.7v8.2c0 .9-.7 1.7-1.7 1.7H10l-4 3.4v-3.4h-.1c-.8 0-1.4-.7-1.4-1.5z"/><path class="d" d="M8.6 10.3h.01M12 10.3h.01M15.4 10.3h.01"/>',
 'cita': '<rect x="4.5" y="5.5" width="15" height="14" rx="1.8"/><path d="M4.5 9.5h15M8.5 3.8v3.4M15.5 3.8v3.4"/><path class="d" d="m9.2 14.4 2 2 3.8-3.9"/>',
 'reporte': '<path d="M7 3.8h10c.8 0 1.5.7 1.5 1.5v13.4c0 .8-.7 1.5-1.5 1.5H7c-.8 0-1.5-.7-1.5-1.5V5.3c0-.8.7-1.5 1.5-1.5zM8.8 7.3h6.4M9.5 16.5v-3M12 16.5v-5"/><path class="d" d="M14.5 16.5v-7"/>',
 'contrato': '<path d="M14 3.8H7.3c-.8 0-1.5.7-1.5 1.5v13.4c0 .8.7 1.5 1.5 1.5h9.4c.8 0 1.5-.7 1.5-1.5V8zM14 3.8V8h4.2M8.8 11h6.4M8.8 13.8h6.4"/><path class="d" d="M8.8 17.2c.8-.9 1.5-.9 2 0 .5.8 1.1.8 1.9-.1"/>',
 'casa': '<path d="M3.8 11.2 12 4.3l8.2 6.9M6.2 9.5v10h11.6v-10"/><path class="d" d="M10.6 19.5v-4.4h2.8v4.4"/>',
 'socios': '<circle cx="9" cy="8.3" r="3"/><path d="M3.8 19c.4-3.1 2.6-5.1 5.2-5.1s4.8 2 5.2 5.1"/><circle class="d" cx="16.2" cy="9.4" r="2.4"/><path class="d" d="M15.8 14.2c2.3.1 4 1.8 4.4 4.6"/>',
 'ubicacion': '<path d="M12 20.5s-6.2-5.6-6.2-10.4a6.2 6.2 0 0 1 12.4 0c0 4.8-6.2 10.4-6.2 10.4z"/><circle class="d" cx="12" cy="10.1" r="2.2"/>',
 'proteccion': '<path d="M12 3.8 5.5 6.3v5c0 4.2 2.8 7.4 6.5 8.9 3.7-1.5 6.5-4.7 6.5-8.9v-5z"/><path class="d" d="m9.2 12 2 2 3.6-3.8"/>',
 'siguiente': '<circle cx="12" cy="12" r="8.2"/><path class="d" d="M8.6 12h6.6M12.6 9l3 3-3 3"/>',
 'brote': '<path d="M12 20v-7.5M7 20h10"/><path class="d" d="M12 12.8c0-3.5 2.4-5.6 6-5.6 0 3.4-2.4 5.6-6 5.6zM12 14.5c0-2.6-1.9-4.3-4.8-4.3 0 2.6 1.9 4.3 4.8 4.3z"/>',
}
def ico(n, cls='ico'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{I[n]}</svg>'

ROMBO = '<div class="filete" aria-hidden="true"><span></span><i></i><span></span></div>'
NAV = [('index.html', 'Inicio'), ('como-funciona.html', 'Cómo funciona'), ('acompanamiento.html', 'Acompañamiento'), ('nosotros.html', 'Nosotros')]
LEGAL = 'Documento informativo. No constituye oferta pública de valores ni garantía de rendimiento. Los resultados dependen de cada proyecto y no están garantizados.'

def url(f): return DOM + ('/' if f == 'index.html' else '/' + f.replace('.html', ''))

def page(fname, title, desc, body, noindex=False, abs_paths=False):
    P = '/' if abs_paths else ''
    links = ''.join(f'<a href="{P}{h}"{" class=\"active\" aria-current=\"page\"" if h == fname else ""}>{t}</a>' for h, t in NAV)
    cta_active = ' active' if fname == 'contacto.html' else ''
    html = f'''<!doctype html>
<html lang="es-MX">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_MX">
<meta property="og:site_name" content="Patreemonial Growth">
<meta property="og:url" content="{url(fname)}">
<meta property="og:image" content="{DOM}/assets/img/og-patreemonial.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Patreemonial Growth">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0C2340">
<link rel="canonical" href="{url(fname)}">{chr(10) + '<meta name="robots" content="noindex,follow">' if noindex else ''}
<link rel="icon" type="image/png" href="{P}assets/favicon.png">
<link rel="apple-touch-icon" href="{P}assets/icono.png">
<link rel="preload" href="/assets/fonts/cardo-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/sourcesans3.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{P}assets/css/styles.css?v={_v('assets/css/styles.css')}">
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
<header>
  <div class="wrap nav">
    <a class="brand" href="{P}index.html" aria-label="Patreemonial Growth, inicio"><img src="{P}assets/logos/patreemonial-simbolo-color.svg" alt="Patreemonial Growth" width="54" height="61"></a>
    <button class="burger" aria-label="Abrir menú" aria-expanded="false" aria-controls="menu"><span></span></button>
    <nav class="menu" id="menu" aria-label="Principal">{links}<a href="{P}contacto.html" class="btn btn-primary{cta_active}">Agendar una llamada</a></nav>
  </div>
</header>
<main id="contenido">
{body}
</main>
<footer>
  <div class="wrap">
    <div class="fgrid">
      <div class="fbrand"><img src="{P}assets/logos/patreemonial-vertical-blanco.svg" alt="Patreemonial Growth" width="220" height="234" loading="lazy"><p class="lema">Raíces firmes, patrimonio que crece.</p></div>
      <div><h2 class="fh">Sitio</h2><ul>{''.join(f'<li><a href="{P}{h}">{t}</a></li>' for h, t in NAV[1:])}<li><a href="{P}contacto.html">Contacto</a></li></ul></div>
      <div><h2 class="fh">Contacto</h2><ul><li><a href="{WA_LINK}" target="_blank" rel="noopener">WhatsApp {WA_NUM}</a></li><li><a href="{P}contacto.html">Agendar una llamada</a></li><li>México · Dallas, Texas</li></ul></div>
    </div>
    <div class="member"><span>Miembro de</span><a href="https://theexogroup.com" target="_blank" rel="noopener" aria-label="EXO GROUP"><img src="{P}assets/img/aliados/exogroup-blanco.png" alt="EXO GROUP" width="112" height="70" loading="lazy"></a></div>
    <div class="legalnote"><p>{LEGAL}</p><div><p>© <span id="yr">2026</span> Patreemonial Growth</p><div class="fbottom-links"><a href="{P}aviso-privacidad.html">Aviso de privacidad</a><button type="button" data-cookie-settings>Configurar cookies</button></div></div></div>
  </div>
</footer>
<a class="wa" href="{WA_LINK}" target="_blank" rel="noopener" aria-label="Escríbanos por WhatsApp al {WA_NUM}">{WA_ICON}</a>
<script src="{P}assets/js/main.js?v={_v('assets/js/main.js')}"></script>
<script src="{P}assets/js/cookies.js?v={_v('assets/js/cookies.js')}" defer></script>
</body>
</html>
'''
    open(ROOT + fname, 'w').write(html)

def head(label, h1, lead, extra=''):
    return f'<section class="page-head"><div class="wrap"><span class="label">{label}</span><h1>{h1}</h1><p class="lead">{lead}</p>{extra}</div></section>'

def cta(t='Tómese el tiempo que necesite. Aquí resolvemos sus dudas.', l='Con gusto le explicamos cada paso, sin prisa: por llamada o por WhatsApp, como usted prefiera.'):
    return f'''<section class="on-dark cta"><div class="wrap"><h2 class="rv">{t}</h2><p class="lead rv">{l}</p><div class="ctas rv"><a href="contacto.html" class="btn btn-light">Agendar una llamada</a><a href="{WA_LINK}" target="_blank" rel="noopener" class="btn btn-ghost">Escribir por WhatsApp</a></div></div></section>'''

FLUJO = [
 ('México', 'Usted compra acciones de una empresa mexicana.'),
 ('La empresa', 'La empresa invierte en Patreemonial LLC, que ejecuta los proyectos en Dallas.'),
 ('Dallas', 'Se compran terrenos y se construyen casas.'),
 ('Venta', 'Las casas se venden y se calcula la utilidad.'),
 ('Socios', 'Usted recibe su parte y su reporte.'),
]
def flujo():
    return '<ol class="flujo">' + ''.join(f'<li class="rv{" fin" if i == 4 else ""}"><span class="n">{i+1} · {t}</span><p>{d}</p></li>' for i, (t, d) in enumerate(FLUJO)) + '</ol>'

# ================= INICIO =================
page('index.html', 'Patreemonial Growth | Sea socio de vivienda en Dallas desde México',
'Patreemonial Growth permite a personas en México ser socias de desarrollos de vivienda en Dallas, con montos accesibles y acompañamiento humano en cada paso.', f'''
<section class="hero">
  <div class="wrap">
    <span class="label">Patreemonial Growth</span>
    <h1>Sea socio de vivienda en Dallas desde México.</h1>
    <p class="lead">Montos accesibles y acompañamiento humano en cada paso.</p>
    <div class="ctas"><a href="contacto.html" class="btn btn-primary">Agendar una llamada</a><a href="{WA_LINK}" target="_blank" rel="noopener" class="btn btn-outline">Escribir por WhatsApp</a></div>
  </div>
</section>

<section class="tight">
  <div class="wrap">
    <div class="split">
      <div>
        <span class="label rv">Una firma patrimonial cercana</span>
        <h2 class="rv">Raíces en México, crecimiento en Dallas.</h2>
        <p class="lead rv">Abrimos la inversión inmobiliaria en Dallas a quien no alcanza a comprar una propiedad completa: usted entra como socio, con montos menores, y lo acompañamos en cada paso.</p>
      </div>
      <div class="promesa rv">
        <span class="label">Nuestra promesa</span>
        <p class="big">Eres socio, no cliente.</p>
        <p>Usted participa como accionista y entiende cómo funciona desde adentro.</p>
      </div>
    </div>
  </div>
</section>

<section class="niebla">
  <div class="wrap">
    <span class="label rv">Tres ideas que nos guían</span>
    <h2 class="rv">Primero las raíces, después los frutos.</h2>
    <div class="ideas">
      <div class="idea rv"><h3>Raíces</h3><p>México, tierra firme, familia y herencia.</p></div>
      <div class="idea verde rv"><h3>Crecimiento</h3><p>Dallas, construcción y valor que se desarrolla con el tiempo.</p></div>
      <div class="idea rv"><h3>Sociedad</h3><p>El inversionista es accionista, no un número de cuenta.</p></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <span class="label rv">Cómo funciona</span>
    <h2 class="rv">De su aportación en México a una casa en Dallas, en cinco pasos.</h2>
    {flujo()}
    <p class="rv more"><a class="link" href="como-funciona.html">Ver cómo funciona ser socio</a></p>
  </div>
</section>

<section class="tight">
  <div class="wrap">
    <div class="explore">
      <a href="como-funciona.html" class="rv">{ico('casa')}<h3>Cómo funciona</h3><p>Qué significa ser socio y cómo se mueve su aportación.</p><span class="go">Conocer el modelo</span></a>
      <a href="acompanamiento.html" class="rv">{ico('reporte')}<h3>Acompañamiento</h3><p>Reportes en la fecha acordada y un asesor que le explica cada paso.</p><span class="go">Ver acompañamiento</span></a>
      <a href="nosotros.html" class="rv">{ico('socios')}<h3>Nosotros</h3><p>Una firma patrimonial cercana, con un árbol dentro del nombre.</p><span class="go">Conocernos</span></a>
    </div>
  </div>
</section>
{cta()}''')

# ================= CÓMO FUNCIONA =================
TERMINOS = [
 ('Empresa propia del proyecto', 'SPV'), ('Banco que presta', 'Lender'), ('Constructor', 'Builder'),
 ('Desembolso por avance de obra', 'Draw'), ('Capital aportado', 'Equity'), ('Análisis de viabilidad', 'Underwriting'),
 ('Orden de reparto', 'Waterfall'), ('Venta o salida', 'Exit'), ('Solicitud de aportación', 'Capital call'),
]
CLARO = [
 ('Los resultados dependen de cada proyecto y no están garantizados.', 'proteccion'),
 ('Su inversión está ligada a terrenos y viviendas reales en Dallas.', 'casa'),
 ('Nosotros nos encargamos del trámite y usted firma acompañado.', 'contrato'),
 ('Le explicamos qué documentos se necesitan; su asesor fiscal confirma su caso.', 'reporte'),
 ('Existe una política de recompra anual, con sus condiciones por escrito.', 'cita'),
 ('Cuando esté listo, le explicamos los siguientes pasos.', 'siguiente'),
]
page('como-funciona.html', 'Cómo funciona ser socio | Patreemonial Growth',
'Usted compra acciones de una empresa mexicana. Esa empresa compra terrenos en Dallas. Así funciona ser socio de Patreemonial Growth.', head('Cómo funciona', '¿Qué significa ser socio?',
'Usted compra acciones de una empresa mexicana. Esa empresa compra terrenos en Dallas.') + f'''
<section>
  <div class="wrap">
    <div class="split">
      <div>
        <span class="label rv">Raíces antes que frutos</span>
        <h2 class="rv">Primero proteger y estructurar, después crecer.</h2>
      </div>
      <div class="pt">
        <p class="lead rv">Las raíces son la estructura legal, la protección y el análisis previo; los frutos, el rendimiento. Usted participa como accionista y entiende cómo funciona desde adentro.</p>
      </div>
    </div>
  </div>
</section>

<section class="niebla">
  <div class="wrap">
    <span class="label rv">El flujo del dinero</span>
    <h2 class="rv">Cinco pasos, de México a Dallas y de regreso a usted.</h2>
    {flujo()}
    <p class="small rv nota">Esquema informativo. Los términos de cada proyecto se documentan por escrito.</p>
  </div>
</section>

<section>
  <div class="wrap">
    <span class="label rv">Hablamos con claridad</span>
    <h2 class="rv">Si una frase no se sostiene en el contrato, no la decimos.</h2>
    <div class="claro">
      {''.join(f'<div class="rv">{ico(i)}<p>{t}</p></div>' for t, i in CLARO)}
    </div>
  </div>
</section>

<section class="niebla">
  <div class="wrap">
    <div class="split">
      <div>
        <span class="label rv">Términos en español</span>
        <h2 class="rv">Sin siglas ni anglicismos sin explicar.</h2>
        <p class="lead rv">Estas son las palabras que usamos y su equivalente en inglés, por si las encuentra en algún documento.</p>
      </div>
      <dl class="terminos rv">
        {''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in TERMINOS)}
      </dl>
    </div>
  </div>
</section>
{ROMBO}
{cta('Cuando esté listo, le explicamos los siguientes pasos.')}''')

# ================= ACOMPAÑAMIENTO =================
page('acompanamiento.html', 'Acompañamiento a socios | Patreemonial Growth',
'Reportes en la fecha acordada, avisos antes de cualquier cambio y un asesor que le explica cada paso, por llamada, correo o WhatsApp.', head('Acompañamiento', 'Un asesor de confianza que le explica con paciencia.',
'Con gusto le explicamos cada paso, sin prisa. Trato de usted, español sencillo y una idea a la vez.') + f'''
<section>
  <div class="wrap">
    <div class="split">
      <div>
        <span class="label rv">Su reporte</span>
        <h2 class="rv">Le enviamos su reporte en la fecha acordada.</h2>
        <p class="lead rv">Y le avisamos antes si algo cambia. Cada reporte muestra, en una sola vista, cómo va el proyecto y cuál es su participación.</p>
      </div>
      <ul class="reporte rv">
        <li>{ico('casa')}<div><h3>Avance de obra</h3><p>Etapas del proyecto: compra del terreno, permisos y cimentación, estructura y techos, acabados y venta.</p></div></li>
        <li>{ico('socios')}<div><h3>Su participación</h3><p>Su aportación y sus acciones.</p></div></li>
        <li>{ico('reporte')}<div><h3>Valor del proyecto por trimestre</h3><p>Una gráfica sencilla para comparar cada trimestre.</p></div></li>
        <li>{ico('cita')}<div><h3>Próximo reporte</h3><p>Siempre con su fecha acordada.</p></div></li>
      </ul>
    </div>
  </div>
</section>

<section class="niebla">
  <div class="wrap">
    <span class="label rv">Como usted prefiera</span>
    <h2 class="rv">El mismo mensaje, por el canal que le acomode.</h2>
    <div class="canales">
      <div class="canal rv">
        <h3>Llamada, correo o reunión presencial</h3>
        <p>Un trato pausado, con ejemplos de terrenos y casas. Estados de cuenta y reportes de forma tradicional, sin exigirle apps ni contraseñas.</p>
        <div class="icos">{ico('llamada')}{ico('contrato')}{ico('ubicacion')}</div>
      </div>
      <div class="canal rv">
        <h3>WhatsApp y mensajes cortos</h3>
        <p>Directo y amable, siempre con el siguiente paso y su fecha. Audios de menos de un minuto y nada de llamadas sorpresa en horario laboral.</p>
        <div class="icos">{ico('mensaje')}{ico('cita')}{ico('siguiente')}</div>
      </div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <span class="label rv">Así le hablamos</span>
    <h2 class="rv">Cálidos, claros, puntuales y respetuosos.</h2>
    <div class="voz">
      <div class="rv"><h3>Cálida</h3><p>«Con gusto le explico cada paso, sin prisa.»</p></div>
      <div class="rv"><h3>Clara</h3><p>«Usted compra acciones de una empresa mexicana. Esa empresa compra terrenos en Dallas.»</p></div>
      <div class="rv"><h3>Puntual</h3><p>«Le enviamos su reporte en la fecha acordada y le avisamos antes si algo cambia.»</p></div>
      <div class="rv"><h3>Respetuosa</h3><p>«Tómese el tiempo que necesite. Aquí resolvemos sus dudas.»</p></div>
    </div>
  </div>
</section>
{cta()}''')

# ================= NOSOTROS =================
page('nosotros.html', 'Nosotros | Patreemonial Growth',
'Una firma patrimonial cercana: más parecida a un despacho de confianza que a una app financiera. Raíces en México, crecimiento en Dallas.', head('Nosotros', 'Una firma patrimonial cercana.',
'Más parecida a un despacho de confianza que a una app financiera. Confianza antes que prisa: sobria, tranquila, sin urgencia artificial.') + f'''
<section>
  <div class="wrap">
    <dl class="esencia">
      <div class="rv"><dt>Propósito</dt><dd>Abrir la inversión inmobiliaria en Dallas a quien no alcanza a comprar una propiedad completa.</dd></div>
      <div class="rv"><dt>Lo que nos distingue</dt><dd>Acceso al mercado de Dallas con montos menores y entrada como socio.</dd></div>
      <div class="rv"><dt>Nuestros valores</dt><dd>Transparencia, comunicación, experiencia y solidez.</dd></div>
      <div class="rv"><dt>Cómo trabajamos</dt><dd>De forma amigable, cálida y respetuosa; puntuales con reportes y entrega de utilidades.</dd></div>
    </dl>
  </div>
</section>

<section class="on-dark nombre">
  <div class="wrap">
    <span class="label rv">El nombre</span>
    <p class="wordmark rv" aria-label="Patreemonial">PA<b>TREE</b>MONIAL</p>
    <p class="lead rv">Dentro de «Patreemonial» aparece <em lang="en">tree</em>, árbol en inglés: las raíces que sostienen el crecimiento.</p>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="split">
      <div class="logo-fig rv"><img src="assets/logos/patreemonial-vertical-color.svg" alt="Logotipo de Patreemonial Growth: un árbol con el horizonte de Dallas entre el tronco y las ramas, y raíces profundas" width="440" height="468" loading="lazy"></div>
      <div>
        <span class="label rv">Un árbol que cuenta la historia</span>
        <h2 class="rv">Cada parte del logotipo tiene un significado.</h2>
        <ol class="partes">
          <li class="rv"><span class="n">1</span><div><h3>Copa y hojas</h3><p>El crecimiento.</p></div></li>
          <li class="rv"><span class="n">2</span><div><h3>Horizonte de Dallas</h3><p>La ciudad que crece entre el tronco y las ramas: el destino de la inversión.</p></div></li>
          <li class="rv"><span class="n">3</span><div><h3>Tronco</h3><p>La sociedad que une a los inversionistas con los proyectos.</p></div></li>
          <li class="rv"><span class="n">4</span><div><h3>Raíces</h3><p>México: tierra firme, familia y herencia.</p></div></li>
        </ol>
      </div>
    </div>
  </div>
</section>

<section class="niebla">
  <div class="wrap quote">
    {ROMBO}
    <p class="big rv">Lo que construye hoy, lo heredan los suyos.</p>
    <p class="small rv">Patreemonial Growth es la marca. Los proyectos en Dallas los ejecuta Patreemonial LLC.</p>
  </div>
</section>
{cta()}''')

# ================= CONTACTO =================
page('contacto.html', 'Contacto | Patreemonial Growth',
'Agende una llamada o escríbanos por WhatsApp. Con gusto le explicamos cada paso para ser socio de vivienda en Dallas desde México.', f'''
<section class="page-head contact-head">
  <div class="wrap">
    <div class="split">
      <div>
        <span class="label">Contacto</span>
        <h1>Cuando esté listo, le explicamos los siguientes pasos.</h1>
        <p class="lead">Tómese el tiempo que necesite. Déjenos sus datos y un asesor le escribe para acordar una llamada.</p>
        <div class="cinfo">
          <a href="{WA_LINK}" target="_blank" rel="noopener"><span>WhatsApp</span><b>{WA_NUM}</b></a>
          <div><span>Dónde estamos</span><b>México · Dallas, Texas</b></div>
        </div>
      </div>
      <form class="form" id="leadForm" novalidate>
        <p class="req-note"><abbr title="obligatorio">*</abbr> Campos obligatorios</p>
        <div class="field"><label for="nombre">Nombre <abbr title="obligatorio">*</abbr></label><input id="nombre" name="nombre" autocomplete="name" required><p class="msg">Escriba su nombre.</p></div>
        <div class="field"><label for="email">Correo electrónico <abbr title="obligatorio">*</abbr></label><input id="email" name="email" type="email" autocomplete="email" required><p class="msg">Escriba un correo válido.</p></div>
        <div class="field"><label for="whatsapp">WhatsApp <abbr title="obligatorio">*</abbr></label><input id="whatsapp" name="whatsapp" type="tel" autocomplete="tel" placeholder="+52 55 0000 0000" required><p class="msg">Escriba un número de 10 a 15 dígitos.</p></div>
        <div class="field"><label for="comentarios">Comentarios</label><textarea id="comentarios" name="comentarios" rows="3" maxlength="1500"></textarea></div>
        <div class="hp" aria-hidden="true"><label for="website">Sitio web</label><input id="website" name="website" tabindex="-1" autocomplete="off"></div>
        <div class="consents">
          <label class="consent"><input type="checkbox" id="aceptaPrivacidad" required><span>He leído el <a href="aviso-privacidad.html" target="_blank">aviso de privacidad</a> y autorizo a Patreemonial Growth a usar mis datos para contactarme y atender esta solicitud. <abbr title="obligatorio">*</abbr></span></label>
          <label class="consent"><input type="checkbox" id="aceptaMarketing"><span>Autorizo recibir publicidad, novedades e invitaciones de Patreemonial Growth y EXO GROUP por correo electrónico y WhatsApp.</span></label>
        </div>
        <div id="pg-turnstile" class="ts-box"></div>
        <button type="submit" class="btn btn-primary">Enviar</button>
        <p class="feedback" id="formFeedback" role="status" aria-live="polite"></p>
        <p class="fine">Este sitio está protegido por Cloudflare Turnstile. Sus datos se usan solo para atender su solicitud.</p>
      </form>
    </div>
  </div>
</section>
<script src="https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit" async defer></script>''')

# ================= AVISO DE PRIVACIDAD (en preparación) =================
page('aviso-privacidad.html', 'Aviso de privacidad | Patreemonial Growth', 'Aviso de privacidad de Patreemonial Growth.',
head('Legal', 'Aviso de privacidad', 'Estamos preparando el aviso de privacidad completo de Patreemonial Growth. Mientras tanto, si tiene dudas sobre el uso de sus datos, escríbanos por WhatsApp.') + f'''
<section>
  <div class="wrap legal-doc" id="cookies">
    <h2>Cookies y tecnologías similares</h2>
    <p>Usamos tecnologías necesarias para la seguridad del sitio y del formulario. Las herramientas de analítica y publicidad solo se activan con su autorización, que puede cambiar en cualquier momento.</p>
    <p><button type="button" class="btn btn-primary" data-cookie-settings>Configurar cookies</button></p>
  </div>
</section>''')

# ================= GRACIAS =================
page('gracias.html', 'Gracias | Patreemonial Growth', 'Recibimos su solicitud.', f'''
<section class="page-head solo">
  <div class="wrap narrow">
    <span class="label">Solicitud recibida</span>
    <h1>Gracias, recibimos sus datos.</h1>
    <p class="lead">Un asesor de Patreemonial Growth le escribirá por WhatsApp o correo electrónico para acordar una llamada. Tómese el tiempo que necesite.</p>
    {ROMBO}
    <div class="ctas"><a href="index.html" class="btn btn-primary">Volver al inicio</a><a href="como-funciona.html" class="btn btn-outline">Ver cómo funciona</a><a href="{WA_LINK}" target="_blank" rel="noopener" class="btn btn-outline">Escribir por WhatsApp</a></div>
  </div>
</section>''', noindex=True)

# ================= 404 =================
page('404.html', 'Página no encontrada | Patreemonial Growth', 'La página que busca no existe.', f'''
<section class="page-head solo">
  <div class="wrap narrow">
    <span class="label">Error 404</span>
    <h1>No encontramos esta página.</h1>
    <p class="lead">Es posible que la dirección haya cambiado. Le ayudamos a encontrar lo que busca.</p>
    <div class="ctas"><a href="/index.html" class="btn btn-primary">Volver al inicio</a><a href="/contacto.html" class="btn btn-outline">Contacto</a></div>
  </div>
</section>''', noindex=True, abs_paths=True)

# ================= SITEMAP =================
urls = ['index.html', 'como-funciona.html', 'acompanamiento.html', 'nosotros.html', 'contacto.html', 'aviso-privacidad.html']
open(ROOT + 'sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{url(u)}</loc></url>\n' for u in urls) + '</urlset>\n')
print('ok')
