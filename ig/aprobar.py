#!/usr/bin/env python3
"""Aprueba (o descarta) borradores y los pone en la cola de Instagram.

    python ig/aprobar.py --borrador ep03_choque_sin_seguro --fecha auto
    python ig/aprobar.py --borrador img_2026w50_a,img_2026w50_b        # varios, separados por coma
    python ig/aprobar.py --borrador todos                               # todos los que haya
    python ig/aprobar.py --borrador ep03_choque_sin_seguro --fecha 2027-01-07
    python ig/aprobar.py --borrador img_2026w50_c --descartar

Un borrador es ig/borradores/<nombre>.yaml mas su archivo: <nombre>.mp4 (video) o <nombre>.jpg (imagen ya
dibujada por disenar.py). Los deja ahi la nube; nada se publica hasta que alguien lo aprueba con este
script, que corre el workflow "Aprobar episodio" desde GitHub (tambien desde el celular).

--fecha auto = el siguiente dia libre de la cadencia (dos dias despues del ultimo post de la cola); con
varios borradores se reparten en dias seguidos de la cadencia, en orden de nombre. Una fecha exacta solo
vale para un borrador. La fila queda marcada `origen: github` para que subir_tanda.py no la borre.
"""
import argparse
import datetime
import sys
from pathlib import Path

import yaml

IG = Path(__file__).resolve().parent
BOR = IG / 'borradores'


def hoy_miami():
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo('America/New_York')).date()
    except Exception:
        return (datetime.datetime.utcnow() - datetime.timedelta(hours=5)).date()


def archivo_de(nombre):
    """El video o la imagen del borrador, o None si todavia no existe."""
    for ext in ('.mp4', '.jpg'):
        if (BOR / f'{nombre}{ext}').exists():
            return BOR / f'{nombre}{ext}'
    return None


def disponibles():
    return sorted(y.stem for y in BOR.glob('*.yaml') if archivo_de(y.stem))


def borrar(nombre, d):
    for f in [BOR / f'{nombre}.yaml', BOR / f'{nombre}.mp4', BOR / f'{nombre}.jpg']:
        if f.exists():
            f.unlink()
    if d.get('imagen'):                      # la foto de IA que iba dentro del diseno
        foto = BOR / Path(str(d['imagen'])).name
        if foto.exists():
            foto.unlink()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--borrador', required=True)
    ap.add_argument('--fecha', default='auto')
    ap.add_argument('--descartar', action='store_true')
    a = ap.parse_args()

    pedido = a.borrador.strip()
    if pedido.lower() in ('todos', 'todas', 'all'):
        nombres = disponibles()
        if not nombres:
            sys.exit('no hay ningun borrador')
    else:
        nombres = sorted({Path(x.strip()).stem for x in pedido.split(',') if x.strip()})
    faltan = [n for n in nombres if not (BOR / f'{n}.yaml').exists() or not archivo_de(n)]
    if faltan:
        sys.exit(f'no existe (o no esta listo) el borrador: {", ".join(faltan)}. Disponibles: {", ".join(disponibles()) or "ninguno"}')
    fichas = {n: (yaml.safe_load((BOR / f'{n}.yaml').read_text(encoding='utf-8')) or {}) for n in nombres}

    if a.descartar:
        for n in nombres:
            borrar(n, fichas[n])
            print(f'borrador {n} descartado')
        return

    sin_texto = [n for n in nombres if not str(fichas[n].get('caption') or '').strip()]
    if sin_texto:
        sys.exit(f'sin caption, no se puede publicar sin texto: {", ".join(sin_texto)}')
    cola_path = IG / 'posts.yaml'
    cola = yaml.safe_load(cola_path.read_text(encoding='utf-8')) or []
    usadas = {str(f['fecha']) for f in cola}
    hoy = hoy_miami()
    auto = a.fecha.strip().lower() in ('', 'auto')
    if not auto:
        if len(nombres) > 1:
            sys.exit('una fecha exacta solo vale para un borrador; con varios usar auto')
        try:
            fecha = datetime.date.fromisoformat(a.fecha.strip())
        except ValueError:
            sys.exit(f'fecha invalida "{a.fecha}": usar AAAA-MM-DD o auto')
        if fecha <= hoy:
            sys.exit(f'la fecha {fecha} ya paso o es hoy; elegir una futura')
        if fecha.isoformat() in usadas:
            sys.exit(f'el {fecha} ya tiene un post en la cola; elegir otra fecha o usar auto')

    (IG / 'reels').mkdir(exist_ok=True)
    (IG / 'img').mkdir(exist_ok=True)
    for n in nombres:
        if auto:
            fecha = max([datetime.date.fromisoformat(x) for x in usadas] + [hoy]) + datetime.timedelta(days=2)
        origen = archivo_de(n)
        reel = origen.suffix == '.mp4'
        origen.rename(IG / ('reels' if reel else 'img') / f"{fecha}.{'mp4' if reel else 'jpg'}")
        cola.append({'fecha': fecha.isoformat(), 'tipo': 'reel' if reel else 'foto',
                     'caption': str(fichas[n]['caption']).strip(), 'origen': 'github'})
        usadas.add(fecha.isoformat())
        borrar(n, fichas[n])
        print(f'{n} aprobado: sale el {fecha} a las 12:00 pm de Miami')
    cola.sort(key=lambda f: str(f['fecha']))
    cola_path.write_text('# Cola publica de @insurancesoldc. Las filas con `origen: github` se aprobaron desde GitHub.\n' +
                         yaml.safe_dump(cola, allow_unicode=True, sort_keys=False, width=1000), encoding='utf-8')


if __name__ == '__main__':
    main()
