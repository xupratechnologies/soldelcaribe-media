#!/usr/bin/env python3
"""Baja a ig/borradores/ los archivos que un borrador solo trae como direccion.

    python ig/traer.py

Por que existe: las tareas de la nube corren con la red restringida y NO pueden descargar de Higgsfield
(lo vimos el 2026-11-30: generaron dos fotos y no pudieron bajarlas). GitHub Actions si puede. Entonces
la nube solo anota la direccion en el .yaml y este script, que corre en GitHub, trae el archivo:

    video_url:  https://...mp4   ->  <nombre>.mp4        (si pesa mas de 45 MB se recodifica)
    imagen_url: https://...jpg   ->  <nombre>_foto.jpg   y anota `imagen: <nombre>_foto.jpg` en el .yaml

Solo acepta direcciones https de los servidores de Higgsfield; cualquier otra se rechaza.
"""
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

import yaml

BOR = Path(__file__).resolve().parent / 'borradores'
SERVIDORES = ('.cloudfront.net', '.higgsfield.ai')
TOPE_VIDEO = 45 * 1024 * 1024
TOPE_DESCARGA = 120 * 1024 * 1024


def bajar(url, destino):
    u = urllib.parse.urlparse(url)
    if u.scheme != 'https' or not (u.hostname or '').endswith(SERVIDORES):
        raise ValueError(f'direccion no permitida: {url}')
    req = urllib.request.Request(url, headers={'User-Agent': 'soldelcaribe-media'})
    with urllib.request.urlopen(req, timeout=120) as r, open(destino, 'wb') as f:
        total = 0
        while True:
            trozo = r.read(1 << 20)
            if not trozo:
                break
            total += len(trozo)
            if total > TOPE_DESCARGA:
                raise ValueError(f'el archivo pasa de {TOPE_DESCARGA >> 20} MB')
            f.write(trozo)
    return total


def main():
    malos = []
    for y in sorted(BOR.glob('*.yaml')):
        d = yaml.safe_load(y.read_text(encoding='utf-8')) or {}
        n = y.stem
        try:
            if d.get('video_url') and not (BOR / f'{n}.mp4').exists():
                tmp = BOR / f'{n}.descarga.mp4'
                peso = bajar(str(d['video_url']), tmp)
                if tmp.read_bytes()[4:8] != b'ftyp':
                    tmp.unlink()
                    raise ValueError('lo descargado no es un video mp4')
                if peso > TOPE_VIDEO:      # GitHub avisa desde 50 MB y rechaza desde 100
                    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(tmp), '-c:v', 'libx264', '-b:v', '6M', '-maxrate', '6.5M',
                                    '-bufsize', '12M', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', str(BOR / f'{n}.mp4')], check=True)
                    tmp.unlink()
                else:
                    tmp.rename(BOR / f'{n}.mp4')
                print(f'video traido: {n} ({peso >> 20} MB)')
            if d.get('imagen_url') and not d.get('imagen'):
                from PIL import Image
                foto = BOR / f'{n}_foto.jpg'
                tmp = BOR / f'{n}.descarga.img'
                bajar(str(d['imagen_url']), tmp)
                im = Image.open(tmp).convert('RGB')
                if im.width > 1600:
                    im = im.resize((1600, round(im.height * 1600 / im.width)))
                im.save(foto, quality=88)
                tmp.unlink()
                y.write_text(y.read_text(encoding='utf-8').rstrip('\n') + f'\nimagen: {foto.name}\n', encoding='utf-8')
                print(f'foto traida: {n}')
        except Exception as e:
            for resto in BOR.glob(f'{n}.descarga.*'):
                resto.unlink()
            malos.append(f'{n}: {e}')
    for m in malos:
        print('::error::' + m)
    sys.exit(1 if malos else 0)


if __name__ == '__main__':
    main()
