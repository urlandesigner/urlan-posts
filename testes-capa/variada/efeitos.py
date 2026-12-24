"""Tratamentos que dão identidade às capas. Cada função recebe e devolve imagem BGR 1080x1350.
Uso: python3 efeitos.py  -> gera v4/bg-*.png a partir dos fundos guardados."""
import cv2, numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
H = Path(__file__).parent; W, A = 1080, 1350
rng = np.random.default_rng(7)
def bgr(h): return [int(h[i:i+2], 16) for i in (5, 3, 1)]
def abre(f, zoom=1, dx=0, dy=0, borda=cv2.BORDER_REFLECT):
    im = cv2.imread(str(H/f)); h, w = im.shape[:2]; nh = int(w*1.25); y = max(0, (h-nh)//2)
    im = cv2.resize(im[y:y+nh], (W, A), interpolation=cv2.INTER_AREA)
    return cv2.warpAffine(im, np.float32([[zoom, 0, dx], [0, zoom, dy]]), (W, A), flags=cv2.INTER_CUBIC, borderMode=borda)
def cinza(im, lo=2, hi=98):
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32); a, b = np.percentile(g, (lo, hi))
    return (np.clip((g-a)/(b-a), 0, 1)*255).astype(np.uint8)
def mapa(g, cores):
    """troca os tons de cinza por uma paleta irreal: [(posição 0-255, '#hex'), ...]"""
    x = [p for p, _ in cores]; lut = np.stack([np.interp(np.arange(256), x, [bgr(c)[k] for _, c in cores]) for k in range(3)], 1)
    return lut.astype(np.uint8)[g]
B = np.array([[0]]); 
for _ in range(3): B = np.block([[4*B, 4*B+2], [4*B+3, 4*B+1]])
def pontilhado(g, cores, cel=5):
    """dithering de Bayer com poucas cores chapadas"""
    p = cv2.resize(g, (W//cel, A//cel), interpolation=cv2.INTER_AREA).astype(np.float32)/255
    t = (np.tile(B, (p.shape[0]//8+1, p.shape[1]//8+1))[:p.shape[0], :p.shape[1]]+.5)/64
    i = np.clip(np.floor(p*(len(cores)-1)+t), 0, len(cores)-1).astype(int)
    return cv2.resize(np.uint8([bgr(c) for c in cores])[i], (W, A), interpolation=cv2.INTER_NEAREST)
def letras(im, g, cel=(12, 17), chars=" .:-=+*oxO08#@", fundo="#000000", mistura=.0):
    """a imagem é desenhada com caracteres"""
    cw, ch = cel; f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", ch-2)
    nx, ny = W//cw, A//ch+1; gp = cv2.resize(g, (nx, ny), interpolation=cv2.INTER_AREA); cp = cv2.resize(im, (nx, ny), interpolation=cv2.INTER_AREA)
    m = Image.new("L", (W, ny*ch)); d = ImageDraw.Draw(m)
    for y in range(ny):
        for x in range(nx): d.text((x*cw, y*ch-1), chars[int(gp[y, x])*(len(chars)-1)//255], 255, f)
    m = np.array(m)[:A].astype(np.float32)[..., None]/255
    cor = cv2.resize(cp, (W, ny*ch), interpolation=cv2.INTER_NEAREST)[:A].astype(np.float32)
    base = np.float32(bgr(fundo))*(1-mistura)+im.astype(np.float32)*mistura
    return (cor*m+base*(1-m)).clip(0, 255).astype(np.uint8)
def pixel(im, cel=18, linhas=.18, ate=1.0, de=0.0):
    """mosaico com grade; de/ate limitam a faixa vertical (transição irregular)"""
    q = cv2.resize(cv2.resize(im, (W//cel, A//cel), interpolation=cv2.INTER_AREA), (W, A), interpolation=cv2.INTER_NEAREST)
    yy = np.arange(A//cel)[:, None]/(A//cel); r = rng.random((A//cel, W//cel))*.22
    m = ((yy+r > de+.11) & (yy+r < ate+.11)).astype(np.uint8)
    m = cv2.resize(m, (W, A), interpolation=cv2.INTER_NEAREST)[..., None]
    o = np.where(m == 1, q, im); g = np.ones((A, W), np.float32); g[::cel//2] = 1-linhas; g[:, ::cel//2] = 1-linhas
    return (o*g[..., None]).astype(np.uint8)
def grao(im, f=22):
    n = cv2.GaussianBlur(rng.normal(0, 1, (A, W)).astype(np.float32), (0, 0), .7)*f
    return (im.astype(np.float32)+n[..., None]).clip(0, 255).astype(np.uint8)
def vidro(im, passo=54, forca=70):
    """vidro canelado: desloca a imagem em faixas verticais"""
    x, y = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(A, dtype=np.float32)); t = (x % passo)/passo
    o = cv2.remap(im, x+(t-.5)*forca, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return (o*(.78+.34*np.sin(t*np.pi))[..., None]).clip(0, 255).astype(np.uint8)
if __name__ == "__main__":
    S = lambda n, i: cv2.imwrite(str(H/f"v4/bg-{n}.png"), i)
    # polvo: pixel + grade, azul profundo > magenta > pêssego
    im = abre("bg-repos-4.png", 1.0, 250, 0, cv2.BORDER_REPLICATE); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); polvo = ((hsv[..., 0] < 20) | (hsv[..., 0] > 165)) & (hsv[..., 1] > 60)
    m = cv2.GaussianBlur(polvo.astype(np.float32), (0, 0), 3); g = cinza(im); g = (g*m*.85+30*m).clip(0, 255).astype(np.uint8)
    S("polvo", grao(pixel(mapa(g, [(0, "#0B1440"), (60, "#3A17A8"), (130, "#F0327C"), (200, "#FF8A5C"), (255, "#FFE3B0")]), 18, .22, 1, .3), 10))
    # astronauta: cor irreal por região + retícula
    im = abre("v3/bg-astronauta.png", 1.24); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); flor = cv2.GaussianBlur(((hsv[..., 0] > 15) & (hsv[..., 0] < 45) & (hsv[..., 1] > 90)).astype(np.float32), (0, 0), 2)[..., None]
    yy = np.arange(A)[:, None]; chao = (yy > 945).astype(np.float32); chao = cv2.GaussianBlur(np.repeat(chao, W, 1), (0, 0), 6)[..., None]
    g = cinza(im); ceu = mapa(cinza(cv2.GaussianBlur(im[:945], (0, 0), 5)), [(0, "#FF2E12"), (150, "#FF5A1F"), (255, "#FFB347")]); ceu = np.vstack([ceu, np.repeat(ceu[-1:], A-945, 0)])
    solo = mapa(g, [(0, "#071B52"), (90, "#1440D8"), (170, "#35C7F0"), (255, "#F4FFF0")]); o = (ceu*(1-chao)+solo*chao).astype(np.uint8)
    pt = np.tile(cv2.GaussianBlur(np.pad(np.full((3, 3), 255, np.uint8), ((1, 2), (1, 2))), (0, 0), .8), (A//6+1, W//6+1))[:A, :W, None]/255.
    S("astronauta", grao((o*(.84+.3*pt)).clip(0, 255).astype(np.uint8), 14))
    # olho: pontilhado chapado de 5 cores
    g = cinza(abre("v3/bg-olho.png", 1.05, -27, -66), 5, 99.6); g = cv2.LUT(g, (255*(np.arange(256)/255)**.72).astype(np.uint8))
    S("olho", pontilhado(g, ["#0A0A12", "#5A1EE0", "#FF3D6E", "#FFB02E", "#FFF6C9"], 5))
    # busto: pontilhado chapado em verdes, bola laranja
    im = abre("v3/bg-busto.png", .88, 65, -125, cv2.BORDER_REPLICATE); h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    fundo = (h[..., 1] > 120) & (h[..., 0] > 150); amar = (h[..., 0] > 18) & (h[..., 0] < 40) & (h[..., 1] > 80) & (h[..., 2] > 90)
    amar = cv2.morphologyEx(amar.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (91, 91))) > 0
    fundo = cv2.morphologyEx(fundo.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5)))>0
    g = cinza(im, 1, 99).astype(np.float32); yy = np.arange(A, dtype=np.float32)[:, None]
    g *= 1-.5*np.exp(-((yy-655)/345)**6); g[~fundo] = 40+g[~fundo]*.84                      # segura o brilho atrás do título
    brilho = np.linspace(0, 46, A)[:, None]; g = np.where(fundo, brilho, g).clip(0, 255).astype(np.uint8)
    o = pontilhado(g, ["#04251B", "#067A4C", "#22C766", "#D6FF57"], 5); l = pontilhado(g, ["#7A1500", "#FF4B1F", "#FFA23A", "#FFE9A8"], 5)
    m = cv2.resize(cv2.resize(amar.astype(np.uint8)*255, (W//5, A//5), interpolation=cv2.INTER_AREA), (W, A), interpolation=cv2.INTER_NEAREST) > 127
    o[m] = l[m]; S("busto", o)
    # tinta: abstrato, luz borrada + vidro canelado + grão
    im = abre("v3/bg-tinta.png", 1.5, -270, -340); h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(np.float32)
    k = cv2.GaussianBlur((h[..., 1]/255).clip(0, 1), (0, 0), 40); k = (k*1.9).clip(0, 1)[..., None]                  # onde não há tinta vira noite
    peso = (h[..., 1:2]/255)**2+1e-3; cor = cv2.GaussianBlur(im.astype(np.float32)*peso, (0, 0), 40)/cv2.GaussianBlur(peso, (0, 0), 40)[..., None]
    o = cor*1.12*k+np.float32(bgr("#0E0A2A"))*(1-k)
    S("tinta", grao(vidro(o.clip(0, 255).astype(np.uint8)), 26))
