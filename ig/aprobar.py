#!/usr/bin/env python3
"""Aprueba (o descarta) un borrador de video y lo pone en la cola de Instagram.

    python ig/aprobar.py --borrador ep03_choque_sin_seguro --fecha auto
    python ig/aprobar.py --borrador ep03_choque_sin_seguro --fecha 2027-01-07
    python ig/aprobar.py --borrador ep03_choque_sin_seguro --descartar

Un borrador es ig/borradores/<nombre>.mp4 + <nombre>.yaml (titulo, caption, fuentes). Los deja ahi la
tarea semanal de la nube; nada se publica hasta que alguien lo aprueba con este script, que corre el
workflow "Aprobar episodio" desde GitHub (tambien desde el celular).

--fecha auto = el siguiente dia libre de la cadencia: dos dias despues del ultimo post de la cola.
La fila queda marcada `origen: github` para que subir_tanda.py (en la computadora) no la borre.
"""
import argparse
import datetime
import sys
from pathlib import Path

import yaml

IG = Path(__file__).resolve().parent


def hoy_miami():
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo('America/New_York')).date()
    except Exception:
        return (datetime.datetime.utcnow() - datetime.timedelta(hours=5)).date()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--borrador', required=True)
    ap.add_argument('--fecha', default='auto')
    ap.add_argument('--descartar', action='store_true')
    a = ap.parse_args()

    nombre = Path(a.borrador.strip()).stem
    video, ficha = IG / 'borradores' / f'{nombre}.mp4', IG / 'borradores' / f'{nombre}.yaml'
    if not video.exists() or not ficha.exists():
        hay = sorted(p.stem for p in (IG / 'borradores').glob('*.yaml'))
        sys.exit(f'no existe el borrador "{nombre}". Borradores disponibles: {", ".join(hay) or "ninguno"}')
    if a.descartar:
        video.unlink()
        ficha.unlink()
        print(f'borrador {nombre} descartado')
        return

    d = yaml.safe_load(ficha.read_text(encoding='utf-8')) or {}
    caption = str(d.get('caption', '')).strip()
    if not caption:
        sys.exit(f'el borrador {nombre} no tiene caption: no se puede publicar sin texto')
    cola_path = IG / 'posts.yaml'
    cola = yaml.safe_load(cola_path.read_text(encoding='utf-8')) or []
    usadas = {str(f['fecha']) for f in cola}
    hoy = hoy_miami()
    if a.fecha.strip().lower() in ('', 'auto'):
        ultima = max([datetime.date.fromisoformat(x) for x in usadas] + [hoy])
        fecha = ultima + datetime.timedelta(days=2)
    else:
        try:
            fecha = datetime.date.fromisoformat(a.fecha.strip())
        except ValueError:
            sys.exit(f'fecha invalida "{a.fecha}": usar AAAA-MM-DD o auto')
        if fecha <= hoy:
            sys.exit(f'la fecha {fecha} ya paso o es hoy; elegir una futura')
    if fecha.isoformat() in usadas:
        sys.exit(f'el {fecha} ya tiene un post en la cola; elegir otra fecha o usar auto')

    (IG / 'reels').mkdir(exist_ok=True)
    video.rename(IG / 'reels' / f'{fecha}.mp4')
    ficha.unlink()
    cola.append({'fecha': fecha.isoformat(), 'tipo': 'reel', 'caption': caption, 'origen': 'github'})
    cola.sort(key=lambda f: str(f['fecha']))
    cola_path.write_text('# Cola publica de @insurancesoldc. Las filas con `origen: github` se aprobaron desde GitHub.\n' +
                         yaml.safe_dump(cola, allow_unicode=True, sort_keys=False, width=1000), encoding='utf-8')
    print(f'{nombre} aprobado: sale el {fecha} a las 12:00 pm de Miami')


if __name__ == '__main__':
    main()
