#!/usr/bin/env python3
"""Dibuja los disenos de Instagram (1080x1350) de Sol del Caribe a partir de sus campos de texto.

Es el UNICO lugar donde vive el diseno. Lo usan:
  - la computadora:  MARKETING/INSTAGRAM/render_posts.py (tandas que prepara Claude con Luis)
  - GitHub Actions:  `python ig/disenar.py` dibuja los borradores de imagen de ig/borradores/ que
                     deja la tarea semanal de la nube (un .yaml con tipo: foto y sin .jpg todavia)

Campos de un diseno: estilo (crema | azul | festivo), etiqueta, titulo (*asi* resalta; el salto de linea
se elige a mano), sub, puntos (lista), sello, y opcionalmente una foto que va arriba.
Si el texto no cabe, NO se dibuja: se avisa. Un diseno cortado no debe llegar a publicarse.
"""
import html
import re
import sys
from pathlib import Path

IG = Path(__file__).resolve().parent
LOGO = (IG / 'assets' / 'logo.png').as_uri()
WHATSAPP = '305-221-7100'

CSS = """
*{margin:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:'DM Sans','Segoe UI Emoji','Noto Color Emoji',sans-serif}
body{display:flex;flex-direction:column;position:relative}
.crema{background:radial-gradient(circle at 50% 18%,#FFFBF2 0%,#FBEBD0 68%,#F4D9AE 100%);--tit:#0A2E5A;--res:#C2410C;--txt:#2A2A3C;
 --tarj:#fff;--tarjtxt:#0A2E5A;--sello:#0A2E5A;--sellotxt:#fff;--sellores:#FFC93C}
.azul{background:radial-gradient(circle at 50% 16%,#17508F 0%,#0A2E5A 62%,#071F3F 100%);--tit:#fff;--res:#FFC93C;--txt:#E8EEF7;
 --tarj:rgba(255,255,255,.1);--tarjtxt:#fff;--sello:#F5A623;--sellotxt:#0A2E5A;--sellores:#0A2E5A}
.festivo{background:radial-gradient(circle at 50% 20%,#B3261E 0%,#7A1410 64%,#4E0B09 100%);--tit:#fff;--res:#FFD66B;--txt:#FBEBD0;
 --tarj:rgba(255,255,255,.1);--tarjtxt:#fff;--sello:#FFD66B;--sellotxt:#5A0E0B;--sellores:#5A0E0B}
.sol{position:absolute;right:-190px;top:-190px;width:560px;height:560px;border-radius:50%;
 background:radial-gradient(circle,rgba(245,166,35,.34) 0%,rgba(245,166,35,0) 68%)}
.sol2{position:absolute;left:-230px;bottom:-60px;width:620px;height:620px;border-radius:50%;
 background:radial-gradient(circle,rgba(245,166,35,.16) 0%,rgba(245,166,35,0) 70%)}
.cab{padding:70px 0 0;display:flex;justify-content:center;position:relative}
.cab .lg{background:#fff;border-radius:30px;padding:16px 30px;box-shadow:0 12px 34px rgba(0,0,0,.22)}
.crema .cab .lg{background:transparent;box-shadow:none;padding:0}
.cab img{height:190px;display:block}
.cuerpo{flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:0 76px;text-align:center;position:relative}
.eti{font-weight:800;font-size:31px;letter-spacing:.2em;color:var(--res);margin-bottom:22px}
h1{font-family:'Playfair Display','Segoe UI Emoji','Noto Color Emoji',serif;font-weight:800;color:var(--tit);font-size:__TAM__px;line-height:1.04}
h1 em{font-style:normal;color:var(--res)}
.raya{width:130px;height:6px;border-radius:3px;background:linear-gradient(90deg,#F5A623,#E09410);margin:34px 0 30px}
.sub{font-size:43px;line-height:1.3;font-weight:500;color:var(--txt);max-width:900px}
.puntos{display:flex;flex-direction:column;gap:18px;width:100%;margin-top:6px}
.sub + .puntos{margin-top:28px}
.p{background:var(--tarj);border-radius:24px;padding:22px 28px;display:flex;align-items:center;gap:24px;text-align:left;
 box-shadow:0 8px 22px rgba(10,46,90,.13);border-left:10px solid #F5A623}
.n{flex:none;width:64px;height:64px;border-radius:50%;background:#0A2E5A;color:#FFC93C;font-family:'Playfair Display',serif;
 font-weight:800;font-size:36px;display:flex;align-items:center;justify-content:center}
.azul .n,.festivo .n{background:#F5A623;color:#0A2E5A}
.t{font-size:40px;font-weight:700;color:var(--tarjtxt);line-height:1.2}
.sello{margin-top:36px;background:var(--sello);color:var(--sellotxt);font-weight:800;font-size:38px;padding:18px 40px;border-radius:999px;
 box-shadow:0 10px 26px rgba(0,0,0,.2)}
.pie{background:#071F3F;color:#fff;height:112px;display:flex;align-items:center;justify-content:space-between;padding:0 60px;
 font-weight:700;font-size:34px;position:relative}
.crema .pie{background:#0A2E5A}
.festivo .pie{background:#3A0806}
.pie b{color:#FFC93C;font-weight:800}
.pie span:last-child{font-size:30px;opacity:.85}
/* posts con foto: la foto ocupa la parte de arriba y el logo va encima, en la esquina */
.foto{height:590px;background-size:cover;background-position:center 30%;position:relative;flex:none}
.foto:after{content:"";position:absolute;left:0;right:0;bottom:0;height:150px;background:linear-gradient(to top,var(--fondo),transparent)}
.crema{--fondo:#FDF3E0}.azul{--fondo:#0E3A6E}.festivo{--fondo:#93201A}
.foto .lg{position:absolute;left:34px;top:34px;background:#fff;border-radius:22px;padding:12px 20px;box-shadow:0 10px 28px rgba(0,0,0,.3);z-index:2}
.foto .lg img{height:104px;display:block}
.confoto.crema{background:linear-gradient(#FDF3E0,#F7E1BC)}
.confoto.azul{background:linear-gradient(#0E3A6E,#071F3F)}
.confoto .sol,.confoto .sol2{display:none}
.confoto .cuerpo{padding-top:6px}
.confoto .raya{margin:22px 0 20px}
.confoto .sub{font-size:39px}
.confoto .t{font-size:36px}.confoto .p{padding:15px 24px}.confoto .n{width:54px;height:54px;font-size:30px}.confoto .puntos{gap:13px}
.confoto .sello{margin-top:22px;font-size:34px;padding:14px 34px}
/* con frase Y lista el texto queda justo: la foto cede un poco de alto */
.denso .foto{height:510px}
"""



def marcar(texto):
    """*asi* -> resaltado; los saltos de linea se respetan."""
    t = html.escape(str(texto).strip())
    return re.sub(r'\*(.+?)\*', r'<em>\1</em>', t).replace('\n', '<br>')


def pagina(p, logo, foto=None):
    """HTML del diseno. `logo` y `foto` son direcciones (file://...) ya resueltas; `foto` es opcional."""
    lineas = str(p['titulo']).strip().splitlines()
    largo = max(len(l.replace('*', '')) for l in lineas)
    tam = 128 if largo <= 12 else 112 if largo <= 15 else 98 if largo <= 18 else 86
    if p.get('puntos'):
        tam = min(tam, 96)
    if foto:
        tam = min(tam - 22, 84 if p.get('puntos') else 96)
    cuerpo =f'<div class="eti">{html.escape(p["etiqueta"])}</div>' if p.get('etiqueta') else ''
    cuerpo += f'<h1>{marcar(p["titulo"])}</h1><div class="raya"></div>'
    if p.get('sub'):
        cuerpo += f'<div class="sub">{marcar(p["sub"])}</div>'
    if p.get('puntos'):
        cuerpo += '<div class="puntos">' + ''.join(
            f'<div class="p"><div class="n">{i}</div><div class="t">{marcar(x)}</div></div>' for i, x in enumerate(p['puntos'], 1)) + '</div>'
    if p.get('sello'):
        cuerpo += f'<div class="sello">{marcar(p["sello"])}</div>'
    return ('<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800'
            '&family=DM+Sans:wght@500;700;800&display=swap" rel="stylesheet"><style>' + CSS.replace('__TAM__', str(tam)) + '</style></head>'
            f'<body class="{p.get("estilo", "crema")}{" confoto" if foto else ""}{" denso" if foto and p.get("sub") and p.get("puntos") else ""}"><div class="sol"></div><div class="sol2"></div>'
            + (f'<div class="foto" style="background-image:url(\'{foto}\')"><div class="lg"><img src="{logo}"></div></div>'
               if foto else f'<div class="cab"><div class="lg"><img src="{logo}"></div></div>') +
            f'<div class="cuerpo">{cuerpo}</div>'
            f'<div class="pie"><span>📲 WhatsApp <b>{WHATSAPP}</b></span><span>@insurancesoldc</span></div></body></html>')



def dibujar(pag, p, salida, foto=None, logo=LOGO):
    """Dibuja el diseno en `salida` (.jpg) con una pagina de Playwright ya abierta (viewport 1080x1350).
    Devuelve False, sin escribir nada, si el texto no cabe."""
    from PIL import Image
    salida = Path(salida)
    h = salida.with_suffix('.tmp.html')      # a un archivo, para que la pagina pueda cargar file://
    h.write_text(pagina(p, logo, foto), encoding='utf-8')
    try:
        pag.goto(h.as_uri(), wait_until='networkidle')
        pag.evaluate('document.fonts.ready')
        if pag.evaluate('(() => { const c = document.querySelector(".cuerpo"); return c.scrollHeight > c.clientHeight + 2 })()'):
            return False
        png = salida.with_suffix('.tmp.png')
        pag.screenshot(path=str(png))
        Image.open(png).convert('RGB').save(salida, quality=92)
        png.unlink()
        return True
    finally:
        h.unlink()


def main():
    """Dibuja los borradores de imagen que todavia no tienen su .jpg."""
    import yaml
    from playwright.sync_api import sync_playwright
    pendientes = []
    for y in sorted((IG / 'borradores').glob('*.yaml')):
        d = yaml.safe_load(y.read_text(encoding='utf-8')) or {}
        if d.get('tipo') == 'foto' and not y.with_suffix('.jpg').exists():
            pendientes.append((y, d))
    if not pendientes:
        print('no hay borradores de imagen por dibujar')
        return
    malos = []
    with sync_playwright() as pw:
        nav = pw.chromium.launch()
        pag = nav.new_page(viewport={'width': 1080, 'height': 1350})
        for y, d in pendientes:
            faltan = [k for k in ('titulo', 'caption') if not str(d.get(k) or '').strip()]
            foto = None
            if d.get('imagen'):
                f = IG / 'borradores' / Path(str(d['imagen'])).name
                if f.exists():
                    foto = f.as_uri()
                else:
                    faltan.append(f'la foto {f.name}')
            if faltan:
                malos.append(f'{y.stem}: falta {", ".join(faltan)}')
            elif dibujar(pag, d, y.with_suffix('.jpg'), foto):
                print('dibujado:', y.stem)
            else:
                malos.append(f'{y.stem}: el texto no cabe en el diseno, hay que acortarlo')
        nav.close()
    if malos:
        for m in malos:
            print('::error::' + m)
        sys.exit(1)


if __name__ == '__main__':
    main()
