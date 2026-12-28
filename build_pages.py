#!/usr/bin/env python3
"""Genera las páginas por búsqueda de estrena.kalagroup.com.mx a partir de index.html.
Uso: python3 build_pages.py   (después de cambiar index.html o los textos de abajo)
Cada página conserva el diseño, el formulario, la calculadora y las etiquetas de medición del index;
solo cambian el título, la descripción, el titular y una sección de texto propia."""
import html, json, re, datetime, pathlib

BASE = 'https://estrena.kalagroup.com.mx/'
ROOT = pathlib.Path(__file__).parent

OFI = [('Silla AC-30 GV', 'Respaldo de malla con cabecera', '$3,313 + IVA'),
       ('Silla directiva AC-10', 'Varios colores', '$6,946 + IVA'),
       ('Escritorio Hamilton', 'Tres medidas, de 120 a 180 cm', 'Desde $5,176 + IVA'),
       ('Estación Zadar', 'Para 2 o 4 personas, acabado roble', 'Desde $11,639 + IVA'),
       ('Estación Zoom', 'Cuatro puestos con mamparas y puertos para cables', '$23,880 + IVA'),
       ('Mesa de juntas Link', 'De 6 a 14 lugares, según la medida', 'Desde $22,049 + IVA')]

def tabla(rows):
    r = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows)
    return f'<table><thead><tr><th>Modelo</th><th>Detalle</th><th>Precio de lista</th></tr></thead><tbody>{r}</tbody></table>'

PAGES = [
 dict(slug='muebles-de-oficina', v='oficina', nav='Muebles de oficina',
  title='Muebles de oficina para empresas: fabricación e instalación en todo México | KALÁ',
  desc='Escritorios, estaciones de trabajo, sillas y mesas de juntas para empresas. Fabricamos en 20 días hábiles, enviamos gratis e instalamos en todo México. Cotiza por WhatsApp.',
  eb='Muebles de oficina para empresas', h='Muebles de oficina<br><b>para equipar a todo tu equipo.</b>',
  s='Escritorios, estaciones, sillas y salas de juntas en una sola propuesta. Fabricamos en 20 días hábiles, enviamos gratis e instalamos en todo México.',
  h2='Muebles de oficina por proyecto, no por pieza',
  body=['KALÁ equipa oficinas completas para empresas, despachos, corporativos y gobierno. Trabajamos por proyecto: nos dices cuántas personas son y qué espacios necesitas, y regresamos una propuesta con distribución, modelos, precio y fecha de entrega.',
        'Un solo equipo hace el levantamiento, el diseño, la fabricación y la instalación. Así no coordinas cinco proveedores ni cinco fechas distintas.'],
  h3a='Qué incluye una oficina KALÁ', lista=['Estaciones de trabajo para áreas abiertas, de 2 a más puestos', 'Escritorios ejecutivos y privados de dirección', 'Sillas operativas, ejecutivas y de visita', 'Mesas de juntas de 6 a 14 lugares', 'Recepción, archivo y guardado'],
  h3b='Precios de referencia', rows=OFI,
  cierre='Los precios son de lista, en pesos más IVA, con envío gratis a todo México. El precio final depende de las medidas y los acabados de tu proyecto.'),
 dict(slug='estaciones-de-trabajo', v='oficina', nav='Estaciones de trabajo',
  title='Estaciones de trabajo para oficina: 2, 4 o más puestos | KALÁ',
  desc='Estaciones de trabajo para oficinas abiertas, con mamparas y paso de cables. Desde $11,639 + IVA. Fabricación en 20 días hábiles e instalación en todo México.',
  eb='Estaciones de trabajo', h='Estaciones de trabajo<br><b>para que quepa todo tu equipo.</b>',
  s='Módulos de 2, 4 o más puestos, con mamparas y paso de cables. Mándanos tu plano o el número de personas y te regresamos la distribución con precio.',
  h2='Estaciones de trabajo para oficinas abiertas',
  body=['Una estación de trabajo bien distribuida mete más puestos en la misma oficina sin que la gente trabaje encimada. Por eso empezamos por tu plano: medimos el espacio y acomodamos los módulos según cuántas personas son y cómo trabajan.',
        'Fabricamos las estaciones a la medida de tu proyecto, con mamparas divisorias, puertos para cables y los acabados que elijas.'],
  h3a='Cómo se cotiza', lista=['Número de puestos que necesitas hoy y los que vas a sumar', 'Medidas del área o plano, aunque sea a mano', 'Si llevan mamparas, cajoneras o paso de cables', 'Ciudad de entrega e instalación'],
  h3b='Precios de referencia', rows=[OFI[3], OFI[4], OFI[0]],
  cierre='Precios de lista en pesos más IVA, con envío gratis. La Estación Zadar se arma para 2 o 4 personas; la Zoom trae cuatro puestos con mamparas.'),
 dict(slug='sillas-de-oficina', v='oficina', nav='Sillas de oficina',
  title='Sillas de oficina por volumen para empresas | KALÁ',
  desc='Sillas operativas, ejecutivas y directivas para empresas, cotizadas por volumen. Desde $3,313 + IVA, con garantía por escrito y envío gratis a todo México.',
  eb='Sillas de oficina para empresas', h='Sillas de oficina<br><b>para todo el equipo, en un solo pedido.</b>',
  s='Operativas, ejecutivas y directivas, cotizadas por volumen. Dinos cuántas necesitas y para qué puesto, y te mandamos opciones con precio.',
  h2='Sillas de oficina para equipos completos',
  body=['Una persona pasa cerca de 2,000 horas al año sentada en su silla de trabajo. Cuando renuevas las sillas de un área completa conviene elegir por tipo de puesto y no una por una.',
        'KALÁ surte sillas a empresas, despachos e instituciones. No vendemos piezas sueltas para casa: atendemos pedidos de oficina, por área o por sucursal.'],
  h3a='Cómo elegir', lista=['Operativas: malla, ajustes y uso de jornada completa', 'Ejecutivas y directivas: cabecera, mayor soporte y mejores acabados', 'De visita y sala de juntas: fijas o con ruedas, fáciles de mover', 'Malla o tapiz, según el clima y el uso'],
  h3b='Precios de referencia', rows=[OFI[0], OFI[1]],
  cierre='Precios de lista en pesos más IVA, con envío gratis a todo México y garantía por escrito.'),
 dict(slug='mesas-de-juntas', v='oficina', nav='Mesas de juntas',
  title='Mesas de juntas para oficina de 6 a 14 lugares | KALÁ',
  desc='Mesas de juntas para salas de 6 a 14 personas, con sillas a juego. Desde $22,049 + IVA. Fabricación en 20 días hábiles e instalación en todo México.',
  eb='Mesas y salas de juntas', h='Mesas de juntas<br><b>a la medida de tu sala.</b>',
  s='De 6 a 14 lugares, con sillas a juego. Comparte las medidas de tu sala y cuántas personas se reúnen, y te mandamos la propuesta.',
  h2='Mesas de juntas para oficinas y corporativos',
  body=['La medida de la mesa sale de dos datos: cuántas personas se sientan y cuánto mide la sala. Con eso definimos el largo, la forma y el espacio de paso alrededor.',
        'Fabricamos la mesa y surtimos las sillas en el mismo pedido, para que la sala quede completa en una sola instalación.'],
  h3a='Datos para cotizar', lista=['Número de lugares, de 6 a 14', 'Medidas de la sala', 'Si lleva paso de cables o conectividad al centro', 'Sillas para la sala y cuántas'],
  h3b='Precios de referencia', rows=[OFI[5], OFI[1]],
  cierre='Precios de lista en pesos más IVA, con envío gratis. El precio de la mesa cambia según la medida.'),
 dict(slug='mobiliario-escolar', v='escuelas', nav='Mobiliario escolar',
  title='Mobiliario escolar para colegios y universidades | KALÁ',
  desc='Mobiliario escolar para aulas, laboratorios y áreas comunes. Cotización por aula o por campus, fichas técnicas para licitación y entrega en todo México.',
  eb='Mobiliario escolar', h='Mobiliario escolar<br><b>por aula o por campus completo.</b>',
  s='Sillas con paleta, mesas y sillas para aulas y laboratorios. Envíanos tu matrícula por grupo y cotizamos sin que sobre ni falte.',
  h2='Mobiliario escolar para colegios, universidades y gobierno',
  body=['Equipamos aulas, laboratorios y salas de usos múltiples para escuelas privadas, universidades e instituciones públicas. Cotizamos por aula o por edificio, y armamos la propuesta por etapas cuando el proyecto lo pide.',
        'Para instituciones y distribuidores con licitación preparamos fichas técnicas y la documentación del expediente.'],
  h3a='Qué surtimos', lista=['Sillas con paleta y pupitres para aula', 'Sillas apilables y de uso rudo', 'Mesas para aula y laboratorio', 'Mobiliario para maestro y áreas administrativas'],
  h3b='Modelos', rows=[('Silla Kyos', 'Para aulas y salas de usos múltiples', 'Por proyecto'), ('Silla Blow', 'Con paleta giratoria, ligera y resistente', 'Por proyecto'), ('Mesa Quick', 'Para aulas y laboratorios', 'Por proyecto')],
  cierre='El mobiliario escolar se cotiza por proyecto, según modelo y cantidad. El envío es gratis a todo México.'),
 dict(slug='pupitres-escolares', v='escuelas', nav='Pupitres y sillas con paleta',
  title='Pupitres y sillas con paleta para escuelas, por volumen | KALÁ',
  desc='Pupitres y sillas con paleta para aulas, cotizados por volumen para colegios, universidades y distribuidores. Fichas técnicas y envío gratis a todo México.',
  eb='Pupitres y sillas con paleta', h='Pupitres y sillas con paleta<br><b>para llenar tus aulas.</b>',
  s='Cotizamos por número de alumnos. Dinos cuántos lugares, el nivel escolar y la ciudad, y te respondemos con modelo, precio y fecha.',
  h2='Pupitres escolares por volumen',
  body=['Un pedido de pupitres se define por tres datos: cuántos alumnos son, de qué nivel y cuántos salones. Con eso recomendamos el modelo y calculamos las piezas exactas, incluidas las de zurdo.',
        'Atendemos a colegios, universidades y a distribuidores que participan en licitaciones, con precio por volumen, logística e instalación.'],
  h3a='Datos para cotizar', lista=['Número de alumnos por salón y número de salones', 'Nivel escolar', 'Si necesitas paleta para zurdo y en qué proporción', 'Ciudad y fecha en que deben estar instalados'],
  h3b='Modelos', rows=[('Silla Blow', 'Con paleta giratoria, ligera y resistente', 'Por proyecto'), ('Silla Kyos', 'Para aulas y salas de usos múltiples', 'Por proyecto')],
  cierre='Los pupitres se cotizan por proyecto según modelo y cantidad, con envío gratis a todo México.'),
]

def sub1(pat, rep, s, flags=0):
    out, n = re.subn(pat, lambda m: rep, s, count=1, flags=flags)
    assert n == 1, pat
    return out

def build():
    src = (ROOT / 'index.html').read_text(encoding='utf-8')
    sol = '<div style="flex-basis:100%"><strong style="color:var(--ink)">Soluciones</strong><div class="sol">' + ''.join(
        f'<a href="/{p["slug"]}">{p["nav"]}</a>' for p in PAGES) + '</div></div>'
    marker = '<!--SOL-->'
    if marker not in src:
        src = src.replace('<footer><div class="wrap">', '<footer><div class="wrap">\n' + marker + sol + '<!--/SOL-->', 1)
    else:
        src = re.sub(r'<!--SOL-->.*?<!--/SOL-->', lambda m: marker + sol + '<!--/SOL-->', src, flags=re.S)
    (ROOT / 'index.html').write_text(src, encoding='utf-8')
    e = html.escape
    for p in PAGES:
        s = src
        url = BASE + p['slug']
        s = sub1(r'<title>.*?</title>', f'<title>{e(p["title"])}</title>', s)
        s = sub1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(p["desc"])}">', s)
        s = sub1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', s)
        s = sub1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e(p["title"])}">', s)
        s = sub1(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{e(p["desc"])}">', s)
        s = sub1(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', s)
        s = sub1(r'<p class="eyebrow" id="eyebrow">.*?</p>', f'<p class="eyebrow" id="eyebrow">{p["eb"]}</p>', s)
        s = sub1(r'<h1 id="h1">.*?</h1>', f'<h1 id="h1">{p["h"]}</h1>', s)
        s = sub1(r'<p class="sub" id="sub">.*?</p>', f'<p class="sub" id="sub">{p["s"]}</p>', s)
        otras = ''.join(f'<a href="/{o["slug"]}">{o["nav"]}</a>' for o in PAGES if o['slug'] != p['slug'])
        sec = ('<section class="blk" id="guia"><div class="wrap seo">'
               f'<h2>{p["h2"]}</h2>' + ''.join(f'<p>{t}</p>' for t in p['body']) +
               f'<h3>{p["h3a"]}</h3><ul>' + ''.join(f'<li>{t}</li>' for t in p['lista']) + '</ul>' +
               f'<h3>{p["h3b"]}</h3>' + tabla(p['rows']) + f'<p>{p["cierre"]}</p>' +
               '<h3>Cómo trabajamos</h3><p>Fabricamos en 20 días hábiles a partir de la confirmación del pedido, enviamos gratis a todo México e instalamos con nuestro equipo. La propuesta con distribución, precio y fecha no tiene costo.</p>'
               '<div class="btns" style="justify-content:flex-start;margin-top:24px"><a class="pill wa" href="#cotiza">Pedir mi propuesta</a></div>'
               f'<h3>También te puede servir</h3><div class="sol">{otras}</div>'
               '</div></section>\n')
        i = s.index('<details>'); j = s.rfind('<section', 0, i)
        s = s[:j] + sec + s[j:]
        pg = json.dumps({'v': p['v'], 'eb': p['eb'], 'h': p['h'], 's': p['s']}, ensure_ascii=False)
        k = s.rindex('<script>\n')
        s = s[:k] + f'<script>window.KALA_PAGE={pg};</script>\n' + s[k:]
        (ROOT / f'{p["slug"]}.html').write_text(s, encoding='utf-8')
    hoy = datetime.date.today().isoformat()
    urls = [BASE] + [BASE + p['slug'] for p in PAGES]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
        f'  <url><loc>{u}</loc><lastmod>{hoy}</lastmod></url>\n' for u in urls) + '</urlset>\n'
    (ROOT / 'sitemap.xml').write_text(sm, encoding='utf-8')
    print('ok', len(PAGES), 'páginas')

if __name__ == '__main__':
    build()
