"""Images du site juge : picto, icônes d'application, image de partage."""
import math, os, subprocess, sys
from fontTools.ttLib import TTFont

OUT = sys.argv[1]
# polices du site, converties pour cairo
fd = os.path.expanduser('~/.fonts'); os.makedirs(fd, exist_ok=True)
for n in ['barlow-condensed-latin-700-normal', 'inter-latin-500-normal']:
    f = TTFont(OUT + '/fonts/' + n + '.woff2'); f.flavor = None; f.save(fd + '/' + n + '.ttf')
subprocess.run(['fc-cache', '-f'], check=False)
import cairocffi as cairo
from PIL import Image
NAVY = (0x1b/255, 0x3d/255, 0x8f/255)
RED = (0xa6/255, 0x1e/255, 0x4d/255)
ACC = '#A61E4D'


def jacket(cx, cy, s, cr, col=RED):
    """Veste rouge d'arbitre, centrée en (cx, cy), largeur ~ s."""
    u = s / 100.0
    def P(x, y): return cx + x * u, cy + y * u
    cr.new_path()
    pts = [(-18, -42), (-34, -36), (-48, -22), (-54, 30), (-44, 32), (-38, 0), (-36, 44), (36, 44), (38, 0), (44, 32), (54, 30), (48, -22), (34, -36), (18, -42)]
    cr.move_to(*P(*pts[0]))
    for p in pts[1:]: cr.line_to(*P(*p))
    cr.line_to(*P(0, -14)); cr.close_path()
    cr.set_source_rgb(*col); cr.fill()
    # col en V (chemise blanche) et revers
    cr.move_to(*P(-18, -42)); cr.line_to(*P(0, -14)); cr.line_to(*P(18, -42)); cr.line_to(*P(8, -42)); cr.line_to(*P(0, -28)); cr.line_to(*P(-8, -42)); cr.close_path()
    cr.set_source_rgb(1, 1, 1); cr.fill()
    cr.set_line_width(2.2 * u); cr.set_source_rgb(1, 1, 1)
    cr.move_to(*P(-18, -42)); cr.line_to(*P(-10, -10)); cr.line_to(*P(0, -14)); cr.stroke()
    cr.move_to(*P(18, -42)); cr.line_to(*P(10, -10)); cr.line_to(*P(0, -14)); cr.stroke()
    # boutons
    for y in (6, 22):
        cr.arc(*P(0, y), 3 * u, 0, 2 * math.pi); cr.fill()
    # écusson
    cr.rectangle(*P(-30, -6), 12 * u, 9 * u); cr.fill()


def picto(size):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size); cr = cairo.Context(s)
    c = size / 2; r = size * 0.43
    cr.set_line_width(size * 0.035); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgb(*NAVY)
    cr.arc(c, c, r, math.radians(-60), math.radians(235)); cr.stroke()
    jacket(c, c * 1.04, size * 0.62, cr)
    return s


def save(surf, path):
    surf.write_to_png(path)


os.makedirs(OUT + '/img/app', exist_ok=True); os.makedirs(OUT + '/img/partage', exist_ok=True)
p = picto(256); save(p, OUT + '/img/picto-juge.png')
Image.open(OUT + '/img/picto-juge.png').save(OUT + '/img/picto-juge.webp', quality=90)
fav = picto(96); save(fav, OUT + '/img/favicon-juge.png')


def app(size, maskable=False, apple=False):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, size, size); cr = cairo.Context(s)
    cr.set_source_rgb(*RED); cr.paint()
    k = 0.8 if maskable else 1.0
    c = size / 2; cy = size * (0.43 if not maskable else 0.45); r = size * 0.27 * k
    cr.set_source_rgb(1, 1, 1); cr.arc(c, cy, r, 0, 2 * math.pi); cr.fill()
    cr.set_source_rgb(*NAVY); cr.set_line_width(size * 0.012 * k)
    cr.arc(c, cy, r * 0.86, math.radians(-60), math.radians(235)); cr.stroke()
    jacket(c, cy * 1.02, r * 1.15, cr)
    cr.select_font_face('Barlow Condensed', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    cr.set_font_size(size * 0.11 * k); t = 'JUGE'
    e = cr.text_extents(t); cr.set_source_rgb(1, 1, 1)
    cr.move_to(c - e[4] / 2, cy + r + size * 0.15 * k); cr.show_text(t)
    return s


save(app(192), OUT + '/img/app/icone-192-v2.png')
save(app(512), OUT + '/img/app/icone-512-v2.png')
save(app(512, maskable=True), OUT + '/img/app/icone-maskable-512-v2.png')
save(app(180), OUT + '/img/app/apple-touch-icon-v2.png')


def partage(path, kicker, title_lines):
    W, H = 1200, 630
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); cr = cairo.Context(s)
    cr.set_source_rgb(0xe9/255, 0xec/255, 0xf0/255); cr.paint()
    cr.set_source_rgb(*RED); cr.rectangle(0, 0, 28, H); cr.fill()
    x0, y0, x1, y1, rr = 80, 70, 1130, 560, 36
    cr.new_path(); cr.arc(x1 - rr, y0 + rr, rr, -math.pi / 2, 0); cr.arc(x1 - rr, y1 - rr, rr, 0, math.pi / 2)
    cr.arc(x0 + rr, y1 - rr, rr, math.pi / 2, math.pi); cr.arc(x0 + rr, y0 + rr, rr, math.pi, 1.5 * math.pi); cr.close_path()
    cr.set_source_rgb(1, 1, 1); cr.fill()
    logo = cairo.ImageSurface.create_from_png(os.environ.get('TMP', '/tmp') + '/logo.png')
    sc = 180 / logo.get_width(); cr.save(); cr.translate(130, 105); cr.scale(sc, sc); cr.set_source_surface(logo, 0, 0); cr.paint(); cr.restore()
    pj = picto(200); cr.set_source_surface(pj, 880, 95); cr.paint()
    cr.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    cr.set_font_size(27); cr.set_source_rgb(*RED); cr.move_to(130, 300); cr.show_text(kicker)
    cr.select_font_face('Barlow Condensed', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    cr.set_font_size(78); cr.set_source_rgb(0x1b/255, 0x24/255, 0x30/255)
    for i, l in enumerate(title_lines): cr.move_to(130, 390 + i * 82); cr.show_text(l)
    cr.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    cr.set_font_size(27); cr.set_source_rgb(0x5a/255, 0x66/255, 0x76/255)
    t = 'juge.montirsportif.com'; e = cr.text_extents(t); cr.move_to(1075 - e[4], 530); cr.show_text(t)
    s.write_to_png(os.environ.get('TMP', '/tmp') + '/partage.png')
    Image.open(os.environ.get('TMP', '/tmp') + '/partage.png').convert('RGB').save(path, quality=88)


Image.open(sys.argv[2]).convert('RGBA').save(os.environ.get('TMP', '/tmp') + '/logo.png')
partage(OUT + '/img/partage/index.jpg', 'JUGE-ARBITRE · MONTIRSPORTIF', ['Le juge-arbitre de tir sportif'])
