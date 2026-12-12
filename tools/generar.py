"""Genera las páginas de la web de Sibarys a partir de las partes en tools/partes.

Uso (desde la raíz del repo):  python3 tools/generar.py

Datos de contacto y redes: completar CONTACTO y REDES más abajo y volver a generar.
"""
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTES = os.path.join(RAIZ, "tools", "partes")

# --- Datos a completar cuando Sibarys los pase -------------------------------
CONTACTO = {
    # (texto, número para WhatsApp sin + ni espacios)
    "reservas": ("+595 982 896 000", "595982896000"),
    "cotizaciones": ("+595 981 338 700", "595981338700"),
    "correo": "comercial@sibarys.com.py",
    "mapa": "https://maps.app.goo.gl/ubNfsNxnJojWJMJY8",
    "direccion": "Av. Itá Yvaté 9699 entre Manuel R. Zavala y San Blas · Luque, Paraguay",
}
# (nombre, url) — los que estén vacíos no se muestran
REDES = [("Instagram", ""), ("Facebook", ""), ("LinkedIn", "")]
# -----------------------------------------------------------------------------


def parte(nombre):
    with open(os.path.join(PARTES, nombre + ".html"), encoding="utf-8") as f:
        return f.read()


FLECHA = '<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17L17 7M9 7h8v8"/></svg>'
WA = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.4 8.4 0 0 1-12.6 7.3L3 20.5l1.8-5.2A8.4 8.4 0 1 1 21 11.5z"/></svg>'


def icono(d, size=24):
    return f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'


ICONOS = {
    "fabrica": '<path d="M3 21V10l6 4V10l6 4V6l6 3v12z"/><path d="M7 17h2M13 17h2M17 17h2"/>',
    "avion": '<path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/>',
    "edificio": '<path d="M3 21h18"/><path d="M5 21V9l7-5 7 5v12"/><path d="M9 21v-6h6v6"/><path d="M9 11h.01M15 11h.01"/>',
    "hotel": '<path d="M2 20V8"/><path d="M2 16h20v4"/><path d="M22 16v-4a3 3 0 0 0-3-3h-8v7"/><circle cx="7" cy="12" r="2"/>',
    "eventos": '<rect x="3" y="4" width="18" height="17" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/><path d="m9 15 2 2 4-4"/>',
    "combustible": '<path d="M3 22V4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v18"/><path d="M3 22h12M7 7h4"/><path d="M15 12h2a2 2 0 0 1 2 2v3a2 2 0 0 0 4 0V9l-3-3"/>',
    "casa": '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/>',
    "parada": '<path d="M12 22s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 15.8 12 22 12 22z"/><circle cx="12" cy="10.5" r="2.5"/>',
    "ruta": '<circle cx="6" cy="19" r="3"/><circle cx="18" cy="5" r="3"/><path d="M9 19h8.5a3.5 3.5 0 0 0 0-7h-11a3.5 3.5 0 0 1 0-7H15"/>',
    "reloj": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "correo": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
}

NAV = [
    ("index.html", "Inicio"),
    ("servicios.html", "Servicios"),
    ("flota.html", "Flota"),
    ("nosotros.html", "Nosotros"),
    ("clientes.html", "Clientes"),
    ("contacto.html", "Contacto"),
]


def head(titulo, descripcion):
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{descripcion}">
<meta name="theme-color" content="#0E0D0C">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{descripcion}">
<meta property="og:image" content="img/og.jpg">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_PY">
<link rel="icon" type="image/png" href="img/favicon.png">
<link rel="preload" href="fonts/inter-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="styles.css">
<script src="app.js" defer></script>
</head>
<body>
'''


def nav(activo):
    links = "\n      ".join(
        f'<a href="{h}"{" class=\"activo\" aria-current=\"page\"" if h == activo else ""}>{t}</a>' for h, t in NAV
    )
    return f'''<div class="nav-wrap contenedor">
  <header class="nav">
    <a class="nav-logo" href="index.html"><img src="img/logo.png" alt="Sibarys Transporte Corporativo" width="48" height="42"></a>
    <button class="btn-menu" type="button" aria-label="Abrir menú" aria-expanded="false"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
    <nav class="nav-links" aria-label="Principal">
      {links}
      <a class="boton boton-oro" href="contacto.html">Cotizar {FLECHA}</a>
    </nav>
  </header>
</div>
'''


def pie():
    redes = [(n, u) for n, u in REDES if u]
    col_redes = (
        '<div><h3>Seguinos</h3><ul>'
        + "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{n}</a></li>' for n, u in redes)
        + "</ul></div>"
        if redes
        else ""
    )
    links = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    return f'''<footer class="pie">
  <div class="contenedor pie-grid">
    <div class="pie-marca">
      <img src="img/logo.png" alt="Sibarys Transporte Corporativo" width="64" height="56">
      <p>Transporte corporativo y ejecutivo desde Luque, Paraguay.</p>
      <p class="pie-horario">{icono(ICONOS["reloj"], 18)}Atención 24 horas, los 7 días</p>
    </div>
    <div><h3>Páginas</h3><ul>{links}</ul></div>
    <div><h3>Contacto</h3><ul>
      <li>Reservas y agendamientos:<br><a href="https://wa.me/{CONTACTO["reservas"][1]}" target="_blank" rel="noopener">{CONTACTO["reservas"][0]}</a></li>
      <li>Cotizaciones:<br><a href="https://wa.me/{CONTACTO["cotizaciones"][1]}" target="_blank" rel="noopener">{CONTACTO["cotizaciones"][0]}</a></li>
      <li><a href="mailto:{CONTACTO["correo"]}">{CONTACTO["correo"]}</a></li>
      <li><a href="{CONTACTO["mapa"]}" target="_blank" rel="noopener">{CONTACTO["direccion"]}</a></li>
    </ul></div>
    {col_redes}
  </div>
  <div class="contenedor pie-base">
    <span>© <span data-anio>2026</span> Sibarys S.A.</span>
    <span>Powered by Riccardo Clemotte</span>
  </div>
</footer>
<a class="wa-flotante" href="contacto.html" data-whatsapp="contacto.html" aria-label="Escribir por WhatsApp"><svg aria-hidden="true" width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.4 8.4 0 0 1-12.6 7.3L3 20.5l1.8-5.2A8.4 8.4 0 1 1 21 11.5z"/></svg></a>
</body>
</html>
'''


def titulo_pagina(a, b, texto):
    return f'''<section class="contenedor titulo-pagina">
  <h1>{a}<span class="oro">{b}</span></h1>
  <p>{texto}</p>
</section>
'''


def cta(titulo="¿Lo hablamos?", texto="Cuéntenos su operación y le armamos una propuesta a medida."):
    return f'''<section class="contacto">
  <div class="cta-caja">
    <div>
      <h2>{titulo}</h2>
      <p>{texto}</p>
    </div>
    <div class="acciones">
      <a class="boton boton-negro" href="contacto.html">Pedir cotización</a>
      <a class="boton boton-borde-negro" href="contacto.html" data-whatsapp="contacto.html">{WA}WhatsApp</a>
    </div>
  </div>
</section>
'''


def a_contacto(html):
    """Los enlaces a #contacto pasan a la página de contacto."""
    return html.replace('href="#contacto"', 'href="contacto.html"').replace(
        'data-whatsapp="#contacto"', 'data-whatsapp="contacto.html"'
    )


RUBROS = [
    ("fabrica", "Industrias y maquiladoras", "Transporte de personal por turnos, con recorridos fijos y paradas asignadas."),
    ("avion", "Aerolíneas y navieras", "Tripulaciones a aeropuertos y puertos, para conexiones y relevos."),
    ("edificio", "Embajadas y organismos", "Comitivas y delegaciones, con traslados seguros y discretos."),
    ("hotel", "Hoteles", "Traslados de huéspedes entre el hotel, el aeropuerto y donde lo necesiten."),
    ("eventos", "Agencias, congresos y eventos", "Grupos y eventos de cualquier tamaño, con la flota que haga falta."),
    ("combustible", "Emblemas de combustible", "Flete de combustible y alcohol en cisternas propias."),
]


def grilla_rubros():
    tarjetas = "".join(
        f'''
      <li class="rubro"><span class="rubro-icono">{icono(ICONOS[i], 26)}</span><h3>{t}</h3><p>{d}</p></li>'''
        for i, t, d in RUBROS
    )
    return f'<ul class="grilla-rubros">{tarjetas}\n    </ul>'


# =============================================================================
# Páginas
# =============================================================================

def pagina_inicio():
    bento = parte("bento")
    return (
        head(
            "Sibarys · Transporte corporativo en Paraguay",
            "Transporte corporativo y ejecutivo para empresas, aerolíneas, embajadas y hoteles. Coordinación y monitoreo 24/7 desde Luque, Paraguay.",
        )
        + nav("index.html")
        + "\n<main>\n"
        + a_contacto(parte("hero"))
        + "\n\n"
        + parte("cinta")
        + f'''

<section class="contenedor seccion" style="padding-top:80px">
  <div class="cabecera">
    <h2 class="titulo-seccion" style="max-width:820px">Seguridad, comodidad y puntualidad. <span class="gris-medio">Para que su empresa nunca se detenga.</span></h2>
    <a class="boton boton-borde" href="nosotros.html" style="min-height:48px;font-size:15px">Conocé Sibarys {FLECHA}</a>
  </div>
{bento}
</section>

<section class="contenedor seccion" style="padding-bottom:0">
  <div class="cabecera">
    <h2 class="titulo-seccion">Lo que hacemos</h2>
    <a class="boton boton-borde" href="servicios.html" style="min-height:48px;font-size:15px">Ver servicios {FLECHA}</a>
  </div>
{parte("servicios_cards")}
</section>

<div class="zona-clara">
{carrusel_flota('Nuestra flota<span style="color:#B08A35">.</span>', '<a href="flota.html">Ver toda la flota</a>')}

{parte("coordinacion")}

  <section class="contenedor seccion" style="padding-top:0;padding-bottom:90px">
    <div class="cabecera">
      <h2 class="titulo-seccion">Confían en nosotros</h2>
      <a class="boton boton-borde-negro" href="clientes.html" style="min-height:48px;font-size:15px">Ver clientes {FLECHA}</a>
    </div>
    {grilla_rubros()}
  </section>
</div>
</main>
'''
        + cta("¿Arrancamos?", "Cuéntenos qué necesita y le armamos una propuesta a medida.")
        + pie()
    )


def pagina_servicios():
    explorador = a_contacto(parte("explorador"))
    explorador = explorador.replace('"unidades": "Scania e Iveco con cisterna", "foto": "img/cisterna-iveco.jpg", "alt": "Camión Iveco con cisterna de alcohol"',
                                    '"unidades": "Camiones Scania con cisterna", "foto": "img/cisterna-scania.jpg", "alt": "Camión Scania con cisterna"')
    return (
        head(
            "Servicios · Sibarys Transporte Corporativo",
            "Transporte de personal, tripulaciones, embajadas y eventos, hoteles y flete de combustible en cisternas propias. Coordinación 24/7.",
        )
        + nav("servicios.html")
        + "\n<main>\n"
        + titulo_pagina("Servi", "cios", "Cinco formas de mover a su gente y su carga. Todas coordinadas en vivo, las 24 horas.")
        + "\n"
        + explorador
        + f'''

<div class="zona-clara" style="margin-top:0">
  <section class="contenedor seccion" style="padding-bottom:100px">
    <h2 class="titulo-seccion" style="margin-bottom:40px">Así trabajamos<span style="color:#B08A35">.</span></h2>
{parte("pasos")}
  </section>
</div>
</main>
'''
        + cta()
        + pie()
    )


CAPACIDADES = [
    ("fotos/hb20.jpg", "Hatchback", "Hyundai HB20 · Chevrolet Onix", 3),
    ("fotos/hb20s.jpg", "Sedán", "Hyundai HB20S · Chevrolet Onix Plus · Kia Soluto · Kia K3", 4),
    ("fotos/creta.jpg", "SUV", "Hyundai Creta · Nissan Kicks · Chevrolet Tracker · Toyota Corolla Cross", 4),
    ("fotos/toyota-hilux.jpg", "4x4", "Toyota Hilux · Toyota Fortuner · Chevrolet S10 · Chevrolet Trailblazer · Maxus T60", None),
    ("fotos/bmw-x1.jpg", "Alta gama", "Audi Q5 · BMW X1 · Mercedes-Benz C250", None),
    ("fotos/staria.jpg", "Van", "Hyundai Staria · Staria híbrida", 10),
    ("fotos/h350.jpg", "Minibús", "H350 (16) · Master (15) · Sprinter 414 (15) · Sprinter 514 (19)", 19),
    ("fotos/volare.jpg", "Bus", "Volare V8L (23) · Volare Fly10 (30) · Marcopolo G6/G7 o similar (44)", 44),
    ("fotos/scania-g420.jpg", "Camión cisterna", "Scania G420 · Scania R410 · Iveco Hi-Way 440", None),
]

# Carrusel de la flota: un vehículo por diapositiva (modelo como título, categoría abajo)
MODELOS = [
    ("hb20.jpg", "Hyundai HB20", "Hatchback", 3),
    ("chevrolet-onix.jpg", "Chevrolet Onix", "Hatchback", 3),
    ("hb20s.jpg", "Hyundai HB20S", "Sedán", 4),
    ("chevrolet-onix-plus.jpg", "Chevrolet Onix Plus", "Sedán", 4),
    ("kia-soluto.jpg", "Kia Soluto", "Sedán", 4),
    ("kia-k3.jpg", "Kia K3", "Sedán", 4),
    ("creta.jpg", "Hyundai Creta", "SUV", 4),
    ("kicks.jpg", "Nissan Kicks", "SUV", 4),
    ("chevrolet-tracker.jpg", "Chevrolet Tracker", "SUV", 4),
    ("toyota-corolla-cross.jpg", "Toyota Corolla Cross", "SUV", 4),
    ("toyota-hilux.jpg", "Toyota Hilux", "4x4", None),
    ("toyota-fortuner.jpg", "Toyota Fortuner", "4x4", None),
    ("chevrolet-s10.jpg", "Chevrolet S10", "4x4", None),
    ("chevrolet-trailblazer.jpg", "Chevrolet Trailblazer", "4x4", None),
    ("maxus-t60.jpg", "Maxus T60", "4x4", None),
    ("audi-q5.jpg", "Audi Q5", "Alta gama", None),
    ("bmw-x1.jpg", "BMW X1", "Alta gama", None),
    ("mercedes-c250.jpg", "Mercedes-Benz C250", "Alta gama", None),
    ("staria.jpg", "Hyundai Staria", "Van", 10),
    ("staria-hibrida.jpg", "Hyundai Staria híbrida", "Van", 10),
    ("h350.jpg", "Hyundai H350", "Minibús", 16),
    ("master.jpg", "Renault Master", "Minibús", 15),
    ("sprinter-414.jpg", "Mercedes-Benz Sprinter 414 CDI", "Minibús", 15),
    ("sprinter.jpg", "Mercedes-Benz Sprinter 514 CDI", "Minibús", 19),
    ("volare-v8l.jpg", "Agrale Volare V8L", "Bus", 23),
    ("volare-fly10.jpg", "Agrale Volare Fly10", "Bus", 30),
    ("marcopolo-g6.jpg", "Marcopolo G6, G7 o similar", "Bus", 44),
    ("scania-g420.jpg", "Scania G420", "Camión cisterna", None),
    ("scania-r410.jpg", "Scania R410", "Camión cisterna", None),
    ("iveco-hiway-440.jpg", "Iveco Hi-Way 440", "Camión cisterna", None),
]

ICONO_PASAJEROS = '<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="3.2"/><path d="M3.5 19c.8-3.2 3-5 5.5-5s4.7 1.8 5.5 5"/><circle cx="17" cy="9" r="2.4"/><path d="M15.5 14.2c2.3.1 4.2 1.7 5 4.8"/></svg>'


def carrusel_flota(titulo, enlace):
    categorias = []
    for _, _, c, _ in MODELOS:
        if c not in categorias:
            categorias.append(c)
    primera = {c: next(i for i, m in enumerate(MODELOS) if m[2] == c) for c in categorias}
    tabs = "".join(
        f'<button class="pestana" type="button" role="tab" data-ir="{primera[c]}" data-cat="{c}" aria-selected="{"true" if k == 0 else "false"}" aria-controls="flota-escena">{c}</button>'
        for k, c in enumerate(categorias)
    )
    slides = "".join(
        f'''
        <figure class="slide-flota{" activo" if i == 0 else ""}" data-cat="{c}" aria-hidden="{"false" if i == 0 else "true"}">
          <img src="img/flota/fotos/{f}" alt="{m}" width="1200" height="675" loading="{"eager" if i == 0 else "lazy"}">
          <figcaption><strong>{m}</strong> <span>{c}</span>{f'<small class="capacidad">{ICONO_PASAJEROS}<i>Hasta <b>{cap}</b> pasajeros</i></small>' if cap else ('<small class="capacidad"><i>De 25.000, 35.000, 37.000 y 40.000 litros</i></small>' if c == "Camión cisterna" else '')}</figcaption>
        </figure>'''
        for i, (f, m, c, cap) in enumerate(MODELOS)
    )
    flecha = lambda d, p: f'<button class="flecha-carrusel {d}" type="button" aria-label="Vehículo {p}"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="{"M15 6l-6 6 6 6" if d == "izq" else "M9 6l6 6-6 6"}"/></svg></button>'
    return f'''  <section class="contenedor seccion" id="flota">
    <div class="cabecera">
      <h2 class="titulo-seccion">{titulo}</h2>
      <div class="pestanas" role="tablist" aria-label="Categorías de vehículos">{tabs}</div>
    </div>
    <div class="carrusel-flota" data-carrusel aria-roledescription="carrusel" aria-label="Vehículos de la flota">
      <div class="escena-flota" id="flota-escena" aria-live="polite">{slides}
      </div>
      {flecha("izq", "anterior")}
      {flecha("der", "siguiente")}
      <p class="contador-carrusel"><span data-actual>1</span> / {len(MODELOS)}</p>
    </div>
    <p class="nota-flota">Imágenes de referencia. Capacidad máxima de pasajeros por vehículo. {enlace}</p>
  </section>'''


GALERIA = [
    ("linea-ejecutiva.jpg", "Línea ejecutiva: sedán, SUV y van", ""),
    ("minibuses.jpg", "Minibuses en nuestro tinglado", "object-position:center 65%"),
    ("vans.jpg", "Vans Hyundai Staria", ""),
    ("sedan-chofer.jpg", "Chofer de la línea ejecutiva", ""),
    ("cisterna-scania.jpg", "Camión cisterna", ""),
]


def pagina_flota():
    tarjetas = "".join(
        f'''
      <li class="tarjeta-capacidad">
        <img src="img/flota/{f}" alt="" loading="lazy">
        <h3>{n}</h3>
        <p>{m}</p>
        {f'<span class="cupo">Hasta <b>{c}</b> pasajeros</span>' if c else ('<span class="cupo">25.000 a 40.000 litros</span>' if n == "Camión cisterna" else ('<span class="cupo">Para ocasiones especiales</span>' if n == "Alta gama" else '<span class="cupo">Doble tracción</span>'))}
      </li>'''
        for f, n, m, c in CAPACIDADES
    )
    fotos = "".join(
        f'<figure class="foto-galeria"><img src="img/{f}" alt="{t}" loading="lazy" style="{e}"><figcaption>{t}</figcaption></figure>'
        for f, t, e in GALERIA
    )
    flota = carrusel_flota("Recorré la flota", '<a href="contacto.html">Cotizar un traslado</a>')
    return (
        head(
            "Flota · Sibarys Transporte Corporativo",
            "Hatchback, sedán, SUV, van, minibús, bus y camiones cisterna. Flota renovada en un 70% en 2025.",
        )
        + nav("flota.html")
        + "\n<main>\n"
        + titulo_pagina("Flo", "ta", "Del hatchback al bus, con la unidad justa para cada traslado. Flota renovada en un 70&nbsp;% en 2025.")
        + f'''
<div class="zona-clara" style="margin-top:0">
{flota}

  <section class="contenedor seccion">
    <h2 class="titulo-seccion" style="margin-bottom:32px">De un vistazo</h2>
    <ul class="grilla-capacidad">{tarjetas}
    </ul>
  </section>

  <section class="contenedor seccion" style="padding-bottom:100px">
    <h2 class="titulo-seccion" style="margin-bottom:32px">Nuestras unidades</h2>
    <div class="galeria">{fotos}</div>
  </section>
</div>
</main>
'''
        + cta("¿Qué vehículo necesita?", "Cuéntenos cuántos pasajeros viajan y le recomendamos la unidad justa.")
        + pie()
    )


def pagina_nosotros():
    bento = parte("bento").replace('<span class="chip">Nuestro equipo</span>', '<span class="chip">Equipo de coordinación y logística</span>').replace('alt="Equipo de Sibarys"', 'alt="Equipo de coordinación y logística de Sibarys"')
    instalaciones = "".join(
        f'<figure class="foto-galeria"><img src="img/{f}" alt="{t}" loading="lazy" style="{e}"><figcaption>{t}</figcaption></figure>'
        for f, t, e in [
            ("monitoreo.jpg", "Sala de coordinación y monitoreo", ""),
            ("minibuses.jpg", "Tinglado propio para la flota", "object-position:center 65%"),
            ("taller.jpg", "Taller de mantenimiento propio", "object-position:center 30%"),
            ("sede.jpg", "Sede en Luque", ""),
        ]
    )
    return (
        head(
            "Nosotros · Sibarys Transporte Corporativo",
            "En transporte corporativo desde 2008. Equipo de coordinación y logística, base operativa 24/7, tinglado y taller propios en Luque.",
        )
        + nav("nosotros.html")
        + "\n<main>\n"
        + titulo_pagina("Noso", "tros", "<span data-anios>18</span> años moviendo a las empresas de Paraguay, desde nuestra base en Luque.")
        + f'''
<section class="contenedor seccion" style="padding-top:0">
  <div class="historia">
    <h2 class="titulo-seccion">Seguridad, comodidad y lujo.</h2>
    <div>
      <p>Se denomina sibarita a una persona de gustos refinados, que aprecia la calidad, el confort y la excelencia. El término proviene de Síbaris (Sýbaris), antigua colonia griega situada en Calabria, al sur de Italia, reconocida por la prosperidad, la sofisticación y el refinado estilo de vida de sus habitantes.</p>
      <p>De esta manera, el origen del nombre se vincula naturalmente con los valores que busca transmitir SÍBARYS: calidad, confort, distinción y excelencia en el servicio.</p>
      <p>Sibarys nació en 2008 y es pionera en el rubro. En 2012 la marca dejó atrás la imagen de remís para presentarse como transporte ejecutivo y corporativo. Hoy trabajamos con flota renovada, base operativa las 24 horas, tinglado propio, taller de mantenimiento y lavadero exclusivo para nuestros móviles.</p>
    </div>
  </div>
{bento}
</section>

<div class="zona-clara">
{parte("coordinacion").replace('<h2 class="titulo-seccion">Cada viaje, en el radar.</h2>', '<h2 class="titulo-seccion">Equipo de coordinación y logística</h2>').replace('<p>Nuestro departamento de coordinación sigue', '<p>Es el corazón de Sibarys. Nuestro departamento de coordinación sigue')}

  <section class="contenedor seccion" style="padding-top:0;padding-bottom:100px">
    <h2 class="titulo-seccion" style="margin-bottom:32px">Nuestras instalaciones</h2>
    <div class="galeria">{instalaciones}</div>
  </section>
</div>
</main>
'''
        + cta()
        + pie()
    )


def pagina_clientes():
    modos = [
        ("parada", "Industrias", "Los buscamos en las paradas del recorrido, según su turno, y los llevamos a planta."),
        ("casa", "Tripulaciones", "Las buscamos en su casa y las llevamos al aeropuerto o al puerto."),
        ("ruta", "Diplomacia y eventos", "Los buscamos donde nos digan y los llevamos adonde quieran ir."),
        ("hotel", "Hoteles", "Buscamos a los huéspedes en el hotel y los llevamos adonde lo necesiten."),
    ]
    tarjetas = "".join(
        f'<li><span class="rubro-icono">{icono(ICONOS[i], 24)}</span><h3>{t}</h3><p>{d}</p></li>' for i, t, d in modos
    )
    return (
        head(
            "Clientes · Sibarys Transporte Corporativo",
            "Industrias, aerolíneas, navieras, embajadas, hoteles, agencias y emblemas de combustible confían en Sibarys.",
        )
        + nav("clientes.html")
        + "\n<main>\n"
        + titulo_pagina("Clien", "tes", "Empresas de distintos rubros confían en Sibarys para mover a su gente todos los días.")
        + f'''
<div class="zona-clara" style="margin-top:0">
  <section class="contenedor seccion" style="padding-top:90px">
    <h2 class="titulo-seccion" style="margin-bottom:32px">Rubros con los que trabajamos</h2>
    {grilla_rubros()}
  </section>

  <section class="contenedor seccion" style="padding-bottom:100px">
    <h2 class="titulo-seccion" style="margin-bottom:12px">Cada cliente, a su medida</h2>
    <p class="bajada">Cada tipo de cliente necesita algo distinto. Así lo resolvemos:</p>
    <ul class="grilla-modos">{tarjetas}</ul>
  </section>
</div>
</main>
'''
        + cta("¿Su empresa necesita transporte?", "Cuéntenos su operación y le armamos una propuesta a medida.")
        + pie()
    )


def pagina_contacto():
    datos = [
        (WA.replace('width="18" height="18"', 'width="24" height="24"'), "Reservas y agendamientos", f'<a href="https://wa.me/{CONTACTO["reservas"][1]}" target="_blank" rel="noopener">{CONTACTO["reservas"][0]}</a>'),
        (WA.replace('width="18" height="18"', 'width="24" height="24"'), "Cotizaciones", f'<a href="https://wa.me/{CONTACTO["cotizaciones"][1]}" target="_blank" rel="noopener">{CONTACTO["cotizaciones"][0]}</a>'),
        (icono(ICONOS["correo"]), "Correo", f'<a href="mailto:{CONTACTO["correo"]}">{CONTACTO["correo"]}</a>'),
        (icono(ICONOS["parada"]), "Dirección", f'<a href="{CONTACTO["mapa"]}" target="_blank" rel="noopener">{CONTACTO["direccion"]}</a>'),
        (icono(ICONOS["reloj"]), "Horario", "Las 24 horas, los 7 días"),
    ]
    tarjetas = "".join(f'<li><span class="rubro-icono">{i}</span><div><h3>{t}</h3><p>{v}</p></div></li>' for i, t, v in datos)
    return (
        head(
            "Contacto · Sibarys Transporte Corporativo",
            "Pida su cotización de transporte corporativo. Atención las 24 horas, los 7 días.",
        )
        + nav("contacto.html")
        + "\n<main>\n"
        + titulo_pagina("Conta", "cto", "Cuéntenos qué necesita y le armamos una propuesta a medida.")
        + f'''
<section class="contacto" id="contacto">
  <div class="contacto-caja">
    <div class="contacto-texto">
      <h2>¿Arrancamos?</h2>
      <p>Complete el formulario y le respondemos a la brevedad. Si prefiere, escríbanos directamente por WhatsApp.</p>
      <ul class="datos-contacto">{tarjetas}</ul>
    </div>
    {parte("formulario")}
  </div>
</section>
</main>
'''
        + pie()
    )


PAGINAS = {
    "index.html": pagina_inicio,
    "servicios.html": pagina_servicios,
    "flota.html": pagina_flota,
    "nosotros.html": pagina_nosotros,
    "clientes.html": pagina_clientes,
    "contacto.html": pagina_contacto,
}

SITIO = "https://www.sibarys.com.py"


def datos_empresa():
    """Datos estructurados (schema.org) para que Google muestre la ficha de la empresa."""
    import json
    d = {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "@id": SITIO + "/#empresa",
        "name": "Sibarys",
        "legalName": "Sibarys S.A.",
        "url": SITIO + "/",
        "logo": SITIO + "/img/logo.png",
        "image": SITIO + "/img/og.jpg",
        "description": "Transporte corporativo y ejecutivo para empresas, aerolíneas, embajadas y hoteles en Paraguay. Flete de combustible y alcohol en cisternas.",
        "foundingDate": "2008",
        "telephone": CONTACTO["reservas"][0],
        "email": CONTACTO["correo"],
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Av. Itá Yvaté 9699 entre Manuel R. Zavala y San Blas",
            "addressLocality": "Luque",
            "addressRegion": "Central",
            "addressCountry": "PY",
        },
        "hasMap": CONTACTO["mapa"],
        "areaServed": {"@type": "Country", "name": "Paraguay"},
        "openingHoursSpecification": {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
            "opens": "00:00",
            "closes": "23:59",
        },
        "contactPoint": [
            {"@type": "ContactPoint", "contactType": "reservations", "telephone": CONTACTO["reservas"][0], "availableLanguage": "es"},
            {"@type": "ContactPoint", "contactType": "sales", "telephone": CONTACTO["cotizaciones"][0], "email": CONTACTO["correo"], "availableLanguage": "es"},
        ],
    }
    redes = [u for u in (REDES.values() if isinstance(REDES, dict) else [r[1] for r in REDES]) if u]
    if redes:
        d["sameAs"] = redes
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>"


def con_dominio(html, nombre):
    """Direcciones completas para buscadores y vistas previas de WhatsApp."""
    url = SITIO + "/" + ("" if nombre == "index.html" else nombre)
    if nombre in ("index.html", "contacto.html"):
        html = html.replace("</head>", datos_empresa() + "\n</head>", 1)
    return html.replace(
        '<meta property="og:image" content="img/og.jpg">',
        f'<meta property="og:image" content="{SITIO}/img/og.jpg">\n<meta property="og:url" content="{url}">\n<link rel="canonical" href="{url}">',
    )


if __name__ == "__main__":
    for nombre, fn in PAGINAS.items():
        with open(os.path.join(RAIZ, nombre), "w", encoding="utf-8") as f:
            f.write(con_dominio(fn(), nombre))
        print("generada", nombre)
    with open(os.path.join(RAIZ, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for nombre in PAGINAS:
            f.write(f"  <url><loc>{SITIO}/{'' if nombre == 'index.html' else nombre}</loc></url>\n")
        f.write("</urlset>\n")
    with open(os.path.join(RAIZ, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {SITIO}/sitemap.xml\n")
