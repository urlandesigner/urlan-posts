"""Fechamento que usa o fundo da capa (estilo E). Uso: python3 fechamento.py <fundo.png> <saida.png> <cor_fundo> <cor_destaque> "Linha 1|Linha <em>2</em>" """
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
H=Path(__file__).parent; bg,out,cf,cd,t=sys.argv[1:6]; veu=sys.argv[6] if len(sys.argv)>6 else ".72"
html=f"""<!doctype html><meta charset=utf-8><style>@font-face{{font-family:GSF;src:url('../../template/fonts/google-sans-flex-latin-full-normal.woff2');font-weight:1 1000}}@font-face{{font-family:Caveat;src:url('../serie/caveat-latin-700-normal.woff2');font-weight:700}}
body{{margin:0}}.c{{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:GSF;color:#fff;background:{cf}}}.bg{{position:absolute;inset:0;width:100%;height:100%;transform:scale(-1,1)}}.v{{position:absolute;inset:0;background:{cf};opacity:{veu}}}
.t{{position:absolute;left:0;right:0;top:320px;text-align:center;font-weight:800;font-size:116px;line-height:1;letter-spacing:-4px}}.t em{{font-style:normal;color:{cd}}}.s{{position:absolute;left:0;right:0;top:690px;text-align:center;font:700 78px/1 Caveat;color:{cd}}}
.k{{position:absolute;left:94px;right:94px;top:860px;height:190px;box-sizing:border-box;border-radius:999px;background:rgba(0,0,0,.42);border:2px solid rgba(255,255,255,.28);display:flex;align-items:center;padding:0 26px 0 24px;gap:28px}}.k img{{width:140px;height:140px;border-radius:50%;object-fit:cover}}
.n{{flex:1;font-weight:700;font-size:40px;line-height:1.2}}.n small{{display:block;font-weight:500;font-size:28px;opacity:.85;margin-top:4px}}.k span{{background:{cd};color:{cf};font-weight:800;font-size:36px;height:96px;padding:0 48px;border-radius:999px;display:flex;align-items:center}}
</style><div class=c><img class=bg src="{bg}"><div class=v></div><div class=t>{t.replace('|','<br>')}</div><div class=s>Comenta aqui embaixo</div><div class=k><img src="../../template/assets/avatar-hd.webp"><div class=n>@urlan.design<small>AI Product Designer</small></div><span>Seguir</span></div></div>"""
f=H/"_f.html"; f.write_text(html)
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={"width":1080,"height":1350}); g.goto(f.resolve().as_uri()); g.evaluate("document.fonts.ready"); g.wait_for_timeout(300); g.screenshot(path=out); b.close()
f.unlink()
