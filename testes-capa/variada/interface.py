"""Fundo de interface: widgets flutuando. Gera v5/bg-interface.png."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import cv2
from efeitos import grao, H
def cal():
    return "".join(f'<i class="{"on" if n in (9,16) else ""}">{n}</i>' for n in range(1, 22))
barras = "".join(f'<b style="height:{h}%;{"background:#FFE25A" if k==4 else ""}"></b>' for k, h in enumerate((38, 62, 30, 74, 96)))
html = f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:G;src:url('../../template/fonts/google-sans-flex-latin-full-normal.woff2');font-weight:1 1000}}
*{{box-sizing:border-box}}body{{margin:0}}.p{{position:relative;width:1080px;height:1350px;overflow:hidden;font:500 24px/1.25 G;color:#fff;
background:radial-gradient(ellipse 470px 560px at 50% 48%,#1B0410 0,#2A0616 45%,rgba(42,6,22,0) 100%),linear-gradient(165deg,#FF5A1F,#F0135A 52%,#FF4B2B)}}
.c{{position:absolute;border-radius:44px;padding:32px;box-shadow:0 44px 80px rgba(30,0,12,.55),inset 0 1.5px 0 rgba(255,255,255,.4)}}
.m{{opacity:.75;font-size:22px}}h3{{margin:4px 0 0;font:700 40px/1.1 G}}.n{{font:300 132px/1 G;letter-spacing:-7px}}
.l{{display:flex;justify-content:space-between;align-items:center;padding:14px 0;border-top:1.5px solid rgba(255,255,255,.18)}}.l em{{font-style:normal;opacity:.8}}
.g{{display:grid;grid-template-columns:repeat(7,1fr);gap:7px;margin-top:16px}}.g i{{font:500 20px/40px G;text-align:center;border-radius:12px;background:rgba(0,0,0,.14)}}.g .on{{background:#1B0410;color:#FFE25A}}
.b{{display:flex;gap:13px;align-items:flex-end;height:150px;margin-top:20px}}.b b{{flex:1;border-radius:10px;background:rgba(255,255,255,.85)}}
.bt{{margin-top:20px;background:#fff;color:#1A2AC8;border-radius:99px;font:700 28px/64px G;text-align:center}}
</style><div class=p>
<div class=c style="left:-46px;top:38px;width:430px;transform:rotate(-9deg);background:linear-gradient(160deg,#2B3BFF,#121A7A)"><div class=m>Hoje, 14:00</div><h3>Reunião com o cliente</h3><div class=bt>Entrar</div></div>
<div class=c style="right:-60px;top:20px;width:420px;transform:rotate(8deg);background:linear-gradient(160deg,#FFD84A,#FF9A1F);color:#2A0616"><div class=m>Faltam</div><div class=n>5</div><h3>dias pra entrega</h3></div>
<div class=c style="left:-190px;top:560px;width:300px;transform:rotate(5deg);background:linear-gradient(160deg,#8C5BFF,#41169E);text-align:right"><div class=m>Foco</div><h3>3h 20</h3></div>
<div class=c style="right:-196px;top:600px;width:300px;transform:rotate(-6deg);background:linear-gradient(160deg,#25D6C0,#067A78)"><div class=m>Revisões</div><h3>2 de 3</h3></div>
<div class=c style="left:-40px;bottom:-26px;width:430px;transform:rotate(7deg);background:linear-gradient(160deg,#1FC777,#05633C)"><div class=m>Prazos</div>
<div class=l><span>Landing page</span><em>amanhã</em></div><div class=l><span>App, fluxo 2</span><em>sexta</em></div><div class=l><span>Identidade</span><em>dia 16</em></div><div class=l><span>Site</span><em>dia 21</em></div></div>
<div class=c style="right:-44px;bottom:-34px;width:410px;transform:rotate(-8deg);background:linear-gradient(160deg,#FF86C0,#B5136F)"><div class=m>Horas na semana</div><h3>32 h</h3><div class=b>{barras}</div></div>
</div>"""
t = H/"_ui.html"; t.write_text(html)
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={"width": 1080, "height": 1350}); g.goto(t.resolve().as_uri()); g.evaluate("document.fonts.ready"); g.wait_for_timeout(300)
    g.screenshot(path=str(H/"v5/bg-interface.png")); b.close()
t.unlink(); cv2.imwrite(str(H/"v5/bg-interface.png"), grao(cv2.imread(str(H/"v5/bg-interface.png")), 13))
