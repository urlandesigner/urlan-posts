"""Fundo de interface: canvas com cursores e cartões de agente. Gera semana/bg-agente.png. Sem logo de ferramenta."""
from playwright.sync_api import sync_playwright
import cv2
from efeitos import grao, H
cur=lambda x,y,c,n,r=0:f'<div style="position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg)"><svg width="62" height="66" viewBox="0 0 62 66"><path d="M6 4l48 22-21 8-9 22z" fill="{c}" stroke="#fff" stroke-width="5" stroke-linejoin="round"/></svg><span style="position:absolute;left:46px;top:52px;background:{c};color:#fff;font-weight:700;font-size:30px;padding:10px 22px;border-radius:14px;white-space:nowrap">{n}</span></div>'
html=f"""<!doctype html><meta charset=utf-8><style>@font-face{{font-family:G;src:url('../../template/fonts/google-sans-flex-latin-full-normal.woff2');font-weight:1 1000}}
*{{box-sizing:border-box}}body{{margin:0}}.p{{position:relative;width:1080px;height:1350px;overflow:hidden;font:500 26px/1.3 G;color:#1B1030;background:radial-gradient(circle at 18px 18px,rgba(120,60,0,.24) 3px,transparent 3.6px) 0 0/36px 36px,linear-gradient(160deg,#FFD23F,#FFB01F)}}
.c{{position:absolute;border-radius:36px;padding:30px;box-shadow:0 36px 60px rgba(120,50,0,.35)}}.l{{display:flex;gap:16px;align-items:center;padding:13px 0}}.o{{width:30px;height:30px;border-radius:50%;flex:none}}
.k{{position:absolute;width:22px;height:22px;background:#fff;border:5px solid #1F5BFF}}</style><div class=p>
<div class=c style="left:34px;top:52px;width:420px;background:#FF4F8B;color:#fff;transform:rotate(-7deg)"><div style="opacity:.85;font-size:24px">Comentário</div><div style="font-weight:700;font-size:34px;line-height:1.2;margin-top:8px">Aumenta esse botão nas três telas</div></div>
<div style="position:absolute;right:46px;top:84px;width:356px;height:236px;border:5px solid #1F5BFF"><div style="position:absolute;inset:14px;border-radius:26px;background:linear-gradient(140deg,#1F5BFF,#17C3B2)"></div><div style="position:absolute;left:52px;right:52px;top:74px;height:82px;border-radius:99px;background:rgba(255,255,255,.35);border:3px solid rgba(255,255,255,.8);color:#fff;font-weight:700;font-size:34px;display:flex;align-items:center;justify-content:center">Comprar</div>
<i class=k style="left:-14px;top:-14px"></i><i class=k style="right:-14px;top:-14px"></i><i class=k style="left:-14px;bottom:-14px"></i><i class=k style="right:-14px;bottom:-14px"></i></div>
<div class=c style="left:-36px;bottom:-30px;width:400px;background:#1B1030;color:#fff;transform:rotate(5deg)"><div style="opacity:.7;font-size:24px;margin-bottom:6px">Fila</div><div class=l><i class=o style="background:#22C98B"></i>Versão desktop</div><div class=l><i class=o style="background:#FFD23F"></i>Adaptar pro celular</div><div class=l><i class=o style="background:#5A4A7A"></i>Estado vazio</div><div class=l><i class=o style="background:#5A4A7A"></i>Textos</div></div>
<div class=c style="right:-46px;bottom:-24px;width:390px;background:#fff;transform:rotate(-6deg)"><div style="color:#7A6E90;font-size:24px;margin-bottom:6px">Memória</div><div class=l><i class=o style="background:#1F5BFF"></i>Espaço de 8 em 8</div><div class=l><i class=o style="background:#FF4F8B"></i>Botão embaixo</div><div class=l><i class=o style="background:#17C3B2"></i>Texto direto</div><div class=l><i class=o style="background:#FF7A2B"></i>Sem exclamação</div></div>
{cur(498,150,'#1F5BFF','Agente')}{cur(812,962,'#E0341F','Você',-4)}</div>"""
t=H/"_ui.html"; t.write_text(html); o=str(H/"semana/bg-agente.png")
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={"width":1080,"height":1350}); g.goto(t.resolve().as_uri()); g.evaluate("document.fonts.ready"); g.wait_for_timeout(300); g.screenshot(path=o); b.close()
t.unlink(); cv2.imwrite(o,grao(cv2.imread(o),11))
