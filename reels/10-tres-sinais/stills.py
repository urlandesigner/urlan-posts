from playwright.sync_api import sync_playwright
import pathlib, sys
from PIL import Image
N=9
u=pathlib.Path('index.html').resolve().as_uri()
with sync_playwright() as pw:
    b=pw.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1920})
    pg.goto(u);pg.evaluate("document.fonts.ready");pg.wait_for_timeout(600)
    for i in range(1,N+1):
        pg.evaluate(f"show({i})");pg.wait_for_timeout(120);pg.screenshot(path=f'still-{i}.png')
    b.close()
ims=[Image.open(f'still-{i}.png').convert('RGB').resize((324,576)) for i in range(1,N+1)]
s=Image.new('RGB',(5*334,2*586),'#F3F1F6')
for k,im in enumerate(ims): s.paste(im,((k%5)*334,(k//5)*586))
s.save('/home/claude/r10-stills.png')
