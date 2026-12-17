# Genera el logo Black Rose desde cero como SVG (texto aún sin convertir a curvas).
import math, sys
W, H = 880, 930
CX, CY, R = 500, 425, 252
def pt(a, r=R): return CX + r * math.cos(math.radians(a)), CY + r * math.sin(math.radians(a))
def arco(a0, a1):
    x0, y0 = pt(a0); x1, y1 = pt(a1); grande = 1 if (a1 - a0) % 360 > 180 else 0
    return f'M{x0:.1f} {y0:.1f} A{R} {R} 0 {grande} 1 {x1:.1f} {y1:.1f}'
def petalo(L, w):
    return (f'M0 0 C{-.5*w:.1f} {-.1*L:.1f} {-1.0*w:.1f} {-.5*L:.1f} {-.66*w:.1f} {-.8*L:.1f} '
            f'Q{-.3*w:.1f} {-.94*L:.1f} 0 {-L:.1f} '
            f'Q{.3*w:.1f} {-.94*L:.1f} {.66*w:.1f} {-.8*L:.1f} '
            f'C{1.0*w:.1f} {-.5*L:.1f} {.5*w:.1f} {-.1*L:.1f} 0 0Z')
def tijera(lado):
    # lado = 1: anillo arriba a la izquierda y hoja hacia abajo a la derecha; -1 es el espejo
    s = lado; rx, ry = 500 - s * 128, 255; px, py = 500, 520
    dx, dy = px - rx, py - ry; l = math.hypot(dx, dy); ux, uy = dx / l, dy / l; nx, ny = -uy, ux
    tx, ty = px + ux * 232, py + uy * 232; bx, by = rx + ux * 60, ry + uy * 60
    f = lambda x, y: f'{x:.1f},{y:.1f}'
    forma = f'<polygon points="{f(bx+nx*14,by+ny*14)} {f(px+nx*12,py+ny*12)} {f(tx,ty)} {f(px-nx*12,py-ny*12)} {f(bx-nx*14,by-ny*14)}" fill="url(#plata)"/>'
    luz = f'<polygon points="{f(px+nx*12,py+ny*12)} {f(tx,ty)} {f(px,py)}" fill="url(#plataLuz)" opacity=".9"/>'
    anillo = f'<circle cx="{rx}" cy="{ry}" r="50" fill="none" stroke="url(#plata)" stroke-width="23"/><circle cx="{rx}" cy="{ry}" r="61" fill="none" stroke="url(#plataLuz)" stroke-width="2" opacity=".8"/>'
    if s == 1:  # cuerno curvo
        tang = f'<path d="M{rx-38*s:.1f} {ry-44} C{rx-48*s:.1f} {ry-80} {rx-30*s:.1f} {ry-108} {rx-4*s:.1f} {ry-124} C{rx-14*s:.1f} {ry-98} {rx-8*s:.1f} {ry-76} {rx+6*s:.1f} {ry-58}Z" fill="url(#plata)"/>'
    else:       # varilla recta
        tang = f'<path d="M{rx-14*s:.1f} {ry-52} L{rx-22*s:.1f} {ry-122} L{rx-4*s:.1f} {ry-128} L{rx+6*s:.1f} {ry-56}Z" fill="url(#plata)"/>'
    return f'<g>{forma}{luz}{anillo}{tang}</g>'
def hoja(ang, x, y, L=150):
    w = 40
    return (f'<g transform="translate({x} {y}) rotate({ang})"><path d="M0 0 C{L*.25:.0f} {-w:.0f} {L*.7:.0f} {-w*.9:.0f} {L} 0 C{L*.7:.0f} {w*.9:.0f} {L*.25:.0f} {w:.0f} 0 0Z" fill="url(#plata)"/>'
            f'<path d="M6 0 L{L-6} 0" stroke="#3a3a3a" stroke-width="2.4" stroke-linecap="round"/>'
            f'<path d="M{L*.3:.0f} 0 l{L*.18:.0f} {-w*.55:.0f} M{L*.5:.0f} 0 l{L*.16:.0f} {-w*.45:.0f} M{L*.3:.0f} 0 l{L*.18:.0f} {w*.55:.0f} M{L*.5:.0f} 0 l{L*.16:.0f} {w*.45:.0f}" stroke="#555" stroke-width="1.6" stroke-linecap="round" fill="none"/></g>')
def rosa():
    out = []
    capas = [(150, 92, 5, -90, 'p1'), (108, 68, 5, -90 + 36, 'p2'), (68, 44, 4, -90 + 18, 'p3')]
    for L, w, n, a0, g in capas:
        for k in range(n):
            a = a0 + k * 360 / n + 90
            out.append(f'<path transform="translate({CX} {CY+14}) rotate({a:.1f})" d="{petalo(L, w)}" fill="url(#{g})" stroke="url(#borde)" stroke-width="2.4" stroke-linejoin="round"/>')
    nucleo = (f'<g transform="translate({CX} {CY+14})" fill="none" stroke="url(#borde)" stroke-width="2.6" stroke-linecap="round">'
              '<path d="M-20 -8 C-22 -34 18 -40 24 -14 C28 6 4 18 -10 8"/><path d="M-6 -4 C-6 -18 10 -18 12 -8 C13 0 4 4 -2 0"/></g>')
    return ''.join(out) + nucleo
def lineas():
    return ''.join(f'<path d="{arco(a, b)}"/>' for a, b in ((112, 218), (261, 279), (322, 68)))
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="60 110 {W} {H}">
<title>Black Rose Barbershop</title>
<defs>
<linearGradient id="plata" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F4F4F4"/><stop offset=".38" stop-color="#BDBDBD"/><stop offset=".58" stop-color="#7C7C7C"/><stop offset=".8" stop-color="#C8C8C8"/><stop offset="1" stop-color="#9E9E9E"/></linearGradient>
<linearGradient id="plataLuz" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#C4C4C4"/></linearGradient>
<linearGradient id="metalRosa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7CDD3"/><stop offset=".4" stop-color="#DA8C9C"/><stop offset=".72" stop-color="#A65A6C"/><stop offset="1" stop-color="#D98B9A"/></linearGradient>
<linearGradient id="anilloRosa" gradientUnits="userSpaceOnUse" x1="250" y1="170" x2="760" y2="690"><stop offset="0" stop-color="#F2BAC3"/><stop offset=".5" stop-color="#C97587"/><stop offset="1" stop-color="#9A5062"/></linearGradient>
<linearGradient id="p1" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#0A0407"/><stop offset=".5" stop-color="#36161F"/><stop offset=".85" stop-color="#9A4C60"/><stop offset="1" stop-color="#EBA7B4"/></linearGradient>
<linearGradient id="p2" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#080305"/><stop offset=".55" stop-color="#2E111A"/><stop offset=".88" stop-color="#A55769"/><stop offset="1" stop-color="#F0B0BC"/></linearGradient>
<linearGradient id="p3" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#060204"/><stop offset=".6" stop-color="#2A0F18"/><stop offset="1" stop-color="#D58A9B"/></linearGradient>
<linearGradient id="borde" x1="0" y1="1" x2="0" y2="0"><stop offset=".3" stop-color="#F4BCC6" stop-opacity="0"/><stop offset=".75" stop-color="#F4BCC6" stop-opacity=".85"/><stop offset="1" stop-color="#FFE3E7"/></linearGradient>
</defs>
<g fill="none" stroke="url(#anilloRosa)" stroke-width="15" stroke-linecap="round">{lineas()}</g>
{tijera(1)}{tijera(-1)}
{hoja(198, 478, 478, 200)}{hoja(148, 476, 510, 205)}{hoja(-18, 522, 478, 200)}{hoja(32, 524, 510, 205)}
{rosa()}
<text x="500" y="905" text-anchor="middle" font-family="Cormorant Garamond" font-weight="700" font-size="132" letter-spacing="4"><tspan fill="url(#plata)">BLACK</tspan><tspan fill="url(#metalRosa)" dx="30">ROSE</tspan></text>
<g stroke="url(#anilloRosa)" stroke-width="3" stroke-linecap="round"><path d="M130 975 H275"/><path d="M725 975 H870"/></g>
<text x="500" y="990" text-anchor="middle" font-family="Futura" font-weight="500" font-size="40" letter-spacing="16" fill="url(#plata)">BARBERSHOP</text>
</svg>'''
import re
opc = sys.argv[2] if len(sys.argv) > 2 else ''
if opc == 'emblema' or opc.endswith(':emblema'):
    svg = re.sub(r'<text.*?</text>', '', svg, flags=re.S)
    svg = re.sub(r'<g stroke="url\(#anilloRosa\)" stroke-width="3".*?</g>', '', svg, flags=re.S)
    svg = svg.replace(f'width="{W}" height="{H}" viewBox="60 110 {W} {H}"', 'width="550" height="625" viewBox="225 115 550 625"')
if opc.startswith('tinta:'):
    _, col, vena = opc.split(':')[:3]
    svg = re.sub(r'<polygon[^>]*url\(#plataLuz\)[^>]*/>', '', svg)
    svg = re.sub(r'<circle[^>]*url\(#plataLuz\)[^>]*/>', '', svg)
    svg = svg.replace('url(#borde)', vena)
    svg = svg.replace('stroke="#3a3a3a"', f'stroke="{vena}"').replace('stroke="#555"', f'stroke="{vena}"')
    svg = re.sub(r'url\(#\w+\)', col, svg)
    svg = svg.replace('stroke-width="2.4" stroke-linejoin="round"', 'stroke-width="3.4" stroke-linejoin="round"')
open(sys.argv[1] if len(sys.argv) > 1 else 'logo.svg', 'w').write(svg)
