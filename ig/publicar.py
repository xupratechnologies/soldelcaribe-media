#!/usr/bin/env python3
"""Publica en @insurancesoldc el post de la fecha, si hay uno en posts.yaml.

    python ig/publicar.py                      # hoy (hora de Miami la decide el workflow)
    python ig/publicar.py --fecha 2026-12-04 --tipo foto   # la imagen de ese dia (12:00 pm)
    python ig/publicar.py --fecha 2026-12-04 --tipo reel   # el video de ese dia (7:00 pm)
    python ig/publicar.py --fecha 2026-12-04 --dry-run   # crea el contenedor y NO publica

Desde el 2026-12-04 salen DOS posts al dia (decision de Luis el 3-dic-2026): una imagen a las 12:00 pm y
un video a las 7:00 pm. Por eso un post se identifica por fecha Y tipo, no solo por fecha. Sin --tipo se
publica el primero que haya ese dia (como antes), para que el respaldo de la computadora siga sirviendo.

Salida: 0 = publicado, o no tocaba | 1 = error.

Variables: IG_TOKEN, IG_USER_ID, IG_BASE_URL (donde GitHub Pages sirve esta carpeta).
Mismo metodo que Finca El Guamito: contenedor -> esperar FINISHED -> publicar. Publicar justo
despues de crear el contenedor falla con "Media ID is not available".
"""
import argparse
import datetime
import os
import sys
import time
from pathlib import Path

import requests
import yaml

AQUI = Path(__file__).resolve().parent
GRAPH = 'https://graph.facebook.com/v21.0'


def limpiar(texto):
    """El token puede venir dentro de un mensaje de error de la API: nunca se imprime."""
    t = os.environ.get('IG_TOKEN', '').strip()
    return str(texto).replace(t, '<TOKEN-OCULTO>') if t else str(texto)


def api(metodo, ruta, **params):
    params['access_token'] = os.environ['IG_TOKEN'].strip()
    r = getattr(requests, metodo)(f'{GRAPH}/{ruta}', params=params, timeout=90)
    d = r.json()
    if 'error' in d:
        raise RuntimeError(f"{limpiar(d['error'].get('message'))} (code {d['error'].get('code')})")
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--fecha', default=datetime.date.today().isoformat())
    ap.add_argument('--tipo', choices=['foto', 'reel'], default=None, help='imagen (12:00 pm) o video (7:00 pm)')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--solo-si-hoy-vacio', action='store_true',
                    help='no publica si la cuenta ya tiene CUALQUIER post de hoy (lo usa el respaldo de la computadora)')
    a = ap.parse_args()

    cola = yaml.safe_load((AQUI / 'posts.yaml').read_text(encoding='utf-8')) or []
    es = lambda f: 'reel' if f.get('tipo') == 'reel' else 'foto'
    fila = next((f for f in cola if str(f.get('fecha')) == a.fecha and a.tipo in (None, es(f))), None)
    if fila is None:
        print(f"no hay {a.tipo or 'post'} para {a.fecha}; no toca")
        return
    ig, base = os.environ['IG_USER_ID'].strip(), os.environ['IG_BASE_URL'].strip().rstrip('/')
    reel = fila.get('tipo') == 'reel'
    url = f"{base}/{'reels' if reel else 'img'}/{a.fecha}.{'mp4' if reel else 'jpg'}"
    caption = str(fila['caption']).strip()
    print(f"{a.fecha} | {'reel' if reel else 'foto'} | {url} | pie de {len(caption)} caracteres")

    try:
        # Si una corrida anterior de hoy ya publico (reintento manual, cron repetido), no se duplica.
        # Se comparan solo letras y numeros: Instagram puede devolver el pie con espacios o emojis distintos.
        def llave(t):
            return ''.join(c for c in str(t).lower() if c.isalnum())[:70]

        def dia_miami(ts):
            d = datetime.datetime.strptime(ts[:19], '%Y-%m-%dT%H:%M:%S').replace(tzinfo=datetime.timezone.utc)
            try:
                from zoneinfo import ZoneInfo
                return d.astimezone(ZoneInfo('America/New_York')).date().isoformat()
            except Exception:
                return (d - datetime.timedelta(hours=5)).date().isoformat()

        for m in api('get', f'{ig}/media', fields='caption,timestamp', limit=10).get('data', []):
            if llave(m.get('caption') or '') == llave(caption) and m.get('timestamp', '')[:10] >= a.fecha:
                print('este post ya esta publicado; no se repite')
                return
            if a.solo_si_hoy_vacio and dia_miami(m.get('timestamp', '1970-01-01T00:00:00')) == a.fecha:
                print('la cuenta ya tiene un post de hoy; el respaldo no publica nada')
                return

        h = requests.head(url, timeout=30, allow_redirects=True)
        tipo = (h.headers.get('Content-Type') or '').lower()
        if h.status_code != 200 or not tipo.startswith('video/' if reel else 'image/'):
            raise RuntimeError(f"{url} no es descargable (HTTP {h.status_code}, {tipo or 'sin tipo'})")

        if reel:
            cid = api('post', f'{ig}/media', media_type='REELS', video_url=url, caption=caption, share_to_feed='true')['id']
        else:
            cid = api('post', f'{ig}/media', image_url=url, caption=caption)['id']
        print('contenedor:', cid)
        limite = time.time() + (15 if reel else 5) * 60
        while True:
            d = api('get', cid, fields='status_code,status')
            if d.get('status_code') == 'FINISHED':
                break
            if d.get('status_code') in ('ERROR', 'EXPIRED') or time.time() > limite:
                raise RuntimeError(f"el contenedor quedo en {d.get('status_code')}: {limpiar(d.get('status'))}")
            time.sleep(10)

        if a.dry_run:
            print('--dry-run: NO se publica. El contenedor caduca solo en 24 h')
            return
        mid = api('post', f'{ig}/media_publish', creation_id=cid)['id']
        print('PUBLICADO:', api('get', mid, fields='permalink').get('permalink', mid))
    except Exception as e:
        print('ERROR:', limpiar(e))
        sys.exit(1)


if __name__ == '__main__':
    main()
