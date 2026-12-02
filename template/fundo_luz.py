"""Fundo contínuo de luz, calculado em ponto flutuante (sem banding).

Gera uma faixa W*n x H com luzes suaves que cruzam os cortes entre slides,
mistura em espaço linear, tone map suave, vinheta, grão e dithering.
"""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

W, H = 1080, 1350

def _lin(hexc):
    c = np.array([int(hexc[i:i+2], 16) for i in (1, 3, 5)], float) / 255
    return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)

def _srgb(x):
    x = np.clip(x, 0, 1)
    return np.where(x <= .0031308, x * 12.92, 1.055 * x ** (1 / 2.4) - .055)

def _ruido(h, w, escala, rng):
    # ruído suave de baixa frequência (pra luz não ficar perfeitamente redonda)
    small = rng.standard_normal((max(2, h // escala), max(2, w // escala)))
    small = gaussian_filter(small, 1.2)
    img = Image.fromarray(((small - small.min()) / (np.ptp(small) + 1e-9) * 65535).astype(np.uint16))
    return np.asarray(img.resize((w, h), Image.BICUBIC), float) / 65535 - .5

def gerar(tons, seed=7):
    n = len(tons); L = W * n
    rng = np.random.default_rng(seed)
    # trabalha em meia resolução (é tudo suave) e sobe no fim
    s = 4; w, h = L // s, H // s
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    xx *= s; yy *= s
    warp_x = _ruido(h, w, 60, rng) * 520
    warp_y = _ruido(h, w, 60, rng) * 420
    X, Y = xx + warp_x, yy + warp_y

    luz = np.zeros((h, w, 3))
    def blob(cx, cy, rx, ry, cor, forca):
        d2 = ((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2
        luz[:] += np.exp(-d2 * 1.6)[..., None] * _lin(cor) * forca

    for i, t in enumerate(tons):
        cx = i * W + W / 2
        if t == 'vivo':
            blob(cx + 60, 620, 820, 900, '#6E22E0', 1.25)
            blob(cx + 180, 430, 430, 460, '#B46BFF', .55)
            blob(cx - 260, 1150, 520, 380, '#3A1FB8', .8)   # um azul-violeta embaixo dá profundidade
            blob(cx + 300, 1250, 360, 260, '#E05BD0', .22)  # toque magenta discreto
        else:
            lado = 1 if i % 2 else -1
            blob(cx + lado * 330, 1180 if i % 2 else 160, 520, 380, '#4A18B0', .38)
            blob(cx - lado * 380, 700, 380, 520, '#24105A', .35)
    # costura: luz centrada em todo corte vivo/escuro
    for i in range(1, n):
        if tons[i] != tons[i - 1]:
            blob(i * W, 880 if i % 2 else 460, 460, 640, '#5A1BC8', .6)

    base = _lin('#0C0912')
    img = base + luz
    img = 1 - np.exp(-img * 1.15)              # tone map suave: realce sem estourar
    # vinheta vertical e um pouco nas pontas da faixa
    v = 1 - .42 * (np.abs(yy / H - .5) * 2) ** 2.2
    img *= v[..., None]

    # sobe pra resolução final antes do grão
    up = np.stack([np.asarray(Image.fromarray((img[..., c] * 65535).astype(np.uint16)).resize((L, H), Image.BICUBIC), float) / 65535
                   for c in range(3)], -1)
    out = _srgb(up)
    grain = rng.standard_normal((H, L)) * .022    # grão de filme, monocromático
    out = out + grain[..., None] * (0.35 + out.mean(-1, keepdims=True))
    out = out * 255 + rng.uniform(-.5, .5, out.shape)  # dithering contra banding
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))

if __name__ == '__main__':
    import sys
    tons = ['vivo', 'escuro', 'escuro', 'vivo', 'escuro', 'escuro', 'escuro', 'vivo']
    gerar(tons).save(sys.argv[1] if len(sys.argv) > 1 else '/tmp/fundo.png')
