import html, math


def _n(v):
    s = ('%.1f' % v).rstrip('0').rstrip('.')
    return '0' if s == '-0' else s


def _e(s):
    return html.escape(str(s), quote=False)


def _g(seq, i, default):
    return seq[i] if len(seq) > i and seq[i] not in (None, '') else default


def tw(s, size=12, mono=False):
    s = str(s)
    if len(s) > 1 and s[0] == '`' and s[-1] == '`':
        s, mono = s[1:-1], True
    if mono:
        return len(s) * size * 0.6
    w = 0.0
    for ch in s:
        if ch in "il.,:;|!'()[] ":
            w += 0.3
        elif ch in 'mwMW@':
            w += 0.86
        elif ch.isupper():
            w += 0.66
        else:
            w += 0.55
    return w * size


def T(x, y, s, cls='', anchor='middle', size=None, bold=False):
    s = str(s)
    if len(s) > 1 and s[0] == '`' and s[-1] == '`':
        s, cls = s[1:-1], (cls + ' m').strip()
    st = []
    if size:
        st.append('font-size:%spx' % _n(size))
    if bold:
        st.append('font-weight:600')
    return '<text x="%s" y="%s" dy=".35em" text-anchor="%s"%s%s>%s</text>' % (
        _n(x), _n(y), anchor, ' class="%s"' % cls if cls else '',
        ' style="%s"' % ';'.join(st) if st else '', _e(s))


def TL(x, y, s, cls='', anchor='middle', size=12, bold=False, lh=None):
    lines = str(s).split('\n')
    lh = lh or size * 1.3
    y0 = y - lh * (len(lines) - 1) / 2
    return ''.join(T(x, y0 + i * lh, l, cls, anchor, size, bold) for i, l in enumerate(lines))


def R(x, y, w, h, cls, rx=3, style=''):
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" class="%s"%s/>' % (
        _n(x), _n(y), _n(w), _n(h), rx, cls, ' style="%s"' % style if style else '')


def L(x1, y1, x2, y2, cls='l', style=''):
    return '<line x1="%s" y1="%s" x2="%s" y2="%s" class="%s"%s/>' % (
        _n(x1), _n(y1), _n(x2), _n(y2), cls, ' style="%s"' % style if style else '')


def P(d, cls='l', style=''):
    return '<path d="%s" class="%s"%s/>' % (d, cls, ' style="%s"' % style if style else '')


def C(cx, cy, r, cls):
    return '<circle cx="%s" cy="%s" r="%s" class="%s"/>' % (_n(cx), _n(cy), _n(r), cls)


def _head(fx, fy, x, y, k, size=8.5, half=4.2):
    dx, dy = x - fx, y - fy
    ln = math.hypot(dx, dy) or 1
    ux, uy = dx / ln, dy / ln
    bx, by = x - ux * size, y - uy * size
    pts = '%s,%s %s,%s %s,%s' % (_n(x), _n(y), _n(bx - uy * half), _n(by + ux * half),
                                  _n(bx + uy * half), _n(by - ux * half))
    return bx + ux * 1.5, by + uy * 1.5, '<polygon points="%s" class="f%s"/>' % (pts, k)


def A(x1, y1, x2, y2, k='', bend=0.0, ctrl=None, head=True, head2=False, width=None, dash=False):
    if k.endswith('-'):
        k, head = k[:-1], False
    st = []
    if width:
        st.append('stroke-width:%s' % width)
    if dash:
        st.append('stroke-dasharray:5 4')
    if ctrl is None and bend:
        dx, dy = x2 - x1, y2 - y1
        ln = math.hypot(dx, dy) or 1
        ctrl = ((x1 + x2) / 2 - dy / ln * bend, (y1 + y2) / 2 + dx / ln * bend)
    fx, fy = ctrl if ctrl else (x1, y1)
    bx, by = ctrl if ctrl else (x2, y2)
    sx, sy, ex, ey, polys = x1, y1, x2, y2, []
    if head:
        ex, ey, p = _head(fx, fy, x2, y2, k)
        polys.append(p)
    if head2:
        sx, sy, p = _head(bx, by, x1, y1, k)
        polys.append(p)
    if ctrl:
        d = 'M%s %s Q%s %s %s %s' % (_n(sx), _n(sy), _n(ctrl[0]), _n(ctrl[1]), _n(ex), _n(ey))
    else:
        d = 'M%s %s L%s %s' % (_n(sx), _n(sy), _n(ex), _n(ey))
    return P(d, 'l' + k, ';'.join(st)) + ''.join(polys)


class Box:
    def __init__(self):
        self.x0 = self.y0 = float('inf')
        self.x1 = self.y1 = float('-inf')

    def add(self, x0, y0, x1, y1):
        self.x0, self.y0 = min(self.x0, x0), min(self.y0, y0)
        self.x1, self.y1 = max(self.x1, x1), max(self.y1, y1)

    def text(self, x, y, s, anchor='middle', size=12):
        w = max(tw(l, size) for l in str(s).split('\n'))
        h = size * 1.3 * len(str(s).split('\n'))
        a = {'start': 0, 'middle': w / 2, 'end': w}[anchor]
        self.add(x - a, y - h / 2, x - a + w, y + h / 2)


def _wrap(box, body, pad=10):
    dx, dy = pad - box.x0, pad - box.y0
    w = box.x1 - box.x0 + 2 * pad
    h = box.y1 - box.y0 + 2 * pad
    if abs(dx) > 0.01 or abs(dy) > 0.01:
        body = '<g transform="translate(%s %s)">%s</g>' % (_n(dx), _n(dy), body)
    return w, h, body


def _hk(hi):
    out = {}
    for k, lst in (hi or {}).items():
        for i in lst:
            out[tuple(i) if isinstance(i, list) else i] = k
    return out


def _arch(a):
    d = abs(a[1] - a[0])
    return min(10 + 6 * d, 64) + (18 if _g(a, 2, '') else 6)


def r_cells(sp):
    rows = sp['rows'] if 'rows' in sp else [sp]
    ch = sp.get('ch', 34)
    gap = sp.get('gap', 0)
    texts = [str(v) for r in rows for v in r['cells'] if v is not None and not str(v).startswith('~')]
    cw = sp.get('cw') or max(32, max([tw(t, 15, True) + 14 for t in texts] or [0]))
    step = cw + gap
    links = sp.get('links', [])
    rgap = sp.get('rgap', 34 if links else 14)
    box, out, top_layer = Box(), [], []
    y, ycell = 0.0, []
    lx = min(r.get('x', 0) for r in rows) * step - 10

    for r in rows:
        cells, ox = r['cells'], r.get('x', 0)
        idx = r.get('idx', sp.get('idx'))
        ptrs, spans, arcs = r.get('ptrs', []), r.get('spans', []), r.get('arcs', [])
        pu = [p for p in ptrs if _g(p, 3, 'below') == 'above']
        pd = [p for p in ptrs if _g(p, 3, 'below') != 'above']
        su = [s for s in spans if _g(s, 4, 'below') == 'above']
        sd = [s for s in spans if _g(s, 4, 'below') != 'above']
        au = [a for a in arcs if _g(a, 4, 'above') == 'above']
        ad = [a for a in arcs if _g(a, 4, 'above') != 'above']
        ih = 16 if idx is not None else 0
        phu, phd = (30 if pu else 0), (30 if pd else 0)
        shu = 22 * (max([_g(s, 5, 0) for s in su] or [-1]) + 1)
        shd = 22 * (max([_g(s, 5, 0) for s in sd] or [-1]) + 1)
        ahu = max([_arch(a) for a in au] or [0])
        ahd = max([_arch(a) for a in ad] or [0])
        yc = y + ahu + shu + phu + ih
        ycell.append((yc, ih, ox))
        box.add(0, y, 0, y)

        def cx(i, ox=ox):
            return (ox + i) * step

        hk = _hk(r.get('hi'))
        plain, coloured = [], []
        for i, v in enumerate(cells):
            if v is None:
                continue
            s = str(v)
            k = hk.get(i, r.get('k', ''))
            col = k.replace('x', '')
            x = cx(i)
            seg = []
            if s.startswith('~'):
                s = s[1:]
            else:
                seg.append(R(x, yc, cw, ch, 'c' + col, 4 if gap else 0))
            if str(v).startswith('~') and tw(s, 15, True) > cw:
                seg.append(T(x + 2, yc + ch / 2, s, 'v td' if col == 'd' else 'v', 'start'))
                box.add(x, yc, x + 2 + tw(s, 15, True), yc + ch)
            else:
                seg.append(T(x + cw / 2, yc + ch / 2, s, 'v td' if col == 'd' else 'v'))
            if 'x' in k:
                seg.append(L(x + 6, yc + ch - 6, x + cw - 6, yc + 6,
                             'l' + (col if col not in ('', 'd') else 'r'), 'stroke-width:2'))
            (coloured if col else plain).append(''.join(seg))
            box.add(x, yc, x + cw, yc + ch)
        out.extend(plain + coloured)

        if idx is not None:
            for i in range(len(cells)):
                lab = (idx + i) if isinstance(idx, int) else (idx[i] if i < len(idx) else '')
                if lab != '' and lab is not None and cells[i] is not None:
                    out.append(T(cx(i) + cw / 2, yc - 9, lab, 'td', size=11))
        if r.get('label'):
            out.append(T(lx, yc + ch / 2, r['label'], 'tk', 'end', 13))
            box.text(lx, yc + ch / 2, r['label'], 'end', 13)
        if r.get('note'):
            nx = cx(len(cells)) - gap + 12
            out.append(T(nx, yc + ch / 2, r['note'], 'tk', 'start', 13))
            box.text(nx, yc + ch / 2, r['note'], 'start', 13)

        for p in pu + pd:
            at, txt, k = p[0], p[1], _g(p, 2, 'a')
            mx = cx(at) + cw / 2
            if p in pu:
                y1 = yc - ih - 3
                top_layer.append(A(mx, y1 - 14, mx, y1, k) + T(mx, y1 - 22, txt, 't' + k, bold=True))
                box.text(mx, y1 - 22, txt)
            else:
                y1 = yc + ch + 3
                top_layer.append(A(mx, y1 + 14, mx, y1, k) + T(mx, y1 + 22, txt, 't' + k, bold=True))
                box.text(mx, y1 + 22, txt)

        for s in su + sd:
            a, b, txt, k, lane = s[0], s[1], s[2], _g(s, 3, 'a'), _g(s, 5, 0)
            xl, xr = cx(a) + 3, cx(b) + cw - 3
            mx = (xl + xr) / 2
            if s in su:
                by = yc - ih - phu - 6 - 22 * lane
                d, ty = 'M%s %s V%s H%s V%s' % (_n(xl), _n(by + 5), _n(by), _n(xr), _n(by + 5)), by - 9
            else:
                by = yc + ch + phd + 6 + 22 * lane
                d, ty = 'M%s %s V%s H%s V%s' % (_n(xl), _n(by - 5), _n(by), _n(xr), _n(by - 5)), by + 10
            top_layer.append(P(d, 'l' + k) + T(mx, ty, txt, 't' + k))
            box.text(mx, ty, txt)

        for a in au + ad:
            i, j, txt, k = a[0], a[1], _g(a, 2, ''), _g(a, 3, 'b')
            hd = 0 if k.endswith('-') else 1
            k = k.rstrip('-')
            h = min(10 + 6 * abs(j - i), 64)
            sgn = 1 if j > i else -1
            x1, x2 = cx(i) + cw / 2 + 4 * sgn, cx(j) + cw / 2 - 4 * sgn
            if a in au:
                by = yc - ih - 2
                cy, ty = by - 2 * h, by - h - 10
            else:
                by = yc + ch + 2
                cy, ty = by + 2 * h, by + h + 10
            top_layer.append(A(x1, by, x2, by, k, ctrl=((x1 + x2) / 2, cy), head=bool(hd)))
            if txt:
                top_layer.append(T((x1 + x2) / 2, ty, txt, 't' + k))
                box.text((x1 + x2) / 2, ty, txt)
            box.add(min(x1, x2), min(by, by + (cy - by) / 2), max(x1, x2), max(by, by + (cy - by) / 2))

        y = yc + ch + phd + shd + ahd
        box.add(0, y, 0, y)
        y += rgap

    for l in links:
        r1, i1, r2, i2 = l[:4]
        k = _g(l, 4, 'b')
        y1c, _, o1 = ycell[r1]
        y2c, ih2, o2 = ycell[r2]
        x1, x2 = (o1 + i1) * step + cw / 2, (o2 + i2) * step + cw / 2
        top_layer.append(A(x1, y1c + ch + 3, x2, y2c - ih2 - 3, k))
        if _g(l, 5, ''):
            top_layer.append(T((x1 + x2) / 2 + 6, (y1c + ch + y2c - ih2) / 2, l[5], 't' + k, 'start'))
    return _wrap(box, ''.join(out + top_layer))


def r_grid(sp):
    rows = sp['cells']
    nr = len(rows)
    nc = max(len(r) for r in rows)
    blank = sp.get('blank', '')
    show = sp.get('text', True)
    vals = [[None if v is None else str(v) for v in row] for row in rows]
    lab = sp.get('lab', {})
    shown = [s for row in vals for s in row if s is not None and s not in blank] + \
            [str(v) for v in lab.values()]
    cw = sp.get('cw') or max(28, max([tw(s, 14, True) + 12 for s in shown] or [0]))
    rh, chh = sp.get('rh'), sp.get('chh')
    fill, hk = sp.get('fill', {}), _hk(sp.get('hi'))
    box, plain, coloured, texts, top_layer = Box(), [], [], [], []
    box.add(0, 0, nc * cw, nr * cw)
    fs = sp.get('fs', 14)
    for r in range(nr):
        for c in range(len(vals[r])):
            s = vals[r][c]
            if s is None:
                continue
            k = hk.get((r, c), fill.get(s, ''))
            col = k.replace('x', '')
            x, y = c * cw, r * cw
            seg = [R(x, y, cw, cw, 'c' + col, 0)]
            t = lab.get((r, c), s if show and s not in blank else '')
            if t != '' and col != 'w':
                texts.append(T(x + cw / 2, y + cw / 2, t, 'v td' if col == 'd' else 'v', size=fs))
            if 'x' in k:
                seg.append(L(x + 6, y + cw - 6, x + cw - 6, y + 6, 'l' + (col if col not in ('', 'd') else 'r'),
                             'stroke-width:2'))
            (coloured if col else plain).append(''.join(seg))
    if chh is not None:
        for c in range(nc):
            top_layer.append(T(c * cw + cw / 2, -9, chh + c, 'td', size=11))
        box.add(0, -17, 0, 0)
    if rh is not None:
        for r in range(nr):
            top_layer.append(T(-7, r * cw + cw / 2, rh + r, 'td', 'end', 11))
            box.text(-7, r * cw + cw / 2, rh + nr - 1, 'end', 11)
    for rc in sp.get('rects', []):
        r1, c1, r2, c2 = rc[:4]
        k = _g(rc, 4, 'a')
        top_layer.append(R(c1 * cw, r1 * cw, (c2 - c1 + 1) * cw, (r2 - r1 + 1) * cw, 'l' + k, 3,
                           'stroke-width:3'))
        if _g(rc, 5, ''):
            ty = r1 * cw - (28 if chh is not None and r1 == 0 else 11)
            top_layer.append(T((c1 + c2 + 1) * cw / 2, ty, rc[5], 't' + k))
            box.text((c1 + c2 + 1) * cw / 2, ty, rc[5])
    for ar in sp.get('arrows', []):
        r1, c1, r2, c2 = ar[:4]
        k, bend = _g(ar, 4, 'a'), _g(ar, 5, 0)
        x1, y1 = c1 * cw + cw / 2, r1 * cw + cw / 2
        x2, y2 = c2 * cw + cw / 2, r2 * cw + cw / 2
        ln = math.hypot(x2 - x1, y2 - y1) or 1
        t = min(cw * 0.3, ln / 3)
        ux, uy = (x2 - x1) / ln, (y2 - y1) / ln
        top_layer.append(A(x1 + ux * t, y1 + uy * t, x2 - ux * t, y2 - uy * t, k, bend, width=2))
    under = []
    if sp.get('path'):
        pk = sp.get('pk', 'a')
        pts = [(c * cw + cw / 2, r * cw + cw / 2) for r, c in sp['path']]
        under.append('<g style="opacity:.55"><polyline points="%s" class="l%s" '
                     'style="stroke-width:3;stroke-linejoin:round"/>%s%s</g>'
                     % (' '.join('%s,%s' % (_n(x), _n(y)) for x, y in pts[:-1]), pk,
                        A(pts[-2][0], pts[-2][1], pts[-1][0], pts[-1][1], pk, width=3),
                        C(pts[0][0], pts[0][1], 4.5, 'f' + pk)))
    return _wrap(box, ''.join(plain + coloured + under + texts + top_layer))


_OFF = {'n': (0, -1), 's': (0, 1), 'e': (1, 0), 'w': (-1, 0),
        'ne': (.8, -.8), 'nw': (-.8, -.8), 'se': (.8, .8), 'sw': (-.8, .8)}


def _edge_point(nd, tx, ty, extra=0.0):
    x, y, _, shp, hw, hh = nd
    dx, dy = tx - x, ty - y
    ln = math.hypot(dx, dy) or 1
    ux, uy = dx / ln, dy / ln
    if shp == 'c':
        t = hw + extra
    else:
        t = min(hw / abs(ux) if abs(ux) > 1e-6 else 1e9, hh / abs(uy) if abs(uy) > 1e-6 else 1e9) + 2 + extra
    return x + ux * t, y + uy * t


def r_graph(sp):
    unit, rad = sp.get('unit', 60), sp.get('r', 16)
    directed = sp.get('dir', False)
    hk = _hk(sp.get('hi'))
    lab, labk, lp = sp.get('lab', {}), sp.get('labk', 'a'), sp.get('labpos', 'ne')
    info = {}
    box = Box()
    for name, v in sp['nodes'].items():
        x, y = v[0] * unit, v[1] * unit
        txt = str(v[2]) if len(v) > 2 and v[2] is not None else str(name)
        shp = v[3] if len(v) > 3 else sp.get('shape', 'c')
        if shp == 'b':
            hw, hh = max(tw(l, 13) for l in txt.split('\n')) / 2 + 11, 8 * len(txt.split('\n')) + 7
        elif shp == 't':
            hw, hh = tw(txt, 13) / 2 + 3, 10
        else:
            hw = hh = max(rad, tw(txt, 13) / 2 + 6)
        info[name] = [x, y, txt, shp, hw, hh]
        box.add(x - hw, y - hh, x + hw, y + hh)

    ehk = {}
    for k, lst in sp.get('ehi', {}).items():
        for e in lst:
            a, b = e.split('-')
            ehk[(a, b)] = k
            if not directed:
                ehk[(b, a)] = k
    pairs = set((e[0], e[1]) for e in sp.get('edges', []))
    edges_svg, labels_svg = [], []
    for e in sp.get('edges', []):
        a, b = e[0], e[1]
        txt, k, bend = _g(e, 2, ''), _g(e, 3, ehk.get((a, b), '')), _g(e, 4, 0)
        if directed and not bend and (b, a) in pairs:
            bend = 13
        na, nb = info[a], info[b]
        x1, y1, x2, y2 = na[0], na[1], nb[0], nb[1]
        ctrl = None
        if bend:
            dx, dy = x2 - x1, y2 - y1
            ln = math.hypot(dx, dy) or 1
            ctrl = ((x1 + x2) / 2 - dy / ln * bend, (y1 + y2) / 2 + dx / ln * bend)
        tx, ty = ctrl if ctrl else (x2, y2)
        sx, sy = _edge_point(na, tx, ty)
        tx, ty = ctrl if ctrl else (x1, y1)
        ex, ey = _edge_point(nb, tx, ty, 2 if directed else 0)
        kk = k.rstrip('-')
        w = 2.6 if kk and kk not in ('d',) else 1.6
        edges_svg.append(A(sx, sy, ex, ey, k + ('' if directed else '-'), ctrl=ctrl, width=w,
                           dash=_g(e, 5, False)))
        if txt:
            if ctrl:
                mx, my = .25 * sx + .5 * ctrl[0] + .25 * ex, .25 * sy + .5 * ctrl[1] + .25 * ey
            else:
                mx, my = (sx + ex) / 2, (sy + ey) / 2
            labels_svg.append(T(mx, my, txt, 'halo t' + (kk or 'k'), size=12.5, bold=True))
        if ctrl:
            box.add(min(sx, ex, ctrl[0]), min(sy, ey, ctrl[1]), max(sx, ex, ctrl[0]), max(sy, ey, ctrl[1]))

    nodes_svg = []
    for name, (x, y, txt, shp, hw, hh) in info.items():
        k = hk.get(name, sp.get('k', ''))
        if shp == 'c':
            nodes_svg.append(C(x, y, hw, 'c' + k))
        elif shp == 'b':
            nodes_svg.append(R(x - hw, y - hh, 2 * hw, 2 * hh, 'c' + k, 6))
        nodes_svg.append(TL(x, y, txt, 'n' + (' td' if k == 'd' else ''), size=13, lh=16))
        if name in lab:
            lt = lab[name]
            lk = labk
            if isinstance(lt, (list, tuple)):
                lt, lk = lt[0], lt[1]
            pos = lp.get(name, 'ne') if isinstance(lp, dict) else lp
            ox, oy = _OFF[pos]
            lx, ly = x + ox * (hw + 9), y + oy * (hh + 9)
            anc = 'start' if ox > 0.1 else ('end' if ox < -0.1 else 'middle')
            labels_svg.append(T(lx, ly, lt, 'halo t' + lk, anc, 12.5, True))
            box.text(lx, ly, lt, anc, 12.5)
    return _wrap(box, ''.join(edges_svg + nodes_svg + labels_svg))


def _parse_tree(s):
    pos = [0]

    def node():
        j = pos[0]
        while pos[0] < len(s) and s[pos[0]] not in '[],':
            pos[0] += 1
        name, kids = s[j:pos[0]].strip(), []
        if pos[0] < len(s) and s[pos[0]] == '[':
            pos[0] += 1
            while True:
                kids.append(node())
                c = s[pos[0]]
                pos[0] += 1
                if c == ']':
                    break
        return name, kids
    return node()


def r_tree(sp):
    root = _parse_tree(sp['tree'])
    sx, sy = sp.get('sx', 0.8), sp.get('sy', 1.0)
    nodes, edges, seen, leaf = {}, [], {}, [0]
    elab = sp.get('elab', {})

    def uid(name):
        if '#' in name:
            return name
        seen[name] = seen.get(name, 0) + 1
        return name if seen[name] == 1 else '%s#%d' % (name, seen[name])

    def walk(t, d):
        name, kids = t
        nid = uid(name)
        if kids:
            res = [walk(k, d + 1) for k in kids]
            x = (res[0][1] + res[-1][1]) / 2
            for cid, _ in res:
                edges.append((nid, cid, elab.get('%s-%s' % (nid, cid), '')))
        else:
            x = leaf[0]
            leaf[0] += 1
        nodes[nid] = [x * sx, d * sy, name.split('#')[0]]
        return nid, x
    walk(root, 0)
    g = dict(sp)
    g['nodes'], g['edges'] = nodes, edges
    return r_graph(g)


def r_flow(sp):
    steps, kk, notes = sp['steps'], sp.get('k', {}), sp.get('notes', {})
    vert = sp.get('dir') == 'v'
    dims = []
    for s in steps:
        lines = s.split('\n')
        dims.append((max(tw(l, 13) for l in lines) + 26, 17 * len(lines) + 16))
    box, out = Box(), []
    pos = []
    if not vert:
        hmax = max(h for _, h in dims)
        x = 0.0
        for i, (w, h) in enumerate(dims):
            pos.append((x, -h / 2, w, h))
            if i + 1 < len(dims):
                x += w + max(40, tw(notes.get(i, ''), 11) + 18)
        for i in range(len(dims) - 1):
            x1 = pos[i][0] + pos[i][2] + 3
            x2 = pos[i + 1][0] - 3
            out.append(A(x1, 0, x2, 0, ''))
            if i in notes:
                out.append(T((x1 + x2) / 2, -11, notes[i], 'td', size=11))
                box.text((x1 + x2) / 2, -11, notes[i], size=11)
        box.add(0, -hmax / 2, x + dims[-1][0], hmax / 2)
        if sp.get('back'):
            i, j, txt = sp['back']
            xi, xj = pos[i][0] + pos[i][2] / 2, pos[j][0] + pos[j][2] / 2
            yb = hmax / 2 + 20
            out.append(P('M%s %s V%s H%s' % (_n(xi), _n(pos[i][1] + pos[i][3] + 3), _n(yb), _n(xj)), 'l'))
            out.append(A(xj, yb, xj, pos[j][1] + pos[j][3] + 3, ''))
            out.append(T((xi + xj) / 2, yb + 11, txt, 'td', size=11))
            box.text((xi + xj) / 2, yb + 11, txt, size=11)
    else:
        wmax = max(w for w, _ in dims)
        y = 0.0
        for i, (w, h) in enumerate(dims):
            pos.append((-w / 2, y, w, h))
            if i + 1 < len(dims):
                y += h + 32
        for i in range(len(dims) - 1):
            y1 = pos[i][1] + pos[i][3] + 3
            y2 = pos[i + 1][1] - 3
            out.append(A(0, y1, 0, y2, ''))
            if i in notes:
                out.append(T(10, (y1 + y2) / 2, notes[i], 'td', 'start', 11))
                box.text(10, (y1 + y2) / 2, notes[i], 'start', 11)
        box.add(-wmax / 2, 0, wmax / 2, y + dims[-1][1])
    for i, (x, y, w, h) in enumerate(pos):
        out.append(R(x, y, w, h, 'c' + kk.get(i, ''), 7))
        out.append(TL(x + w / 2, y + h / 2, steps[i], 'tk', size=13, lh=17))
    return _wrap(box, ''.join(out))


def r_bars(sp):
    vals = sp['vals']
    labels = sp.get('labels', [''] * len(vals))
    texts = sp.get('texts', [str(v) for v in vals])
    H, bw = sp.get('h', 110), sp.get('bw', 34)
    vmax = sp.get('max') or max(vals) or 1
    hk = _hk(sp.get('hi'))
    slot = max([bw + 14] + [tw(l, 11) + 10 for lab in labels for l in str(lab).split('\n')])
    box, out = Box(), []
    n = len(vals)
    out.append(L(-4, H, n * slot + 4, H, 'l'))
    for i, v in enumerate(vals):
        x = i * slot + (slot - bw) / 2
        h = H * v / vmax
        out.append(R(x, H - h, bw, h, 'c' + hk.get(i, sp.get('k', 'b')), 2))
        out.append(T(x + bw / 2, H - h - 9, texts[i], 'tk halo', size=12))
        if labels[i] != '':
            nl = len(str(labels[i]).split('\n'))
            out.append(TL(x + bw / 2, H + 9 + 7 * nl, labels[i], 'td', size=11, lh=14))
            box.add(x, H, x + bw, H + 12 + 14 * nl)
        box.add(x, H - h - 18, x + bw, H)
    if sp.get('ref'):
        rv, rt = sp['ref']
        y = H - H * rv / vmax
        out.append(L(-4, y, n * slot + 4, y, 'lr', 'stroke-dasharray:5 4'))
        out.append(T(n * slot + 10, y, rt, 'tr', 'start', 12))
        box.text(n * slot + 10, y, rt, 'start')
    box.add(-4, 0, n * slot + 4, H)
    return _wrap(box, ''.join(out))


def r_line(sp):
    series = sp['series']
    xl = sp.get('x', [])
    n = max(len(s['pts']) for s in series)
    dx, H = sp.get('dx', 30), sp.get('h', 110)
    allv = [v for s in series for v in s['pts']]
    lo = sp.get('lo', min(0, min(allv)))
    hi = sp.get('hi', max(allv))
    hi = hi if hi != lo else lo + 1

    def X(i):
        return i * dx

    def Y(v):
        return (hi - v) / (hi - lo) * H
    box, out = Box(), []
    box.add(-6, Y(hi), X(n - 1) + 6, Y(lo))
    for v in sorted(set([lo, hi] + ([0] if lo < 0 < hi else []))):
        out.append(L(-6, Y(v), X(n - 1) + 6, Y(v), 'ld' if v not in (0,) else 'l'))
        out.append(T(-12, Y(v), v, 'td', 'end', 11))
        box.text(-12, Y(v), v, 'end', 11)
    for i in range(n):
        if i < len(xl) and xl[i] != '':
            out.append(T(X(i), Y(lo) + 14, xl[i], 'td', size=11))
            box.text(X(i), Y(lo) + 14, xl[i], size=11)
    for m in sp.get('marks', []):
        out.append(L(X(m[0]), Y(hi) - 4, X(m[0]), Y(lo), 'la', 'stroke-dasharray:4 3'))
        if _g(m, 1, ''):
            out.append(T(X(m[0]), Y(hi) - 12, m[1], 'ta'))
            box.text(X(m[0]), Y(hi) - 12, m[1])
    for s in series:
        k = s.get('k', 'a')
        pts = s['pts']
        out.append('<polyline points="%s" class="l%s" style="stroke-width:2.2;stroke-linejoin:round"/>'
                   % (' '.join('%s,%s' % (_n(X(i)), _n(Y(v))) for i, v in enumerate(pts)), k))
        hk = _hk(s.get('hi'))
        for i, v in enumerate(pts):
            out.append(C(X(i), Y(v), 4.5 if i in hk else 3, 'f' + hk.get(i, k)))
            if s.get('vals'):
                out.append(T(X(i), Y(v) - 11, v, 'tk halo', size=11))
                box.text(X(i), Y(v) - 11, v, size=11)
        if s.get('name'):
            out.append(T(X(len(pts) - 1) + 10, Y(pts[-1]), s['name'], 't' + k, 'start', 12, True))
            box.text(X(len(pts) - 1) + 10, Y(pts[-1]), s['name'], 'start')
    return _wrap(box, ''.join(out))


def r_plane(sp):
    w, h = sp.get('w', 8), sp.get('h', 6)
    x0, y0 = sp.get('x0', 0), sp.get('y0', 0)
    u = sp.get('unit', 30)
    pts = sp.get('pts', {})

    def X(x):
        return (x - x0) * u

    def Y(y):
        return (y0 + h - y) * u

    def at(p):
        q = pts[p] if isinstance(p, str) else p
        return X(q[0]), Y(q[1])
    box, out, top = Box(), [], []
    box.add(0, 0, w * u, h * u)
    for i in range(w + 1):
        out.append(L(i * u, 0, i * u, h * u, 'ld'))
    for j in range(h + 1):
        out.append(L(0, j * u, w * u, j * u, 'ld'))
    ax = X(0) if x0 <= 0 <= x0 + w else 0
    ay = Y(0) if y0 <= 0 <= y0 + h else h * u
    out.append(L(0, ay, w * u, ay, 'l', 'stroke-width:1.6'))
    out.append(L(ax, 0, ax, h * u, 'l', 'stroke-width:1.6'))
    tick = sp.get('tick', 1 if max(w, h) <= 10 else 2)
    for i in range(w + 1):
        v = x0 + i
        if v % tick == 0:
            out.append(T(X(v), ay + 11, v, 'td', size=10))
    for j in range(h + 1):
        v = y0 + j
        if v % tick == 0 and (v != 0 or ax != X(0)):
            out.append(T(ax - 7, Y(v), v, 'td', 'end', 10))
    box.add(-20, 0, w * u, h * u + 20)
    for rc in sp.get('rects', []):
        (ax1, ay1), (ax2, ay2) = at(rc[:2]), at(rc[2:4])
        k = _g(rc, 4, 'a')
        out.append(R(min(ax1, ax2), min(ay1, ay2), abs(ax2 - ax1), abs(ay2 - ay1), 'c%s op' % k, 0))
        if _g(rc, 5, ''):
            top.append(T((ax1 + ax2) / 2, (ay1 + ay2) / 2, rc[5], 'halo t' + k, size=12, bold=True))
    for pg in sp.get('polys', []):
        ps = [at(p) for p in pg[0]]
        out.append('<polygon points="%s" class="c%s op"/>' % (
            ' '.join('%s,%s' % (_n(x), _n(y)) for x, y in ps), _g(pg, 1, 'a')))
    for ci in sp.get('circles', []):
        cx, cy = at(ci[:2])
        out.append(C(cx, cy, ci[2] * u, 'l' + _g(ci, 3, 'b')))
    for s in sp.get('segs', []):
        (x1, y1), (x2, y2) = at(s[0]), at(s[1])
        st = 'stroke-width:2.2' + (';stroke-dasharray:5 4' if _g(s, 3, False) else '')
        top.append(L(x1, y1, x2, y2, 'l' + _g(s, 2, 'a'), st))
    for s in sp.get('arrows', []):
        (x1, y1), (x2, y2) = at(s[0]), at(s[1])
        top.append(A(x1, y1, x2, y2, _g(s, 2, 'a'), width=2.2))
    for name, q in pts.items():
        x, y = X(q[0]), Y(q[1])
        k = _g(q, 4, 'a')
        top.append(C(x, y, 4, 'f' + k))
        txt = _g(q, 2, name)
        if txt != '-':
            ox, oy = _OFF[_g(q, 3, 'ne')]
            lx, ly = x + ox * 10, y + oy * 11
            anc = 'start' if ox > 0.1 else ('end' if ox < -0.1 else 'middle')
            top.append(T(lx, ly, txt, 'halo t' + k, anc, 12.5, True))
            box.text(lx, ly, txt, anc, 12.5)
    return _wrap(box, ''.join(out + top))


def r_ring(sp):
    vals = [str(v) for v in (sp.get('cells') or range(sp['n']))]
    n = len(vals)
    r = sp.get('r', 16)
    RR = sp.get('R', max(54, n * (2 * r + 8) / (2 * math.pi)))
    idx = sp.get('idx')
    hk = _hk(sp.get('hi'))
    box, out, top = Box(), [], []

    def ang(i):
        return -math.pi / 2 + 2 * math.pi * i / n

    def pt(i, rad):
        return rad * math.cos(ang(i)), rad * math.sin(ang(i))
    ro = RR + r + (24 if idx is not None else 10)
    for a in sp.get('arcs', []):
        i, j, k, txt, mode = a[0], a[1], _g(a, 2, 'a'), _g(a, 3, ''), _g(a, 4, 'out')
        if mode == 'chord':
            (x1, y1), (x2, y2) = pt(i, RR), pt(j, RR)
            ln = math.hypot(x2 - x1, y2 - y1) or 1
            ux, uy = (x2 - x1) / ln, (y2 - y1) / ln
            top.append(A(x1 + ux * (r + 2), y1 + uy * (r + 2), x2 - ux * (r + 3), y2 - uy * (r + 3), k,
                         bend=-14, width=2))
            continue
        t1 = ang(i) + (r + 2) / ro
        t2 = ang(j) - (r + 2) / ro
        while t2 <= t1:
            t2 += 2 * math.pi
        sx, sy = ro * math.cos(t1), ro * math.sin(t1)
        ex, ey = ro * math.cos(t2), ro * math.sin(t2)
        tx, ty = -math.sin(t2), math.cos(t2)
        bx, by, poly = _head(ex - tx * 10, ey - ty * 10, ex, ey, k)
        big = 1 if t2 - t1 > math.pi else 0
        top.append(P('M%s %s A%s %s 0 %d 1 %s %s' % (_n(sx), _n(sy), _n(ro), _n(ro), big, _n(bx), _n(by)),
                     'l' + k, 'stroke-width:2') + poly)
        if txt:
            tm = (t1 + t2) / 2
            lx, ly = (ro + 14) * math.cos(tm), (ro + 14) * math.sin(tm)
            anc = 'start' if math.cos(tm) > 0.3 else ('end' if math.cos(tm) < -0.3 else 'middle')
            top.append(T(lx, ly, txt, 't' + k, anc, 12, True))
            box.text(lx, ly, txt, anc)
        box.add(-ro - 4, -ro - 4, ro + 4, ro + 4)
    for i, v in enumerate(vals):
        x, y = pt(i, RR)
        k = hk.get(i, '')
        out.append(C(x, y, r, 'c' + k))
        out.append(T(x, y, v, 'v' + (' td' if k == 'd' else ''), size=14))
        box.add(x - r, y - r, x + r, y + r)
        if idx is not None:
            lx, ly = pt(i, RR + r + 10)
            out.append(T(lx, ly, idx + i, 'td', size=11))
            box.add(lx - 8, ly - 8, lx + 8, ly + 8)
    if sp.get('center'):
        out.append(TL(0, 0, sp['center'], 'tk', size=13))
    return _wrap(box, ''.join(out + top))


def r_stack(sp):
    stacks, ops = sp['stacks'], sp.get('ops', [])
    items = [str(v) for s in stacks for v in s['items']]
    cw = sp.get('cw') or max(44, max([tw(t, 14, True) + 22 for t in items] or [0]))
    ch = 28
    cap = sp.get('cap') or max(len(s['items']) for s in stacks)
    H = cap * ch + 6
    box, out = Box(), []
    x = 0.0
    for si, s in enumerate(stacks):
        out.append(P('M%s 0 V%s H%s V0' % (_n(x - 5), _n(H), _n(x + cw + 5)), 'l', 'stroke-width:2.2'))
        hk = _hk(s.get('hi'))
        for i, v in enumerate(s['items']):
            y = H - 3 - (i + 1) * ch
            out.append(R(x, y + 1, cw, ch - 2, 'c' + hk.get(i, s.get('k', '')), 3))
            out.append(T(x + cw / 2, y + ch / 2, v, 'v', size=14))
        if s.get('title'):
            out.append(T(x + cw / 2, H + 15, s['title'], 'tk', size=12.5))
            box.text(x + cw / 2, H + 15, s['title'], size=12.5)
        box.add(x - 6, -4, x + cw + 6, H + 2)
        if si + 1 < len(stacks):
            op = ops[si] if si < len(ops) else ''
            g = max(54, tw(op, 12) + 26)
            out.append(A(x + cw + 12, H / 2, x + cw + g - 12, H / 2, 'a'))
            if op:
                out.append(T(x + cw + g / 2, H / 2 - 13, op, 'ta', size=12))
            x += cw + g
    return _wrap(box, ''.join(out))


def r_dots(sp):
    n, g = sp['n'], sp['g']
    full, rem = divmod(n, g)
    st, dr = 17, 5.5
    box, out = Box(), []
    x = 0.0
    for i in range(full):
        w = g * st + 8
        out.append(R(x, 0, w, st + 12, 'cb', 8))
        for j in range(g):
            out.append(C(x + 4 + st / 2 + j * st, (st + 12) / 2, dr, 'fb'))
        out.append(T(x + w / 2, st + 26, sp.get('glabel', 'group %d') % (i + 1), 'td', size=11))
        box.add(x, 0, x + w, st + 32)
        x += w + 12
    for j in range(rem):
        out.append(C(x + st / 2 + j * st, (st + 12) / 2, dr, 'fa'))
    if rem:
        out.append(T(x + rem * st / 2, st + 26, sp.get('rlabel', 'left over'), 'ta', size=11))
        box.text(x + rem * st / 2, st + 26, sp.get('rlabel', 'left over'), size=11)
        box.add(x, 0, x + rem * st, st + 12)
    return _wrap(box, ''.join(out))


_SEG = {
    'a': (0, 0, 1, 0), 'b': (1, 0, 1, 1), 'c': (1, 1, 1, 2), 'd': (0, 2, 1, 2),
    'e': (0, 1, 0, 2), 'f': (0, 0, 0, 1), 'g': (0, 1, 1, 1)}
_DIG = {'0': 'abcdef', '1': 'bc', '2': 'abged', '3': 'abgcd', '4': 'fgbc', '5': 'afgcd',
        '6': 'afgedc', '7': 'abc', '8': 'abcdefg', '9': 'abcdfg'}


def r_seg7(sp):
    digits = sp['digits']
    s = sp.get('size', 26)
    lab = sp.get('lab', False)
    on = sp.get('on', {})
    box, out = Box(), []
    x = 0.0
    for d in digits:
        k = on.get(d, 'a')
        for seg, (x1, y1, x2, y2) in _SEG.items():
            lit = seg in _DIG[d]
            out.append(L(x + x1 * s, y1 * s, x + x2 * s, y2 * s, 'l' + (k if lit else 'd'),
                         'stroke-width:%s;stroke-linecap:round' % (5 if lit else 3)))
            if lab:
                mx, my = x + (x1 + x2) / 2 * s, (y1 + y2) / 2 * s
                if x1 == x2:
                    ox, oy = (-11 if x1 == 0 else 11), 0
                else:
                    ox, oy = 0, {0: -10, 1: -9, 2: 10}[y1]
                out.append(T(mx + ox, my + oy, 'abcdefg'.index(seg) if lab == 'num' else seg, 'td', size=11))
        box.add(x - (14 if lab else 4), -(14 if lab else 4), x + s + (14 if lab else 4), 2 * s + (14 if lab else 4))
        x += s + (40 if lab else 20)
    return _wrap(box, ''.join(out))


def r_panels(sp):
    items, ops = sp['panels'], sp.get('ops', [])
    arrow, vert = sp.get('arrow', True), sp.get('dir') == 'v'
    gap = sp.get('gap', 46 if arrow else 18)
    rs = [RENDER[p[0]](p[1]) for p in items]
    titles = [p[2] if len(p) > 2 else '' for p in items]
    out = []
    if not vert:
        hmax = max(h for _, h, _ in rs)
        x = 0.0
        for i, (w, h, body) in enumerate(rs):
            out.append('<g transform="translate(%s %s)">%s</g>' % (_n(x), _n((hmax - h) / 2), body))
            if titles[i]:
                out.append(TL(x + w / 2, hmax + 10, titles[i], 'tk', size=12.5))
            if i + 1 < len(rs):
                op = ops[i] if i < len(ops) else ''
                g = max(gap, tw(op, 12) + 22)
                if arrow:
                    out.append(A(x + w + 2, hmax / 2, x + w + g - 2, hmax / 2, 'a', width=1.8))
                    if op:
                        out.append(T(x + w + g / 2, hmax / 2 - 13, op, 'ta', size=12))
                x += w + g
            else:
                x += w
        tl = max([len(t.split('\n')) for t in titles if t] or [0])
        return x, hmax + (6 + 16 * tl if tl else 0), ''.join(out)
    wmax = max(w for w, _, _ in rs)
    y = 0.0
    for i, (w, h, body) in enumerate(rs):
        if titles[i]:
            out.append(T(wmax / 2, y + 8, titles[i], 'tk', size=12.5))
            y += 16
        out.append('<g transform="translate(%s %s)">%s</g>' % (_n((wmax - w) / 2), _n(y), body))
        y += h
        if i + 1 < len(rs):
            if arrow:
                out.append(A(wmax / 2, y + 2, wmax / 2, y + gap - 2, 'a', width=1.8))
                op = ops[i] if i < len(ops) else ''
                if op:
                    out.append(T(wmax / 2 + 12, y + gap / 2, op, 'ta', 'start', 12))
            y += gap
    return wmax, y, ''.join(out)


def r_raw(sp):
    return sp['w'], sp['h'], sp['body']


RENDER = {'cells': r_cells, 'grid': r_grid, 'graph': r_graph, 'tree': r_tree, 'flow': r_flow,
          'bars': r_bars, 'line': r_line, 'plane': r_plane, 'ring': r_ring, 'stack': r_stack,
          'dots': r_dots, 'seg7': r_seg7, 'panels': r_panels, 'raw': r_raw}


def render(kind, spec, label=''):
    w, h, body = RENDER[kind](spec)
    w, h = math.ceil(w), math.ceil(h)
    sc = spec.get('scale', 1)
    return ('<svg class="fsvg" viewBox="0 0 %d %d" width="%s" height="%s" role="img" aria-label="%s">%s</svg>'
            % (w, h, _n(w * sc), _n(h * sc), html.escape(label, quote=True), body))
