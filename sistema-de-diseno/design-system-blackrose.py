# Genera "Black Rose - Sistema de diseño.figcraft" en 3 páginas: 1 Portada, 2 Fundamentos + detalles de marca + componentes, 3 Aplicación (desktop y móvil).
# Uso: python3 design-system-blackrose.py [--forzar]   (necesita Pillow solo si cambias las imágenes)
import json, zipfile, math, os, sys, hashlib, subprocess, re, zlib, struct
os.chdir(os.path.dirname(os.path.abspath(__file__)))
exec(open('figcraft_base.py').read())
OUT = "Black Rose - Sistema de diseño.figcraft"
assert not os.path.exists(OUT) or '--forzar' in sys.argv, 'ya existe: puede tener ediciones a mano (usar --forzar)'

# ---------- tokens (colores medidos del logo)
def gradN(stops, x1=0.0, y1=0.0, x2=1.0, y2=1.0):
    return {"type": "gradient", "kind": "linear", "stops": [{"position": p, "color": (rgb(c[:7], int(c[7:9], 16) / 255) if len(c) == 9 else rgb(c))} for p, c in stops], "from": [x1, y1], "to": [x2, y2], "width": [1.0, 0.0] if x1 == x2 else [0.0, 1.0], "opacity": 1.0, "visible": True, "blend": "normal"}
NG = {'950': '#050506', '900': '#0B0B0C', '800': '#121214', '700': '#1A1A1D', '600': '#232327', '500': '#34343A', '400': '#55555C', '300': '#8A8A92'}
PL = {'50': '#F4F4F4', '100': '#E6E6E6', '200': '#D8D8D8', '300': '#BDBDBD', '400': '#A0A0A0', '500': '#7C7C7C'}
RS = {'100': '#F7CDD3', '200': '#F0B0BC', '300': '#E59CAA', '400': '#DA8C9C', '500': '#C97587', '600': '#A65A6C', '700': '#884858', '800': '#5E2B3A', '900': '#36161F'}
HUESO = '#F5F2F0'
BLANCO = '#FFFFFF'
NEGRO, ROSA, ROSA_L, ROSA_O, VINO = NG['900'], RS['400'], RS['100'], RS['600'], RS['800']
CST = {}
for grupo, ramp in (('Negro', NG), ('Plata', PL), ('Rosa', RS)):
    for k, h in ramp.items(): CST[h] = paint_style(f'{grupo}/{k}', solid(h))
CST[HUESO] = paint_style('Hueso', solid(HUESO)); CST[BLANCO] = paint_style('Blanco', solid(BLANCO))
def metal(x1=0.0, y1=0.0, x2=1.0, y2=1.0): return gradN(((0, RS['100']), (.45, RS['400']), (1, RS['600'])), x1, y1, x2, y2)
def plata(x1=0.0, y1=0.0, x2=1.0, y2=1.0): return gradN(((0, PL['50']), (.5, PL['300']), (1, PL['500'])), x1, y1, x2, y2)
def velo(x1=0.0, y1=0.0, x2=1.0, y2=1.0): return gradN(((0, NG['700']), (1, NG['950'])), x1, y1, x2, y2)
paint_style('Degradado/Metal rosa', metal()); paint_style('Degradado/Plata', plata()); paint_style('Degradado/Velo negro', velo())
# (tamaño, peso, interlineado, tracking %, familia)   Títulos en Cormorant Garamond (como BLACK ROSE), texto en Montserrat (parecida a la de BARBERSHOP)
TIPOS = {'Display': (96, 'Bold', 96, -1), 'H1': (64, 'Bold', 68, -1), 'H2': (44, 'Bold', 50, 0), 'H3': (30, 'Bold', 36, 0), 'H4': (20, 'Semi Bold', 28, 0), 'Cuerpo L': (18, 'Regular', 30, 0), 'Cuerpo': (16, 'Regular', 26, 0),
         'Pequeño': (13, 'Medium', 20, 0), 'Etiqueta': (12, 'Semi Bold', 16, 24), 'Botón': (14, 'Semi Bold', 20, 6),
         'Móvil/Display': (52, 'Bold', 52, -1), 'Móvil/H1': (40, 'Bold', 44, -1), 'Móvil/H2': (30, 'Bold', 34, 0), 'Móvil/Cuerpo': (15, 'Regular', 24, 0)}
SERIF.update('Texto/' + k for k in ('Display', 'H1', 'H2', 'H3', 'Móvil/Display', 'Móvil/H1', 'Móvil/H2'))
TS = {k: text_style('Texto/' + k, s, w, lh, ls) for k, (s, w, lh, ls) in TIPOS.items()}
SERIFK = {'Display', 'H1', 'H2', 'H3', 'Móvil/Display', 'Móvil/H1', 'Móvil/H2'}
KW = {'Black': .74, 'Extra Bold': .70, 'Bold': .68, 'Semi Bold': .63, 'Medium': .60, 'Regular': .58}

# ---------- primitivas
def T(p, s, x, y, k='Cuerpo', c=PL['200'], w=None, align=None, size=None, wt=None, ls=None, lh=None, stroke=None, serif=None):
    sz, weight, l_h, l_s = TIPOS[k]; custom = any(v is not None for v in (size, wt, ls, lh))
    es_serif = (k in SERIFK) if serif is None else serif
    sz = size or sz; weight = wt or weight; l_h = lh or (round(sz * 1.12) if size else l_h); l_s = l_s if ls is None else ls
    if es_serif: weight = {'Semi Bold': 'Bold', 'Extra Bold': 'Bold', 'Black': 'Bold'}.get(weight, weight)
    k_ancho = (.5 if es_serif else KW[weight])
    lines = s.split('\n')
    ancho = w or max(len(t) for t in lines) * sz * (k_ancho + l_s / 100) + 6
    n_l = sum(max(1, math.ceil(len(t) * sz * (k_ancho + l_s / 100) / ancho)) for t in lines) if w else len(lines)
    FAMOVR[0] = 'Cormorant Garamond' if es_serif else 'Montserrat'
    i, n = text(p, s, sz, weight, c, None if custom else TS[k], l_h, l_s, w, x=x, y=y, fstyle=CST.get(c))
    n['width'] = float(ancho); n['height'] = float(n_l * l_h)
    if align: n['align_h'] = align
    if stroke: n['strokes'] = [solid(stroke[0])]; n['stroke'] = dict(STROKE0, weight=float(stroke[1]), align='outside', join='round')
    return i
def R(p, x, y, w, h, fill=None, r=0, g=None, stroke=None, sw=1.0, name='Forma', shadow=None, radii=None):
    n = {"name": name, "type": "rectangle", "blend": "normal", "transform": [1.0, 0.0, 0.0, 1.0, float(x), float(y)], "width": float(w), "height": float(h),
         "fills": [g] if g else [solid(fill)] if fill else [], "stroke": dict(STROKE0), "child_layout": CL('fixed', 'fixed')}
    if fill in CST and not g: n['styles'] = {"fill": CST[fill], "stroke": None, "effect": None, "grid": None, "text": None}
    if r or radii: n["corners"] = {"radii": [float(v) for v in (radii or [r] * 4)], "smoothing": 0.0}
    if stroke: n["strokes"] = [solid(stroke)]; n["stroke"] = dict(STROKE0, weight=float(sw))
    if shadow: n["effects"] = [{"type": "dropShadow", "color": rgb(ROSA, shadow[0]), "offset": [0.0, float(shadow[1])], "radius": float(shadow[2]), "spread": 0.0, "blend": "normal", "show_behind": False, "visible": True}]
    return add(n, p)
def F(p, name, x, y, w, h, fill=None, r=0, g=None, clip=True, stroke=None, typ='frame'):
    i, f = frame(p, name, x, y, w, h, fill=fill, r=r, fillgrad=g, clip=clip, stroke=(stroke, 1) if stroke else None, typ=typ, sh='fixed', sv='fixed')
    if typ == 'component': f['description'] = ''; f['props'] = {}
    return i
def C(p, name, x, y, w, h, **k): return F(p, name, x, y, w, h, typ='component', **k)
IMGS = {}
def img_bytes(b, w, h):
    k = hashlib.sha256(b).hexdigest(); IMGS[k] = (b, w, h); return k
def dimensiones(ruta):
    o = subprocess.run(['sips', '-g', 'pixelWidth', '-g', 'pixelHeight', ruta], capture_output=True, text=True).stdout
    return (int(re.search(k + r': (\d+)', o).group(1)) for k in ('pixelWidth', 'pixelHeight'))
def imagen_fill(key, crop, bn=False, opacidad=1.0):
    return [{"type": "image", "image": key, "scale_mode": "crop", "scale": 0.5, "rotation": 0, "crop": crop, "filters": {"exposure": 0.0, "contrast": 0.0, "saturation": -1.0 if bn else 0.0, "temperature": 0.0, "tint": 0.0, "highlights": 0.0, "shadows": 0.0}, "opacity": opacidad, "visible": True, "blend": "normal"}]
def FOTO(p, x, y, w, h, ruta, r=0, bn=False, foco=(0.5, 0.35), radii=None, name='Foto', zoom=1.0):
    iw, ih = dimensiones(ruta); key = img_bytes(open(ruta, 'rb').read(), iw, ih)
    k = max(w / iw, h / ih) * zoom; sw, sh = w / (iw * k), h / (ih * k)
    i = R(p, x, y, w, h, r=r, radii=radii, name=name)
    N[i]['fills'] = imagen_fill(key, [sw, 0.0, 0.0, sh, (1 - sw) * foco[0], (1 - sh) * foco[1]], bn)
    return i
LOGOS = {'logo': 'logo/black-rose-logo.png', 'emblema': 'logo/black-rose-emblema.png', 'negro': 'logo/black-rose-negro.png', 'plata': 'logo/black-rose-plata.png', 'rosa': 'logo/black-rose-rosa.png'}
def LOGO(p, x, y, alto, kind='logo', comp=None):
    ruta = LOGOS[kind]; iw, ih = dimensiones(ruta); w = round(alto * iw / ih)
    key = img_bytes(open(ruta, 'rb').read(), iw, ih)
    g = (C if comp else F)(p, comp or 'Logo ' + kind, x, y, w, alto, clip=False)
    i = R(g, 0, 0, w, alto, name='Logo'); N[i]['fills'] = imagen_fill(key, [1.0, 0.0, 0.0, 1.0, 0.0, 0.0])
    return g
def LOGO_C(p, cw, y, alto, kind='logo'):
    iw, ih = dimensiones(LOGOS[kind]); return LOGO(p, round((cw - alto * iw / ih) / 2), y, alto, kind)
def LOGO_H(p, x, y, esc=1.0, claro=False, comp=None):
    # firma horizontal: emblema + BLACK ROSE / BARBERSHOP, para encabezados
    g = (C if comp else F)(p, comp or 'Logo horizontal', x, y, 210 * esc, 46 * esc, clip=False)
    LOGO(g, 0, 0, 46 * esc, 'negro' if claro else 'emblema')
    T(g, 'BLACK', 46 * esc, 2 * esc, 'H3', NEGRO if claro else PL['200'], size=24 * esc, serif=True, wt='Bold', ls=3, lh=26 * esc)
    T(g, 'ROSE', 140 * esc, 2 * esc, 'H3', ROSA_O if claro else ROSA, size=24 * esc, serif=True, wt='Bold', ls=3, lh=26 * esc)
    T(g, 'BARBERSHOP', 47 * esc, 29 * esc, 'Etiqueta', NG['500'] if claro else PL['400'], size=9 * esc, ls=34, lh=12 * esc, w=160 * esc)
    return g

# ---------- componentes
def BTN(p, x, y, label, kind='Primario', comp=None, w=None, claro=False):
    bg, fg, bd = {'Primario': (None, NEGRO, None), 'Hover': (None, NEGRO, None), 'Plata': (None, NEGRO, None), 'Contorno': (None, ROSA_L, ROSA), 'Oscuro': (NG['700'], PL['100'], NG['500']), 'Desactivado': (NG['700'], NG['400'], None)}[kind]
    if claro and kind == 'Contorno': fg, bd = VINO, ROSA_O
    if claro and kind == 'Desactivado': bg, fg = '#E4DFDB', '#9A948F'
    w = w or round(len(label) * 9.2 + 64)
    b = (C if comp else F)(p, comp or 'Botón ' + label, x, y, w, 52, clip=False)
    g = {'Primario': metal(0, .5, 1, .5), 'Hover': gradN(((0, '#FFE3E7'), (.5, RS['300']), (1, RS['500'])), 0, .5, 1, .5), 'Plata': plata(0, .5, 1, .5)}.get(kind)
    R(b, 0, 0, w, 52, fill=bg, r=26, g=g, stroke=bd, sw=1.5, name='Fondo', shadow=(.35, 6, 22) if kind in ('Primario', 'Hover') else None)
    T(b, label.upper(), 0, 16, 'Botón', fg, w=w, align='center')
    return b
def SERVICIO(p, x, y, titulo, detalle, precio, destacado=False, w=360, h=150, comp=None):
    c = (C if comp else F)(p, comp or titulo, x, y, w, h, clip=False)
    R(c, 0, 0, w, h, fill=None if destacado else NG['800'], r=20, g=gradN(((0, VINO), (1, NG['900'])), 0, 0, 1, 1) if destacado else None, stroke=ROSA_O if destacado else NG['600'], sw=1.5, name='Fondo')
    T(c, titulo, 24, 24, 'H3', BLANCO, w=w - 48, size=28)
    T(c, detalle, 24, 70, 'Pequeño', PL['300'] if not destacado else RS['100'], w=w - 48)
    R(c, 24, h - 56, w - 48, 1, fill=NG['500'] if not destacado else RS['700'], name='Línea')
    T(c, precio, 24, h - 42, 'H4', ROSA_L if destacado else ROSA, w=w - 48)
    return c
def HORARIO(p, x, y, comp=None, w=400):
    c = (C if comp else F)(p, comp or 'Horario', x, y, w, 170, clip=False)
    R(c, 0, 0, w, 170, fill=NG['800'], r=20, stroke=NG['600'], sw=1.5, name='Fondo')
    for i, (d, h) in enumerate((('Lunes a viernes', '10:00 a 20:00'), ('Sábado', '10:00 a 18:00'), ('Domingo', 'Cerrado'))):
        T(c, d, 24, 26 + i * 44, 'Cuerpo', PL['100'], w=200); T(c, h, w - 224, 26 + i * 44, 'Cuerpo', ROSA if h != 'Cerrado' else NG['300'], w=200, align='right')
        if i < 2: R(c, 24, 56 + i * 44, w - 48, 1, fill=NG['600'], name='Línea')
    return c
def CITA(p, x, y, comp=None):
    c = (C if comp else F)(p, comp or 'Cita', x, y, 640, 220)
    R(c, 0, 0, 640, 220, r=24, g=gradN(((0, VINO), (1, NG['900'])), 0, 0, 1, 1), stroke=RS['700'], name='Fondo'); T(c, '“', 28, 6, 'Display', RS['400'], size=120, w=80)
    T(c, 'Entré por un corte y salí con otro aire. Aquí te escuchan antes de tocar la tijera.', 100, 48, 'H3', BLANCO, w=500, size=26, lh=34); T(c, 'CLIENTE · EJEMPLO', 100, 164, 'Etiqueta', RS['200'], w=300)
    return c
def CAMPO(p, x, y, label, valor, activo=False, comp=None):
    c = (C if comp else F)(p, comp or 'Campo ' + label, x, y, 320, 80, clip=False)
    T(c, label, 0, 0, 'Pequeño', PL['200'], w=300); R(c, 0, 26, 320, 52, fill=NG['800'], r=14, stroke=ROSA if activo else NG['500'], sw=2 if activo else 1.5, name='Caja'); T(c, valor, 18, 40, 'Cuerpo', PL['100'] if activo else NG['300'], w=290)
    return c
def CHIP(p, x, y, label, abierto=False, comp=None):
    w = round(len(label) * 7.6 + (46 if abierto else 32)); c = (C if comp else F)(p, comp or 'Etiqueta ' + label, x, y, w, 34, clip=False)
    R(c, 0, 0, w, 34, fill=VINO if not abierto else NG['800'], r=17, stroke=ROSA_O, sw=1, name='Fondo')
    if abierto: R(c, 14, 13, 8, 8, fill='#4ADE80', r=4, name='Punto')
    T(c, label, 28 if abierto else 0, 8, 'Pequeño', RS['100'], w=w - (40 if abierto else 0), align=None if abierto else 'center')
    return c
def FILA(p, x, y, w, c_=NG['600']): return R(p, x, y, w, 1, fill=c_, name='Línea')
def PIE_LAMINA(p, x, y, w):
    R(p, x, y, w, 1, fill=NG['500'], name='Línea de pie')
    T(p, 'BLACK ROSE BARBERSHOP | 2026', x, y + 12, 'Pequeño', PL['400'], w=360); T(p, 'Sistema de diseño', x + w - 200, y + 12, 'Pequeño', PL['400'], w=200, align='right')
def lamina(pg, nombre, x, y, w, h, num, titulo, sub, fill=NEGRO):
    a = F(pg, nombre, x, y, w, h, fill=fill, r=32, stroke=NG['600'])
    LOGO_H(a, 64, 48, .95)
    T(a, titulo, 64, 128, 'H1', BLANCO, w=w - 400); T(a, sub, 64, 214, 'Cuerpo L', PL['300'], w=w - 420)
    T(a, num, w - 224, 44, 'Display', NG['500'], size=110, wt='Medium', w=170, align='right', lh=112)
    PIE_LAMINA(a, 64, h - 72, w - 128)
    return a
def etiqueta(p, s, x, y, w=600): T(p, s.upper(), x, y, 'Etiqueta', ROSA, w=w)

# ================= 1. PORTADA (es la miniatura del archivo: 16:9, como la portada de un archivo de Figma)
p1 = page('1 · Portada', '#151518')
def tile(p, x, y, nombre, claro):
    bg, card, fg, sub, linea = (HUESO, '#EAE5E1', NEGRO, NG['400'], '#D5CEC8') if claro else (NEGRO, NG['800'], BLANCO, PL['400'], NG['600'])
    a = F(p, nombre, x, y, 960, 620, fill=bg, r=32, stroke=linea)
    LOGO_H(a, 40, 30, 1, claro=claro); T(a, nombre, 640, 44, 'Etiqueta', sub, w=280, align='right')
    filas = (('Negro', NG['900'], [NG[k] for k in ('900', '800', '700', '600', '500', '400')]), ('Plata', PL['200'], [PL[k] for k in ('50', '100', '200', '300', '400', '500')]),
             ('Rosa metálico', ROSA, [RS[k] for k in ('100', '200', '300', '400', '500', '600')]), ('Vino', VINO, [RS[k] for k in ('600', '700', '800', '900', '900', '900')]))
    for i, (n, base, ramp) in enumerate(filas):
        y = 100 + i * 122; c = F(a, 'Color ' + n, 40, y, 250, 110, fill=base, r=16, stroke=linea)
        oscuro = luminance(base) < .3; T(c, n, 18, 14, 'Pequeño', BLANCO if oscuro else NEGRO, w=150); T(c, base, 130, 14, 'Pequeño', PL['300'] if oscuro else NG['500'], w=102, align='right')
        for j, h in enumerate(ramp): R(c, j * 250 / 6, 72, 250 / 6 + .5, 38, fill=h, name=h)
    for i, (n, k, w_, ser) in enumerate((('Display', 'Bold', 'Bold', True), ('Títulos', 'Bold', 'Bold', True), ('Texto', 'Regular', 'Regular', False))):
        y = 100 + i * 122; c = F(a, 'Tipo ' + n, 306, y, 190, 110, fill=card, r=16)
        T(c, n, 16, 10, 'Pequeño', sub, size=11, w=90); T(c, k, 84, 10, 'Pequeño', sub, size=11, w=90, align='right'); T(c, 'Aa', 16, 30, 'Display', fg, size=62, wt=w_, w=120, serif=ser, lh=70)
    c = F(a, 'Marca', 306, 466, 190, 110, fill=card, r=16); T(c, 'Cormorant', 16, 14, 'H3', fg, w=170, size=24); T(c, '+ Montserrat', 16, 50, 'Pequeño', sub, w=170)
    c = F(a, 'Botones', 512, 100, 408, 232, fill=card, r=16)
    BTN(c, 20, 24, 'Reservar hora', 'Primario', w=178); BTN(c, 210, 24, 'Ver precios', 'Contorno', w=178, claro=claro)
    BTN(c, 20, 90, 'Escríbenos', 'Oscuro', w=178); BTN(c, 210, 90, 'Cerrado', 'Desactivado', w=178, claro=claro)
    CHIP(c, 20, 168, 'Abierto ahora', True); CHIP(c, 190, 168, 'Barba')
    c = F(a, 'Campo y tarjeta', 512, 344, 408, 232, fill=card, r=16)
    R(c, 20, 22, 368, 52, fill=NG['800'] if not claro else BLANCO, r=26, stroke=NG['500'], name='Buscador'); T(c, 'Buscar servicio…', 44, 36, 'Cuerpo', NG['300'], w=250)
    R(c, 20, 96, 368, 116, fill=VINO if not claro else NG['900'], r=18, stroke=ROSA_O, name='Tarjeta'); T(c, 'Corte + barba', 40, 112, 'H3', BLANCO, size=24, w=240); T(c, '$18.000', 40, 160, 'H4', ROSA_L, w=200)
cv = F(p1, 'Portada', 0, 0, 1920, 1080, fill=NEGRO); COVER = cv
FOTO(cv, 0, 0, 1920, 1080, '../img/portada.jpg', foco=(.72, .4), name='Foto')
R(cv, 0, 0, 1920, 1080, g=gradN(((0, '#0B0B0CF7'), (.42, '#0B0B0CD0'), (.75, '#0B0B0C33'), (1, '#0B0B0C00')), 0, .5, 1, .5), name='Degradado lateral')
R(cv, 0, 760, 1920, 320, g=gradN(((0, '#0B0B0C00'), (1, NEGRO)), .5, 0, .5, 1), name='Fundido inferior')
LOGO(cv, 140, 120, 330, 'logo')
T(cv, 'Sistema de diseño', 140, 520, 'Display', BLANCO, size=104, w=1100, lh=108)
R(cv, 144, 664, 240, 6, g=metal(0, .5, 1, .5), r=3, name='Trazo metal')
T(cv, 'Fundamentos · Detalles de marca · Componentes · Aplicación', 140, 706, 'Cuerpo L', PL['300'], w=1300, size=28, lh=36)

# ================= 2. FUNDAMENTOS, DETALLES DE MARCA Y COMPONENTES (una página, 3 columnas de izquierda a derecha)
p2 = page('2 · Fundamentos, marca y componentes', '#151518')
for x, t, sub in ((0, 'Fundamentos', 'Color, tipografía, forma y espacio.'), (1700, 'Detalles de marca', 'Logo, metal y degradados, fotografía.'), (3400, 'Componentes', 'Botones, campos, etiquetas y tarjetas, sobre negro y sobre hueso.')):
    T(p2, t, x, 40, 'Display', BLANCO, size=84, w=1600, lh=90); T(p2, sub, x, 150, 'Cuerpo L', PL['300'], w=1600); R(p2, x, 214, 1600, 4, g=metal(0, .5, 1, .5), r=2, name='Trazo ' + t)
a = lamina(p2, 'Color', 0, 280, 1600, 1100, '01', 'Color', 'El negro manda. La plata da la estructura y el rosa metálico marca lo importante.')
for fila, (n, ramp, y) in enumerate((('Negro', NG, 290), ('Plata', PL, 500), ('Rosa metálico', RS, 710))):
    etiqueta(a, n, 64, y)
    paso = 1472 / len(ramp)
    for j, (k, h) in enumerate(ramp.items()):
        x = 64 + j * paso; R(a, x, y + 28, paso - 10, 100, fill=h, r=16, stroke=NG['500'], name=f'{n}/{k}'); T(a, k, x + 4, y + 138, 'Pequeño', BLANCO, w=80); T(a, h, x + 4, y + 158, 'Pequeño', PL['400'], size=11, w=100)
etiqueta(a, 'Combinaciones aprobadas (contraste AA)', 64, 930)
for j, (bg, fg, t) in enumerate(((NEGRO, PL['100'], 'Plata sobre negro'), (NEGRO, ROSA, 'Rosa sobre negro'), (ROSA, NEGRO, 'Negro sobre rosa'), (VINO, RS['100'], 'Rosa claro sobre vino'), (HUESO, NEGRO, 'Negro sobre hueso'))):
    assert contraste(bg, fg) >= 4.5, t
    x = 64 + j * 296; R(a, x, 958, 280, 70, fill=bg, r=16, stroke=NG['500'], name=t); T(a, t, x + 18, 972, 'Pequeño', fg, w=250); T(a, f'{contraste(bg, fg):.1f} : 1', x + 18, 998, 'Pequeño', fg, w=120)
a = lamina(p2, 'Tipografía', 0, 1480, 1600, 1060, '02', 'Tipografía', 'Cormorant Garamond para títulos, como en BLACK ROSE. Montserrat para texto y botones, cercana a la de BARBERSHOP.')
y = 290
for k in ('Display', 'H1', 'H2', 'H3', 'H4', 'Cuerpo L', 'Cuerpo', 'Pequeño', 'Etiqueta', 'Botón'):
    s, w_, lh, ls = TIPOS[k]; T(a, k, 64, y + lh / 2 - 10, 'Pequeño', ROSA, w=180); T(a, f'{s} / {lh} · {w_}', 260, y + lh / 2 - 10, 'Pequeño', PL['400'], w=240)
    T(a, 'Forjamos estilo' if k == 'Display' else 'Cortamos las reglas' if k in ('H1', 'H2', 'H3') else 'CORTAMOS LAS REGLAS' if k in ('Etiqueta', 'Botón') else 'Un corte con carácter', 540, y, k, BLANCO, w=1000); y += lh + 26
a = lamina(p2, 'Forma y espacio', 0, 2640, 1600, 780, '03', 'Forma y espacio', 'Esquinas amplias, bordes finos en carbón y un brillo rosa suave en lo que se destaca.')
etiqueta(a, 'Radios', 64, 290)
for j, (n, r) in enumerate((('Campo 14', 14), ('Tarjeta 20', 20), ('Foto 32', 32), ('Píldora 999', 60))):
    R(a, 64 + j * 180, 320, 150, 120, fill=VINO, r=r, stroke=ROSA_O, name=n); T(a, n, 64 + j * 180, 452, 'Pequeño', PL['200'], w=150, align='center')
etiqueta(a, 'Brillo', 840, 290)
for j, (n, s) in enumerate((('Reposo', (.12, 4, 14)), ('Elevado', (.22, 10, 30)), ('Destacado', (.38, 16, 48)))):
    R(a, 840 + j * 236, 320, 200, 120, fill=NG['800'], r=20, name=n, shadow=s, stroke=NG['500']); T(a, n, 840 + j * 236, 452, 'Pequeño', PL['200'], w=200, align='center')
etiqueta(a, 'Espaciado (base 8)', 64, 520)
for j, e in enumerate((4, 8, 16, 24, 32, 48, 64, 96, 128)):
    x = 64 + sum((v + 56) for v in (4, 8, 16, 24, 32, 48, 64, 96, 128)[:j]); R(a, x, 556, e, e, fill=ROSA, name=f'Espacio {e}'); T(a, str(e), x, 696, 'Pequeño', PL['200'], w=50)

# --- Fundamentos: proporción de color (venía del Resumen)
a = F(p2, 'Proporción de color', 0, 3520, 1600, 190, fill=NEGRO, r=32, stroke=NG['600'])
T(a, 'Cuánto de cada color', 40, 28, 'H4', BLANCO, w=500)
for x, w, c, t, f in ((40, 1064, NG['800'], '70 %  Negro: fondos y aire', PL['200']), (1104, 304, PL['300'], '20 %  Plata: estructura y texto', NEGRO), (1408, 152, ROSA, '10 %  Rosa', NEGRO)):
    R(a, x, 76, w, 80, fill=c, name=t, stroke=NG['600']); T(a, t, x + 20, 106, 'Pequeño', f, w=w - 30)

# --- Detalles de marca (columna 2)
a = lamina(p2, 'Logo', 1700, 280, 1600, 1160, '04', 'Logo', 'Completo para portadas y firmas, emblema para íconos y sellos, y versiones de una tinta.')
for j, (bg, k, borde) in enumerate(((NG['950'], 'logo', NG['600']), (HUESO, 'negro', '#D5CEC8'))):
    c = F(a, 'Logo sobre ' + ('negro' if j == 0 else 'hueso'), 64 + j * 748, 290, 724, 460, fill=bg, r=24, stroke=borde)
    LOGO_C(c, 724, 30, 400, k)
etiqueta(a, 'Emblema y una tinta', 64, 790)
for j, (bg, k) in enumerate(((NG['950'], 'emblema'), (NG['950'], 'plata'), (NG['950'], 'rosa'), (HUESO, 'negro'))):
    c = F(a, 'Muestra ' + k, 64 + j * 372, 820, 352, 220, fill=bg, r=20, stroke=NG['600'] if bg != HUESO else '#D5CEC8')
    LOGO_C(c, 352, 22, 176, k)
a = lamina(p2, 'Metal y degradados', 1700, 1540, 1600, 880, '05', 'Metal y degradados', 'El brillo metálico es la firma: plata para la estructura y rosa para lo que importa.')
for j, (n, g) in enumerate((('Metal rosa', metal(0, 0, 1, 1)), ('Plata', plata(0, 0, 1, 1)), ('Velo negro', velo(0, 0, 1, 1)))):
    R(a, 64 + j * 500, 290, 460, 220, g=g, r=24, name=n, stroke=NG['500']); T(a, n, 64 + j * 500, 526, 'H4', BLANCO, w=300)
etiqueta(a, 'Detalles', 64, 590)
R(a, 80, 640, 200, 14, g=metal(0, .5, 1, .5), r=7, name='Trazo metal')
T(a, 'Trazo', 80, 668, 'Pequeño', PL['300'], w=200)
R(a, 340, 625, 120, 120, r=60, stroke=ROSA_O, sw=14, name='Anillo'); T(a, 'Anillo del emblema', 340, 760, 'Pequeño', PL['300'], w=160)
for j in range(3): R(a, 560 + j * 160, 640, 130, 2, fill=ROSA if j == 1 else PL['400'], name='Línea'); T(a, ('BARBERSHOP', 'BLACK ROSE', 'DESDE 2026')[j], 560 + j * 160, 660, 'Etiqueta', PL['200'], w=140, ls=34)
T(a, 'Líneas finas con etiqueta, siempre en mayúsculas separadas', 560, 700, 'Pequeño', PL['300'], w=460)
a = lamina(p2, 'Fotografía', 1700, 2520, 1600, 1000, '06', 'Fotografía', 'Ambiente oscuro, luz neón rosa y ladrillo. Siempre con degradado para que el texto se lea.')
FOTO(a, 64, 290, 700, 420, '../img/portada.jpg', r=24, foco=(.7, .4), name='Portada completa')
c = F(a, 'Foto con degradado lateral', 800, 290, 736, 420, r=24)
FOTO(c, 0, 0, 736, 420, '../img/portada.jpg', foco=(.7, .4)); R(c, 0, 0, 736, 420, g=gradN(((0, NG['950']), (.6, '#0B0B0CCC'), (1, '#0B0B0C00')), 0, .5, 1, .5), name='Degradado'); T(c, 'Forjamos estilo.', 36, 150, 'H2', BLANCO, w=420, size=44); T(c, 'Cortamos las reglas.', 36, 200, 'H2', ROSA, w=420, size=44)
FOTO(a, 64, 740, 340, 130, '../img/portada.jpg', r=20, foco=(.72, .25), zoom=1.7, name='Recorte rostro'); FOTO(a, 420, 740, 340, 130, '../img/portada.jpg', r=20, foco=(.2, .5), zoom=1.3, name='Recorte local')
T(a, 'Recortes: retrato y ambiente del local, ambos con el mismo tono rosado.', 800, 760, 'Cuerpo', PL['300'], w=700)

# --- Componentes (columna 3)
a = lamina(p2, 'Botones y campos', 3400, 280, 1600, 700, '07', 'Botones y campos', 'Píldora con brillo rosa. Un solo botón principal por pantalla.')
etiqueta(a, 'Variantes y estados', 64, 290)
for j, k in enumerate(('Primario', 'Hover', 'Plata', 'Contorno', 'Oscuro', 'Desactivado')):
    BTN(a, 64 + j * 245, 326, 'Reservar hora', k, comp='Botón/' + k, w=222); T(a, k, 64 + j * 245, 390, 'Pequeño', PL['400'], w=222, align='center')
etiqueta(a, 'Campos', 64, 470)
CAMPO(a, 64, 502, 'Nombre', 'Tu nombre', comp='Campo/Vacío'); CAMPO(a, 410, 502, 'Teléfono', '+56 9 1234 5678', True, comp='Campo/Activo')
etiqueta(a, 'Etiquetas', 800, 470)
CHIP(a, 800, 510, 'Abierto ahora, hasta las 20:00', True, comp='Etiqueta/Abierto'); CHIP(a, 1130, 510, 'Barba', comp='Etiqueta/Servicio'); CHIP(a, 1230, 510, 'Niños', comp='Etiqueta/Niños')
a = lamina(p2, 'Tarjetas', 3400, 1080, 1600, 1080, '08', 'Tarjetas', 'Carbón con borde fino para listar. Vino con borde rosa para destacar el servicio estrella.')
SERVICIO(a, 64, 290, 'Corte de pelo', 'Tijera o máquina, con lavado', '$12.000', comp='Servicio/Normal')
SERVICIO(a, 448, 290, 'Corte + barba', 'El combo de la casa', '$18.000', True, comp='Servicio/Destacado')
HORARIO(a, 832, 290, comp='Horario/Semana')
LOGO_H(a, 1290, 300, comp='Logo/Horizontal'); LOGO(a, 1290, 380, 140, 'emblema', comp='Logo/Emblema')
CITA(a, 64, 520, comp='Cita/Destacada')
for j, (n, d, pr) in enumerate((('Barba', 'Perfilado, recorte y aceite', '$8.000'), ('Afeitado a navaja', 'Con toalla caliente', '$10.000'), ('Corte niño', 'Hasta 12 años, con paciencia', '$9.000'))):
    SERVICIO(a, 64 + j * 384, 790, n, d, pr, comp='Servicio/' + n)

tile(p2, 3400, 2260, 'SOBRE NEGRO · principal', False)
tile(p2, 3400, 2980, 'SOBRE HUESO · impresos y fondos claros', True)

# ================= 3. APLICACIÓN (frame desktop y frame móvil)
p3 = page('3 · Aplicación', '#151518')
d = F(p3, 'Desktop · inicio', 0, 0, 1440, 2000, fill=NEGRO)
FOTO(d, 0, 0, 1440, 800, '../img/portada.jpg', foco=(.72, .4), name='Foto portada')
R(d, 0, 0, 1440, 800, g=gradN(((0, '#0B0B0CF2'), (.4, '#0B0B0C99'), (.7, '#0B0B0C00')), 0, .5, 1, .5), name='Degradado lateral'); R(d, 0, 560, 1440, 240, g=gradN(((0, '#0B0B0C00'), (1, NEGRO)), .5, 0, .5, 1), name='Fundido inferior')
R(d, 0, 0, 1440, 92, fill='#0B0B0CB8', name='Encabezado'); R(d, 0, 92, 1440, 1, fill=NG['600'], name='Línea encabezado')
LOGO_H(d, 100, 22, 1)
for j, l in enumerate(('Precios', 'El local', 'Horario', 'Preguntas')): T(d, l, 700 + j * 112, 34, 'Botón', PL['100'], w=100, ls=2)
BTN(d, 1164, 20, 'Pedir hora', 'Primario', w=176)
CHIP(d, 100, 200, 'Abierto ahora, hasta las 20:00', True)
T(d, 'Forjamos estilo.', 100, 262, 'Display', BLANCO, size=84, w=760, lh=90); T(d, 'Cortamos las reglas.', 100, 354, 'Display', ROSA, size=84, w=760, lh=90)
T(d, 'Una barbería donde el metal, la técnica y la personalidad se encuentran para definir tu mejor versión.', 100, 484, 'Cuerpo L', PL['300'], w=480)
BTN(d, 100, 586, 'Reservar mi hora', 'Primario', w=220); BTN(d, 336, 586, 'Ver precios', 'Contorno', w=190)
etiqueta(d, 'Precios', 100, 880); T(d, 'Un corte con carácter', 100, 910, 'H1', BLANCO, size=56, w=700, lh=60)
SV = [('Corte de pelo', 'Tijera o máquina, con lavado', '$12.000'), ('Barba', 'Perfilado, recorte y aceite', '$8.000'), ('Corte + barba', 'El combo de la casa', '$18.000'),
      ('Afeitado a navaja', 'Con toalla caliente', '$10.000'), ('Corte niño', 'Hasta 12 años, con paciencia', '$9.000'), ('Cejas y contorno', 'Detalle final con navaja', '$4.000')]
for j, (n, t, pr) in enumerate(SV): SERVICIO(d, 100 + (j % 3) * 420, 1040 + (j // 3) * 180, n, t, pr, j == 2, w=400)
etiqueta(d, 'Cuándo venir', 100, 1440); HORARIO(d, 100, 1472); CITA(d, 560, 1472)
R(d, 0, 1740, 1440, 260, fill=NG['950'], name='Cierre'); R(d, 0, 1740, 1440, 1, fill=NG['600'], name='Línea')
LOGO(d, 100, 1778, 130, 'emblema'); T(d, 'Aparta tu silla', 260, 1790, 'H1', BLANCO, size=52, w=600, lh=56); BTN(d, 260, 1866, 'Pedir hora', 'Primario', w=200)
PIE_LAMINA(d, 100, 1930, 1240)
m = F(p3, 'Móvil · inicio', 1540, 0, 390, 1700, fill=NEGRO)
FOTO(m, 0, 0, 390, 640, '../img/portada.jpg', foco=(.8, .3), name='Foto portada')
R(m, 0, 0, 390, 640, g=gradN(((0, '#0B0B0C00'), (.45, '#0B0B0CCC'), (1, NEGRO)), .5, 0, .5, 1), name='Degradado'); R(m, 0, 0, 390, 64, fill='#0B0B0CB8', name='Encabezado')
LOGO_H(m, 20, 10, .85); R(m, 322, 14, 48, 36, fill=None, r=18, stroke=ROSA_O, sw=1.5, name='Menú'); R(m, 336, 28, 20, 2, fill=ROSA_L, name='línea'); R(m, 336, 36, 20, 2, fill=ROSA_L, name='línea')
CHIP(m, 20, 360, 'Abierto ahora', True)
T(m, 'Forjamos estilo.', 20, 410, 'Móvil/Display', BLANCO, size=44, w=350, lh=46); T(m, 'Cortamos las reglas.', 20, 458, 'Móvil/Display', ROSA, size=44, w=350, lh=46)
T(m, 'Una barbería donde el metal, la técnica y la personalidad se encuentran.', 20, 520, 'Móvil/Cuerpo', PL['300'], w=340)
BTN(m, 20, 590, 'Reservar mi hora', 'Primario', w=350)
T(m, 'Un corte con carácter', 20, 700, 'Móvil/H2', BLANCO, w=350)
for j, (n, t, pr) in enumerate(SV[:4]): SERVICIO(m, 20, 760 + j * 166, n, t, pr, j == 2, w=350, h=150)
HORARIO(m, 20, 1440, w=350); R(m, 0, 1640, 390, 60, fill=NG['950'], name='Pie'); T(m, 'BLACK ROSE BARBERSHOP', 20, 1662, 'Pequeño', PL['400'], w=300)

# ---------- guardar
lib = nid(); N[lib] = {"id": lib, "name": "Library components", "type": "page", "background": rgb('#F5F5F5'), "flows": [], "prototype": {"device": "None", "background": rgb('#1E1E1E'), "rotation": "portrait"}, "children": [], "width": 0.0, "height": 0.0}
num = lambda i, n, c, v: {"id": i, "name": n, "collection": c, "resolvedType": "number", "values": v, "description": ""}
VARS = {"collections": [{"id": "V:1", "name": "Espaciado", "modes": [{"id": "V:1m", "name": "Base"}]}, {"id": "V:2", "name": "Radios", "modes": [{"id": "V:2m", "name": "Base"}]}],
        "variables": [num(f"V:e{e}", f"Espacio/{e}", "V:1", {"V:1m": {"type": "number", "value": float(e)}}) for e in (4, 8, 16, 24, 32, 48, 64, 96, 128)] + [num(f"V:r{r}", f"Radio/{n}", "V:2", {"V:2m": {"type": "number", "value": float(r)}}) for n, r in (('Campo', 14), ('Tarjeta', 20), ('Foto', 32), ('Píldora', 999))]}
doc = {"format": "figcraft", "version": 1, "imageIndex": [{"hash": k, "width": w, "height": h} for k, (b, w, h) in IMGS.items()], "name": OUT[:-9], "pages": PAGES, "nodes": {str(k): v for k, v in N.items()}, "next_id": NEXT[0], "styles": STY, "variables": VARS, "current_page": PAGES[0], "document_colors": [], "comments": [], "libraries": {"enabled": [], "store": lib, "components": [], "styles": []}}
assert all(c in N for n in N.values() for c in n.get('children', [])), 'hijo huérfano'
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("document.json", json.dumps(doc, ensure_ascii=False)); z.writestr("versions/index.json", json.dumps({"versions": []}))
    for k, (b, _, _) in IMGS.items(): z.writestr('images/' + k, b)
cli = '/Applications/FigCraft.app/Contents/MacOS/figcraft-cli'; guion = OUT + '.guion.json'
json.dump([{"command": "object.setThumbnail", "params": {"id": COVER}}], open(guion, 'w'))
r = subprocess.run([cli, 'run', '--in', OUT, '--out', OUT, '--in-place', guion], capture_output=True, text=True); os.remove(guion)
print('miniatura:', (r.stdout.strip() or r.stderr.strip())[:300])
print('ok', len(N), 'nodos,', len(STY), 'estilos,', sum(n['type'] == 'component' for n in N.values()), 'componentes,', len(IMGS), 'imágenes')
