# Genera las páginas de PaTREEmonial Growth con encabezado y pie comunes.
# Uso: python3 herramientas/generar_sitio.py  (desde la raíz del repositorio)
# Versiona CSS/JS por hash para que el navegador no muestre archivos viejos.
import hashlib, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
DOM = 'https://patreemonial.com'
def _v(f): return hashlib.md5(open(ROOT + f, 'rb').read()).hexdigest()[:8]

WA_NUM = '+52 477 157 9766'
WA_LINK = 'https://wa.me/524771579766?text=Hola%2C%20quiero%20informaci%C3%B3n%20de%20PaTREEmonial'
IG_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>'
FB_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H8v3h2.5V21h3z"/></svg>'
SOCIAL = ('<div class="social"><a href="https://www.instagram.com/patreemonial.growth" target="_blank" rel="noopener" aria-label="Instagram de PaTREEmonial">' + IG_SVG + '</a>'
          '<a href="https://www.facebook.com/Patreemonial" target="_blank" rel="noopener" aria-label="Facebook de PaTREEmonial">' + FB_SVG + '</a></div>')
WA_ICON = '<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="16" fill="#25D366"/><path fill="#fff" d="M16.02 6.5c-5.24 0-9.5 4.25-9.5 9.48 0 1.67.44 3.3 1.27 4.74L6.44 25.6l5.02-1.32a9.5 9.5 0 0 0 4.55 1.16h.01c5.23 0 9.49-4.25 9.49-9.48 0-2.53-.99-4.91-2.78-6.7a9.42 9.42 0 0 0-6.71-2.76zm0 17.33h-.01a7.88 7.88 0 0 1-4.01-1.1l-.29-.17-2.98.78.8-2.9-.19-.3a7.85 7.85 0 0 1-1.2-4.18c0-4.35 3.54-7.88 7.89-7.88 2.1 0 4.08.82 5.57 2.31a7.83 7.83 0 0 1 2.3 5.58c0 4.35-3.54 7.86-7.88 7.86zm4.32-5.89c-.24-.12-1.4-.69-1.62-.77-.22-.08-.37-.12-.53.12-.16.24-.61.77-.75.93-.14.16-.28.18-.51.06-.24-.12-1-.37-1.91-1.18-.7-.63-1.18-1.41-1.32-1.64-.14-.24-.01-.37.1-.49.11-.11.24-.28.36-.42.12-.14.16-.24.24-.4.08-.16.04-.3-.02-.42-.06-.12-.53-1.28-.73-1.75-.19-.46-.39-.4-.53-.4h-.45c-.16 0-.42.06-.63.3-.22.24-.83.81-.83 1.97 0 1.16.85 2.29.97 2.45.12.16 1.67 2.55 4.05 3.57.57.24 1.01.39 1.35.5.57.18 1.09.15 1.5.09.46-.07 1.4-.57 1.6-1.12.2-.55.2-1.03.14-1.12-.06-.1-.22-.16-.46-.28z"/></svg>'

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
 'aportacion': '<circle class="d" cx="12" cy="6.2" r="2.2"/><path class="d" d="M12 8.4v3"/><rect x="6.5" y="11.4" width="11" height="7.6" rx="1.2"/><path d="M10 15.2h4"/>',
 'sociedad': '<circle cx="9.3" cy="12" r="5"/><circle class="d" cx="14.7" cy="12" r="5"/>',
 'construccion': '<path d="M3.8 19.5h16.4M5.5 19.5v-6l4-3.4 4 3.4v6M16.5 19.5V5.5M14.5 5.5h4.5"/><path class="d" d="M18.5 5.5v3.2"/>',
 'recompra': '<path d="M18.6 9.2A7.2 7.2 0 1 0 19.2 13"/><path d="M19 4.6v4.6h-4.6"/><path class="d" d="m12 9.4 2.4 2.4-2.4 2.4-2.4-2.4z"/>',
 'info': '<circle cx="12" cy="12" r="8.2"/><path class="d" d="M12 11v5M12 8h.01"/>',
 'revision': '<path d="M15.5 9V5.3c0-.8-.7-1.5-1.5-1.5H6.5c-.8 0-1.5.7-1.5 1.5v13.4c0 .8.7 1.5 1.5 1.5h4M8 7.5h4.5M8 10.5h3"/><circle class="d" cx="15.5" cy="15" r="3.2"/><path class="d" d="m17.8 17.3 2.4 2.4"/>',
 'expediente': '<path d="M3.8 7V18c0 .8.7 1.5 1.5 1.5h13.4c.8 0 1.5-.7 1.5-1.5V9c0-.8-.7-1.5-1.5-1.5h-7L9.8 5.5H5.3c-.8 0-1.5.7-1.5 1.5zM13 12.3h4.2M13 15h4.2"/><circle class="d" cx="9" cy="12.3" r="1.5"/><path class="d" d="M6.6 16.2c.4-1.2 1.3-1.8 2.4-1.8s2 .6 2.4 1.8"/>',
 'mexdallas': '<circle cx="5.5" cy="17.5" r="1.6"/><path d="M7.1 17.5h1.5M10.4 17.5h1.5M13.7 17.5h1.3"/><path class="d" d="M18 18s-3.4-3-3.4-5.7a3.4 3.4 0 0 1 6.8 0C21.4 15 18 18 18 18z"/><circle class="d" cx="18" cy="12.3" r="1.1"/>',
 'reparto': '<circle cx="12" cy="5.5" r="2"/><path d="M12 7.5v4.5M12 12l-6 4.2M12 12v4.2M12 12l6 4.2"/><circle class="d" cx="6" cy="18" r="1.8"/><circle class="d" cx="12" cy="18" r="1.8"/><circle class="d" cx="18" cy="18" r="1.8"/>',
 'firma': '<path d="M4.5 19.5h7"/><path d="m14.8 4.8 3.4 3.4L9 17.4l-4.2.8.8-4.2z"/><circle class="d" cx="17.3" cy="16.5" r="2.4"/><circle class="d" cx="17.3" cy="16.5" r=".6"/>',
 'venta': '<path d="M5.5 20V4M5.5 5.5h12.5M16 5.5v2"/><rect x="11" y="7.5" width="9" height="7" rx="1"/><path class="d" d="m13.5 11 1.6 1.6 2.6-2.8"/>',
 'brote': '<path d="M12 20v-7.5M7 20h10"/><path class="d" d="M12 12.8c0-3.5 2.4-5.6 6-5.6 0 3.4-2.4 5.6-6 5.6zM12 14.5c0-2.6-1.9-4.3-4.8-4.3 0 2.6 1.9 4.3 4.8 4.3z"/>',
}
def ico(n, cls='ico'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{I[n]}</svg>'

ROMBO = '<div class="filete" aria-hidden="true"><span></span><i></i><span></span></div>'
NAV = [('index.html', 'Inicio'), ('metodo-tree.html', 'Método TREE®'), ('por-que-dallas.html', 'Por qué Dallas'), ('como-invertir.html', 'Cómo invertir'), ('proteccion.html', 'Protección'), ('nosotros.html', 'Nosotros')]
LEGAL = 'Documento informativo. No constituye una oferta pública de valores ni asesoría fiscal, legal o de inversión. Toda inversión inmobiliaria implica riesgos, incluida la pérdida parcial o total del capital. En caso de diferencia, prevalece lo establecido en el Memorándum de Inversión, los contratos y los estatutos aplicables.'

def url(f): return DOM + ('/' if f == 'index.html' else '/' + f.replace('.html', ''))

def page(fname, title, desc, body, noindex=False, abs_paths=False, home=False):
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
<meta property="og:site_name" content="PaTREEmonial Growth">
<meta property="og:url" content="{url(fname)}">
<meta property="og:image" content="{DOM}/assets/img/og-patreemonial.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="PaTREEmonial Growth">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0C2340">
<link rel="canonical" href="{url(fname)}">{chr(10) + '<meta name="robots" content="noindex,follow">' if noindex else ''}
<link rel="icon" type="image/png" href="{P}assets/favicon.png">
<link rel="apple-touch-icon" href="{P}assets/icono.png">
<link rel="preload" href="/assets/fonts/cardo-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/sourcesans3.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{P}assets/css/styles.css?v={_v('assets/css/styles.css')}">
</head>
<body{' class="home"' if home else ''}>
<a class="skip" href="#contenido">Saltar al contenido</a>
<header>
  <div class="wrap nav">
    <a class="brand" href="{P}index.html" aria-label="PaTREEmonial Growth, inicio"><img class="dark" src="{P}assets/logos/patreemonial-simbolo-color.svg" alt="PaTREEmonial Growth" width="54" height="61"><img class="light" src="{P}assets/logos/patreemonial-simbolo-blanco.svg" alt="PaTREEmonial Growth" width="54" height="61"></a>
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
      <div class="fbrand"><a href="{P}index.html" aria-label="PaTREEmonial Growth, ir al inicio"><img src="{P}assets/logos/patreemonial-vertical-blanco.svg" alt="PaTREEmonial Growth" width="220" height="234" loading="lazy"></a><p class="lema">Raíces firmes, patrimonio que crece.</p>{SOCIAL}</div>
      <div><h2 class="fh">Sitio</h2><ul>{''.join(f'<li><a href="{P}{h}">{t}</a></li>' for h, t in NAV[1:])}<li><a href="{P}contacto.html">Contacto</a></li></ul></div>
      <div><h2 class="fh">Contacto</h2><ul><li><a href="tel:+524771579766">Teléfono +52 477 157 9766</a></li><li><a href="{WA_LINK}" target="_blank" rel="noopener">WhatsApp {WA_NUM}</a></li><li>México · Dallas–Fort Worth, Texas</li><li><a href="https://www.instagram.com/patreemonial.growth" target="_blank" rel="noopener">Instagram</a></li><li><a href="https://www.facebook.com/Patreemonial" target="_blank" rel="noopener">Facebook</a></li></ul></div>
    </div>
    <div class="member"><span>Miembro de</span><a href="https://theexogroup.com" target="_blank" rel="noopener" aria-label="EXO GROUP"><img src="{P}assets/img/aliados/exogroup-blanco.png" alt="EXO GROUP" width="112" height="70" loading="lazy"></a></div>
    <div class="legalnote"><p>{LEGAL}</p><div><p>© <span id="yr">2026</span> PaTREEmonial Growth</p><div class="fbottom-links"><a href="{P}aviso-privacidad.html">Aviso de privacidad</a><button type="button" data-cookie-settings>Configurar cookies</button></div></div></div>
  </div>
</footer>
<a class="wa" href="{WA_LINK}" target="_blank" rel="noopener" aria-label="Escríbanos por WhatsApp al {WA_NUM}">{WA_ICON}</a>
<script src="{P}assets/js/main.js?v={_v('assets/js/main.js')}"></script>
<script src="{P}assets/js/cookies.js?v={_v('assets/js/cookies.js')}" defer></script>
</body>
</html>
'''
    open(ROOT + fname, 'w').write(html)

def head(label, h1, lead, extra='', photo=''):
    if photo:
        return f'<section class="page-head photo {photo}"><div class="bg" aria-hidden="true"></div><div class="wrap"><span class="label">{label}</span><h1>{h1}</h1><p class="lead">{lead}</p>{extra}</div></section>'
    return f'<section class="page-head"><div class="wrap"><span class="label">{label}</span><h1>{h1}</h1><p class="lead">{lead}</p>{extra}</div></section>'

def cta(t='Tómese el tiempo que necesite. Aquí resolvemos sus dudas.', l='Converse con nosotros por videollamada o en persona, como usted prefiera.'):
    return f'''<section class="on-dark cta"><div class="wrap"><h2 class="rv">{t}</h2><p class="lead rv">{l}</p><div class="ctas rv"><a href="contacto.html" class="btn btn-light">Agendar una llamada</a><a href="{WA_LINK}" target="_blank" rel="noopener" class="btn btn-ghost">Escribir por WhatsApp</a></div></div></section>'''

TEL = '+52 477 157 9766'
TEL_LINK = 'tel:+524771579766'
IG = 'https://www.instagram.com/patreemonial.growth'
FB = 'https://www.facebook.com/Patreemonial'

RECORRIDO = [
 ('aportacion', 'Usted', 'aporta su capital'),
 ('sociedad', 'SAPI mexicana o JV general', 'según dónde esté su dinero'),
 ('expediente', 'LLC en Texas', 'administra el capital'),
 ('construccion', 'Proyectos en DFW', 'compra, obra y venta'),
]
def recorrido():
    return '<ol class="recorrido">' + ''.join(f'<li class="rv{" fin" if i == 3 else ""}"><span class="dot">{ico(a)}</span><h3>{t}</h3><p>{d}</p></li>' for i, (a, t, d) in enumerate(RECORRIDO)) + '</ol>'

TREE = [
 ('T', 'Transparencia', 'Usted sabe en todo momento dónde está su capital. Cada mes recibe un informe de avance, capital ejercido, inventario y ventas, y cada año participa en una reunión de resultados.'),
 ('R', 'Respaldo', 'Su inversión tiene certeza jurídica. Desde México, usted es accionista de una SAPI mexicana y su aportación se formaliza ante notario. Desde Estados Unidos, su participación queda establecida en un contrato de JV con la LLC en Texas.'),
 ('E', 'Estructura', 'Las mismas reglas aplican a todos. Su capital pasa de la SAPI mexicana a la LLC en Texas y de ahí a los proyectos en DFW. La utilidad es proporcional a lo que usted aporta, en ciclos de 12 meses.'),
 ('E', 'Expansión', 'Su patrimonio crece en dólares, en uno de los mercados con mayor crecimiento de Estados Unidos. Cada año usted decide si mantiene, incrementa o retira su inversión.'),
]

# ================= INICIO =================
page('index.html', 'PaTREEmonial Growth | Raíces firmes, patrimonio que crece.',
'Inversión en proyectos residenciales en Dallas–Fort Worth, desde México o desde Estados Unidos, con el Método TREE®: transparencia, respaldo, estructura y expansión.', f'''
<section class="hero photo">
  <div class="bg" aria-hidden="true"></div>
  <div class="wrap">
    <span class="label">PaTREEmonial Growth</span>
    <h1>Raíces firmes, patrimonio que crece.</h1>
    <p class="lead">Inversión en proyectos residenciales en Dallas–Fort Worth, desde México o desde Estados Unidos.</p>
    <div class="ctas"><a href="contacto.html" class="btn btn-light">Agendar una llamada</a><a href="metodo-tree.html" class="btn btn-ghost">Conocer el Método TREE®</a></div>
  </div>
</section>

<section class="tight">
  <div class="wrap">
    <span class="label rv">PaTREEmonial en una página</span>
    <h2 class="rv">Usted invierte en vivienda en Dallas–Fort Worth sin armar por su cuenta la empresa, los aliados ni la estructura.</h2>
    <div class="cols3">
      <div class="col rv"><span class="n">Qué es</span><p>Una plataforma que dirige capital de México y Estados Unidos hacia proyectos de vivienda en DFW, a través de una SAPI mexicana y una LLC en Texas.</p></div>
      <div class="col rv"><span class="n">Para quién</span><p>Personas y empresas que quieren diversificar su patrimonio en dólares, pero no tienen el tiempo, los aliados o el capital para desarrollar solas.</p></div>
      <div class="col rv"><span class="n">Cómo funciona</span><p>Usted aporta su capital. La LLC lo destina a proyectos de vivienda, desde la compra hasta la venta, y usted recibe su utilidad en proporción al capital que aportó.</p></div>
    </div>
  </div>
</section>

<section class="niebla">
  <div class="wrap">
    <span class="label rv">El recorrido de su capital</span>
    <h2 class="rv">Su capital entra desde donde está, con las mismas reglas.</h2>
    {recorrido()}
    <div class="stats">
      <div class="stat rv"><b>12 meses</b><p>de plazo, con decisión en cada aniversario.</p></div>
      <div class="stat rv"><b>Cada mes</b><p>un informe de avance, más una reunión anual.</p></div>
      <div class="stat rv"><b>2 rutas</b><p>de entrada: desde México o desde Estados Unidos.</p></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="split">
      <div>
        <span class="label rv">Nuestra metodología</span>
        <h2 class="rv">Método TREE®</h2>
        <p class="lead rv">Antes de hablar de rendimiento, cuatro principios ordenan cómo se cuida su capital.</p>
        <p class="rv more"><a class="link" href="metodo-tree.html">Conocer el método</a></p>
      </div>
      <ul class="tree-mini">
        {''.join(f'<li class="rv{" verde" if i == 3 else ""}"><b>{l}</b><span>{t}</span></li>' for i, (l, t, _) in enumerate(TREE))}
      </ul>
    </div>
  </div>
</section>

<section class="tight">
  <div class="wrap">
    <div class="explore">
      <a href="por-que-dallas.html" class="rv">{ico('ubicacion')}<h3>Por qué Dallas</h3><p>Un mercado que crece y exige disciplina.</p><span class="go">Ver el mercado</span></a>
      <a href="como-invertir.html" class="rv">{ico('firma')}<h3>Cómo invertir</h3><p>Dos rutas de entrada y su camino, paso a paso.</p><span class="go">Ver las rutas</span></a>
      <a href="proteccion.html" class="rv">{ico('proteccion')}<h3>Protección</h3><p>Proteger antes de crecer: los riesgos y cómo los atendemos.</p><span class="go">Ver la protección</span></a>
    </div>
  </div>
</section>
{cta()}''', home=True)

# ================= MÉTODO TREE =================
page('metodo-tree.html', 'Método TREE® | PaTREEmonial Growth',
'Transparencia, Respaldo, Estructura y Expansión: los cuatro principios del Método TREE® que ordenan cómo se cuida su capital.', head('Nuestra metodología', 'Método TREE®',
'Antes de hablar de rendimiento, cuatro principios ordenan cómo se cuida su capital.') + f'''
<section>
  <div class="wrap">
    <div class="tree">
      {''.join(f'<article class="rv{" verde" if i == 3 else ""}"><span class="letra" aria-hidden="true">{l}</span><h2>{t}</h2><p>{d}</p></article>' for i, (l, t, d) in enumerate(TREE))}
    </div>
  </div>
</section>
<section class="on-dark banda">
  <div class="wrap">
    <p class="rv">Primero se protege y se ordena; después se crece.</p>
    <p class="big rv">Raíces antes que frutos.</p>
  </div>
</section>
<section>
  <div class="wrap">
    <span class="label rv">El recorrido de su capital</span>
    <h2 class="rv">Las mismas reglas, desde México o desde Estados Unidos.</h2>
    {recorrido()}
    <p class="rv more"><a class="link" href="como-invertir.html">Ver las dos rutas de entrada</a></p>
  </div>
</section>
{cta()}''')

# ================= POR QUÉ DALLAS =================
CONDADOS = [('Rockwall', 29.9), ('Collin', 28.7), ('Ellis', 28.5), ('Wise', 27.7), ('Johnson', 26.0), ('Parker', 23.9)]
PERFILES = [
 ('casa', 'El rentista', 'Desde México', 'Vive de sus rentas y sigue comprando preventas, aunque cada vez le rindan menos.', 'Cambiar el flujo mensual por un mejor rendimiento anual, en dólares y en un mercado de menor riesgo.'),
 ('socios', 'El ejecutivo', 'Desde México', 'Tiene un puesto alto y poco tiempo. Su patrimonio ha ganado plusvalía, pero esa plusvalía no le genera flujo mientras no venda.', 'Que su patrimonio trabaje sin descuidar su carrera, a través de una empresa que ya resolvió el camino.'),
 ('ubicacion', 'El empresario', 'Desde Estados Unidos', 'Ve crecer la ciudad todos los días, pero su negocio lo absorbe, y armar aliados financieros y de construcción le tomaría años.', 'Participar en proyectos de vivienda sin poner todo el capital ni construir la red desde cero.'),
]
page('por-que-dallas.html', 'Por qué Dallas–Fort Worth | PaTREEmonial Growth',
'DFW sigue sumando habitantes, hogares y empleo. Por eso, elegir bien dónde y qué construir importa más que nunca.', f'''
<section class="page-head photo dfw">
  <div class="bg" aria-hidden="true"></div>
  <div class="wrap">
    <div class="split head-split">
      <div>
        <span class="label">Por qué Dallas–Fort Worth</span>
        <h1>Un mercado que crece y exige disciplina.</h1>
        <p class="lead">DFW sigue sumando habitantes, hogares y empleo. Por eso, elegir bien dónde y qué construir importa más que nunca.</p>
      </div>
      <div class="cifra"><b>558</b><span>personas nuevas cada día</span><small>203,786 habitantes más en un año</small></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <span class="label rv">Más empleo, más hogares</span>
    <h2 class="rv">Lo que usted ve crecer en la calle, las cifras lo confirman.</h2>
    <div class="stats four">
      <div class="stat rv"><b>8.48 M</b><p>habitantes en el área metropolitana en 2025, frente a 7.25 M en 2016.</p></div>
      <div class="stat rv"><b>4.35 M</b><p>empleos, <em class="up">+23.6%</em> desde 2016.</p></div>
      <div class="stat rv"><b>3.01 M</b><p>hogares en 2024, <em class="up">+22.9%</em> desde 2016.</p></div>
      <div class="stat rv"><b>1 de 3</b><p>nuevos texanos llegó a DFW entre 2020 y 2025.</p></div>
    </div>
  </div>
</section>

<section class="niebla">
  <div class="wrap">
    <div class="split">
      <div class="rv">
        <h2 class="h3">Hacia dónde va</h2>
        <p class="small">Crecimiento de población por condado, 2020–2026</p>
        <ul class="barras">
          {''.join(f'<li><span>{c}</span><i><s style="width:{v/29.9*100:.1f}%"></s></i><b>{v:.1f}%</b></li>' for c, v in CONDADOS)}
        </ul>
      </div>
      <div class="rv balance">
        <h2 class="h3">Un mercado más balanceado</h2>
        <dl>
          <div><dt>Inventario de vivienda</dt><dd><span>2016: 1.8 meses</span><b>oct. 2026: 4.6 meses</b></dd></div>
          <div><dt>Precio mediano de venta</dt><dd><span>2016: US$232K</span><b>oct. 2026: US$379K</b></dd></div>
        </dl>
        <p>Ya no basta con construir: hay que validar la demanda, la competencia y el precio de venta de cada zona.</p>
      </div>
    </div>
    <p class="small fuentes rv">Fuentes: Census Bureau, NCTCOG, BLS, ACS, Texas REALTORS® (oct. 2026) y TRERC. La región prevé cerca de 10 millones de habitantes hacia 2035 (previsión de NCTCOG, con otra delimitación geográfica).</p>
  </div>
</section>

<section>
  <div class="wrap">
    <span class="label rv">La oportunidad</span>
    <h2 class="rv">Hay capital y hay interés. Falta la estructura.</h2>
    <p class="lead rv">Muchas personas quieren invertir en Estados Unidos. Lo que les falta no es dinero, sino el conocimiento, el tiempo y los aliados para hacerlo con orden.</p>
    <div class="dominar rv"><span class="small">Invertir en vivienda en Texas exige dominar</span><ul><li>Terrenos</li><li>Permisos</li><li>Constructores</li><li>Bancos que prestan</li><li>Mercado de venta</li></ul><span class="small">Sin ese conocimiento, quien invierte asume riesgos que no alcanza a ver.</span></div>
    <div class="perfiles">
      {''.join(f'<article class="rv"><div class="pf-h">{ico(i)}<div><h3>{t}</h3><span>{o}</span></div></div><p>{d}</p><div class="pf-b"><b>Busca</b><p>{b}</p></div></article>' for i, t, o, d, b in PERFILES)}
    </div>
  </div>
</section>
{ROMBO}
{cta('PaTREEmonial pone la estructura; usted decide cuánto sembrar.')}''')

# ================= CÓMO INVERTIR =================
RUTAS = [
 ('Quién puede entrar', 'Persona física o moral', 'Persona física o LLC'),
 ('Cómo participa', 'Accionista de una SAPI mexicana', 'Socio mediante un JV general con la LLC en Texas'),
 ('Formalización', 'Acciones ante notario', 'Contrato de JV'),
]
PASOS_MX = [('info', 'Conozca el proyecto', 'Presentación y Memorándum de Inversión.'), ('expediente', 'Valide sus datos', 'Identificación, origen de recursos y aviso de riesgos.'), ('contrato', 'Firme sus contratos', 'Suscripción de acciones y pacto de accionistas.'), ('firma', 'Aporte ante notario', 'Cheque de caja; único paso presencial.'), ('venta', 'Reciba sus acciones', 'Registro como accionista y constancia.')]
PASOS_US = [('info', 'Conozca el proyecto', 'Presentación y Memorándum de Inversión.'), ('expediente', 'Valide sus datos', 'Identificación y origen de recursos.'), ('contrato', 'Firme el JV', 'Contrato con la LLC en Texas.'), ('aportacion', 'Aporte su capital', 'Y reciba la constancia de su participación.')]
def pasos(lst):
    return '<ol class="pasos">' + ''.join(f'<li class="rv">{ico(i)}<h3><span>{n+1}.</span> {t}</h3><p>{d}</p></li>' for n, (i, t, d) in enumerate(lst)) + '</ol>'
SIGLAS = [('SAPI', 'Sociedad anónima promotora de inversión: la empresa mexicana de la que usted es accionista.'), ('JV', 'Joint venture o coinversión: el contrato con el que participa desde Estados Unidos.'), ('LLC', 'Limited liability company: la empresa en Texas que administra el capital.'), ('DFW', 'Dallas–Fort Worth, el área metropolitana donde están los proyectos.')]
page('como-invertir.html', 'Cómo invertir | PaTREEmonial Growth',
'Dos rutas de entrada, desde México o desde Estados Unidos, con las mismas reglas. Conozca su camino paso a paso y el ciclo de 12 meses.', head('Dos rutas de entrada', 'Su capital entra desde donde está.',
'Usted puede invertir desde México o desde Estados Unidos. En ambos casos aplican las mismas reglas.', photo='casa') + f'''
<section>
  <div class="wrap">
    <div class="rutas rv" role="table" aria-label="Comparación de las dos rutas de entrada">
      <div class="rh" role="row"><span role="columnheader"></span><div role="columnheader"><small>Si su dinero está en México</small><h2><img class="bandera" src="assets/img/banderas/mx.svg" alt="" width="40" height="30">Ruta México</h2></div><div role="columnheader"><small>Si su dinero está en Estados Unidos</small><h2><img class="bandera" src="assets/img/banderas/us.svg" alt="" width="40" height="30">Ruta Estados Unidos</h2></div></div>
      {''.join(f'<div class="rr" role="row"><b role="rowheader">{a}</b><span role="cell">{b}</span><span role="cell">{c}</span></div>' for a, b, c in RUTAS)}
    </div>
    <div class="igual rv">
      <h2 class="h3">Igual en ambas rutas</h2>
      <div>
        <p>{ico('construccion')}<span><b>Su capital trabaja en</b>El portafolio de proyectos residenciales en DFW.</span></p>
        <p>{ico('reparto')}<span><b>Reparto</b>Proporcional al capital aportado.</span></p>
        <p>{ico('cita')}<span><b>Plazo</b>12 meses, con decisión anual.</span></p>
        <p>{ico('reporte')}<span><b>Información</b>Informe mensual y reunión anual (asamblea en la ruta México).</span></p>
      </div>
    </div>
    <p class="small rv nota">El tratamiento fiscal depende de su situación particular; le recomendamos confirmarlo con su asesor fiscal.</p>
  </div>
</section>

<section class="niebla">
  <div class="wrap">
    <span class="label rv">Su camino y sus frutos</span>
    <h2 class="rv">Su camino, paso a paso.</h2>
    <p class="lead rv">Invertir sigue un proceso formal y un ciclo anual que usted conoce desde el primer día.</p>
    <h3 class="sub rv">Desde México</h3>
    {pasos(PASOS_MX)}
    <h3 class="sub rv">Desde Estados Unidos</h3>
    {pasos(PASOS_US)}
  </div>
</section>

<section>
  <div class="wrap">
    <div class="split">
      <div>
        <span class="label rv">El ciclo de 12 meses</span>
        <h2 class="rv">Cada año, usted decide qué hacer con sus frutos.</h2>
        <p class="lead rv">Su capital trabaja 12 meses sin retiros, contados desde el día de su aportación. Al cumplirse el año, usted decide:</p>
        <div class="decide">
          <div class="rv">{ico('venta')}<h3>Mantener</h3><p>Conserva su participación.</p></div>
          <div class="rv">{ico('aportacion')}<h3>Incrementar</h3><p>Aporta más capital.</p></div>
          <div class="rv">{ico('recompra')}<h3>Salir</h3><p>Pide la recompra, sujeta a recursos.</p></div>
        </div>
      </div>
      <div class="reparte rv">
        {ico('brote')}
        <h2 class="h3">Cómo se reparte la utilidad</h2>
        <p>Proporcional al capital que usted aporta, calculada sobre 12 meses.</p>
        <p class="small">Los resultados dependen de cada proyecto y no están garantizados. El resultado real puede ser mayor o menor, e incluso puede haber pérdida.</p>
      </div>
    </div>
  </div>
</section>

<section class="niebla">
  <div class="wrap">
    <div class="split">
      <div>
        <span class="label rv">Términos en español</span>
        <h2 class="rv">Sin siglas sin explicar.</h2>
        <p class="lead rv">Las siglas que encontrará en este sitio y en sus documentos.</p>
      </div>
      <dl class="terminos siglas rv">
        {''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in SIGLAS)}
      </dl>
    </div>
  </div>
</section>
{cta('Cuando esté listo, le explicamos los siguientes pasos.', 'Reciba el Memorándum de Inversión del proyecto vigente y analícelo con calma.')}''')

# ================= PROTECCIÓN =================
RIESGOS = [
 ('venta', 'Precio de venta menor', 'Comparables de mercado (CMA) conservadores y escenarios negativos antes de invertir.'),
 ('construccion', 'Sobrecostos', 'Presupuesto con contingencia y aprobación de cambios.'),
 ('cita', 'Retrasos en permisos, obra o venta', 'Revisión de permisos antes de comprar, calendario y seguimiento constante.'),
 ('ubicacion', 'Concentración', 'Portafolio con varios proyectos, no una sola casa.'),
 ('recompra', 'Liquidez', 'El plazo de 12 meses se explica desde el inicio. La salida se solicita en la ventana anual y depende de la disponibilidad de recursos.'),
 ('mexdallas', 'Tipo de cambio y fiscal', 'Revisión con asesores en México y Estados Unidos.'),
]
page('proteccion.html', 'Protección | PaTREEmonial Growth',
'Toda inversión inmobiliaria tiene riesgos. Los identificamos, los atendemos y se los comunicamos con la misma claridad que el rendimiento.', head('Protección', 'Proteger antes de crecer.',
'Toda inversión inmobiliaria tiene riesgos. Los identificamos, los atendemos y se los comunicamos con la misma claridad que el rendimiento.', photo='reportes') + f'''
<section>
  <div class="wrap">
    <div class="riesgos">
      {''.join(f'<div class="rv">{ico(i)}<div><h2 class="h3">{t}</h2><p>{d}</p></div></div>' for i, t, d in RIESGOS)}
    </div>
  </div>
</section>

<section class="niebla">
  <div class="wrap">
    <span class="label rv">Información constante</span>
    <h2 class="rv">Usted sabe en todo momento dónde está su capital.</h2>
    <ol class="meses rv" aria-label="Meses del ciclo">
      {''.join(f'<li{" class=\"fin\"" if m == 12 else ""}>{m}</li>' for m in range(1, 13))}
    </ol>
    <div class="meses-leyenda rv"><p><b>Cada mes:</b> avance de obra, capital ejercido, inventario y ventas.</p><p><b class="bt">Mes 12:</b> reunión de resultados y su decisión.</p></div>
  </div>
</section>

<section>
  <div class="wrap">
    <span class="label rv">Principios no negociables</span>
    <h2 class="rv">Lo que no cambia, sea cual sea el proyecto.</h2>
    <div class="principios">
      <div class="rv">{ico('proteccion')}<p>Nunca llamamos «garantizado» a un rendimiento que depende del proyecto.</p></div>
      <div class="rv">{ico('revision')}<p>No aprobamos un proyecto sin modelar escenarios negativos de precio y plazo.</p></div>
      <div class="rv">{ico('expediente')}<p>El capital se usa solo en los proyectos y se reporta con trazabilidad.</p></div>
    </div>
  </div>
</section>
{ROMBO}
{cta()}''')

# ================= NOSOTROS =================
page('nosotros.html', 'Nosotros | PaTREEmonial Growth',
'Una firma patrimonial cercana: más parecida a un despacho de confianza que a una app financiera. Raíces en México, crecimiento en Dallas.', head('Nosotros', 'Una firma patrimonial cercana.',
'Más parecida a un despacho de confianza que a una app financiera. Confianza antes que prisa: sobria, tranquila, sin urgencia artificial.') + f'''
<section>
  <div class="wrap">
    <dl class="esencia">
      <div class="rv"><dt>Promesa</dt><dd>Eres socio, no cliente. Usted participa como accionista y entiende cómo funciona desde adentro.</dd></div>
      <div class="rv"><dt>Propósito</dt><dd>Abrir la inversión inmobiliaria en Dallas a quien no alcanza a comprar una propiedad completa.</dd></div>
      <div class="rv"><dt>Nuestros valores</dt><dd>Transparencia, comunicación, experiencia y solidez.</dd></div>
      <div class="rv"><dt>Cómo trabajamos</dt><dd>De forma amigable, cálida y respetuosa; puntuales con reportes y entrega de utilidades.</dd></div>
    </dl>
  </div>
</section>

<section class="on-dark nombre">
  <div class="wrap">
    <span class="label rv">El nombre</span>
    <p class="wordmark rv" aria-label="PaTREEmonial">PA<b>TREE</b>MONIAL</p>
    <p class="lead rv">Dentro de «PaTREEmonial» aparece <em lang="en">tree</em>, árbol en inglés: las raíces que sostienen el crecimiento.</p>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="split">
      <div class="logo-fig rv"><img src="assets/logos/patreemonial-vertical-color.svg" alt="Logotipo de PaTREEmonial Growth: un árbol con el horizonte de Dallas entre el tronco y las ramas, y raíces profundas" width="440" height="468" loading="lazy"></div>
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

<section>
  <div class="wrap quote">
    {ROMBO}
    <p class="big rv">Un patrimonio no se mide por un solo año, sino por lo que deja a su familia.</p>
    <p class="small rv">PaTREEmonial Growth es la marca. Los proyectos en Dallas–Fort Worth los ejecuta PaTREEmonial LLC.</p>
  </div>
</section>
{cta()}''')

# ================= CONTACTO =================
page('contacto.html', 'Contacto | PaTREEmonial Growth',
'Converse con nosotros por videollamada o en persona. Reciba el Memorándum de Inversión del proyecto vigente y decida con información.', f'''
<section class="page-head contact-head">
  <div class="wrap">
    <div class="split">
      <div>
        <span class="label">Su siguiente paso</span>
        <h1>Cuando esté listo, le explicamos los siguientes pasos.</h1>
        <p class="lead">Tómese el tiempo que necesite. Déjenos sus datos y un asesor le escribe para acordar una conversación.</p>
        <ol class="siguiente">
          <li>{ico('llamada')}<div><h2 class="h3">Converse con nosotros</h2><p>Por videollamada o en persona, como usted prefiera.</p></div></li>
          <li>{ico('revision')}<div><h2 class="h3">Revise el proyecto</h2><p>Reciba el Memorándum de Inversión del proyecto vigente.</p></div></li>
          <li>{ico('siguiente')}<div><h2 class="h3">Decida con información</h2><p>Analícelo con calma y, si lo desea, con su asesor fiscal.</p></div></li>
        </ol>
        <div class="cinfo">
          <a href="{TEL_LINK}"><span>Teléfono</span><b>{TEL}</b></a>
          <a href="{WA_LINK}" target="_blank" rel="noopener"><span>WhatsApp</span><b>{WA_NUM}</b></a>
          <div><span>Redes</span>{SOCIAL}</div>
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
          <label class="consent"><input type="checkbox" id="aceptaPrivacidad" required><span>He leído el <a href="aviso-privacidad.html" target="_blank">aviso de privacidad</a> y autorizo a PaTREEmonial Growth a usar mis datos para contactarme y atender esta solicitud. <abbr title="obligatorio">*</abbr></span></label>
          <label class="consent"><input type="checkbox" id="aceptaMarketing"><span>Autorizo recibir publicidad, novedades e invitaciones de PaTREEmonial Growth y EXO GROUP por correo electrónico y WhatsApp.</span></label>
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
# Aviso de privacidad: se genera desde interno/AVISO-DE-PRIVACIDAD.md solo cuando ya no tiene datos pendientes [ ].
import re as _re, html as _html
def _inline(t):
    t = _html.escape(t, quote=False)
    t = _re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = _re.sub(r'\*(.+?)\*', r'<em>\1</em>', t)
    t = _re.sub(r'([\w.+-]+@[\w-]+\.[\w.]+)', r'<a href="mailto:\1">\1</a>', t)
    return t
def aviso_html(md):
    out, toc, lst, fecha = [], [], None, ''
    def close():
        nonlocal lst
        if lst: out.append(f'</{lst}>'); lst = None
    for l in md.split('\n'):
        s = l.strip()
        if not s or s.startswith('# ') or s.startswith('>'): close(); continue
        if s.startswith('Última actualización'): fecha = s; continue
        m = _re.match(r'^## (\d+)\. (.+)$', s)
        if m:
            close(); aid = 'cookies' if 'Cookies' in m.group(2) else f'sec-{m.group(1)}'
            toc.append((aid, m.group(1), m.group(2))); out.append(f'<h2 id="{aid}">{m.group(1)}. {_html.escape(m.group(2))}</h2>'); continue
        if s.startswith('### '): close(); out.append(f'<h3>{_inline(s[4:])}</h3>'); continue
        m = _re.match(r'^(-|\d+\.) (.+)$', s)
        if m:
            kind = 'ul' if m.group(1) == '-' else 'ol'
            if lst != kind: close(); out.append(f'<{kind}>'); lst = kind
            out.append(f'<li>{_inline(m.group(2))}</li>'); continue
        close(); out.append(f'<p>{_inline(s)}</p>')
    close()
    t = '<ul class="toc">' + ''.join(f'<li><a href="#{a}"><span>{n}</span>{_html.escape(x)}</a></li>' for a, n, x in toc) + '</ul>'
    return fecha, t, '\n'.join(out)

_md = open(ROOT + 'interno/AVISO-DE-PRIVACIDAD.md').read()
if '[' not in _md.split('\n', 4)[-1].replace('[ ]', ''):
    _fecha, _toc, _body = aviso_html(_md)
    page('aviso-privacidad.html', 'Aviso de privacidad | PaTREEmonial Growth', 'Aviso de privacidad integral de PaTREEmonial Growth: qué datos tratamos, para qué y cómo ejercer sus derechos.',
    head('Legal', 'Aviso de privacidad', 'Cómo tratamos y protegemos sus datos personales, y cómo puede ejercer sus derechos.') + f'''
<section>
  <div class="wrap legal-doc">
    <p class="meta">{_fecha}</p>
    {_toc}
    {_body}
    <p><button type="button" class="btn btn-primary" data-cookie-settings>Configurar cookies</button></p>
  </div>
</section>''')
else:
    page('aviso-privacidad.html', 'Aviso de privacidad | PaTREEmonial Growth', 'Aviso de privacidad de PaTREEmonial Growth.',
    head('Legal', 'Aviso de privacidad', 'Estamos preparando el aviso de privacidad completo de PaTREEmonial Growth. Mientras tanto, si tiene dudas sobre el uso de sus datos, escríbanos por WhatsApp.') + '''
    <section>
      <div class="wrap legal-doc" id="cookies">
        <h2>Cookies y tecnologías similares</h2>
        <p>Usamos tecnologías necesarias para la seguridad del sitio y del formulario. Las herramientas de analítica y publicidad solo se activan con su autorización, que puede cambiar en cualquier momento.</p>
        <p><button type="button" class="btn btn-primary" data-cookie-settings>Configurar cookies</button></p>
      </div>
    </section>''')

# ================= GRACIAS =================
page('gracias.html', 'Gracias | PaTREEmonial Growth', 'Recibimos su solicitud.', f'''
<section class="page-head solo">
  <div class="wrap narrow">
    <span class="label">Solicitud recibida</span>
    <h1>Gracias, recibimos sus datos.</h1>
    <p class="lead">Un asesor de PaTREEmonial Growth le escribirá por WhatsApp o correo electrónico para acordar una conversación. Tómese el tiempo que necesite.</p>
    {ROMBO}
    <div class="ctas"><a href="index.html" class="btn btn-primary">Volver al inicio</a><a href="metodo-tree.html" class="btn btn-outline">Conocer el Método TREE®</a><a href="{WA_LINK}" target="_blank" rel="noopener" class="btn btn-outline">Escribir por WhatsApp</a></div>
  </div>
</section>''', noindex=True)

# ================= 404 =================
page('404.html', 'Página no encontrada | PaTREEmonial Growth', 'La página que busca no existe.', '''
<section class="page-head solo">
  <div class="wrap narrow">
    <span class="label">Error 404</span>
    <h1>No encontramos esta página.</h1>
    <p class="lead">Es posible que la dirección haya cambiado. Le ayudamos a encontrar lo que busca.</p>
    <div class="ctas"><a href="/index.html" class="btn btn-primary">Volver al inicio</a><a href="/contacto.html" class="btn btn-outline">Contacto</a></div>
  </div>
</section>''', noindex=True, abs_paths=True)

urls = ['index.html', 'metodo-tree.html', 'por-que-dallas.html', 'como-invertir.html', 'proteccion.html', 'nosotros.html', 'contacto.html', 'aviso-privacidad.html']
open(ROOT + 'sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{url(u)}</loc></url>\n' for u in urls) + '</urlset>\n')
print('ok')
