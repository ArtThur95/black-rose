# Base para armar archivos .figcraft (copiada de la del sistema de diseño de MKT PLUS; solo cambia cómo se elige la fuente).
import json, zipfile, math, os, copy
FAMSID = {}; FAMOVR = ['Montserrat']; SERIF = set()
N = {}; NEXT = [2]; STY = []; PAGES = []
def nid(): i = NEXT[0]; NEXT[0] += 1; return i
def rgb(h, a=1.0): h = h.lstrip('#'); return {"r": int(h[0:2], 16) / 255, "g": int(h[2:4], 16) / 255, "b": int(h[4:6], 16) / 255, "a": a}
def solid(h, a=1.0): return {"type": "solid", "color": rgb(h, a), "opacity": 1.0, "visible": True, "blend": "normal"}
def grad(c1, c2, x1=0.0, y1=0.0, x2=1.0, y2=1.0):
    return {"type": "gradient", "kind": "linear", "stops": [{"position": 0.0, "color": rgb(c1)}, {"position": 1.0, "color": rgb(c2)}], "from": [x1, y1], "to": [x2, y2], "width": [0.0, 1.0], "opacity": 1.0, "visible": True, "blend": "normal"}
STROKE0 = {"weight": 1.0, "align": "inside", "sides": None, "cap_start": "none", "cap_end": "none", "join": "miter", "miter_limit": 4.0, "dashes": []}
CL = lambda h='hug', v='hug': {"sizing_h": h, "sizing_v": v, "absolute": False, "min_w": None, "max_w": None, "min_h": None, "max_h": None, "grid_column": None, "grid_row": None, "grid_column_span": 0, "grid_row_span": 0}
def add(node, parent):
    node['id'] = nid(); node['parent'] = parent; N[node['id']] = node
    if parent in N: N[parent].setdefault('children', []).append(node['id'])
    return node['id']
def page(name, bg='#F5F5F5'):
    i = nid(); N[i] = {"id": i, "name": name, "type": "page", "background": rgb(bg), "flows": [], "prototype": {"device": "None", "background": rgb('#1E1E1E'), "rotation": "portrait"}, "children": [], "width": 0.0, "height": 0.0}; PAGES.append(i); return i
def paint_style(name, paint):
    sid = f"9:{len(STY) + 1}"; STY.append({"id": sid, "name": name, "description": "", "type": "paint", "paints": [paint]}); return sid
def text_style(name, size, weight, lh, ls=0.0, case="original"):
    sid = f"9:{len(STY) + 1}"
    FAMSID[sid] = "Cormorant Garamond" if name in SERIF else "Montserrat"; STY.append({"id": sid, "name": name, "description": "", "type": "text", "style": {"font_family": ("Cormorant Garamond" if name in SERIF else "Montserrat"), "font_style": weight, "font_size": float(size), "line_height": {"unit": "pixels", "value": float(lh)}, "letter_spacing": {"unit": "percent", "value": float(ls)}, "decoration": "none", "case": case, "fills": None, "link": None}}); return sid
def frame(parent, name, x=0, y=0, w=100, h=100, fill=None, r=0, layout=None, clip=False, stroke=None, effects=None, typ='frame', fillgrad=None, fstyle=None, sh='hug', sv='hug', dashed=False):
    f = {"name": name, "type": typ, "children": [], "transform": [1.0, 0.0, 0.0, 1.0, float(x), float(y)], "width": float(w), "height": float(h), "clip": clip}
    if fillgrad: f["fills"] = [fillgrad]
    elif fill: f["fills"] = [solid(fill)]
    if r: f["corners"] = {"radii": [float(r)] * 4, "smoothing": 0.0}
    if stroke: f["strokes"] = [solid(stroke[0])]; f["stroke"] = dict(STROKE0, weight=float(stroke[1]), dashes=[10.0, 5.0] if dashed else [])
    if effects: f["effects"] = effects
    if layout: f["layout"] = {"mode": layout.get('mode', 'vertical'), "wrap": layout.get('wrap', False), "gap": float(layout.get('gap', 0)), "cross_gap": float(layout.get('gap', 0)), "padding": [float(p) for p in layout.get('pad', [0, 0, 0, 0])], "main_align": layout.get('main', 'min'), "cross_align": layout.get('cross', 'min'), "content_align": "auto", "grid_columns": 2, "grid_rows": 2, "column_tracks": [], "row_tracks": [], "strokes_included": False, "reverse_z": False}
    f["child_layout"] = CL(sh, sv)
    if fstyle: f["styles"] = {"fill": fstyle, "stroke": None, "effect": None, "grid": None, "text": None}
    return add(f, parent), f
def text(parent, s, size=16, weight="Regular", color="#1E0038", sid=None, lh=None, ls=0.0, w=None, case="original", x=0, y=0, name=None, fstyle=None):
    lh = lh or round(size * 1.4)
    k = 0.64 if weight in ("Bold", "Extra Bold", "Semi Bold") else 0.58
    tw = w or max(8, len(s) * size * k + (len(s) * size * ls / 100))
    lines = 1 if not w else max(1, math.ceil(len(s) * size * k / w))
    t = {"name": name or s[:40], "type": "text", "characters": s, "style": {"font_family": FAMSID.get(sid, FAMOVR[0]), "font_style": weight, "font_size": float(size), "line_height": {"unit": "pixels", "value": float(lh)}, "letter_spacing": {"unit": "percent", "value": float(ls)}, "decoration": "none", "case": case, "fills": None, "link": None},
         "blend": "normal", "transform": [1.0, 0.0, 0.0, 1.0, float(x), float(y)], "width": float(tw), "height": float(lines * lh), "fills": [solid(color)], "stroke": dict(STROKE0, align="outside"), "child_layout": CL('fixed' if w else 'hug', 'hug')}
    if w: t['auto_resize'] = 'height'
    if sid: t["style"]["style_id"] = sid
    t["styles"] = {"fill": fstyle, "stroke": None, "effect": None, "grid": None, "text": sid}
    return add(t, parent), t
def relayout(i):
    n = N[i]
    for c in n.get('children', []): relayout(c)
    L = n.get('layout')
    if not L: return
    ch = [N[c] for c in n['children']]; pt, pr, pb, pl = L['padding']; g = L['gap']; hor = L['mode'] == 'horizontal'
    main = sum((c['width'] if hor else c['height']) for c in ch) + g * max(0, len(ch) - 1)
    cross = max([(c['height'] if hor else c['width']) for c in ch] or [0])
    cw = (main if hor else cross); chh = (cross if hor else main)
    if n['child_layout']['sizing_h'] == 'hug': n['width'] = cw + pl + pr
    if n['child_layout']['sizing_v'] == 'hug': n['height'] = chh + pt + pb
    avail_m = (n['width'] - pl - pr) if hor else (n['height'] - pt - pb); avail_c = (n['height'] - pt - pb) if hor else (n['width'] - pl - pr)
    pos = (pl if hor else pt) + {'min': 0, 'center': (avail_m - main) / 2, 'max': avail_m - main}[L['main_align']]
    for c in ch:
        cs = c['height'] if hor else c['width']; off = {'min': 0, 'center': (avail_c - cs) / 2, 'max': avail_c - cs}[L['cross_align']] + (pt if hor else pl)
        c['transform'][4], c['transform'][5] = (pos, off) if hor else (off, pos)
        pos += (c['width'] if hor else c['height']) + g
def luminance(h):
    c = rgb(h); f = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(c['r']) + 0.7152 * f(c['g']) + 0.0722 * f(c['b'])
def contraste(a, b): la, lb = sorted([luminance(a), luminance(b)], reverse=True); return (la + 0.05) / (lb + 0.05)
