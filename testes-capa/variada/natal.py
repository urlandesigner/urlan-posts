"""Capas de Natal. Gera natal/bg-azulejos.png (abstrata) e natal/bg-noite.png (cena). Sem crédito."""
from cenas import *
from playwright.sync_api import sync_playwright
def f8(x): return np.clip(x, 0, 255).astype(np.uint8)
def azulejos():
    V, P, E, C, R, O = "#C8102E", "#0C4A34", "#062A1E", "#F6EBD6", "#FF9DB0", "#F4B63F"
    def arvore(f, a, t): return f'<rect width=180 height=180 fill="{f}"/><rect x=80 y=140 width=20 height=40 fill="{t}"/>' + "".join(f'<path d="M90 {y} L{90+w} {y+58} H{90-w}Z" fill="{a}"/><path d="M90 {y} L{90+w} {y+58} H90Z" fill="url(#s)"/>' for y, w in ((90, 74), (54, 58), (18, 42)))
    def bola(f, a, t): return f'<rect width=180 height=180 fill="{f}"/><rect x=78 y=14 width=24 height=26 rx=5 fill="{t}"/><circle cx=90 cy=100 r=64 fill="{a}"/><path d="M27 88 H153 A64 64 0 0 1 153 112 H27 A64 64 0 0 1 27 88Z" fill="{t}"/><circle cx=90 cy=100 r=64 fill="url(#b)"/>'
    def estrela(f, a, t): return f'<rect width=180 height=180 fill="{f}"/><path d="M90 8 L108 72 L172 90 L108 108 L90 172 L72 108 L8 90 L72 72Z" fill="{a}"/><path d="M90 8 L108 72 L90 90Z M172 90 L108 108 L90 90Z M90 172 L72 108 L90 90Z M8 90 L72 72 L90 90Z" fill="url(#s)"/><circle cx=90 cy=90 r=13 fill="{t}"/>'
    def bala(f, a, t): return f'<rect width=180 height=180 fill="{f}"/>' + "".join(f'<path d="M{x} 0 H{x+36} L{x-144} 180 H{x-180}Z" fill="{a}"/>' for x in range(0, 400, 72)) + '<rect width=180 height=180 fill="url(#d)"/>'
    def presente(f, a, t): return f'<rect width=180 height=180 fill="{f}"/><rect x=26 y=66 width=128 height=96 fill="{a}"/><rect x=76 y=66 width=28 height=96 fill="{t}"/><path d="M90 66 C30 66 34 14 62 20 C82 24 90 50 90 66 C90 50 98 24 118 20 C146 14 150 66 90 66Z" fill="{t}"/><rect x=26 y=66 width=128 height=96 fill="url(#d)"/>'
    def quarto(f, a, t): return f'<rect width=180 height=180 fill="{f}"/><circle cx=0 cy=180 r=180 fill="{a}"/><circle cx=0 cy=180 r=180 fill="url(#q)"/><circle cx=0 cy=180 r=78 fill="{t}"/>'
    linhas = {0: [(arvore, C, P, V), (quarto, V, R, C), (estrela, E, O, V), (bala, C, V, C), (bola, R, V, O), (arvore, V, C, O)],
      180: [(bala, R, C, C), (bola, P, O, C), (arvore, R, E, V), (presente, O, V, C), (quarto, C, P, O), (estrela, E, R, C)],
      968: [(quarto, O, V, C), (presente, P, R, V), (bala, V, C, C), (bola, C, P, O), (estrela, V, C, O), (bala, C, P, C)],
      1148: [(bola, E, R, O), (arvore, O, P, V), None, None, (presente, R, P, O), (bola, C, V, O)]}
    corpo = "".join(f'<svg x="{i*180}" y="{y}" width="180" height="180" overflow="hidden">{q[0](*q[1:])}</svg>' for y, l_ in linhas.items() for i, q in enumerate(l_) if q)
    corpo = ''.join(f'<rect x="{i*180}" y=1300 width=180 height=50 fill="{q[1]}"/>' for i, q in enumerate(linhas[1148]) if q)+corpo
    svg = f'''<body style="margin:0"><svg width=1080 height=1350 style="display:block;background:{E}"><defs><linearGradient id=s x1=0 y1=0 x2=1 y2=1><stop stop-color="#000" stop-opacity=".08"/><stop offset=1 stop-color="#000" stop-opacity=".42"/></linearGradient>
<linearGradient id=d x1=0 y1=0 x2=1 y2=1><stop offset=.3 stop-color="#000" stop-opacity=0 /><stop offset=1 stop-color="#000" stop-opacity=".32"/></linearGradient><radialGradient id=b cx=.34 cy=.3 r=.85><stop stop-color="#fff" stop-opacity=".55"/><stop offset=.35 stop-color="#fff" stop-opacity=0 /><stop offset=1 stop-color="#000" stop-opacity=".5"/></radialGradient>
<radialGradient id=q cx=.5 cy=.5 r=.5><stop offset=.4 stop-color="#000" stop-opacity=".45"/><stop offset=.75 stop-color="#000" stop-opacity=0 /></radialGradient></defs>{corpo}</svg>'''
    t = H/"_n.html"; t.write_text("<!doctype html>"+svg); sai = H/"natal/bg-azulejos.png"
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport={"width": W, "height": A}); g.goto(t.resolve().as_uri()); g.screenshot(path=str(sai)); b.close()
    t.unlink(); cv2.imwrite(str(sai), grao(cv2.imread(str(sai)), 30))
def noite():
    c = 5; w, a = W//c, A//c; y, x = np.mgrid[0:a, 0:w].astype(np.float32); r = np.random.default_rng(25); t = (np.tile(B, (a//8+1, w//8+1))[:a, :w]+.5)/64
    pal = np.float32([bgr(k) for k in ("#14051C", "#4A0A2C", "#A3142F", "#F04A3A", "#FFB36B")]); v = np.clip((y/205)**2.1*4.0, 0, 4)
    d = np.hypot(x-w/2, y-30); v = np.clip(v+1.7*np.exp(-(d/27)**1.5), 0, 4); i = np.clip(np.floor(v+t), 0, 4).astype(int); o = pal[i].astype(np.uint8)
    ex, ey = np.abs(x-w/2), np.abs(y-30); es = (ex/26+ey/2.2 < 1) | (ex/2.2+ey/26 < 1) | (np.hypot(ex, ey) < 5) | ((np.abs(ex-ey) < 1.2) & (ex < 9)); o[es] = bgr("#FFF6DA")
    def neve(base, amp, f, p, claro, escuro):
        topo = base+amp*np.sin(x/f+p); m = y > topo; s = np.clip(1.15-(y-topo)/46, 0, 1); o[m] = bgr(escuro); o[m & (s > t)] = bgr(claro)
    def pinheiro(cx, pe, alt):
        for k in range(5, -1, -1):
            y0 = pe-alt+alt*.145*k; h_ = alt*.29; lg = alt*(.10+.068*k); f = (y-y0)/h_; m = (f >= 0) & (f <= 1) & (np.abs(x-cx) <= f*lg*(1+.10*np.sin(x*1.7+k)))
            l = np.clip(.62-(x-cx)/(lg*2.0)-.35*f, 0, 1); o[m] = bgr("#05251F"); o[m & (l > t)] = bgr("#0F6B4A"); o[m & (l-.42 > t)] = bgr("#3FC27F")
            o[m & (np.abs(x-cx) > f*lg*.80) & (f > .15) & (f < .95) & (x < cx)] = bgr("#FFF1DC")
        for _ in range(int(alt/4)):
            f = r.random(); px, py = cx+r.uniform(-1, 1)*f*alt*.34, pe-alt+f*alt*.97; m = np.hypot(x-px, y-py) < (1.9 if alt > 90 else 1.3); o[m] = bgr(["#FF4A4A", "#FFD04A", "#FF9DC0", "#7FE7FF"][r.integers(4)])
        o[np.hypot(x-cx, y-(pe-alt)) < 2.6] = bgr("#FFD04A"); o[(np.abs(x-cx) < alt*.035) & (y >= pe-2) & (y < pe+alt*.06)] = bgr("#2A0E12")
    neve(203, 4, 26, .4, "#FF9DA8", "#7A1238")
    for cx, pe, al in ((62, 208, 34), (84, 206, 24), (132, 206, 25), (153, 209, 31)): pinheiro(cx, pe, al)
    neve(221, 5, 31, 2.2, "#FFE3DA", "#B5486B")
    pinheiro(24, 240, 92); pinheiro(190, 241, 102)
    neve(243, 4, 38, 3.6, "#FFFBF2", "#F0A7B4")
    for _ in range(210):
        px, py = r.integers(0, w), r.integers(0, a); s_ = 1 if r.random() < .75 else 2; o[py:py+s_, px:px+s_] = bgr("#FFF6EA")
    cv2.imwrite(str(H/"natal/bg-noite.png"), cv2.resize(o, (W, A), interpolation=cv2.INTER_NEAREST))
if __name__ == "__main__": azulejos(); noite()
