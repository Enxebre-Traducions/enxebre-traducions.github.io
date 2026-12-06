#!/usr/bin/env python3
"""Clon mínimo de BMP2Tile (Maxim) para Linux: lo que usa el makefile de la retraducción de Phantasy Star.
El BMP2Tile original es C# con System.Drawing (solo Windows); aquí, la misma lógica (Converter.cs, Tile.cs,
Tilemap.cs, Palette.cs) en Python + los compresores originales compilados como .so (lib/).
Acciones (en orden, como el original): <imagen|.bin> -noremovedupes -removedupes -mirror -nomirror -tileoffset N
-excludeindices 1,5-9 -tilerange a-b -palsms -fullpalette -savetiles f -savetilemap f -savepalette f"""
import sys, os, struct, zlib, ctypes

LIB = os.path.join(os.path.dirname(os.path.realpath(__file__)), 'lib')


def leer_png(f):
    """(ancho, alto, índices[], paleta[(r,g,b)]) de un PNG con paleta (o gris de 1 bit)."""
    from PIL import Image
    im = Image.open(f)
    # paleta EXACTA del PLTE (Pillow la rellena a 256)
    d = open(f, 'rb').read(); pal = []
    p = 8
    while p < len(d):
        n, t = struct.unpack('>I4s', d[p:p + 8])
        if t == b'PLTE':
            c = d[p + 8:p + 8 + n]; pal = [tuple(c[i:i + 3]) for i in range(0, n, 3)]
        p += 12 + n
    if im.mode == 'P':
        px = list(im.get_flattened_data() if hasattr(im, 'get_flattened_data') else im.getdata())
    elif im.mode in ('1', 'L'):
        px = [1 if v else 0 for v in (im.get_flattened_data() if hasattr(im, 'get_flattened_data') else im.getdata())]
        pal = pal or [(0, 0, 0), (255, 255, 255)]
    else:
        raise SystemExit('%s: la imagen no tiene paleta (%s)' % (f, im.mode))
    return im.width, im.height, px, pal


def leer_bin(f):
    data = open(f, 'rb').read()
    assert len(data) % 32 == 0, '%s no es múltiplo de 32' % f
    h = len(data) // 32 * 8
    px = []
    for y in range(h):
        row = data[y * 4:y * 4 + 4]
        for x in range(8):
            px.append(sum(((row[b] >> (7 - x)) & 1) << b for b in range(4)))
    return 8, h, px, [(255, 0, 0), (255, 255, 255)]


class Tile:
    def __init__(self, data):
        self.sprite = any(x > 15 for x in data)
        self.d = [x & 0xf for x in data]

    def planar(self):
        out = bytearray()
        for r in range(0, 64, 8):
            for s in range(4):
                v = 0
                for x in range(8): v = (v << 1) | ((self.d[r + x] >> s) & 1)
                out.append(v)
        return bytes(out)

    def hf(self): return [self.d[y * 8 + 7 - x] for y in range(8) for x in range(8)]
    def vf(self): return [self.d[(7 - y) * 8 + x] for y in range(8) for x in range(8)]
    def hvf(self): return [self.d[(7 - y) * 8 + 7 - x] for y in range(8) for x in range(8)]

    def compare(self, c, mirror):
        if self.d == c.d: return 'id'
        if mirror:
            if self.d == c.hf(): return 'h'
            if self.d == c.vf(): return 'v'
            if self.d == c.hvf(): return 'hv'
        return None


class Entry:
    def __init__(self, i, sprite=False):
        self.i, self.h, self.v, self.pri, self.spr = i, False, False, False, sprite

    def value(self):
        return (self.i & 0x1ff) | (self.h << 9) | (self.v << 10) | (self.spr << 11) | (self.pri << 12)


class Conv:
    def __init__(self):
        self.f = None; self.dedup = True; self.mirror = True; self.offset = 0
        self.excl = []; self.rango = (0, 1 << 30); self.full = False
        self.reset()

    def reset(self):
        self.tiles = None; self.tmap = None; self.opt = False; self.usados = set()

    def cargar(self):
        if self.tiles is not None: return
        w, h, px, pal = leer_bin(self.f) if self.f.endswith('.bin') else leer_png(self.f)
        assert w % 8 == 0 and h % 8 == 0, 'tamaño no múltiplo de 8'
        self.w, self.h, self.pal = w, h, pal
        self.tiles = []
        for ty in range(0, h, 8):
            for tx in range(0, w, 8):
                d = [px[(ty + y) * w + tx + x] for y in range(8) for x in range(8)]
                if max(d) > 31: raise SystemExit('usa más de 32 colores en %d,%d' % (tx, ty))
                if max(d) > 15 and not self.elegir_paleta(d):
                    raise SystemExit('mezcla las dos paletas en %d,%d' % (tx, ty))
                self.usados |= set(d)
                self.tiles.append(Tile(d))
        self.tmap = [Entry(self.offset + k, self.tiles[k].sprite) for k in range(len(self.tiles))]

    def elegir_paleta(self, d):
        if min(d) > 15: return True
        p = self.pal[:32]
        for lo, hi in ((16, 31), (0, 15)):
            rng = list(range(lo, min(hi, len(p) - 1) + 1)); nd = []
            for b in d:
                if b < lo or b > hi:
                    cand = [k for k in rng if p[k] == p[b]]
                    if not cand: break
                    b = cand[0]
                nd.append(b)
            else:
                d[:] = nd; return True
        return False

    def optimizar(self):
        self.cargar()
        if self.opt or not self.dedup: return
        i = 0
        while i < len(self.tiles):
            t = self.tiles[i]; ti = i + self.offset; j = i + 1
            while j < len(self.tiles):
                m = t.compare(self.tiles[j], self.mirror)
                if m is None: j += 1; continue
                del self.tiles[j]
                rep = j + self.offset
                for e in self.tmap:
                    if e.i == rep:
                        e.i = ti
                        if m in ('h', 'hv'): e.h = True
                        if m in ('v', 'hv'): e.v = True
                    elif e.i > rep:
                        e.i -= 1
            i += 1
        self.opt = True

    def comprimir(self, fn, ext, *args):
        if ext == 'bin': return args[0]
        lib = ctypes.CDLL(os.path.join(LIB, 'libgfxcomp_%s.so' % {'psgcompr': 'phantasystargaiden', 'pscompr': 'phantasystar'}[ext]))
        f = getattr(lib, fn); f.restype = ctypes.c_int32
        size = 16 * 1024
        while size <= 1024 * 1024:
            dest = ctypes.create_string_buffer(size)
            r = f(*args[1:], dest, ctypes.c_uint32(size))
            if r < 0: break
            if r > 0: return dest.raw[:r]
            size *= 2
        raise SystemExit('fallo al comprimir')

    def savetiles(self, fn):
        self.optimizar()
        ts = self.tiles[self.rango[0]:min(len(self.tiles), self.rango[1] + 1)]
        src = b''.join(t.planar() for t in ts)
        ext = fn.rsplit('.', 1)[1].lower()
        out = self.comprimir('compressTiles', ext, src, src, ctypes.c_uint32(len(ts)))
        open(fn, 'wb').write(out)

    def savetilemap(self, fn):
        self.optimizar()
        tm = [Entry(e.i, e.spr) for e in self.tmap]
        for a, b in zip(tm, self.tmap): a.h, a.v, a.pri = b.h, b.v, b.pri
        for ex in self.excl:              # como el original: acumulativo, en orden de inserción
            for e in tm:
                if e.i >= ex: e.i += 1
        src = b''.join(struct.pack('<H', e.value()) for e in tm)
        ext = fn.rsplit('.', 1)[1].lower()
        out = self.comprimir('compressTilemap', ext, src, src, ctypes.c_uint32(self.w // 8), ctypes.c_uint32(self.h // 8))
        open(fn, 'wb').write(out)

    def savepalette(self, fn):
        self.cargar()
        alto = max(self.usados)
        pal = list(self.pal)
        if self.full:
            req = 32 if alto > 15 else 16
            pal = (pal + [(0, 0, 0)] * req)[:req]
        else:
            pal = pal[:alto + 1]
        ch = lambda b: 0 if b < 56 else 1 if b < 122 else 2 if b < 188 else 3
        open(fn, 'wb').write(bytes((ch(b) << 4) | (ch(g) << 2) | ch(r) for r, g, b in pal))


def main(a):
    c = Conv(); k = 0
    while k < len(a):
        x = a[k]; k += 1
        if not x.startswith('-'): c.f = x; c.reset(); continue
        o = x.lstrip('-').lower()
        if o == 'loadimage': c.f = a[k]; k += 1; c.reset()
        elif o in ('noremovedupes', 'noremoveduplicates'): c.dedup = False
        elif o in ('removedupes', 'removeduplicates'): c.dedup = True
        elif o in ('mirror', 'usemirroring'): c.mirror = True
        elif o in ('nomirror', 'nomirroring'): c.mirror = False
        elif o == 'tileoffset': c.offset = int(a[k]); k += 1
        elif o == 'excludeindices':
            for r in a[k].split(','):
                if '-' in r:
                    s, e = map(int, r.split('-')); c.excl += [i for i in range(s, e + 1) if i not in c.excl]
                elif int(r) not in c.excl: c.excl.append(int(r))
            k += 1
        elif o == 'tilerange': s, e = map(int, a[k].split('-')); c.rango = (s, e); k += 1
        elif o in ('palsms', 'smspalette'): pass
        elif o == 'fullpalette': c.full = True
        elif o == 'minimumpalette': c.full = False
        elif o == 'savetiles': c.savetiles(a[k]); k += 1
        elif o == 'savetilemap': c.savetilemap(a[k]); k += 1
        elif o == 'savepalette': c.savepalette(a[k]); k += 1
        else: raise SystemExit('opción no soportada: ' + x)


if __name__ == '__main__':
    main(sys.argv[1:])
