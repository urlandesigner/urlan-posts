"""Capas variadas: estrutura fixa (título, fontes, rodapé), fundo/cor/textura livres.
Uso: python3 capa.py [--v2] [nome ...]   (sem nome, gera todas) -> <nome>.png 1080x1350
--v2: título menor e mais leve, textura mais presente; salva em v2/ sem tocar nas originais.
textura: None ou "led" (grade de pontos, cel = tamanho do ponto em px). veu: CSS por cima do fundo."""
import sys
from pathlib import Path
import numpy as np, cv2
from playwright.sync_api import sync_playwright
H = Path(__file__).parent
CAPAS = {
 "freelancer": dict(bg="bg-freelancer.png", a="Ideias de", t="Widgets", b="pra designer freelancer",
    titulo="#E2321F", mao="#1B1714", rodape="#1B1714", sombra="none"),
 "viagem": dict(bg="bg-viagem.png", a="Peça em uma frase", t="Seu<br>widget", b="no Claude",
    titulo="#fff", mao="#14225A", rodape="#fff", sombra_mao="none", zoom=1.12, ancora=(0, .6),
    veu="radial-gradient(ellipse 260px 110px at 50% 91%,rgba(8,20,84,.95) 40%,rgba(8,20,84,0))"),
 "agentes": dict(bg="bg-agentes.png", a="A IA pergunta antes", t="Posso?", b="Muse, o agente da Meta",
    titulo="#fff", mao="#8CFF55", rodape="#fff", textura="led", cel=9,
    veu="linear-gradient(180deg,rgba(0,0,0,0) 76%,rgba(0,0,0,.9) 88%)"),
 "referencias": dict(bg="bg-referencias.png", a="Onde buscar", t="Telas<br>reais", b="além do Dribbble",
    titulo="#fff", mao="#FFE56B", rodape="#1D2B4A", rodape_x=-330,
    veu="radial-gradient(ellipse 620px 430px at 52% 47%,rgba(22,52,110,.82),rgba(22,52,110,.62) 60%,rgba(22,52,110,0))"),
 "repos-4": dict(bg="bg-repos-4.png", a="Bombando", t="Repos do<br>GitHub", b="Parte 4",
    titulo="#10231D", mao="#10231D", rodape="#10231D", sombra="none", textura="led", cel=9, dx=265, rodape_x=-365),
}
CAPAS.update({   # v3: imagens escolhidas pelo impacto, texto da primeira versão
 "v3/papagaio": dict(bg="v3/bg-papagaio.png", a="Ideias de", t="Widgets", b="pra designer freelancer",
    titulo="#0A1836", mao="#0A1836", rodape="#0A1836", sombra="none", sombra_mao="0 0 10px rgba(255,236,214,.95),0 0 26px rgba(255,236,214,.9)",
    zoom=1.05, ancora=(0, 0), dx=135, dy=-66, rodape_x=-330),
 "v3/astronauta": dict(bg="v3/bg-astronauta.png", a="Peça em uma frase", t="Seu<br>widget", b="no Claude",
    titulo="#fff", mao="#FFE04A", rodape="#fff", zoom=1.24, ancora=(0, 0),
    veu="linear-gradient(180deg,rgba(20,30,10,0) 82%,rgba(20,30,10,.7) 100%)"),
 "v3/olho": dict(bg="v3/bg-olho.png", a="A IA pergunta antes", t="Posso?", b="Muse, o agente da Meta",
    titulo="#fff", mao="#FFB547", rodape="#fff", zoom=1.05, ancora=(.5, 0), dy=-66),
 "v3/busto": dict(bg="v3/bg-busto.png", a="Onde buscar", t="Telas<br>reais", b="além do Dribbble",
    titulo="#15131A", mao="#15131A", rodape="#15131A", sombra="none", zoom=.88, ancora=(.5, 0), dy=-125),
 "v3/tinta": dict(bg="v3/bg-tinta.png", a="5 duplas novas", t="Color<br>combos", b="Parte 4",
    titulo="#15131A", mao="#15131A", rodape="#15131A", sombra="none", zoom=1.0,
    veu="radial-gradient(ellipse 520px 400px at 50% 47%,rgba(255,255,255,.96) 62%,rgba(255,255,255,0)),radial-gradient(ellipse 230px 110px at 50% 91%,#fff 55%,rgba(255,255,255,0))"),
})
CAPAS.update({   # v4: fundos tratados por efeitos.py
 "v4/polvo": dict(bg="v4/bg-polvo.png", a="Bombando", t="Repos do<br>GitHub", b="Parte 4", titulo="#fff", mao="#7FE7FF", rodape="#fff", rodape_x=-365),
 "v4/astronauta": dict(bg="v4/bg-astronauta.png", a="Peça em uma frase", t="Seu<br>widget", b="no Claude", titulo="#fff", mao="#FFF3A6", rodape="#fff",
    veu="radial-gradient(ellipse 300px 130px at 50% 91%,rgba(5,16,60,.9) 40%,rgba(5,16,60,0))"),
 "v4/olho": dict(bg="v4/bg-olho.png", a="A IA pergunta antes", t="Posso?", b="Muse, o agente da Meta", titulo="#fff", mao="#FFB02E", rodape="#fff"),
 "v4/busto": dict(bg="v4/bg-busto.png", a="Onde buscar", t="Telas<br>reais", b="além do Dribbble", titulo="#fff", mao="#fff", rodape="#fff", sombra="0 2px 16px rgba(3,28,20,.85)"),
 "v4/tinta": dict(bg="v4/bg-tinta.png", a="5 duplas novas", t="Color<br>combos", b="Parte 4", titulo="#fff", mao="#fff", rodape="#fff"),
})
CAPAS.update({   # v5: cenas de cenas.py e interface
 "v5/erro": dict(bg="v5/bg-escritorio.png", a="Quem começa com IA no design", t="O maior<br>erro", b="Teste da NN/g", titulo="#fff", mao="#D8FF5E", rodape="#fff",
    veu="radial-gradient(ellipse 560px 330px at 50% 47%,rgba(11,10,51,.62) 40%,rgba(11,10,51,0)),radial-gradient(ellipse 260px 120px at 50% 92%,rgba(11,10,51,.75) 30%,rgba(11,10,51,0))"),
 "v5/temas": dict(bg="v5/bg-nuvens.png", a="Temas no Claude Code", t="Com a sua<br>marca", b="No app desktop", titulo="#fff", mao="#FFB347", rodape="#fff"),
 "v5/pergunta": dict(bg="v5/bg-mar.png", a="Antes de criar a tela", t="A IA<br>pergunta", b="você responde", titulo="#fff", mao="#FFE9C2", rodape="#fff",
    veu="radial-gradient(ellipse 240px 100px at 50% 92%,rgba(3,26,34,.92) 45%,rgba(3,26,34,0))"),
 "v5/ux": dict(bg="v5/bg-couro.png", a="Mais rápido, não mais leve", t="IA no<br>UX", b="Pesquisa com 521 pessoas", titulo="#fff", mao="#fff", rodape="#fff", sombra="0 3px 26px rgba(60,5,20,.7)",
    veu="linear-gradient(180deg,rgba(30,4,14,0) 74%,rgba(30,4,14,.8) 100%)"),
 "v5/widgets": dict(bg="v5/bg-interface.png", a="Ideias de", t="Widgets", b="pra designer freelancer", titulo="#fff", mao="#FFE25A", rodape="#fff"),
})
CAPAS.update({   # v6: sem imagem, fundos de abstratas.py
 "v6/barras": dict(bg="v6/bg-barras.png", a="A IA te deixou", t="Mais<br>rápido", b="e o dia não encurtou", titulo="#fff", mao="#F6FFC4", rodape="#fff"),
 "v6/aneis": dict(bg="v6/bg-aneis.png", a="Peça em uma frase", t="Seu<br>widget", b="no Claude", titulo="#fff", mao="#BFE4FF", rodape="#fff"),
 "v6/bolas": dict(bg="v6/bg-bolas.png", a="5 duplas novas", t="Color<br>combos", b="Parte 4", titulo="#1B0F12", mao="#1B0F12", rodape="#1B0F12", sombra="none"),
 "v6/aura": dict(bg="v6/bg-aura.png", a="Ele substitui gente?", t="Usuário<br>sintético", b="Estudo da NN/g", titulo="#fff", mao="#FFF0A0", rodape="#fff"),
 "v6/relevo": dict(bg="v6/bg-relevo.png", a="Bombando", t="Repos do<br>GitHub", b="Parte 4", titulo="#fff", mao="#B6FF2E", rodape="#fff"),
 "v6/arcos": dict(bg="v6/bg-arcos.png", a="Onde buscar", t="Telas<br>reais", b="além do Dribbble", titulo="#F7E7C6", mao="#FFC53A", rodape="#F7E7C6", sombra="none"),
})
CAPAS.update({   # Natal 2026, fundos de natal.py
 "natal/azulejos": dict(bg="natal/bg-azulejos.png", a="Color combos de", t="Natal", b="5 duplas pra usar", titulo="#F6EBD6", mao="#F4B63F", rodape="#F6EBD6", sombra="none"),
 "natal/noite": dict(bg="natal/bg-noite.png", a="Color combos de", t="Natal", b="5 duplas pra usar", titulo="#fff", mao="#FFF3D6", rodape="#7A0C2E", sombra="0 3px 18px rgba(60,2,20,.85)"),
})
CAPAS.update({   # semana de 28/12/2026
 "semana/ux2027": dict(bg="v6/bg-aneis.png", a="O que esperar do", t="UX em<br>2027", b="segundo 100 designers", titulo="#fff", mao="#BFE4FF", rodape="#fff"),
 "semana/repos4": dict(bg="v6/bg-relevo.png", a="Pra quem desenha", t="Repos do<br>GitHub", b="Parte 4", titulo="#fff", mao="#B6FF2E", rodape="#fff"),
 "semana/figma": dict(bg="semana/bg-agente.png", a="9 novidades no", t="Agente<br>do Figma", b="e quais já dá pra usar", titulo="#1B1030", mao="#1B1030", rodape="#1B1030", sombra="none"),
})
CAPAS.update({   # semana de 04/01/2027
 "jan/lorem": dict(bg="v6/bg-barras.png", a="Pare de usar", t="Lorem<br>ipsum", b="5 textos pra testar sua tela", titulo="#fff", mao="#F6FFC4", rodape="#fff"),
 "jan/skills": dict(bg="v6/bg-aura.png", a="5 skills pra tirar a", t="Cara<br>de IA", b="da sua tela", titulo="#fff", mao="#FFF0A0", rodape="#fff", sombra="0 3px 24px rgba(120,0,50,.45)"),
 "jan/azul": dict(bg="v6/bg-fenda.png", a="Color combos com", t="Luminous<br>Blue", b="uma das cores de 2027", titulo="#fff", mao="#D4F53C", rodape="#fff"),
})
V2 = "--v2" in sys.argv
if V2:
    CAPAS["freelancer"].update(textura="led", cel=8, forca=.24)
    CAPAS["agentes"].update(cel=12, forca=.5, zoom=1.15, ancora=(.62, 0), veu="radial-gradient(ellipse 380px 60px at 50% 60%,rgba(0,0,0,.72) 40%,rgba(0,0,0,0))", mao="#B4FF8F", rodape="#0B2A05")
    CAPAS["referencias"].update(textura="led", cel=10, forca=.4,
        veu="radial-gradient(ellipse 560px 360px at 52% 47%,rgba(22,52,110,.78),rgba(22,52,110,.5) 60%,rgba(22,52,110,0))")
    CAPAS["repos-4"].update(cel=12, forca=.3)
def fundo(c):
    im = cv2.imread(str(H/c["bg"])); h, w = im.shape[:2]
    nh = int(w*1.25); y = (h-nh)//2
    im = cv2.resize(im[y:y+nh], (1080, 1350), interpolation=cv2.INTER_AREA)
    z, (ox, oy), dx = c.get("zoom", 1), c.get("ancora", (.5, .5)), c.get("dx", 0)   # dy: idem na vertical; ancora: ponto fixo do zoom; dx: empurra a imagem
    M = np.float32([[z, 0, 1080*(1-z)*ox + dx], [0, z, 1350*(1-z)*oy + c.get('dy', 0)]])
    im = cv2.warpAffine(im, M, (1080, 1350), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    if c.get("textura") == "led":
        n = c["cel"]; W2, H2 = -(-1080//n), -(-1350//n)
        big = cv2.resize(cv2.resize(im, (W2, H2), interpolation=cv2.INTER_AREA), (W2*n, H2*n), interpolation=cv2.INTER_NEAREST)[:1350, :1080]
        k = c.get('forca', .24); p = .88 if V2 else .6
        im = cv2.addWeighted(big, p, im, 1-p, 0)
        cel = np.zeros((n*8, n*8), np.uint8); cv2.circle(cel, (n*4, n*4), int(n*4.1), 255, -1, cv2.LINE_AA)
        m = np.tile(cv2.resize(cel, (n, n), interpolation=cv2.INTER_AREA), (H2, W2))[:1350, :1080]
        m = cv2.merge([cv2.addWeighted(m, k, np.full_like(m, 255), 1-k, 0)]*3)
        im = cv2.multiply(im, m, scale=1/255)
    p = H/"_bg.png"; cv2.imwrite(str(p), im); return p.name
def html(c):
    s = c.get("sombra", "0 6px 40px rgba(0,0,0,.28)")
    mao, tam, peso, ls = (72, 176, 640, -5) if V2 else (86, 210, 800, -6)
    return f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:GSF;src:url('../../template/fonts/google-sans-flex-latin-full-normal.woff2');font-weight:1 1000}}
@font-face{{font-family:Caveat;src:url('../serie/caveat-latin-700-normal.woff2');font-weight:700}}
body{{margin:0}}.c{{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:GSF}}
.bg,.v{{position:absolute;inset:0;width:100%;height:100%}}
.mid{{position:absolute;left:0;right:0;top:50%;transform:translateY(-54%);text-align:center}}
.s{{font:700 {mao}px/1 Caveat;color:{c['mao']};text-shadow:{c.get('sombra_mao', s)}}}
.t{{font-weight:{peso};font-size:{tam}px;line-height:.94;letter-spacing:{ls}px;margin:18px 0 26px;color:{c['titulo']};text-shadow:{s}}}
.sw{{position:absolute;left:{c.get('rodape_x',0)}px;width:1080px;bottom:70px;text-align:center;font:700 56px/1 Caveat;color:{c['rodape']}}}.sw svg{{display:block;margin:0 auto 6px}}
</style><div class=c><img class=bg src="{fundo(c)}"><div class=v style="background:{c.get('veu','none')}"></div>
<div class=mid><div class=s>{c['a']}</div><div class=t>{c['t']}</div><div class=s>{c['b']}</div></div>
<div class=sw><svg width=64 height=64 viewBox="0 0 24 24" fill=none stroke="{c['rodape']}" stroke-width=1.6 stroke-linecap=round stroke-linejoin=round><path d="M5 12h14M13 6l6 6-6 6"/></svg>Deslize pra ver</div></div>"""
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={"width":1080,"height":1350}); f = H/"_tmp.html"
    for n in [x for x in sys.argv[1:] if x != "--v2"] or [k for k in CAPAS if "/" not in k]:
        f.write_text(html(CAPAS[n])); g.goto(f.resolve().as_uri()); g.evaluate("document.fonts.ready"); g.wait_for_timeout(300)
        g.screenshot(path=str((H/"v2" if V2 else H)/f"{n}.png"))
    b.close()
for x in ("_tmp.html","_bg.png"): (H/x).unlink(missing_ok=True)
