import math, os
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen

CAP = 700
XH = 520
ASC = 740
DESC = -230

def arc_pts(cx, cy, r, a0, a1, step=7):
    n = max(2, int(abs(a1 - a0) / step))
    pts = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts

def circle(cx, cy, r, cw=False):
    pts = arc_pts(cx, cy, r, 0, -360 if cw else 360, 8)
    return [('M', pts[0])] + [('L', p) for p in pts[1:]]

def ring(cx, cy, ro, ri):
    return circle(cx, cy, ro) + circle(cx, cy, ri, cw=True)

def line(p1, p2, w):
    x1, y1 = p1; x2, y2 = p2
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    nx, ny = -dy / L * w / 2, dx / L * w / 2
    return [('M', (x1 + nx, y1 + ny)), ('L', (x2 + nx, y2 + ny)),
            ('L', (x2 - nx, y2 - ny)), ('L', (x1 - nx, y1 - ny))]

def box(x0, y0, x1, y1):
    return [('M', (x0, y0)), ('L', (x1, y0)), ('L', (x1, y1)), ('L', (x0, y1))]

def arc(cx, cy, r, w, a0, a1):
    outer = arc_pts(cx, cy, r + w / 2, a0, a1)
    inner = arc_pts(cx, cy, r - w / 2, a1, a0)
    return ([('M', outer[0])] + [('L', p) for p in outer[1:]] +
            [('L', inner[0])] + [('L', p) for p in inner[1:]])

def stem(x, y0, y1, s):
    return box(x, y0, x + s, y1)

def hbar(x0, x1, y, s):
    return box(x0, y - s / 2, x1, y + s / 2)

def dot(cx, cy, r):
    return circle(cx, cy, r)

# ---------------- Uppercase ----------------
def g_A(s):
    w = 640; ap = (w / 2, CAP)
    return [line((40, 0), ap, s), line((w - 40, 0), ap, s), line((140, 250), (w - 140, 250), s)]
def g_B(s):
    x1 = 60 + s; w = 600
    return [stem(60, 0, CAP, s),
            arc(x1, 525, 175, s, -90, 90),
            arc(x1, 175, 175, s, -90, 90)]
def g_C(s):
    return [arc(330, 350, 300, s, 42, 318)]
def g_D(s):
    x1 = 60 + s
    return [stem(60, 0, CAP, s), arc(x1, 350, 350, s, -90, 90)]
def g_E(s):
    w = 560
    return [stem(60, 0, CAP, s), box(60, CAP - s, w - 20, CAP),
            hbar(60, w - 80, 350, s), box(60, 0, w - 20, s)]
def g_F(s):
    w = 540
    return [stem(60, 0, CAP, s), box(60, CAP - s, w - 20, CAP), hbar(60, w - 60, 360, s)]
def g_G(s):
    w = 620
    return [arc(320, 350, 300, s, 42, 318), line((320, 360), (w - 20, 360), s),
            line((w - 20, 360), (w - 20, 250), s)]
def g_H(s):
    w = 640
    return [stem(60, 0, CAP, s), stem(w - 60 - s, 0, CAP, s), hbar(60, w - 60, 350, s)]
def g_I(s):
    return [stem(150 - s / 2, 0, CAP, s)]
def g_J(s):
    w = 420; x = w - 60
    return [line((x, CAP), (x, 80), s), arc(x - 80, 80, 80, s, 0, 90)]
def g_K(s):
    w = 600; x1 = 60 + s
    return [stem(60, 0, CAP, s), line((x1, 330), (w - 40, CAP), s), line((x1, 370), (w - 60, 0), s)]
def g_L(s):
    w = 520
    return [stem(60, 0, CAP, s), box(60, 0, w - 20, s)]
def g_M(s):
    w = 760
    return [stem(60, 0, CAP, s), stem(w - 60 - s, 0, CAP, s),
            line((60 + s / 2, CAP), (w / 2, 160), s), line((w / 2, 160), (w - 60 - s / 2, CAP), s)]
def g_N(s):
    w = 680
    return [stem(60, 0, CAP, s), stem(w - 60 - s, 0, CAP, s),
            line((60 + s / 2, CAP), (w - 60 - s / 2, 0), s)]
def g_O(s):
    return [ring(340, 350, 350, 350 - s)]
def g_P(s):
    x1 = 60 + s
    return [stem(60, 0, CAP, s), arc(x1, 525, 175, s, -90, 90)]
def g_Q(s):
    return [ring(340, 350, 350, 350 - s), line((400, 130), (560, -50), s)]
def g_R(s):
    w = 620; x1 = 60 + s
    return [stem(60, 0, CAP, s), arc(x1, 525, 175, s, -90, 90), line((220, 360), (w - 20, 0), s)]
def g_S(s):
    return [arc(300, 525, 175, s, 0, 180), line((125, 525), (475, 175), s),
            arc(300, 175, 175, s, 0, -180)]
def g_T(s):
    w = 560
    return [box(20, CAP - s, w - 20, CAP), stem(w / 2 - s / 2, 0, CAP - s, s)]
def g_U(s):
    w = 640
    return [stem(60, 280, CAP, s), stem(w - 60 - s, 280, CAP, s),
            arc(w / 2, 280, 260, s, 180, 360)]
def g_V(s):
    w = 640
    return [line((40, CAP), (w / 2, 0), s), line((w - 40, CAP), (w / 2, 0), s)]
def g_W(s):
    w = 880
    return [line((40, CAP), (250, 0), s), line((250, 0), (w / 2, 560), s),
            line((w / 2, 560), (w - 250, 0), s), line((w - 250, 0), (w - 40, CAP), s)]
def g_X(s):
    w = 600
    return [line((60, CAP), (w - 60, 0), s), line((w - 60, CAP), (60, 0), s)]
def g_Y(s):
    w = 600
    return [line((60, CAP), (w / 2, 360), s), line((w - 60, CAP), (w / 2, 360), s),
            line((w / 2, 360), (w / 2, 0), s)]
def g_Z(s):
    w = 580
    return [box(40, CAP - s, w - 40, CAP), box(40, 0, w - 40, s),
            line((w - 80, CAP - s), (80, s), s)]

# ---------------- Lowercase ----------------
def g_a(s):
    w = 560
    return [ring(250, 260, 260, 260 - s), stem(w - 60 - s, 0, XH, s)]
def g_b(s):
    x1 = 60 + s
    w = x1 + 520
    return [stem(60, 0, ASC, s), ring(x1 + 260, 260, 260, 260 - s)]
def g_c(s):
    return [arc(280, 260, 220, s, 40, 320)]
def g_d(s):
    x1 = 60 + s
    w = x1 + 520
    return [ring(280, 260, 260, 260 - s), stem(w - 60 - s, 0, ASC, s)]
def g_e(s):
    w = 540
    return [arc(270, 260, 260, s, -50, 310), line((10, 260), (w - 10, 260), s)]
def g_f(s):
    w = 360
    return [line((180, 80), (180, 640), s), arc(270, 640, 90, s, 180, 90),
            line((60, 300), (320, 300), s)]
def g_g(s):
    w = 560; x = w - 70
    return [ring(270, 300, 220, 220 - s), line((x, XH), (x, 80), s),
            arc(x - 80, 80, 80, s, 0, -90)]
def g_h(s):
    w = 600; x1 = 60 + s; x2 = w - 60 - s
    return [stem(60, 0, ASC, s), stem(x2, 300, XH, s),
            arc((x1 + x2) / 2, 300, (x2 - x1) / 2, s, 180, 0)]
def g_i(s):
    return [stem(140 - s / 2, 0, XH, s), dot(140, 650, s / 2 + 8)]
def g_j(s):
    w = 300; x = w - 80
    return [line((x, XH), (x, 80), s), arc(x - 80, 80, 80, s, 0, -90),
            dot(x, 650, s / 2 + 8)]
def g_k(s):
    w = 540; x1 = 60 + s
    return [stem(60, 0, ASC, s), line((x1, 300), (w - 40, XH), s), line((x1, 340), (w - 60, 0), s)]
def g_l(s):
    return [stem(140 - s / 2, 0, ASC, s)]
def g_m(s):
    w = 880; x1 = 60 + s; x2 = 430; x3 = 800
    return [stem(60, 0, XH, s), stem(x2, 300, XH, s), stem(x3, 300, XH, s),
            arc((x1 + x2) / 2, 300, (x2 - x1) / 2, s, 180, 0),
            arc((x2 + s + x3) / 2, 300, (x3 - x2 - s) / 2, s, 180, 0)]
def g_n(s):
    w = 600; x1 = 60 + s; x2 = w - 60 - s
    return [stem(60, 0, XH, s), stem(x2, 300, XH, s),
            arc((x1 + x2) / 2, 300, (x2 - x1) / 2, s, 180, 0)]
def g_o(s):
    return [ring(280, 260, 260, 260 - s)]
def g_p(s):
    x1 = 60 + s
    return [stem(60, DESC, XH, s), ring(x1 + 260, 260, 260, 260 - s)]
def g_q(s):
    x1 = 60 + s
    w = x1 + 520
    return [ring(280, 260, 260, 260 - s), stem(w - 60 - s, DESC, XH, s)]
def g_r(s):
    w = 400; x1 = 60 + s
    return [stem(60, 0, XH, s), line((x1, 500), (w - 30, 340), s)]
def g_s(s):
    return [arc(280, 390, 130, s, 0, 180), line((150, 390), (410, 130), s),
            arc(280, 130, 130, s, 0, -180)]
def g_t(s):
    w = 360
    return [line((180, 80), (180, XH), s), arc(260, XH - 20, 80, s, 180, 90),
            line((60, 280), (320, 280), s)]
def g_u(s):
    w = 600
    return [stem(60, 0, 240, s), stem(w - 60 - s, 0, 240, s),
            arc(w / 2, 240, 240, s, 180, 360)]
def g_v(s):
    w = 540
    return [line((40, XH), (w / 2, 0), s), line((w - 40, XH), (w / 2, 0), s)]
def g_w(s):
    w = 820
    return [line((40, XH), (230, 0), s), line((230, 0), (w / 2, 420), s),
            line((w / 2, 420), (w - 230, 0), s), line((w - 230, 0), (w - 40, XH), s)]
def g_x(s):
    w = 520
    return [line((50, XH), (w - 50, 0), s), line((w - 50, XH), (50, 0), s)]
def g_y(s):
    w = 540
    return [line((40, XH), (w / 2, 120), s), line((w - 40, XH), (w / 2, 120), s),
            line((w / 2, 120), (180, DESC), s)]
def g_z(s):
    w = 500
    return [box(40, XH - s, w - 40, XH), box(40, 0, w - 40, s),
            line((w - 70, XH - s), (70, s), s)]

# ---------------- Digits ----------------
def g_0(s):
    return [ring(310, 350, 350, 350 - s)]
def g_1(s):
    w = 420
    return [line((140, 600), (210 + s / 2, CAP), s), stem(210 - s / 2, 0, CAP, s),
            box(90, 0, w - 90, s)]
def g_2(s):
    w = 580
    return [arc(290, 520, 180, s, 180, 0), line((470, 520), (60, s), s),
            box(60, 0, w - 40, s)]
def g_3(s):
    return [arc(280, 525, 175, s, 100, -70), arc(280, 175, 175, s, 70, -100)]
def g_4(s):
    w = 620
    return [line((400, CAP), (80, 240), s), stem(440 - s / 2, 0, CAP, s),
            hbar(60, 460, 240, s)]
def g_5(s):
    w = 580
    return [box(120, CAP - s, w - 40, CAP), line((120, CAP - s), (120, 410), s),
            arc(290, 260, 170, s, 136, -90), line((120, 410), (121, 431), s)]
def g_6(s):
    return [ring(300, 200, 200, 200 - s), arc(290, 430, 230, s, 20, 160)]
def g_7(s):
    w = 560
    return [box(40, CAP - s, w - 40, CAP), line((w - 60, CAP - s), (180, 0), s)]
def g_8(s):
    return [ring(300, 525, 175, 175 - s), ring(300, 175, 175, 175 - s)]
def g_9(s):
    return [ring(300, 500, 200, 200 - s), line((470, 320), (430, -60), s)]

# ---------------- Punctuation ----------------
def g_period(s):
    return [dot(140, s / 2 + 6, s / 2 + 6)]
def g_comma(s):
    return [dot(140, s / 2 + 6, s / 2 + 6), line((150, 20), (90, DESC + 60), s)]
def g_colon(s):
    return [dot(140, 340, s / 2 + 6), dot(140, s / 2 + 6, s / 2 + 6)]
def g_semicolon(s):
    return [dot(140, 340, s / 2 + 6), dot(150, s / 2 + 6, s / 2 + 6),
            line((160, 20), (100, DESC + 60), s)]
def g_exclam(s):
    w = 280
    return [line((140, 240), (140, XH), s), dot(140, s / 2 + 6, s / 2 + 6)]
def g_question(s):
    w = 560
    return [arc(280, 530, 170, s, 170, -30), line((430, 440), (280, 250), s),
            dot(280, s / 2 + 6, s / 2 + 6)]
def g_hyphen(s):
    return [hbar(40, 320, 350, s)]
def g_endash(s):
    return [hbar(20, 540, 350, s)]
def g_emdash(s):
    return [hbar(20, 880, 350, s)]
def g_apos(s):
    return [line((150, CAP), (125, 570), s)]
def g_quotedbl(s):
    return [line((110, CAP), (85, 570), s), line((210, CAP), (185, 570), s)]
def g_parenleft(s):
    return [arc(300, 350, 260, s, 100, 260)]
def g_parenright(s):
    return [arc(60, 350, 260, s, 80, -80)]
def g_bracketleft(s):
    return [line((240, ASC + 40), (240, DESC - 40), s), box(120, ASC + 40 - s, 240, ASC + 40),
            box(120, DESC - 40, 240, DESC - 40 + s)]
def g_bracketright(s):
    return [line((120, ASC + 40), (120, DESC - 40), s), box(120, ASC + 40 - s, 240, ASC + 40),
            box(120, DESC - 40, 240, DESC - 40 + s)]
def g_at(s):
    return [ring(450, 350, 320, 320 - s), ring(450, 350, 130, 130 - s)]
def g_ampersand(s):
    return [ring(370, 520, 150, 150 - s), ring(470, 220, 190, 190 - s),
            line((240, 660), (660, 40), s)]
def g_percent(s):
    return [ring(160, 560, 90, 90 - s), ring(740, 140, 90, 90 - s),
            line((140, 40), (760, 660), s)]
def g_asterisk(s):
    return [line((140, 480), (140, 720), s), line((30, 540), (250, 660), s),
            line((250, 540), (30, 660), s)]
def g_plus(s):
    return [hbar(40, 320, 350, s), box(180 - s / 2, 200, 180 + s / 2, 500)]
def g_equal(s):
    return [hbar(40, 320, 420, s), hbar(40, 320, 280, s)]
def g_slash(s):
    return [line((60, 0), (300, CAP), s)]
def g_backslash(s):
    return [line((60, CAP), (300, 0), s)]
def g_bar(s):
    return [stem(140 - s / 2, DESC, ASC, s)]

GLYPHS = {
    'A': (640, g_A), 'B': (600, g_B), 'C': (620, g_C), 'D': (640, g_D), 'E': (560, g_E),
    'F': (540, g_F), 'G': (620, g_G), 'H': (640, g_H), 'I': (300, g_I), 'J': (420, g_J),
    'K': (600, g_K), 'L': (520, g_L), 'M': (760, g_M), 'N': (680, g_N), 'O': (680, g_O),
    'P': (580, g_P), 'Q': (680, g_Q), 'R': (620, g_R), 'S': (600, g_S), 'T': (560, g_T),
    'U': (640, g_U), 'V': (640, g_V), 'W': (880, g_W), 'X': (600, g_X), 'Y': (600, g_Y),
    'Z': (580, g_Z),
    'a': (560, g_a), 'b': (620, g_b), 'c': (520, g_c), 'd': (620, g_d), 'e': (540, g_e),
    'f': (360, g_f), 'g': (560, g_g), 'h': (600, g_h), 'i': (280, g_i), 'j': (300, g_j),
    'k': (540, g_k), 'l': (280, g_l), 'm': (880, g_m), 'n': (600, g_n), 'o': (560, g_o),
    'p': (620, g_p), 'q': (620, g_q), 'r': (400, g_r), 's': (560, g_s), 't': (360, g_t),
    'u': (600, g_u), 'v': (540, g_v), 'w': (820, g_w), 'x': (520, g_x), 'y': (540, g_y),
    'z': (500, g_z),
    '0': (620, g_0), '1': (420, g_1), '2': (580, g_2), '3': (560, g_3), '4': (620, g_4),
    '5': (580, g_5), '6': (600, g_6), '7': (560, g_7), '8': (600, g_8), '9': (600, g_9),
    ' ': (280, lambda s: []),
    '.': (280, g_period), ',': (280, g_comma), ':': (280, g_colon),
    ';': (280, g_semicolon), '!': (280, g_exclam), '?': (560, g_question),
    '-': (360, g_hyphen), 'endash': (560, g_endash), 'emdash': (900, g_emdash),
    'quotesingle': (280, g_apos), 'quotedbl': (360, g_quotedbl), 'parenleft': (340, g_parenleft),
    'parenright': (340, g_parenright), 'bracketleft': (360, g_bracketleft), 'bracketright': (360, g_bracketright),
    '@': (900, g_at), 'ampersand': (760, g_ampersand), 'percent': (900, g_percent),
    'asterisk': (280, g_asterisk), 'plus': (360, g_plus), 'equal': (360, g_equal),
    'slash': (360, g_slash), 'backslash': (360, g_backslash), 'bar': (280, g_bar),
}

CMAP_EXTRA = {
    ord('\u2013'): 'endash', ord('\u2014'): 'emdash', ord("'"): 'quotesingle',
    ord('"'): 'quotedbl', ord('('): 'parenleft', ord(')'): 'parenright',
    ord('['): 'bracketleft', ord(']'): 'bracketright', ord('&'): 'ampersand',
    ord('%'): 'percent', ord('*'): 'asterisk', ord('+'): 'plus', ord('='): 'equal',
    ord('/'): 'slash', ord('\\'): 'backslash', ord('|'): 'bar',
}

# ---------------- Latin accents ----------------
def acc_acute(cx, y, s):
    return [line((cx - 25, y), (cx + 45, y + 150), s)]
def acc_grave(cx, y, s):
    return [line((cx + 25, y), (cx - 45, y + 150), s)]
def acc_circ(cx, y, s):
    return [line((cx - 60, y + 30), (cx, y + 150), s), line((cx, y + 150), (cx + 60, y + 30), s)]
def acc_tilde(cx, y, s):
    return [arc(cx - 30, y + 80, 30, s, 180, 0), arc(cx + 30, y + 50, 30, s, 180, 360)]
def acc_diaer(cx, y, s):
    return [dot(cx - 38, y + 120, s / 2 + 8), dot(cx + 38, y + 120, s / 2 + 8)]
def acc_ring(cx, y, s):
    return [ring(cx, y + 115, 48, max(10, 48 - int(s * 0.8)))]

TOP_ACCENTS = {'acute': acc_acute, 'grave': acc_grave, 'circ': acc_circ,
               'tilde': acc_tilde, 'diaer': acc_diaer, 'ring': acc_ring}

def compose(base, accents):
    w, bfn = GLYPHS[base]
    def fn(s):
        cs = split_contours(bfn(s))
        if base.isupper():
            top = CAP
        elif base in 'bdfhklt':
            top = ASC
        elif base in 'ij':
            top = 710
        else:
            top = XH
        cx = w / 2
        for a in accents:
            if a == 'cedilla':
                cs += [line((cx, 20), (cx + 12, -60), s), arc(cx - 25, -60, 25, s, 0, -90)]
            else:
                cs += TOP_ACCENTS[a](cx, top + 60, s)
        return cs
    return (w, fn)

def g_AE(s):
    return [line((40, 0), (240, CAP), s), line((440, 0), (240, CAP), s),
            hbar(120, 360, 250, s), stem(480, 0, CAP, s),
            box(480, CAP - s, 940, CAP), hbar(480, 880, 350, s), box(480, 0, 940, s)]
def g_Oslash(s):
    return [ring(340, 350, 350, 350 - s), line((150, 40), (550, 660), s)]
def g_Eth(s):
    return g_D(s) + [box(40, 330, 620, 330 + s)]
def g_Thorn(s):
    return [stem(60, DESC, CAP, s), arc(60 + s, 525, 175, s, -90, 90)]
def g_germandbls(s):
    x1 = 80 + s
    return [stem(80, -120, CAP, s), arc(x1, 520, 165, s, -90, 90), arc(x1, 190, 190, s, -90, 90)]
def g_ae(s):
    return [ring(210, 260, 220, 220 - s), stem(410, 0, XH, s),
            arc(650, 260, 200, s, -50, 310), line((470, 260), (860, 260), s)]
def g_oslash(s):
    return [ring(280, 260, 260, 260 - s), line((110, 60), (450, 460), s)]
def g_eth(s):
    w = 620
    return g_d(s) + [line((w - 150, 600), (w + 30, 600), s)]
def g_thorn(s):
    x1 = 60 + s
    return [stem(60, 0, ASC, s), ring(x1 + 260, 260, 260, 260 - s)]

EXTENDED = {}
def add(name, ch, w, fn):
    EXTENDED[name] = (ch, w, fn)

for nm, base, acc in [
    ('Agrave','A',['grave']), ('Aacute','A',['acute']), ('Acircumflex','A',['circ']),
    ('Atilde','A',['tilde']), ('Adiaeresis','A',['diaer']), ('Aring','A',['ring']),
    ('Ccedilla','C',['cedilla']), ('Egrave','E',['grave']), ('Eacute','E',['acute']),
    ('Ecircumflex','E',['circ']), ('Ediaeresis','E',['diaer']),
    ('Igrave','I',['grave']), ('Iacute','I',['acute']), ('Icircumflex','I',['circ']),
    ('Idiaeresis','I',['diaer']), ('Ntilde','N',['tilde']),
    ('Ograve','O',['grave']), ('Oacute','O',['acute']), ('Ocircumflex','O',['circ']),
    ('Otilde','O',['tilde']), ('Odiaeresis','O',['diaer']),
    ('Ugrave','U',['grave']), ('Uacute','U',['acute']), ('Ucircumflex','U',['circ']),
    ('Udiaeresis','U',['diaer']), ('Yacute','Y',['acute']),
    ('agrave','a',['grave']), ('aacute','a',['acute']), ('acircumflex','a',['circ']),
    ('atilde','a',['tilde']), ('adiaeresis','a',['diaer']), ('aring','a',['ring']),
    ('ccedilla','c',['cedilla']), ('egrave','e',['grave']), ('eacute','e',['acute']),
    ('ecircumflex','e',['circ']), ('ediaeresis','e',['diaer']),
    ('igrave','i',['grave']), ('iacute','i',['acute']), ('icircumflex','i',['circ']),
    ('idiaeresis','i',['diaer']), ('ntilde','n',['tilde']),
    ('ograve','o',['grave']), ('oacute','o',['acute']), ('ocircumflex','o',['circ']),
    ('otilde','o',['tilde']), ('odiaeresis','o',['diaer']),
    ('ugrave','u',['grave']), ('uacute','u',['acute']), ('ucircumflex','u',['circ']),
    ('udiaeresis','u',['diaer']), ('yacute','y',['acute']), ('ydiaeresis','y',['diaer']),
]:
    ch = chr({
        'Agrave':0xC0,'Aacute':0xC1,'Acircumflex':0xC2,'Atilde':0xC3,'Adiaeresis':0xC4,
        'Aring':0xC5,'Ccedilla':0xC7,'Egrave':0xC8,'Eacute':0xC9,'Ecircumflex':0xCA,
        'Ediaeresis':0xCB,'Igrave':0xCC,'Iacute':0xCD,'Icircumflex':0xCE,'Idiaeresis':0xCF,
        'Ntilde':0xD1,'Ograve':0xD2,'Oacute':0xD3,'Ocircumflex':0xD4,'Otilde':0xD5,
        'Odiaeresis':0xD6,'Ugrave':0xD9,'Uacute':0xDA,'Ucircumflex':0xDB,'Udiaeresis':0xDC,
        'Yacute':0xDD,'agrave':0xE0,'aacute':0xE1,'acircumflex':0xE2,'atilde':0xE3,
        'adiaeresis':0xE4,'aring':0xE5,'ccedilla':0xE7,'egrave':0xE8,'eacute':0xE9,
        'ecircumflex':0xEA,'ediaeresis':0xEB,'igrave':0xEC,'iacute':0xED,
        'icircumflex':0xEE,'idiaeresis':0xEF,'ntilde':0xF1,'ograve':0xF2,'oacute':0xF3,
        'ocircumflex':0xF4,'otilde':0xF5,'odiaeresis':0xF6,'ugrave':0xF9,'uacute':0xFA,
        'ucircumflex':0xFB,'udiaeresis':0xFC,'yacute':0xFD,'ydiaeresis':0xFF,
    }[nm])
    add(nm, ch, *compose(base, acc))

add('AE', '\u00C6', 980, g_AE)
add('Oslash', '\u00D8', 680, g_Oslash)
add('Eth', '\u00D0', 640, g_Eth)
add('Thorn', '\u00DE', 580, g_Thorn)
add('germandbls', '\u00DF', 560, g_germandbls)
add('ae', '\u00E6', 900, g_ae)
add('oslash', '\u00F8', 560, g_oslash)
add('eth', '\u00F0', 620, g_eth)
add('thorn', '\u00FE', 620, g_thorn)

for name, (ch, w, fn) in EXTENDED.items():
    GLYPHS[name] = (w, fn)

GLYPH_CHARS = {name: name for name in GLYPHS if len(name) == 1}
GLYPH_CHARS.update({name: ch for name, (ch, w, fn) in EXTENDED.items()})

def split_contours(items):
    out = []
    for item in items:
        cur = []
        for seg in item:
            if seg[0] == 'M' and cur:
                out.append(cur)
                cur = []
            cur.append(seg)
        if cur:
            out.append(cur)
    return out

def draw(pen, contour):
    for seg in contour:
        t = seg[0]
        if t == 'M':
            pen.moveTo(seg[1])
        elif t == 'L':
            pen.lineTo(seg[1])
        elif t == 'C':
            pen.curveTo(*seg[1:])
    pen.closePath()

def build(style, stroke, path):
    order = ['.notdef'] + list(GLYPHS.keys())
    glyf = {}
    metrics = {}
    cmap = {}
    pen = TTGlyphPen(None)
    glyf['.notdef'] = pen.glyph()
    metrics['.notdef'] = (600, 0)
    for ch, (w, fn) in GLYPHS.items():
        pen = TTGlyphPen(None)
        for contour in split_contours(fn(stroke)):
            draw(pen, contour)
        glyf[ch] = pen.glyph()
        metrics[ch] = (w, 0)
    for name, ch in GLYPH_CHARS.items():
        if ch != ' ':
            cmap[ord(ch)] = name
    cmap.update(CMAP_EXTRA)
    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder(order)
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyf)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=800, descent=-300)
    fb.setupNameTable({
        'familyName': 'Vetra Sans',
        'styleName': style,
        'uniqueFontIdentifier': f'VetraSans-{style}',
        'fullName': f'Vetra Sans {style}',
        'psName': f'VetraSans-{style}',
        'version': 'Version 1.0',
    })
    fb.setupOS2(sTypoAscender=800, sTypoDescender=-300, sTypoLineGap=200,
                usWinAscent=800, usWinDescent=300, sCapHeight=CAP, sXHeight=XH)
    fb.setupPost()
    fb.save(path)
    print('saved', path)

os.makedirs('/workspace/fontgen/out', exist_ok=True)
build('Light', 55, '/workspace/fontgen/out/VetraSans-Light.ttf')
build('Regular', 90, '/workspace/fontgen/out/VetraSans-Regular.ttf')
build('Bold', 135, '/workspace/fontgen/out/VetraSans-Bold.ttf')
