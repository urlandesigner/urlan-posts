"""Carrossel contínuo (teste): fundo único de cor e luz, cortado em N slides, com texto por cima.

Uso: python3 template/continuo.py <pasta-do-post> [saida]
Lê post.json no formato do template Texto escuro (cover, slides[text/sub/pos], closing.lines).
"""
import json, re, os, sys, pathlib
from playwright.sync_api import sync_playwright
from PIL import Image
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import fundo_luz

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = (ROOT / 'template/fonts').as_uri()
AVATAR = (ROOT / 'template/assets/avatar-hd.webp').as_uri()
W, H = 1080, 1350
ENFASE = os.environ.get('ENFASE', 'peso')  # peso (padrão, aprovado em 01/12) | branco | cor

# tom de cada slide: "vivo" (roxo cheio) ou "escuro"; a luz sempre cruza o corte entre eles
def plano(n):
    tons = ['vivo'] + ['escuro'] * (n - 2) + ['vivo']  # capa e fechamento em roxo cheio
    for i in range(3, n - 2, 3):  # e um roxo a cada 3 no meio, pra dar ritmo
        tons[i] = 'vivo'
    return tons

def fundo_svg(tons):
    n = len(tons); L = W * n
    blobs = []
    for i, t in enumerate(tons):
        cx = i * W + W / 2
        if t == 'vivo':
            blobs += [f'<ellipse cx="{cx+40}" cy="690" rx="760" ry="820" fill="#6A20D1"/>',
                      f'<ellipse cx="{cx+120}" cy="520" rx="400" ry="400" fill="#9B4DFF" opacity=".8"/>']
        else:
            # vazamento discreto do vizinho e uma luz baixa própria
            blobs.append(f'<ellipse cx="{cx + (260 if i % 2 else -260)}" cy="{1180 if i % 2 else 180}" rx="320" ry="240" fill="#4B14A6" opacity=".75"/>')
    # luz no meio de cada corte entre um escuro e um vivo, pra costurar
    for i in range(1, n):
        if tons[i] != tons[i - 1]:
            blobs.append(f'<ellipse cx="{i*W}" cy="{900 if i % 2 else 420}" rx="300" ry="420" fill="#5A17B8" opacity=".85"/>')
    return f'''<svg width="{L}" height="{H}" viewBox="0 0 {L} {H}" xmlns="http://www.w3.org/2000/svg">
<defs><filter id="b" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="170"/></filter>
<filter id="gr" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="3" stitchTiles="stitch"/>
<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .2 0"/></filter>
<linearGradient id="v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".45"/><stop offset=".22" stop-color="#000" stop-opacity="0"/>
<stop offset=".75" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></linearGradient></defs>
<rect width="{L}" height="{H}" fill="#0E0B12"/><g filter="url(#b)">{''.join(blobs)}</g>
<rect width="{L}" height="{H}" fill="url(#v)"/><rect width="{L}" height="{H}" filter="url(#gr)"/></svg>'''

CSS = f'''@font-face{{font-family:GSF;src:url({FONTS}/google-sans-flex-latin-full-normal.woff2);font-weight:1 1000}}
*{{margin:0;box-sizing:border-box}}html,body{{width:{W}px;height:{H}px;overflow:hidden}}
.s{{position:relative;width:{W}px;height:{H}px;font-family:GSF;color:#fff;background-size:cover}}
.hd{{position:absolute;left:84px;right:84px;top:72px;display:flex;align-items:center;gap:18px;font-size:28px;font-weight:600}}
.hd img{{width:64px;height:64px;border-radius:50%;object-fit:cover}}.hd small{{display:block;font-size:22px;font-weight:500;opacity:.6}}
.hd .n{{margin-left:auto;font-size:30px;font-weight:700;color:#C9A8FF}}
.ft{{position:absolute;right:84px;bottom:64px;font-size:24px;font-weight:500;opacity:.6}}
.box{{position:absolute;left:84px;right:84px}}
.t{{font-weight:800;font-size:96px;line-height:1;letter-spacing:-3px}}
.t em{{font-style:normal;color:#C9A8FF}}
.vivo .t{{line-height:1.15}}.vivo .t em{{color:#fff;background:#141118;padding:0 16px;border-radius:14px;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
.rule{{width:300px;height:8px;border-radius:4px;background:#A255FD;margin:44px 0 36px}}
.vivo .rule{{background:#fff}}
.sub{{font-size:44px;font-weight:500;line-height:1.25;color:#E3DCEC;letter-spacing:-.3px}}
.kick{{font-size:40px;font-weight:600;color:#C9A8FF;margin-bottom:22px}}.vivo .kick{{color:#fff;opacity:.8}}
.pill{{display:inline-flex;align-items:center;gap:14px;margin-top:48px;background:#141118;color:#fff;border-radius:999px;padding:20px 34px;font-size:32px;font-weight:600}}
.card{{position:absolute;left:84px;right:84px;bottom:150px;height:180px;border-radius:28px;background:rgba(20,17,24,.55);border:2px solid rgba(255,255,255,.14);display:flex;align-items:center;padding:0 36px;gap:32px}}
.card img{{width:116px;height:116px;border-radius:50%;object-fit:cover}}
.card div{{flex:1;font-weight:500;font-size:34px;line-height:1.35;color:#EADDFF}}
%EXTRA%.card span{{background:#fff;color:#7120D1;font-weight:700;font-size:34px;height:84px;padding:0 42px;border-radius:999px;display:flex;align-items:center}}'''

EXTRA = {
  'cor': '',
  'branco': '.t em,.vivo .t em{color:#fff;background:none;padding:0}.vivo .t{line-height:1}',
  'peso': '.t{font-weight:380;letter-spacing:-2.5px}.t em,.vivo .t em{font-weight:850;color:#fff;background:none;padding:0}.vivo .t{line-height:1}',
}
md = lambda s: re.sub(r'\*\*(.+?)\*\*', r'<em>\1</em>', s)
POS = {'top': 'top:250px', 'middle': 'top:470px', 'bottom': 'bottom:190px'}

def main(pasta, saida):
    p = json.load(open(ROOT / pasta / 'post.json'))
    n = len(p['slides']) + 2
    tons = plano(n)
    out = ROOT / saida; out.mkdir(parents=True, exist_ok=True)
    hd = lambda i: f'<div class="hd"><img src="{AVATAR}"><div>Urlan Dipré<small>@urlan.design</small></div><div class="n">{i:02d}/{n:02d}</div></div>'
    ft = '<div class="ft">Salve · Siga</div>'
    corpo = []
    c = p['cover']
    titulo = c.get('title_md') or md(c['title']).replace('maior erro', '<em>maior erro</em>')
    corpo.append(f'<div class="box" style="bottom:200px"><div class="t" style="font-size:112px">{titulo}</div>'
                 f'<div class="pill">Arrasta pro lado <span>→</span></div></div>')
    for s in p['slides']:
        corpo.append(f'<div class="box" style="{POS.get(s.get("pos","middle"))}"><div class="t">{md(s["text"])}</div>'
                     f'<div class="rule"></div><div class="sub">{md(s["sub"])}</div></div>')
    linhas = '<br>'.join(md(x) for x in p['closing']['lines'])
    corpo.append(f'<div class="box" style="top:420px"><div class="t" style="font-size:120px">{linhas}</div>'
                 f'<div class="sub" style="margin-top:40px">Comenta aqui embaixo.</div></div>'
                 f'<div class="card"><img src="{AVATAR}"><div>@urlan.design<br>AI Product Designer</div><span>Seguir</span></div>')
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        tira = fundo_luz.gerar(tons)  # luz calculada em float, sem banding
        pg = b.new_page(viewport={'width': W, 'height': H})
        for i, html in enumerate(corpo):
            tira.crop((i * W, 0, (i + 1) * W, H)).save(out / f'bg-{i+1:02d}.png')
            f = out / f'_s{i+1:02d}.html'
            f.write_text(f'<html><head><meta charset="utf-8"><style>{CSS.replace("%EXTRA%", EXTRA[ENFASE])}</style></head><body><div class="s {tons[i]}" '
                         f'style="background-image:url(bg-{i+1:02d}.png)">{hd(i+1)}{html}{ft}</div></body></html>')
            pg.goto(f.as_uri())
            pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
            pg.screenshot(path=str(out / f'slide-{i+1:02d}.png')); f.unlink()
        b.close()
    print(n, tons)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else f'testes-capa/continuo/{pathlib.Path(sys.argv[1]).name}')
