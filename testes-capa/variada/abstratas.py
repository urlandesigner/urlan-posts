"""Capas sem imagem: só cor, forma, degradê e textura. Gera v6/bg-*.png. Uso: python3 abstratas.py [nome ...]"""
import sys
from cenas import *
def f8(x): return np.clip(x, 0, 255).astype(np.uint8)
def cor(t, paleta): return mapa(f8(t*255), paleta).astype(np.float32)
def barras():
    """tubos verticais de luz, cada um com o degradê deslocado"""
    l = 72; c = np.floor(X/l); u = (X % l)/l; desl = .30*np.sin(c*.62+.4)+.12*np.sin(c*1.9)
    t = np.clip(1.12-Y/A*1.25+desl, 0, 1); t = t*(.62+.38*np.sin(u*np.pi)**.6)
    o = cor(t, [(0, "#021B22"), (70, "#04505C"), (140, "#00A79A"), (205, "#7BF0B4"), (255, "#F6FFC4")])
    return grao(f8(o*(1-.55*np.exp(-u/.05))[..., None]), 24)
def aneis():
    """ondas concêntricas em relevo"""
    d = np.hypot((X-1010)*1.0, (Y-1400)*1.0)+26*np.sin(np.arctan2(Y-1400, X-1010)*5); w = np.sin(d/33); s = np.cos(d/33)
    lz = np.clip(.5+.5*s*np.cos(np.arctan2(Y-1400, X-1010)-2.3), 0, 1); q = np.clip(1.15-d/1750, .12, 1)
    o = cor(np.clip(lz*q*1.05, 0, 1), [(0, "#060C5E"), (90, "#1130E8"), (170, "#3E8BFF"), (230, "#BFE4FF"), (255, "#FFFFFF")])
    return grao(f8(o*(.86+.14*w)[..., None]), 20)
def bolas():
    """retícula gigante: o tamanho do ponto desenha uma onda"""
    p = 45; k = 2; o = np.zeros((A*k, W*k, 3), np.uint8); o[:] = bgr("#F4EAD7")
    for j in range(-1, A//p+2):
        for i in range(-1, W//p+2):
            x = i*p+(p/2 if j % 2 else 0); y = j*p; v = .5+.5*np.sin(x/210+1.1+.9*np.sin(y/260)); v *= .30+.95*(abs(y-620)/680)**1.25; v *= 1-.95*np.exp(-(((x-540)/235)**2+((y-1235)/120)**2)**1.6); r = 3+min(v, 1.15)*24
            c = "#E4261B" if (x/W+y/A) < 1.12+.25*np.sin(y/150) else "#FF7FA6"; cv2.circle(o, (int(x*k), int(y*k)), int(r*k), bgr(c), -1, cv2.LINE_AA)
    return grao(cv2.resize(o, (W, A), interpolation=cv2.INTER_AREA), 13)
def aura():
    """manchas de luz borradas, granulado forte e grade de pixel na base"""
    o = np.zeros((A, W, 3), np.float32); o[:] = bgr("#FF2E7E")
    for x, y, r, c, a in ((150, 130, 430, "#FFC23D", 1), (980, 330, 420, "#FF6A2B", .95), (330, 1230, 470, "#FFE36B", .95), (1010, 1120, 400, "#C40A5E", 1), (560, 640, 380, "#E8145F", .9)):
        m = np.exp(-(((X-x)**2+(Y-y)**2)/r**2)**1.25)[..., None]*a; o = o*(1-m)+np.float32(bgr(c))*m
    return grao(pixel(f8(o), 54, .16, 1.2, .52), 34)
def relevo():
    """curvas de nível, só linhas"""
    n = ruido(620, 3, 14, .38); v = n*24; gy, gx = np.gradient(v); g = np.hypot(gx, gy)+1e-4; d = np.abs(v-np.round(v))/g; m = (np.round(v) % 4 == 0)
    li = np.clip(np.where(m, 3.1, 1.5)-d+.5, 0, 1); b = np.clip((np.hypot((X-540)/520, (Y-625)/330))-.55, .10, 1)*(1-.93*np.exp(-(((X-540)/215)**2+((Y-1232)/95)**2)**1.6))
    c = cor(np.clip(n*1.5-.25, 0, 1), [(0, "#00C46A"), (130, "#B6FF2E"), (255, "#FFF36B")]); f = cor(np.clip(n*.9, 0, 1), [(0, "#030A07"), (255, "#0C2A1B")])
    return grao(f8(f*(1-(li*b)[..., None])+c*(li*b)[..., None]), 11)
def arcos():
    """quartos de círculo com sombra granulada"""
    L_ = 270; o = np.zeros((A, W, 3), np.float32); o[:] = bgr("#0A3B34"); r = np.random.default_rng(8)
    pal = [("#FF6B2C", "#0A3B34"), ("#FFB9D2", "#D3224F"), ("#F7E7C6", "#FF6B2C"), ("#D3224F", "#FFB9D2"), ("#FFC53A", "#0F6B5A"), ("#0F6B5A", "#F7E7C6")]
    ant = -1
    for j in (0, 4):
        for i in range(4):
            if j and i in (1, 2): continue
            k = r.integers(6); k = (k+1) % 6 if k == ant else k; ant = k; a, b = pal[k]; x0, y0 = i*L_, j*L_; x, y = np.meshgrid(np.arange(L_, dtype=np.float32), np.arange(L_, dtype=np.float32))
            q = (i+(j > 0)) % 4; cx, cy = ((0, 0), (L_, 0), (L_, L_), (0, L_))[q]; d = np.hypot(x-cx, y-cy); m = np.clip(L_-d, 0, 1)[..., None]; m2 = np.clip(L_*.45-d, 0, 1)[..., None]
            s = (.70+.30*np.clip(d/L_, 0, 1)**1.6)[..., None]; fu = (1-.38*np.exp(-np.clip(d-L_, 0, None)/55))[..., None]; e = 1-.34*np.exp(-np.clip(d-L_*.45, 0, None)/38)[..., None]
            o[y0:y0+L_, x0:x0+L_] = (np.float32(bgr(b))*fu*(1-m)+np.float32(bgr(a))*s*e*m)*(1-m2)+np.float32(bgr(b))*(.8+.2*(d/L_/.45).clip(0, 1))[..., None]*m2
    return grao(f8(o), 30)
def fenda():
    """campo azul com fitas de luz curvas, para o Luminous Blue (jan/2027)"""
    o = np.zeros((A, W, 3), np.float32); o[:] = bgr("#1B3F8D"); o *= (1.12-.55*np.clip(Y/A, 0, 1))[..., None]
    for k, (base, amp, lar, pal) in enumerate([(130, 70, 105, ("#FF7A3D", "#FFD0E0")), (1058, 22, 54, ("#D4F53C", "#A8F0CF"))]):
        cy = base+amp*np.sin(X/235+k*2.1)+(X-540)*(.045 if k else -.14); d = (Y-cy)/lar
        m = np.clip((1-np.abs(d))*lar/2, 0, 1)*np.clip(1-np.abs(d), 0, 1)**.35; u = np.clip((d+1)/2, 0, 1)
        sombra = np.exp(-np.clip(d-1, 0, None)/.55)*(d > 1)*.45; o *= (1-sombra)[..., None]
        c = np.float32(bgr(pal[0]))*(1-u[..., None])+np.float32(bgr(pal[1]))*u[..., None]; c *= (.72+.34*np.clip(np.sin(u*np.pi), 0, 1)**.8)[..., None]
        o = o*(1-m[..., None])+c*m[..., None]
    o *= (1-.5*np.exp(-(((X-540)/260)**2+((Y-1255)/90)**2)**1.5))[..., None]
    return grao(f8(o), 24)
if __name__ == "__main__":
    for n in sys.argv[1:] or ["barras", "aneis", "bolas", "aura", "relevo", "arcos"]: cv2.imwrite(str(H/f"v6/bg-{n}.png"), globals()[n]())
