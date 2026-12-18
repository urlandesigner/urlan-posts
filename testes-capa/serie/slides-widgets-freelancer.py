# Gera os slides 2 a 5 do carrossel "widgets pra designer freelancer" (lista numerada + widget de exemplo em cada ideia).
import pathlib
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parents[2]
D = R / "2026-12-widgets-freelancer"
CSS = """
@font-face{font-family:GSF;src:url('../../template/fonts/google-sans-flex-latin-full-normal.woff2') format('woff2');font-weight:1 1000}
@font-face{font-family:Inter;src:url('../../template/fonts/inter-latin-500-normal.woff2') format('woff2');font-weight:500}
*{box-sizing:border-box;margin:0;padding:0}html,body{margin:0}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;background:#15131A;color:#fff;font-family:GSF}
.glow{position:absolute;left:-200px;right:-200px;bottom:-380px;height:900px;background:radial-gradient(ellipse at 50% 60%,rgba(162,85,253,.30),rgba(162,85,253,0) 65%)}
.chip{position:absolute;left:96px;top:96px;display:inline-flex;align-items:center;gap:14px;height:64px;padding:0 28px 0 8px;border-radius:999px;background:rgba(162,85,253,.16);border:2px solid rgba(162,85,253,.45);font-weight:700;font-size:34px;color:#E3D2FF}
.chip b{width:48px;height:48px;border-radius:50%;background:#A255FD;color:#fff;display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:800}
.h{position:absolute;left:96px;right:96px;top:196px;font-weight:800;font-size:88px;line-height:1.04;letter-spacing:-2.5px}
.h em{font-style:normal;color:#A255FD}
.sub{position:absolute;left:96px;right:96px;font-weight:500;font-size:44px;line-height:1.16;color:#8E8999}
.foot{position:absolute;left:96px;right:96px;bottom:70px;display:flex;justify-content:space-between;align-items:center;font-size:30px;color:#8E8999}
.foot i{width:60px;height:60px;border-radius:50%;background:#A255FD;display:flex;align-items:center;justify-content:center}
.ex{position:absolute;left:96px;bottom:150px;font-family:Inter;font-weight:500;font-size:26px;letter-spacing:.5px;color:#8E8999}
.w{position:absolute;left:96px;right:96px;border-radius:56px;border:2px solid rgba(255,255,255,.16);box-shadow:inset 0 2px 0 rgba(255,255,255,.18),0 40px 90px rgba(0,0,0,.5)}
.lab{font-family:Inter;font-weight:500;font-size:26px;letter-spacing:3px;color:rgba(255,255,255,.7)}
"""
ARROW = '<i><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></i>'
def page(body):
    return f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="s"><div class="glow"></div>{body}<div class="foot"><span>@urlan.design</span>{ARROW}</div></div></body></html>'

def idea(n, head, sub, widget):
    return page(f'<div class="chip"><b>{n}</b>Ideia {n} de 3</div><p class="h">{head}</p><p class="sub" style="top:470px">{sub}</p>{widget}<div class="ex">Widget de exemplo, criado por mim.</div>')

# 1) prazos
rows = [("Clínica Vida", "Landing page", "amanhã", True), ("Loja Nova", "Banner", "22 dez", False), ("Café Brasa", "Cardápio", "26 dez", False)]
rh = "".join(f'<div style="display:flex;align-items:center;height:104px;border-top:2px solid rgba(255,255,255,.10);font-size:38px"><div style="flex:1"><b style="font-weight:700">{c}</b><span style="color:rgba(255,255,255,.62);margin-left:14px">{t}</span></div>'
    + (f'<span style="background:#C9A8FF;color:#1A0B45;font-weight:800;font-size:30px;padding:10px 26px;border-radius:999px">{d}</span>' if hot else f'<span style="font-size:34px;color:rgba(255,255,255,.8)">{d}</span>') + '</div>' for c, t, d, hot in rows)
w1 = f'<div class="w" style="top:640px;height:500px;padding:40px 48px;background:linear-gradient(160deg,#2a1a5e,#171236)"><div class="lab" style="margin-bottom:26px">ENTREGAS</div>{rh}</div>'
# 2) reuniao
w2 = '''<div class="w" style="top:640px;height:500px;padding:44px 52px;background:linear-gradient(160deg,#F6F2FF,#E6DDF8);color:#1B1626;border-color:rgba(255,255,255,.8)">
<div style="display:flex;justify-content:space-between;align-items:center"><span class="lab" style="color:#6f6881">REUNIÃO DE HOJE</span><span style="font-family:Inter;font-weight:500;font-size:28px;background:#1B1626;color:#F6F2FF;padding:8px 20px;border-radius:999px">em 35 min</span></div>
<div style="font-weight:800;font-size:76px;letter-spacing:-2px;margin-top:30px">14:00</div>
<div style="font-weight:700;font-size:42px;margin-top:6px">Revisão de layout, Café Brasa</div>
<div style="font-family:Inter;font-weight:500;font-size:30px;color:#6f6881;margin-top:10px">Pauta: ajustes do cardápio</div>
<div style="position:absolute;left:52px;right:52px;bottom:40px;height:96px;border-radius:28px;background:linear-gradient(180deg,#B88CFF,#8A55F0);color:#fff;font-weight:800;font-size:44px;display:flex;align-items:center;justify-content:center;box-shadow:0 14px 34px rgba(138,85,240,.45)">Entrar</div></div>'''
# 3) contagem
w3 = '''<div class="w" style="top:640px;height:500px;padding:44px 52px;background:linear-gradient(155deg,#1a1450 0%,#34197a 55%,#66228f 100%)">
<div class="lab">ENTREGA</div>
<div style="font-weight:800;font-size:200px;letter-spacing:-8px;line-height:1;margin-top:16px">5<span style="font-size:80px;letter-spacing:-2px;color:#C9A8FF;margin-left:18px">dias</span></div>
<div style="font-family:Inter;font-weight:500;font-size:34px;color:rgba(255,255,255,.78);margin-top:6px">Landing page, Clínica Vida</div>
<div style="position:absolute;left:52px;right:52px;bottom:48px;height:16px;border-radius:8px;background:rgba(255,255,255,.18)"><div style="width:62%;height:100%;border-radius:8px;background:#C9A8FF"></div></div></div>'''
# lista (slide 2)
items = ["Prazos dos clientes", "A reunião de hoje", "Contagem da entrega"]
li = "".join(f'<div style="display:flex;align-items:center;gap:30px;height:120px;border-top:2px solid rgba(255,255,255,.12);font-weight:700;font-size:64px;letter-spacing:-1.5px"><span style="width:76px;height:76px;border-radius:50%;background:#A255FD;display:flex;align-items:center;justify-content:center;font-size:44px;font-weight:800">{i}</span>{t}</div>' for i, t in enumerate(items, 1))
p2 = page(f'<p class="h" style="top:150px;font-size:104px;letter-spacing:-3.5px">3 ideias de widget pra <em>designer freelancer</em>.</p><div style="position:absolute;left:96px;right:96px;top:640px">{li}</div><p class="sub" style="top:1050px;font-size:44px">São sugestões minhas, não exemplos da Anthropic.</p>')
pages = {
  "slide-02": p2,
  "slide-03": idea(1, "<em>Prazos</em> dos clientes na tela inicial.", "O widget lê uma planilha com cliente, entrega e data.", w1),
  "slide-04": idea(2, "A <em>reunião</em> de hoje com botão de entrar.", "O exemplo oficial de preparo de reunião já traz um botão de entrar.", w2),
  "slide-05": idea(3, "<em>Contagem regressiva</em> da entrega.", "A Anthropic cita contagem de lançamento. Troque pelo dia da entrega.", w3),
}
with sync_playwright() as pw:
    br = pw.chromium.launch(); pg = br.new_page(viewport={"width": 1080, "height": 1350})
    for name, html in pages.items():
        f = pathlib.Path(__file__).parent / f"_{name}.html"; f.write_text(html)
        pg.goto("file://" + str(f)); pg.wait_for_timeout(600)
        pg.screenshot(path=str(D / f"{name}.png")); f.unlink()
    br.close()
