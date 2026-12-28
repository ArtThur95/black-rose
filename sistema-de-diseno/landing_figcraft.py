# Arma en la página 3 la landing completa (escritorio y celular) a partir de landing.json.
import json, re, base64, struct, os
def color(c):
    v = [float(x) for x in re.findall(r'[\d.]+', c)]
    if c.startswith('color('): r, g, b = [x * 255 for x in v[:3]]
    else: r, g, b = v[:3]
    return '#%02X%02X%02X' % (round(r), round(g), round(b)), (v[3] if len(v) > 3 else 1.0)
def partes(s):
    out, d, a = [], 0, ''
    for ch in s:
        d += ch == '('; d -= ch == ')'
        if ch == ',' and d == 0: out.append(a.strip()); a = ''
        else: a += ch
    return out + [a.strip()]
def degradados(bi, w, h):
    import math
    out = []
    for g in partes(bi):
        if not g.startswith('linear-gradient('): continue
        a = partes(g[16:-1]); ang = 180.0
        if a[0].endswith('deg'): ang = float(a.pop(0)[:-3])
        elif a[0].startswith('to '): ang = {'to right': 90, 'to left': 270, 'to top': 0, 'to bottom': 180}.get(a.pop(0), 180)
        st = []
        for i, s in enumerate(a):
            m = re.match(r'((?:rgba?|color)\([^)]*\))\s*([\d.]+%)?', s)
            if not m: continue
            hx, al = color(m.group(1)); pos = float(m.group(2)[:-1]) / 100 if m.group(2) else i / max(1, len(a) - 1)
            st.append({"position": min(1, max(0, pos)), "color": rgb(hx, al)})
        if len(st) < 2: continue
        dx, dy = math.sin(math.radians(ang)), -math.cos(math.radians(ang))
        out.append({"type": "gradient", "kind": "linear", "stops": st, "from": [.5 - dx / 2, .5 - dy / 2], "to": [.5 + dx / 2, .5 + dy / 2], "width": [0.0, 1.0], "opacity": 1.0, "visible": True, "blend": "normal"})
    return out[::-1]
def foto(p, c, x, y):
    ruta = os.path.join('..', c['src'].split('?')[0])
    if not os.path.exists(ruta): return print('falta foto', c['src'])
    pos = [float(v[:-1]) / 100 if v.endswith('%') else .5 for v in c['pos'].split()]
    i = FOTO(p, x, y, c['w'], c['h'], ruta, r=c['radio'], foco=(pos[0], pos[-1]), name=os.path.basename(ruta))
def landing(pagina):
    data = json.load(open('landing.json')); px = 0
    for nombre, titulo in (('desktop', 'Desktop · landing completa'), ('movil', 'Móvil · landing completa')):
        d = data[nombre]; W = d['width']
        root = F(pagina, titulo, px, 0, W, d['alto'], fill=color(d['fondo'])[0])
        for bl in sorted(d['bloques'], key=lambda b: b['nombre'] == 'header'):
            sec = F(root, bl['nombre'], bl['x'], bl['y'], bl['w'], bl['h'], fill=None, clip=False)
            fondo = lambda c: c['t'] in ('foto', 'caja') and c['w'] * c['h'] >= .5 * bl['w'] * bl['h']
            for c in sorted(bl['capas'], key=lambda c: not fondo(c)):
                x, y = c['x'] - bl['x'], c['y'] - bl['y']
                if c['t'] == 'texto':
                    hx, al = color(c['color']); FAMOVR[0] = 'Cormorant Garamond' if 'Cormorant' in c['fam'].split(',')[0] else 'Montserrat'
                    peso = {300: 'Light', 400: 'Regular', 500: 'Medium', 600: 'SemiBold', 700: 'Bold', 800: 'ExtraBold'}.get(int(c['peso']), 'Regular').replace('SemiBold', 'Semi Bold').replace('ExtraBold', 'Extra Bold')
                    i, n = text(sec, c['s'], c['size'], peso, hx, None, c['lh'], c['ls'] / c['size'] * 100, x=x, y=y)
                    n['width'] = float(c['w'] + 2); n['height'] = float(c['lh']); n['opacity'] = c['op'] * al
                elif c['t'] == 'foto': foto(sec, c, x, y)
                elif c['t'] == 'captura' and c.get('png'):
                    b = base64.b64decode(c['png']); iw, ih = struct.unpack('>II', b[16:24])
                    i = R(sec, x, y, c['w'], c['h'], name='Ilustración'); N[i]['fills'] = imagen_fill(img_bytes(b, iw, ih), [1.0, 0.0, 0.0, 1.0, 0.0, 0.0])
                elif c['t'] == 'caja':
                    hx, al = color(c['bg']); fills = ([solid(hx, al)] if al > 0 else []) + degradados(c['bi'], c['w'], c['h'])
                    borde = c.get('borde')
                    if not fills and not borde: continue
                    i = R(sec, x, y, c['w'], c['h'], r=min(c['radio'], c['w'] / 2, c['h'] / 2), name='Caja')
                    N[i]['fills'] = fills; N[i]['opacity'] = c['op']
                    if borde:
                        bh, ba = color(borde['c']); N[i]['strokes'] = [solid(bh, ba)]; N[i]['stroke'] = dict(STROKE0, weight=borde['w'])
                    m = re.search(r'url\("?([^")]+)"?\)', c['bi'])
                    if m and not m.group(1).startswith('data:'):
                        r = m.group(1).split('/img/')[-1]
                        foto(sec, {'src': 'img/' + r, 'pos': '50% 50%', 'w': c['w'], 'h': c['h'], 'radio': c['radio']}, x, y)
        px += W + 100
