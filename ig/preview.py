#!/usr/bin/env python3
"""Arma preview/index.html: la pagina con codigo donde se ven los borradores por aprobar y los posts programados.

    PREVIEW_CODE=... python ig/preview.py

Corre igual en la computadora (lo llama MARKETING/INSTAGRAM/generar_preview.py) y en GitHub Actions
(secreto PREVIEW_CODE). El repo es publico, asi que los textos van cifrados (AES-GCM, clave derivada del
codigo con PBKDF2) y el navegador los descifra con el codigo. Las imagenes y los videos si son publicos
para quien conozca su direccion exacta: Instagram los necesita asi.
"""
import base64
import datetime
import json
import os
import sys
from pathlib import Path

import yaml
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

IG = Path(__file__).resolve().parent
ITER = 250000
DIAS = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']
MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']

PAGINA = r"""<!doctype html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>Sol del Caribe · Próximas publicaciones</title>
<style>
:root{--azul:#0A2E5A;--oro:#F5A623;--crema:#FFFBF2;--tinta:#1b2440}
*{box-sizing:border-box}body{margin:0;font-family:"Segoe UI",system-ui,-apple-system,Arial,sans-serif;background:#f3ede0;color:var(--tinta)}
header{background:var(--azul);color:#fff;padding:22px 16px;text-align:center}
header h1{margin:0;font-size:22px}header p{margin:6px 0 0;opacity:.85;font-size:14px}
.puerta{max-width:380px;margin:60px auto;padding:26px 20px;background:#fff;border-radius:18px;box-shadow:0 8px 26px rgba(10,46,90,.14);text-align:center}
.puerta h2{margin:0 0 6px;font-size:20px;color:var(--azul)}.puerta p{margin:0 0 16px;font-size:14px;color:#555}
.puerta input{width:100%;font-size:20px;padding:12px;border:2px solid #cfd6e4;border-radius:12px;text-align:center;letter-spacing:.08em;text-transform:uppercase}
.puerta button{margin-top:12px;width:100%;font-size:17px;font-weight:700;padding:13px;border:0;border-radius:12px;background:var(--azul);color:#fff;cursor:pointer}
.error{color:#b3261e;font-size:14px;min-height:20px;margin-top:10px}
main{max-width:1180px;margin:0 auto;padding:16px}
.aviso{background:var(--crema);border-left:5px solid var(--oro);border-radius:10px;padding:12px 14px;font-size:14px;margin-bottom:16px}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:18px}
.c{background:#fff;border-radius:16px;padding:12px;box-shadow:0 4px 14px rgba(0,0,0,.08)}
.f{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:10px;font-weight:700;color:var(--azul);font-size:15px}
.t{font-size:12px;font-weight:700;padding:4px 9px;border-radius:999px;background:#e8eefb;color:var(--azul);white-space:nowrap}
.t.r{background:#fde9cf;color:#8a4b00}.t.h{background:#d9f2e1;color:#126b3a}
img,video{width:100%;border-radius:12px;display:block;background:#eee}
pre{white-space:pre-wrap;word-wrap:break-word;font-family:inherit;font-size:14.5px;line-height:1.5;margin:12px 2px 2px}
.h{font-size:19px;color:var(--azul);margin:22px 4px 12px}.c.b{outline:3px dashed var(--oro)}.fu{font-size:12.5px;color:#666;border-top:1px solid #eee;padding-top:8px}
footer{text-align:center;font-size:12px;color:#777;padding:24px 16px}
</style></head><body>
<header><h1>Sol del Caribe Insurance</h1><p>Próximas publicaciones de Instagram · @insurancesoldc</p></header>
<div class="puerta" id="puerta"><h2>Vista previa privada</h2><p>Escribe el código que te compartimos.</p>
<input id="cod" autocomplete="off" autocapitalize="characters" placeholder="CÓDIGO"><button id="ok">Entrar</button><div class="error" id="err"></div></div>
<main id="main" hidden></main><footer>Actualizado el __FECHA__ · Preparado por Xupra</footer>
<script>
const D=__DATOS__;
const b=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
async function abrir(cod){
  const k0=await crypto.subtle.importKey("raw",new TextEncoder().encode(cod.trim().toUpperCase()),"PBKDF2",false,["deriveKey"]);
  const k=await crypto.subtle.deriveKey({name:"PBKDF2",salt:b(D.s),iterations:D.n,hash:"SHA-256"},k0,{name:"AES-GCM",length:256},false,["decrypt"]);
  return JSON.parse(new TextDecoder().decode(await crypto.subtle.decrypt({name:"AES-GCM",iv:b(D.i)},k,b(D.c))));
}
function pintar(x){
  const m=document.getElementById("main"),e=t=>t.replace(/[&<>]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;"}[c]));
  const bor=(x.borradores||[]).length?'<h2 class="h">Borradores por aprobar</h2><div class="g">'+x.borradores.map(p=>
    '<div class="c b"><div class="f"><span>'+e(p.titulo)+'</span><span class="t r">'+(p.tipo=="reel"?'Borrador · video':'Borrador · imagen')+'</span></div>'+
    (p.tipo=="reel"?'<video src="'+p.media+'" controls preload="metadata" playsinline></video>':'<img loading="lazy" src="'+p.media+'" alt="">')+'<pre>'+e(p.texto)+'</pre>'+
    (p.fuentes?'<pre class="fu">'+e(p.fuentes)+'</pre>':'')+'</div>').join("")+'</div><h2 class="h">Programadas</h2>':'';
  m.innerHTML='<div class="aviso">'+e(x.nota)+'</div>'+bor+'<div class="g">'+x.posts.map(p=>
    '<div class="c"><div class="f"><span>'+e(p.dia)+'</span><span class="t '+(p.hoy?'h':p.tipo=="reel"?'r':'')+'">'+(p.hoy?'Hoy':p.tipo=="reel"?'Reel (video)':'Imagen')+'</span></div>'+
    (p.tipo=="reel"?'<video src="'+p.media+'" controls preload="metadata" playsinline></video>':'<img loading="lazy" src="'+p.media+'" alt="">')+
    '<pre>'+e(p.texto)+'</pre></div>').join("")+'</div>';
  document.getElementById("puerta").hidden=true;m.hidden=false;
}
async function entrar(){
  const c=document.getElementById("cod").value,err=document.getElementById("err");err.textContent="";
  if(!c.trim())return;
  try{pintar(await abrir(c));try{sessionStorage.setItem("c",c)}catch(_){}}
  catch(_){err.textContent="Código incorrecto. Revísalo e intenta de nuevo."}
}
document.getElementById("ok").onclick=entrar;
document.getElementById("cod").addEventListener("keydown",e=>{if(e.key=="Enter")entrar()});
try{const g=sessionStorage.getItem("c");if(g){document.getElementById("cod").value=g;entrar()}}catch(_){}
</script></body></html>"""



def hoy_miami():
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo('America/New_York')).date()
    except Exception:
        return (datetime.datetime.utcnow() - datetime.timedelta(hours=5)).date()


def borradores():
    """Cada borrador es ig/borradores/<nombre>.yaml (titulo, caption, fuentes) mas su archivo: <nombre>.mp4 (video)
    o <nombre>.jpg (imagen ya dibujada por disenar.py). Sin archivo todavia no se muestra."""
    res = []
    for y in sorted((IG / 'borradores').glob('*.yaml')):
        d = yaml.safe_load(y.read_text(encoding='utf-8')) or {}
        for ext in ('.mp4', '.jpg'):
            if y.with_suffix(ext).exists():
                res.append((y.stem, ext, d))
                break
    return res


def main():
    codigo = os.environ.get('PREVIEW_CODE', '').strip().upper()
    if not codigo:
        sys.exit('falta PREVIEW_CODE')
    hoy = hoy_miami()
    posts = []
    for p in yaml.safe_load((IG / 'posts.yaml').read_text(encoding='utf-8')) or []:
        d = datetime.date.fromisoformat(str(p['fecha']))
        if d < hoy:
            continue
        reel = p.get('tipo') == 'reel'
        posts.append({'dia': f"{DIAS[d.weekday()]} {d.day} de {MESES[d.month - 1]} · {'7:00 pm' if reel else '12:00 pm'}",
                      '_o': (str(p['fecha']), 1 if reel else 0), 'tipo': 'reel' if reel else 'foto', 'hoy': d == hoy,
                      'media': f"../ig/{'reels' if reel else 'img'}/{p['fecha']}.{'mp4' if reel else 'jpg'}", 'texto': p['caption']})
    bor = [{'titulo': str(d.get('nombre_visible') or d.get('titulo', n)).replace('*', '').replace(chr(10), ' ').strip(),
            'tipo': 'reel' if ext == '.mp4' else 'foto', 'media': f'../ig/borradores/{n}{ext}', 'texto': str(d.get('caption', '')).strip(),
            'fuentes': 'Nombre para aprobarlo: ' + n + (chr(10) + 'Fuentes: ' + '; '.join(d['fuentes']) if d.get('fuentes') else '')}
           for n, ext, d in borradores()]
    posts.sort(key=lambda x: x.pop('_o'))        # por dia, y dentro del dia primero la imagen del mediodia
    nota = (f'{len(posts)} publicaciones programadas. Salen solas dos al día (hora de Miami): una imagen a las 12:00 pm '
            'y un video a las 7:00 pm. '
            'Si quieres cambiar un texto o una imagen, avísanos antes de su fecha.')
    if bor:
        nota = f'{len(bor)} borrador(es) esperando aprobación. ' + nota
    datos = {'nota': nota, 'posts': posts, 'borradores': bor}
    sal, iv = os.urandom(16), os.urandom(12)
    clave = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=sal, iterations=ITER).derive(codigo.encode())
    cif = AESGCM(clave).encrypt(iv, json.dumps(datos, ensure_ascii=False).encode('utf-8'), None)
    e = lambda x: base64.b64encode(x).decode()
    dest = IG.parent / 'preview'
    dest.mkdir(exist_ok=True)
    (dest / 'index.html').write_text(PAGINA.replace('__DATOS__', json.dumps({'s': e(sal), 'i': e(iv), 'c': e(cif), 'n': ITER}))
                                     .replace('__FECHA__', f'{hoy.day} de {MESES[hoy.month - 1]} de {hoy.year}'), encoding='utf-8')
    print(len(posts), 'posts y', len(bor), 'borradores en la vista previa')


if __name__ == '__main__':
    main()
