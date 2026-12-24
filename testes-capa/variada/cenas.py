"""Cenas desenhadas por código (sem crédito). Gera v5/bg-*.png. Uso: python3 cenas.py [nome ...]"""
import sys
from efeitos import *
Y, X = np.mgrid[0:A, 0:W].astype(np.float32)
def ruido(escala, oit=5, s=1, pers=.5):
    r = np.random.default_rng(s); o = np.zeros((A, W), np.float32); amp = 1
    for k in range(oit):
        e = max(2, escala/2**k); n = r.random((int(A/e)+3, int(W/e)+3)).astype(np.float32)
        o += amp*cv2.resize(n, (W, A), interpolation=cv2.INTER_CUBIC); amp *= pers
    return (o-o.min())/(o.max()-o.min())
def aberra(im, d=5):
    o = im.copy(); o[:, d:, 2] = im[:, :-d, 2]; o[:, :-d, 0] = im[:, d:, 0]; return o
def nuvens():
    r = np.random.default_rng(11); c = 5; w, a = W//c, A//c; y, x = np.mgrid[0:a, 0:w].astype(np.float32)
    lum = np.zeros((a, w), np.float32); masc = np.zeros((a, w), bool); baixo = masc.copy(); borda = np.zeros((a, w), bool); L = np.array([-.55, -.75, .36])
    def monte(cx, base, larg, alt, n):
        b = [(cx+r.normal(0, .42)*larg, 0, 0) for _ in range(n)]; b = [(px, base-alt*np.exp(-((px-cx)/larg*1.5)**2)*r.uniform(.45, 1), r.uniform(9, 21)*larg/70) for px, _, _ in b]
        for px, py, q in sorted(b, key=lambda t: t[1]):
            d = ((x-px)**2+(y-py)**2)/q**2; m = d < 1; z = np.sqrt(np.clip(1-d, 0, 1))
            l = np.clip(L[0]*(x-px)/q+L[1]*(y-py)/q+L[2]*z, 0, 1)*1.05+.1
            lum[m] = l[m]*np.clip(1.25-(py-(base-alt))/(alt*1.5), .35, 1.2); masc[m] = True
        m = (y > base-6) & (np.abs(x-cx) < larg*1.2); baixo[m] = True; lum[m] *= .6
    monte(30, 262, 74, 78, 90); monte(196, 258, 66, 92, 90)
    corte = (np.abs(x-108) < 44) & (y > 222); masc &= ~corte
    t = (np.tile(B, (a//8+1, w//8+1))[:a, :w]+.5)/64; o = np.zeros((a, w, 3), np.uint8); o[:] = bgr("#0A0710")
    borda = masc & (cv2.erode(masc.astype(np.uint8), np.ones((3, 3), np.uint8)) == 0)
    px, py, q = 178, 14, 54; d = np.hypot(x-px, y-py); lp = np.clip((-(x-px)*.7+(y-py)*.55)/q*.9+.42, 0, 1)*(d < q)
    anel = np.abs(np.hypot((x-px)*.94+(y-py)*.34, ((y-py)*.94-(x-px)*.34)*4.2)-86) < 5; frente = ((y-py)*.94-(x-px)*.34) > 0
    o[(d < q)] = bgr("#2B1466"); o[(lp > t)] = bgr("#2B4BFF"); o[(lp-.45 > t*.7)] = bgr("#FF3FA4"); o[(lp-.8 > t*.5)] = bgr("#FFF1B8")
    o[anel & (frente | (d > q)) & (t < .8)] = bgr("#FF8A3C")
    for _ in range(46): o[r.integers(0, 190), r.integers(0, w)] = bgr(["#FFF1B8", "#FF3FA4", "#2B4BFF"][r.integers(3)])
    o[masc] = bgr("#0A0710"); o[masc & (lum*1.9 > t)] = bgr("#2B4BFF"); o[masc & (lum*2.1-.75 > t)] = bgr("#FF3FA4"); o[masc & (lum*2.6-1.62 > t)] = bgr("#FFF1B8")
    o[borda & (t < .55)] = bgr("#FF8A3C")
    return cv2.resize(o, (W, A), interpolation=cv2.INTER_NEAREST)
def mar():
    hz = 905; o = mapa((255*np.clip(Y/hz, 0, 1)).astype(np.uint8), [(0, "#04222B"), (120, "#0B5563"), (215, "#1F9C9A"), (255, "#F0A56B")]).astype(np.float32)
    d = np.hypot(X-540, Y-590); lua = np.clip((392-d)/9, 0, 1)*(Y < hz); tl = np.clip((Y-200)/780, 0, 1)
    cl = (np.float32(bgr("#FF6A3D"))*(1-tl[..., None])+np.float32(bgr("#D81E4A"))*tl[..., None])*(.9+.16*ruido(300, 4, 6)[..., None])
    halo = np.exp(-np.clip(d-380, 0, None)/150)*(Y < hz)*.5; o = o*(1-halo[..., None])+np.float32(bgr("#FF9A5C"))*halo[..., None]; o = o*(1-lua[..., None])+cl*lua[..., None]
    p = np.clip((Y-hz)/(A-hz), 0, 1); on = np.sin(np.clip(Y-hz, 0, None)**.62*2.3+np.sin(X/70+(Y-hz)/23)*1.3+ruido(160, 3, 2)*9)
    mar_ = mapa((255*p).astype(np.uint8), [(0, "#17777D"), (90, "#0A4550"), (255, "#031A22")]).astype(np.float32)*(1+.22*on[..., None])
    ref = np.exp(-((X-540)/(250+210*p))**2)*np.clip(on*.65+.5, 0, 1)*(1-.45*p); mar_ = mar_*(1-ref[..., None]*.8)+np.float32(bgr("#FF6A3D"))*ref[..., None]*.8
    o = np.where((Y >= hz)[..., None], mar_, o); o = aberra(cv2.GaussianBlur(o.clip(0, 255).astype(np.uint8), (0, 0), 2.6), 6)
    r = np.random.default_rng(2); m = Image.new("L", (W, A)); dr = ImageDraw.Draw(m); ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 20)
    for j in range(48, A//21+1):
        for i in range(W//15):
            v = ref[min(A-1, j*21+10), i*15+7]*1.1+r.normal(0, .08)
            if v > .3: dr.text((i*15, j*21), "~=+xo8S0#"[min(8, int((v-.3)*12))], int(min(255, 110+260*(v-.3))), ft)
    m = np.array(m).astype(np.float32)[..., None]/255
    return grao((o*(1-m)+np.float32(bgr("#FFE9C2"))*m).clip(0, 255).astype(np.uint8), 17)
def couro():
    n1, n2 = ruido(620, 2, 21), ruido(480, 2, 4); u = X*.75+Y; fina = rng.normal(0, 1, (A, W)).astype(np.float32)
    k = np.zeros((13, 13), np.float32); cv2.line(k, (3, 12), (9, 0), 1, 1); k /= k.sum(); pelo = cv2.filter2D(cv2.GaussianBlur(fina, (0, 0), 1.0), -1, k); pelo /= pelo.std()
    f = u/215+n1*2.4+n2*1.6+.9*np.sin((X-Y*.6)/330)+pelo*.04; t = (np.sin(f)+1)/2; t = np.where(np.cos(f) > 0, t**.75, t**2.6)
    im = mapa((t*255).clip(0, 255).astype(np.uint8), [(0, "#17060F"), (70, "#5A0F2C"), (140, "#E8391F"), (215, "#FF7A35"), (255, "#FFB585")]).astype(np.float32)
    s = mapa((255*np.clip((np.sin(f*.5+1)+1)/2, 0, 1)).astype(np.uint8), [(0, "#FFFFFF"), (150, "#FFFFFF"), (255, "#B9A2FF")]).astype(np.float32)/255
    relevo = cv2.GaussianBlur(pelo-np.roll(pelo, (3, 2), (0, 1)), (0, 0), .8)
    return grao((im*s*(1+relevo[..., None]*.11*(.35+t[..., None]))).clip(0, 255).astype(np.uint8), 9)
def escritorio():
    im = abre("v5/bruto-escritorio.png"); h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); g = cinza(im, 1, 99.5)
    tela_ = (h[..., 0] > 45) & (h[..., 0] < 80) & (h[..., 1] > 70) & (h[..., 2] > 120); tela_ = cv2.GaussianBlur(tela_.astype(np.float32), (0, 0), 1.2)[..., None]
    papel = cv2.GaussianBlur(((g > 175) & (h[..., 1] < 95) & (Y > 560)).astype(np.float32), (0, 0), 1)[..., None]
    ceu = np.clip(1-((X-540)/500)**2-((Y-415)/405)**2, 0, 1); ceu = cv2.GaussianBlur(((ceu > .02) & (Y < 418)).astype(np.float32), (0, 0), 1.5)[..., None]   # vidraça
    sala = mapa(g, [(0, "#0B0A33"), (60, "#1B1C9A"), (120, "#4A35E8"), (180, "#C65BFF"), (255, "#FFC2F1")]).astype(np.float32)
    cs = mapa(g, [(0, "#5A0A3C"), (90, "#E0246B"), (165, "#FF7A2F"), (225, "#FFD23F"), (255, "#FFF8C9")]).astype(np.float32)
    o = sala*(1-ceu)+cs*ceu; o = o*(1-papel)+np.float32(bgr("#FF8FB8"))*papel; o = o*(1-tela_)+np.float32(bgr("#CBFF3D"))*(.55+.5*g[..., None]/255)*tela_
    o = o.clip(0, 255).astype(np.uint8); cor = cv2.bilateralFilter(o, 9, 60, 7); c = 18
    q = cv2.resize(cv2.resize(cor, (W//c, A//c), interpolation=cv2.INTER_AREA), (W, A), interpolation=cv2.INTER_NEAREST)
    r = np.random.default_rng(5); y, x = np.mgrid[0:A//c, 0:W//c]; lado = np.abs(x-W//c/2)/(W//c/2); v = lado*1.05+(y/(A//c))*.35-r.random(x.shape)*.45   # pixel só nas laterais
    m = cv2.resize(((v > .78) & (y > 22)).astype(np.uint8), (W, A), interpolation=cv2.INTER_NEAREST)[..., None]; cor = np.where(m == 1, q, cor)
    gr = np.ones((A, W, 1), np.float32); gr[::6] = .8; gr[:, ::6] = .86
    return grao((cor*gr*1.12).clip(0, 255).astype(np.uint8), 12)
if __name__ == "__main__":
    for n in sys.argv[1:] or ["nuvens", "mar", "couro", "escritorio"]: cv2.imwrite(str(H/f"v5/bg-{n}.png"), globals()[n]())
