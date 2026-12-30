#!/usr/bin/env python3
"""Genera index.html y las 6 landing pages de estrena.kalagroup.com.mx.
Uso: python3 build_pages.py   (después de cambiar los textos de abajo)
La lógica (folio, WhatsApp, formulario, cotizador, eventos) vive en kala.js.
Respaldo del sitio anterior: etiqueta git  respaldo-antes-cro-30dic."""
import html, json, datetime, pathlib

BASE = 'https://estrena.kalagroup.com.mx/'
ROOT = pathlib.Path(__file__).parent
VER = datetime.date.today().strftime('%Y%m%d')

SVG_WA = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.66 15L2 22l5.13-1.3A10 10 0 1 0 12 2Zm0 1.8a8.2 8.2 0 1 1-4.2 15.25l-.36-.21-2.9.74.77-2.82-.24-.38A8.2 8.2 0 0 1 12 3.8Zm-3.3 3.9c-.2 0-.5.07-.75.35-.26.28-.98.96-.98 2.34s1 2.72 1.15 2.9c.14.2 1.95 3.1 4.8 4.22 2.37.93 2.85.75 3.37.7.5-.05 1.65-.67 1.9-1.33.23-.65.23-1.2.16-1.32-.07-.12-.26-.2-.55-.33-.28-.14-1.65-.82-1.9-.9-.26-.1-.45-.15-.64.14-.19.28-.73.9-.9 1.1-.16.18-.33.2-.6.07-.3-.14-1.2-.44-2.3-1.4a8.500 8.500 0 0 1-1.580-1.980c-.170-.280-.020-.440.120-.580.130-.130.280-.330.420-.500.140-.160.190-.280.280-.470.100-.190.050-.350-.020-.500-.070-.140-.620-1.540-.870-2.100-.220-.500-.450-.510-.640-.520Z"/></svg>'

def wa(place, label='Cotizar por WhatsApp', msg=None, cls='btn wa'):
    m = f' data-msg="{html.escape(msg, quote=True)}"' if msg else ''
    return f'<a class="{cls}" data-wa="{place}"{m} href="https://wa.me/523346535807" rel="noopener">{SVG_WA}<span>{label}</span></a>'

BENEFITS = [('Fabricación en 20 días hábiles', 'Con fecha de entrega por escrito en tu propuesta.'),
            ('Envío e instalación sin costo', 'En todo México, con nuestro propio equipo.'),
            ('Garantía por escrito', 'Cada proyecto se entrega con su garantía documentada.'),
            ('Proyectos empresariales e institucionales', 'Facturamos y preparamos fichas técnicas y documentación.'),
            ('Condiciones por volumen', 'El precio mejora conforme crece el proyecto.'),
            ('Asesoría especializada', 'Un asesor lleva tu proyecto de principio a fin.'),
            ('Personalización de acabados', 'Colores, medidas y materiales según tu espacio.'),
            ('Equipamiento integral', 'Un solo proveedor para todo el mobiliario.')]

STEPS = [('01', 'Nos cuentas tu proyecto', 'Por WhatsApp o formulario: cuántas personas, qué espacios y en qué ciudad.'),
         ('02', 'Diseño y propuesta', 'Distribución, modelos, acabados, precio y fecha en un solo documento.'),
         ('03', 'Fabricación', 'En 20 días hábiles a partir de la confirmación del pedido.'),
         ('04', 'Envío e instalación', 'Entregamos e instalamos sin costo en todo México.')]

FAQ = [('¿En cuánto tiempo recibo mi mobiliario?', 'Fabricamos en 20 días hábiles a partir de la confirmación del pedido. La fecha de entrega queda por escrito en tu propuesta.'),
       ('¿La propuesta tiene costo?', 'No. Te enviamos distribución, modelos, acabados, precio y fecha sin costo ni compromiso.'),
       ('¿Atienden fuera de Jalisco?', 'Sí. El envío y la instalación no tienen costo en todo México.'),
       ('¿Qué garantía tiene el mobiliario?', 'Cada proyecto se entrega con garantía por escrito. Las condiciones vienen detalladas en tu propuesta.'),
       ('¿Puedo ver el mobiliario antes de decidir?', 'Sí. Te enviamos por WhatsApp fotos, medidas y la ficha de cada modelo, además del catálogo 2027.'),
       ('¿Facturan y atienden licitaciones?', 'Sí. Facturamos y preparamos fichas técnicas y documentación para empresas, instituciones educativas y gobierno.')]

G_OFI = [('g-oficina', 'Oficina abierta'), ('g-estaciones', 'Estaciones de trabajo'), ('g-juntas', 'Sala de juntas'),
         ('g-direccion', 'Escritorio de dirección'), ('g-colab', 'Sala de reuniones'), ('g-privado', 'Privado')]
G_EDU = [('g-aula', 'Aula equipada'), ('g-think', 'Silla con paleta'), ('g-colab', 'Sala de reuniones'),
         ('g-juntas2', 'Sala de maestros y juntas'), ('g-direccion', 'Dirección'), ('g-oficina', 'Áreas administrativas')]

QB_OFI = dict(unit='Personas', tipos=['Oficina nueva', 'Ampliación de oficina', 'Renovación de mobiliario', 'Corporativo o varias sedes'],
              cant=['1 a 5', '6 a 12', '15 a 30', '30 a 100', 'Más de 100'],
              prods=['Estaciones de trabajo', 'Escritorios', 'Sillas', 'Mesas de juntas', 'Recepción', 'Archivo y guardado'])
QB_EDU = dict(unit='Alumnos o piezas', tipos=['Aulas nuevas', 'Renovación de aulas', 'Institución completa', 'Universidad', 'Licitación o proyecto especial'],
              cant=['Menos de 50', '50 a 150', '150 a 500', '500 a 1,000', 'Más de 1,000'],
              prods=['Pupitres', 'Sillas con paleta', 'Mesas y sillas', 'Escritorio de maestro', 'Pizarrones', 'Mobiliario administrativo'])

PAGES = [
 dict(slug='index', code='GENERAL', tipo='Proyecto', label='Mobiliario para empresas e instituciones', hero='home', cat=('Catálogo Oficina 2027', 'KALA-Oficina-2027.pdf'), gal=G_OFI[:3] + G_EDU[:3], qb=QB_OFI,
  title='Mobiliario para oficinas e instituciones educativas | KALÁ Group',
  desc='Diseñamos, fabricamos e instalamos mobiliario para empresas e instituciones educativas. Fabricación en 20 días hábiles, envío e instalación sin costo en México.',
  eb='Mobiliario para empresas e instituciones', h='Equipamos el espacio donde trabaja y aprende tu equipo.',
  s='Diseñamos, fabricamos e instalamos mobiliario para oficinas, corporativos, escuelas y universidades. Cuéntanos tu proyecto y recibe una propuesta con distribución, modelos y fecha de entrega.',
  msg='Hola KALÁ, quiero cotizar un proyecto de mobiliario para mi empresa o institución.', msgG='Hola KALÁ, encontré su anuncio en Google y quiero cotizar un proyecto de mobiliario.',
  solT='Soluciones por tipo de proyecto',
  sols=[('Oficinas y corporativos', 'Estaciones, escritorios, sillas, salas de juntas y guardado en una sola propuesta.', 'quiero cotizar el equipamiento de una oficina.'),
        ('Escuelas y colegios', 'Aulas completas: pupitres, mesas, sillas y escritorio de maestro.', 'quiero cotizar mobiliario para una escuela.'),
        ('Universidades', 'Sillas con paleta y mobiliario por volumen para aulas y áreas comunes.', 'quiero cotizar mobiliario para una universidad.'),
        ('Licitaciones y proyectos especiales', 'Fichas técnicas, documentación y fabricación a la medida.', 'quiero cotizar una licitación o proyecto especial.')],
  seoH='Un solo proveedor para todo el proyecto',
  seo=['KALÁ Group trabaja por proyecto con empresas, despachos, corporativos, escuelas, universidades, arquitectos y constructoras. Un mismo equipo hace el diseño, la fabricación y la instalación.',
       'Cada propuesta incluye distribución, modelos, acabados, precio y fecha de entrega por escrito.']),
 dict(slug='muebles-de-oficina', code='OFICINA', tipo='Oficina', label='Muebles de oficina', hero='oficina', cat=('Catálogo Oficina 2027', 'KALA-Oficina-2027.pdf'), gal=G_OFI, qb=QB_OFI,
  title='Muebles de oficina para empresas: diseño, fabricación e instalación | KALÁ',
  desc='Equipamiento integral de oficinas para empresas: estaciones, escritorios, sillas, salas de juntas y guardado. Fabricación en 20 días hábiles, envío e instalación sin costo en México.',
  eb='Muebles de oficina para empresas', h='Tu próxima oficina comienza aquí.',
  s='Diseñamos, fabricamos e instalamos el mobiliario completo de tu oficina: estaciones, escritorios, sillas, salas de juntas y guardado, en una sola propuesta para tu empresa.',
  msg='Hola KALÁ, me interesa cotizar un proyecto de equipamiento para mi empresa.', msgG='Hola KALÁ, encontré su anuncio en Google y me interesa cotizar un proyecto de equipamiento para mi empresa.',
  solT='Soluciones según el tamaño de tu oficina',
  sols=[('Oficinas de 6 a 12 personas', 'Estaciones compactas, privado de dirección y una sala de juntas.', 'quiero cotizar una oficina de 6 a 12 personas.'),
        ('Oficinas de 15 a 30 personas', 'Área abierta con estaciones, privados, sala de juntas y recepción.', 'quiero cotizar una oficina de 15 a 30 personas.'),
        ('Oficinas de 30 a 100 personas', 'Distribución por áreas, varias salas, guardado y sillería completa.', 'quiero cotizar una oficina de 30 a 100 personas.'),
        ('Proyectos corporativos', 'Más de 100 personas, varios pisos o varias sedes con un mismo estándar.', 'quiero cotizar un proyecto corporativo de más de 100 personas.')],
  seoH='Muebles de oficina por proyecto, no por pieza',
  seo=['KALÁ equipa oficinas completas para empresas, despachos, corporativos y gobierno. Nos dices cuántas personas son y qué espacios necesitas, y regresamos una propuesta con distribución, modelos, acabados y fecha de entrega.',
       'Incluye estaciones de trabajo, escritorios ejecutivos, salas de juntas, almacenamiento y sillería. Un solo equipo diseña, fabrica e instala.']),
 dict(slug='estaciones-de-trabajo', code='ESTACIONES', tipo='Oficina', label='Estaciones de trabajo', hero='estaciones', cat=('Catálogo Oficina 2027', 'KALA-Oficina-2027.pdf'), gal=[G_OFI[1], G_OFI[0], G_OFI[4]], qb=QB_OFI,
  title='Estaciones de trabajo para oficina, a la medida de tu equipo | KALÁ',
  desc='Estaciones de trabajo para oficinas abiertas, con mamparas y paso de cables, a la medida de tu espacio. Fabricación en 20 días hábiles e instalación sin costo en México.',
  eb='Estaciones de trabajo', h='Diseñamos el espacio donde crece tu equipo.',
  s='Estaciones de trabajo para áreas abiertas, con mamparas, paso de cables y los acabados que elijas. Envíanos tu plano o el número de personas y te regresamos la distribución.',
  msg='Hola KALÁ, quiero cotizar estaciones de trabajo para mi equipo.', msgG='Hola KALÁ, encontré su anuncio en Google y quiero cotizar estaciones de trabajo para mi equipo.',
  solT='Estaciones según el tamaño de tu equipo',
  sols=[('Equipos de 6 a 12 personas', 'Módulos de 2 y 4 puestos que aprovechan cada metro.', 'quiero cotizar estaciones de trabajo para 6 a 12 personas.'),
        ('Equipos de 15 a 30 personas', 'Islas de trabajo con mamparas y guardado por puesto.', 'quiero cotizar estaciones de trabajo para 15 a 30 personas.'),
        ('Áreas de 30 a 100 personas', 'Distribución sobre plano para áreas operativas y administrativas.', 'quiero cotizar estaciones de trabajo para 30 a 100 personas.'),
        ('Pisos corporativos', 'Un mismo estándar para varios pisos o sedes, por etapas.', 'quiero cotizar estaciones de trabajo para un proyecto corporativo.')],
  seoH='Estaciones de trabajo para oficinas abiertas',
  seo=['Empezamos por tu plano: medimos el espacio y acomodamos los módulos según cuántas personas son y cómo trabajan.',
       'Fabricamos las estaciones a la medida del proyecto, con mamparas divisorias, puertos para cables y los acabados que elijas.']),
 dict(slug='sillas-de-oficina', code='SILLAS', tipo='Oficina', label='Sillas de oficina', hero='sillas', cat=('Catálogo Sillas 2027', 'KALA-Sillas-2027.pdf'), gal=[('g-silla', 'Silla ejecutiva'), G_OFI[0], G_OFI[2]], qb=dict(QB_OFI, unit='Sillas', cant=['Menos de 10', '10 a 30', '30 a 100', 'Más de 100'], tipos=['Equipo operativo', 'Áreas administrativas', 'Dirección', 'Sala de capacitación', 'Renovación corporativa'], prods=['Sillas operativas', 'Sillas ejecutivas', 'Sillas directivas', 'Sillas de visita', 'Sillas de capacitación']),
  title='Sillas de oficina por volumen para empresas | KALÁ',
  desc='Sillas operativas, ejecutivas y directivas para empresas, con condiciones por volumen y garantía por escrito. Envío sin costo a todo México.',
  eb='Sillas de oficina para empresas', h='Equipa a todo tu equipo con comodidad y diseño.',
  s='Sillas operativas, ejecutivas y directivas para empresas, con condiciones por volumen. Dinos cuántas necesitas y para qué puesto, y te enviamos opciones.',
  msg='Hola KALÁ, me interesa conocer sus opciones de sillas corporativas y condiciones por volumen para mi empresa.', msgG='Hola KALÁ, me interesa conocer sus opciones de sillas corporativas y condiciones por volumen para mi empresa.',
  solT='Sillas para cada área de tu empresa',
  sols=[('Equipos operativos', 'Sillas de uso continuo para jornadas completas.', 'quiero cotizar sillas para un equipo operativo.'),
        ('Áreas administrativas', 'Sillas ejecutivas con ajustes y respaldo de malla.', 'quiero cotizar sillas para áreas administrativas.'),
        ('Dirección', 'Sillas directivas para privados y salas de consejo.', 'quiero cotizar sillas de dirección.'),
        ('Salas de capacitación', 'Sillas de visita y capacitación, apilables o con paleta.', 'quiero cotizar sillas para una sala de capacitación.'),
        ('Renovaciones corporativas', 'Cambio completo de sillería con condiciones por volumen.', 'quiero cotizar la renovación de las sillas de mi empresa.')],
  seoH='Sillas de oficina para equipos completos',
  seo=['Cuando renuevas las sillas de un área completa conviene elegir por tipo de puesto y no una por una.',
       'KALÁ surte sillas a empresas, despachos e instituciones: atendemos pedidos por área o por proyecto, con garantía por escrito.']),
 dict(slug='mesas-de-juntas', code='JUNTAS', tipo='Oficina', label='Mesas y salas de juntas', hero='juntas', cat=('Catálogo Oficina 2027', 'KALA-Oficina-2027.pdf'), gal=[G_OFI[2], ('g-juntas2', 'Sala de juntas'), G_OFI[3]], qb=dict(QB_OFI, unit='Lugares en la sala', cant=['6 a 8', '10 a 14', 'Más de 14', 'Varias salas'], tipos=['Sala de juntas', 'Sala de consejo', 'Sala de capacitación', 'Varias salas'], prods=['Mesa de juntas', 'Sillas', 'Credenza', 'Pizarrón', 'Paso de cables y conectividad']),
  title='Mesas y salas de juntas para empresas | KALÁ',
  desc='Mesas de juntas de 6 a 14 lugares y salas completas para empresas, con acabados a elegir y paso de cables. Fabricación en 20 días hábiles e instalación sin costo en México.',
  eb='Mesas y salas de juntas', h='El espacio donde se toman las grandes decisiones.',
  s='Mesas de juntas de 6 a 14 lugares y salas completas para tu empresa, con los acabados de tu marca, paso de cables y sillería a juego.',
  msg='Hola KALÁ, quiero cotizar una sala de juntas para mi empresa y conocer sus opciones de diseño.', msgG='Hola KALÁ, quiero cotizar una sala de juntas para mi empresa y conocer sus opciones de diseño.',
  solT='Salas según tu forma de reunirte',
  sols=[('Salas de 6 a 8 lugares', 'Para juntas de equipo y videollamadas.', 'quiero cotizar una sala de juntas de 6 a 8 lugares.'),
        ('Salas de 10 a 14 lugares', 'Para consejo, clientes y presentaciones.', 'quiero cotizar una sala de juntas de 10 a 14 lugares.'),
        ('Salas de capacitación', 'Mesas y sillas para grupos, fáciles de reacomodar.', 'quiero cotizar una sala de capacitación.'),
        ('Varias salas', 'Un mismo diseño para todas las salas de tu oficina.', 'quiero cotizar varias salas de juntas.')],
  seoH='Salas de juntas a la medida de tu empresa',
  seo=['La mesa se define por el número de lugares y la medida de la sala. Con eso proponemos forma, medida, acabados y conectividad.',
       'Fabricamos la mesa y surtimos las sillas, la credenza y el resto de la sala para que todo combine.']),
 dict(slug='mobiliario-escolar', code='ESCUELAS', tipo='Escuela o universidad', label='Mobiliario escolar', hero='educacion', cat=('Catálogo Educación 2027', 'KALA-Educacion-2027.pdf'), gal=G_EDU, qb=QB_EDU,
  title='Mobiliario escolar para escuelas y universidades | KALÁ',
  desc='Equipamiento para instituciones educativas: pupitres, sillas con paleta, mesas y mobiliario administrativo. Fabricación en 20 días hábiles, envío e instalación sin costo en México.',
  eb='Mobiliario para instituciones educativas', h='Transformamos espacios en ambientes de aprendizaje.',
  s='Equipamos aulas, laboratorios y áreas administrativas de escuelas, colegios y universidades. Fabricamos por volumen y entregamos instalado en tu plantel.',
  msg='Hola KALÁ, quiero cotizar el equipamiento de nuestra institución educativa.', msgG='Hola KALÁ, encontré su anuncio en Google y quiero cotizar el equipamiento de nuestra institución educativa.',
  solT='Soluciones para tu institución',
  sols=[('Aulas de 25 alumnos', 'Pupitres o mesas y sillas, más escritorio de maestro.', 'quiero cotizar un aula de 25 alumnos.'),
        ('Aulas de 30 alumnos', 'El equipamiento completo del aula en un solo pedido.', 'quiero cotizar un aula de 30 alumnos.'),
        ('Aulas de 40 alumnos', 'Distribución pensada para aprovechar el espacio.', 'quiero cotizar un aula de 40 alumnos.'),
        ('Instituciones completas', 'Todas las aulas y áreas administrativas de tu plantel.', 'quiero cotizar el equipamiento completo de una institución.'),
        ('Universidades y volumen', 'Sillas con paleta y mobiliario por volumen.', 'quiero cotizar mobiliario por volumen para una universidad.'),
        ('Licitaciones y proyectos especiales', 'Fichas técnicas y documentación para tu proceso.', 'quiero cotizar una licitación o proyecto especial de mobiliario escolar.')],
  seoH='Mobiliario escolar por proyecto',
  seo=['KALÁ trabaja con escuelas, colegios, universidades y dependencias. Nos dices cuántas aulas y alumnos son, y regresamos una propuesta con modelos, acabados y fecha de entrega.',
       'Facturamos y preparamos fichas técnicas y documentación para compras institucionales y licitaciones.']),
 dict(slug='pupitres-escolares', code='PUPITRES', tipo='Escuela o universidad', label='Pupitres y sillas con paleta', hero='pupitres', cat=('Catálogo Educación 2027', 'KALA-Educacion-2027.pdf'), gal=[G_EDU[1], G_EDU[0], G_EDU[2]], qb=dict(QB_EDU, unit='Piezas'),
  title='Pupitres y sillas con paleta por volumen para instituciones | KALÁ',
  desc='Pupitres y sillas con paleta para escuelas y universidades, con condiciones por volumen y garantía por escrito. Fabricación en 20 días hábiles y envío sin costo a todo México.',
  eb='Pupitres y sillas con paleta', h='Equipamiento escolar para instituciones que piensan en grande.',
  s='Pupitres y sillas con paleta para escuelas, colegios y universidades, con condiciones por volumen. Dinos cuántas piezas necesitas y te enviamos una propuesta.',
  msg='Hola KALÁ, me interesa recibir una propuesta de pupitres y mobiliario escolar por volumen.', msgG='Hola KALÁ, me interesa recibir una propuesta de pupitres y mobiliario escolar por volumen.',
  solT='Pupitres según tu proyecto',
  sols=[('Aulas de 25 alumnos', 'Pupitres o sillas con paleta para un aula.', 'quiero cotizar pupitres para un aula de 25 alumnos.'),
        ('Aulas de 30 alumnos', 'El pedido completo de un aula, entregado e instalado.', 'quiero cotizar pupitres para un aula de 30 alumnos.'),
        ('Aulas de 40 alumnos', 'Modelos que aprovechan mejor el espacio.', 'quiero cotizar pupitres para un aula de 40 alumnos.'),
        ('Instituciones completas', 'Todas las aulas de tu plantel con un mismo modelo.', 'quiero cotizar pupitres para toda una institución.'),
        ('Universidades y volumen', 'Sillas con paleta por cientos o miles de piezas.', 'quiero cotizar sillas con paleta por volumen para una universidad.'),
        ('Licitaciones y proyectos especiales', 'Fichas técnicas y documentación para tu proceso.', 'quiero cotizar pupitres para una licitación.')],
  seoH='Pupitres por volumen para instituciones',
  seo=['Atendemos pedidos institucionales: escuelas, colegios, universidades, constructoras y gobierno.',
       'Cada propuesta incluye modelo, acabados, cantidad, precio por volumen y fecha de entrega por escrito.']),
]

CSS = (ROOT / 'kala.css').read_text(encoding='utf-8')
NAV = [('Oficinas', '/muebles-de-oficina'), ('Estaciones', '/estaciones-de-trabajo'), ('Sillas', '/sillas-de-oficina'), ('Juntas', '/mesas-de-juntas'), ('Educación', '/mobiliario-escolar'), ('Pupitres', '/pupitres-escolares')]
REDIR = '''<script>(function(){try{var q=new URLSearchParams(location.search),v=(q.get('v')||location.hash.replace('#','')).toLowerCase(),m={oficina:'/muebles-de-oficina',oficinas:'/muebles-de-oficina',escuelas:'/mobiliario-escolar',educacion:'/mobiliario-escolar',sillas:'/sillas-de-oficina'};if(m[v])location.replace(m[v]+location.search)}catch(e){}})()</script>\n'''
TAGS = '''<script async src="https://www.googletagmanager.com/gtag/js?id=AW-18646892480"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','AW-18646892480');</script>
<script>!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init','1217793287485665');fbq('track','PageView');</script>
<noscript><img height="1" width="1" style="display:none" alt="" src="https://www.facebook.com/tr?id=1217793287485665&ev=PageView&noscript=1"></noscript>
<script>window.KALA_LI_CONV=33333634;_linkedin_partner_id="10339394";window._linkedin_data_partner_ids=window._linkedin_data_partner_ids||[];window._linkedin_data_partner_ids.push(_linkedin_partner_id);</script>
<script>(function(l){if(!l){window.lintrk=function(a,b){window.lintrk.q.push([a,b])};window.lintrk.q=[]}var s=document.getElementsByTagName("script")[0];var b=document.createElement("script");b.type="text/javascript";b.async=true;b.src="https://snap.licdn.com/li.lms-analytics/insight.min.js";s.parentNode.insertBefore(b,s);})(window.lintrk);</script>
<noscript><img height="1" width="1" style="display:none" alt="" src="https://px.ads.linkedin.com/collect/?pid=10339394&fmt=gif"></noscript>'''

def opts(xs):
    return ''.join(f'<option>{x}</option>' for x in xs)

def page(p):
    e = html.escape
    url = BASE + ('' if p['slug'] == 'index' else p['slug'])
    hero = p['hero']
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'FurnitureStore', '@id': 'https://kalagroup.com.mx/#negocio', 'name': 'KALÁ Group', 'alternateName': 'Kalá', 'url': 'https://kalagroup.com.mx/',
         'image': f'{BASE}img/p/h-{hero}-1200.webp', 'logo': BASE + 'img/logo.png',
         'description': 'Diseño, fabricación e instalación de mobiliario para oficinas e instituciones educativas. Fabricación en 20 días hábiles, envío e instalación sin costo en México.',
         'telephone': '+52 33 4653 5807', 'email': 'alo@kalagroup.com.mx', 'currenciesAccepted': 'MXN',
         'address': {'@type': 'PostalAddress', 'streetAddress': 'Puerto Chamela 600A, Col. Miramar', 'addressLocality': 'Zapopan', 'addressRegion': 'Jalisco', 'postalCode': '45060', 'addressCountry': 'MX'},
         'areaServed': {'@type': 'Country', 'name': 'México'}, 'foundingDate': '2016', 'sameAs': ['https://kalagroup.com.mx/', 'https://www.instagram.com/kalaworkmx/']},
        {'@type': 'WebPage', '@id': url + '#pagina', 'url': url, 'name': p['title'], 'inLanguage': 'es-MX', 'about': {'@id': 'https://kalagroup.com.mx/#negocio'}},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}]}
    cfg = {k: p[k] for k in ('code', 'tipo', 'label', 'msg', 'msgG')}
    cfg['unit'] = p['qb']['unit']
    nav = ''.join(f'<a href="{h}"{" aria-current=page" if h == "/" + p["slug"] else ""}>{t}</a>' for t, h in NAV)
    sols = ''.join(f'<article class="sol" data-sol="{e(t)}"><h3>{t}</h3><p>{d}</p>{wa("solucion", "Cotizar este proyecto", m, "lnk")}</article>' for t, d, m in p['sols'])
    ben = ''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in BENEFITS)
    steps = ''.join(f'<li><em>{n}</em><b>{t}</b><span>{d}</span></li>' for n, t, d in STEPS)
    gal = ''.join(f'<figure><img src="/img/p/{f}.webp" alt="{e(c)} KALÁ" width="640" height="480" loading="lazy" decoding="async"><figcaption>{c}</figcaption></figure>' for f, c in p['gal'])
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
    qb = p['qb']
    checks = ''.join(f'<label class="ck"><input type="checkbox" name="qb_p" value="{e(x)}"><span>{x}</span></label>' for x in qb['prods'])
    return f'''<!doctype html>
<html lang="es-MX">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(p['title'])}</title>
<meta name="description" content="{e(p['desc'])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="es_MX"><meta property="og:site_name" content="KALÁ Group">
<meta property="og:title" content="{e(p['title'])}"><meta property="og:description" content="{e(p['desc'])}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}img/p/h-{hero}-1200.webp">
<meta name="theme-color" content="#111111">
<link rel="icon" href="/img/logo.png">
{REDIR if p['slug'] == 'index' else ''}<link rel="preload" as="image" href="/img/p/h-{hero}-640.webp" imagesrcset="/img/p/h-{hero}-640.webp 640w, /img/p/h-{hero}-1200.webp 1200w" imagesizes="(max-width:900px) 100vw, 50vw" fetchpriority="high">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet" media="print" onload="this.media='all'">
<noscript><link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet"></noscript>
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{TAGS}
</head>
<body>
<header class="nav"><div class="wrap">
<a href="/" aria-label="KALÁ Group, inicio"><img src="/img/p/logo.webp" alt="KALÁ" width="64" height="26"></a>
<nav aria-label="Soluciones">{nav}</nav>
{wa('nav', 'WhatsApp', None, 'navwa')}
</div></header>

<main>
<section class="hero"><div class="wrap">
<div class="htxt">
<p class="eb">{p['eb']}</p>
<h1>{p['h']}</h1>
<p class="lead">{p['s']}</p>
<div class="btns">{wa('hero')}<a class="btn ghost" href="#propuesta" data-go="propuesta">Solicitar propuesta</a></div>
<ul class="proof"><li>Fabricación en 20 días hábiles</li><li>Envío e instalación sin costo en México</li><li>Garantía por escrito</li></ul>
</div>
<div class="himg"><img src="/img/p/h-{hero}-640.webp" srcset="/img/p/h-{hero}-640.webp 640w, /img/p/h-{hero}-1200.webp 1200w" sizes="(max-width:900px) 100vw, 50vw" alt="{e(p['label'])} KALÁ" width="1200" height="900" fetchpriority="high" decoding="async"></div>
</div></section>

<section class="blk"><div class="wrap">
<h2>{p['solT']}</h2>
<div class="sols">{sols}</div>
</div></section>

<section class="blk gray"><div class="wrap">
<h2>Por qué KALÁ</h2>
<ul class="ben">{ben}</ul>
<div class="btns c">{wa('beneficios')}</div>
</div></section>

<section class="blk" id="cotizador"><div class="wrap narrow">
<h2>¿Qué espacio necesitas equipar?</h2>
<p class="sub">Arma tu solicitud en un minuto y envíala por WhatsApp. Sin precios automáticos: un asesor te responde con una propuesta real.</p>
<div class="card" id="qb">
<div class="g2">
<label>Tipo de proyecto<select id="qb_tipo">{opts(qb['tipos'])}</select></label>
<label>{qb['unit']}<select id="qb_cant">{opts(qb['cant'])}</select></label>
</div>
<fieldset><legend>Productos requeridos</legend><div class="cks">{checks}</div></fieldset>
<div class="g2">
<label>Ciudad de entrega<input id="qb_ciudad" autocomplete="address-level2" placeholder="Ej. Guadalajara"></label>
<label>Fecha aproximada de compra<select id="qb_fecha"><option>Este mes</option><option>En 1 a 3 meses</option><option>En más de 3 meses</option><option>Por definir</option></select></label>
</div>
<p class="err" id="qb_err" role="alert"></p>
<button class="btn dark" type="button" id="qb_go">Ver resumen</button>
<div class="res" id="qb_res" hidden><h3>Resumen de tu proyecto</h3><ul id="qb_list"></ul>{wa('cotizador', 'Enviar por WhatsApp').replace('<a ', '<a id="qb_wa" ')}</div>
</div>
</div></section>

<section class="blk gray"><div class="wrap">
<h2>Así trabajamos</h2>
<ol class="steps">{steps}</ol>
</div></section>

<section class="blk"><div class="wrap">
<h2>Espacios KALÁ</h2>
<div class="gal">{gal}</div>
<div class="btns c">{wa('galeria', 'Pedir fotos de proyectos', 'quiero ver fotos de proyectos instalados parecidos al mío.')}<a class="btn ghost" href="/catalogos/{p['cat'][1]}" target="_blank" rel="noopener">{p['cat'][0]} (PDF)</a></div>
</div></section>

<section class="blk gray" id="propuesta"><div class="wrap narrow">
<h2>Solicita tu propuesta</h2>
<p class="sub">Déjanos tus datos y un asesor te contacta por WhatsApp.</p>
<form class="card" id="f" novalidate>
<div class="fields">
<div class="g2">
<label>Nombre<input id="f_nombre" autocomplete="name" required></label>
<label>WhatsApp (10 dígitos)<input id="f_tel" type="tel" inputmode="numeric" autocomplete="tel-national" placeholder="33 1234 5678" required></label>
<label>Empresa o institución<input id="f_empresa" autocomplete="organization"></label>
<label>Ciudad<input id="f_ciudad" autocomplete="address-level2"></label>
</div>
<details class="more"><summary>Agregar detalles (opcional)</summary>
<div class="g2">
<label>Correo<input id="f_correo" type="email" autocomplete="email"></label>
<label>Número de personas o piezas<input id="f_cant" inputmode="numeric"></label>
<label>Fecha estimada<select id="f_fecha"><option value="">Sin definir</option><option>Este mes</option><option>En 1 a 3 meses</option><option>En más de 3 meses</option></select></label>
<label>Presupuesto aproximado<select id="f_presu"><option value="">Por definir</option><option>Menos de $50,000</option><option>$50,000 a $100,000</option><option>$100,000 a $250,000</option><option>$250,000 a $500,000</option><option>Más de $500,000</option></select></label>
</div></details>
<p class="err" id="f_err" role="alert"></p>
<button class="btn dark" id="f_btn" type="submit">Solicitar propuesta</button>
<p class="fail" id="f_fail" hidden>No pudimos confirmar el envío. Inténtalo de nuevo o escríbenos directo: {wa('form_error', 'Abrir WhatsApp', None, 'lnk').replace('<a ', '<a id="f_wa2" ')}</p>
<p class="fine">Usamos tus datos solo para atender tu solicitud. <a href="/aviso-de-privacidad">Aviso de privacidad</a>.</p>
</div>
<div class="ok" id="f_ok" hidden><h3>Recibimos tu solicitud.</h3><p>Un asesor te escribirá por WhatsApp. Si prefieres avanzar ahora, escríbenos tú:</p>{wa('form_ok', 'Continuar por WhatsApp').replace('<a ', '<a id="f_wa" ')}</div>
</form>
</div></section>

<section class="blk"><div class="wrap narrow">
<h2>Preguntas frecuentes</h2>
{faq}
<div class="btns">{wa('faq', 'Tengo otra pregunta', 'tengo una pregunta sobre un proyecto de mobiliario.')}</div>
</div></section>

<section class="blk seo"><div class="wrap narrow">
<h2>{p['seoH']}</h2>
{''.join(f'<p>{t}</p>' for t in p['seo'])}
</div></section>

<section class="final"><div class="wrap">
<h2>Proyectos 2027: empecemos por tu espacio.</h2>
<p>Cuéntanos qué necesitas y recibe una propuesta con distribución, modelos y fecha de entrega.</p>
<div class="btns c">{wa('final')}<a class="btn ghost inv" href="#propuesta" data-go="propuesta">Solicitar propuesta</a></div>
</div></section>
</main>

<footer><div class="wrap">
<div class="fl"><b>Soluciones</b>{''.join(f'<a href="{h}">{t}</a>' for t, h in NAV)}</div>
<div><b>KALÁ Group</b><br>Mobiliario para oficinas e instituciones educativas.<br>Puerto Chamela 600A, Col. Miramar, Zapopan, Jalisco, C.P. 45060<br><a href="https://kalagroup.com.mx/">kalagroup.com.mx</a></div>
<div><b>Contacto</b><br>{wa('footer', 'WhatsApp 33 4653 5807', None, 'plain')}<br><a id="mailLink" href="mailto:scarrillo@kalagroup.com.mx">scarrillo@kalagroup.com.mx</a><br><a href="/aviso-de-privacidad">Aviso de privacidad</a><br><small id="refFoot"></small></div>
</div></footer>

{wa('flotante', 'WhatsApp', None, 'float')}
<div class="mbar">{wa('barra_movil', 'WhatsApp', None, 'btn wa')}<a class="btn dark" href="#propuesta" data-go="propuesta">Propuesta</a></div>
<script>window.KALA={json.dumps(cfg, ensure_ascii=False)}</script>
<script src="/kala.js?v={VER}" defer></script>
</body>
</html>
'''

def main():
    today = datetime.date.today().isoformat()
    for p in PAGES:
        (ROOT / f"{p['slug']}.html").write_text(page(p), encoding='utf-8')
    urls = [BASE] + [BASE + p['slug'] for p in PAGES[1:]] + [BASE + 'aviso-de-privacidad']
    (ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls) + '</urlset>\n', encoding='utf-8')
    print('ok', len(PAGES), 'páginas')

if __name__ == '__main__':
    main()
