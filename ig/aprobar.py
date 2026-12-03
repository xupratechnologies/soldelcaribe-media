#!/usr/bin/env python3
"""Pasa borradores a la cola de Instagram (o los descarta), y quita posts de la cola.

Desde el 2026-11-30 Luis decidio que NADA espera aprobacion: el workflow "Recibir borradores" corre esto
con `--borrador todos --si-hay` apenas llega un borrador, y el post sale solo en su fecha. Para frenar algo
ya programado esta `--quitar`.

    python ig/aprobar.py --borrador ep03_choque_sin_seguro --fecha auto
    python ig/aprobar.py --borrador img_2026w50_a,img_2026w50_b        # varios, separados por coma
    python ig/aprobar.py --borrador todos                               # todos los que haya
    python ig/aprobar.py --borrador ep03_choque_sin_seguro --fecha 2027-01-07
    python ig/aprobar.py --borrador img_2026w50_c --descartar
    python ig/aprobar.py --quitar 2026-12-09                             # saca de la cola el post de ese dia
    python ig/aprobar.py --quitar 2026-12-09 --tipo reel                 # si ese dia hay imagen y video, cual

Un borrador es ig/borradores/<nombre>.yaml mas su archivo: <nombre>.mp4 (video) o <nombre>.jpg (imagen ya
dibujada por disenar.py). Los deja ahi la nube; nada se publica hasta que alguien lo aprueba con este
script, que corre el workflow "Aprobar episodio" desde GitHub (tambien desde el celular).

DOS POSTS AL DIA desde el 2026-12-04 (decision de Luis el 3-dic-2026): una imagen a las 12:00 pm y un video
a las 7:00 pm. Cada dia tiene entonces dos casillas, una por tipo, y la llave de la cola es (fecha, tipo).

--fecha auto = el primer dia que tenga libre la casilla de ESE tipo, a partir de manana (hora de Miami); con
varios borradores toman los siguientes dias libres, en orden de nombre. Asi lo nuevo llena los huecos de la
cola y sale pronto. Una fecha exacta solo vale para un borrador.

La regla vieja de "dos episodios de Que pasaria si nunca en dias consecutivos" (30-nov-2026) ya no aplica:
Luis pidio un video animado TODOS los dias. Lo que si sigue: variar el gancho y no repetir tema. La fila queda marcada `origen: github` para que subir_tanda.py no la borre.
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


def es_serie(fila):
    """Fila de la cola que es un episodio de 'Que pasaria si'."""
    return fila.get('serie') == 'que_pasaria_si' or 'pasaría si' in str(fila.get('caption', '')).lower()


def tipo_de(fila):
    return 'reel' if fila.get('tipo') == 'reel' else 'foto'


HORA = {'foto': '12:00 pm', 'reel': '7:00 pm'}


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


def quitar(fecha, tipo=''):
    """Saca de la cola el post de esa fecha (y su archivo). Solo fechas futuras: lo ya publicado no se toca.
    Si ese dia hay imagen y video hay que decir cual con --tipo: quitar los dos sin querer deja el dia vacio."""
    try:
        d = datetime.date.fromisoformat(fecha)
    except ValueError:
        sys.exit(f'fecha invalida "{fecha}": usar AAAA-MM-DD')
    if d <= hoy_miami():
        sys.exit(f'el {fecha} ya paso o es hoy: desde aqui solo se quitan posts futuros')
    cola_path = IG / 'posts.yaml'
    cola = yaml.safe_load(cola_path.read_text(encoding='utf-8')) or []
    del_dia = [f for f in cola if str(f['fecha']) == fecha]
    if not del_dia:
        sys.exit(f'no hay ningun post programado para el {fecha}')
    tipo = tipo.strip().lower()
    if tipo in ('video', 'reel'):
        tipo = 'reel'
    elif tipo in ('imagen', 'foto'):
        tipo = 'foto'
    elif tipo:
        sys.exit(f'tipo invalido "{tipo}": usar foto o reel')
    if not tipo:
        if len(del_dia) > 1:
            sys.exit(f'el {fecha} tiene imagen y video: decir cual con --tipo foto o --tipo reel')
        tipo = tipo_de(del_dia[0])
    resto = [f for f in cola if not (str(f['fecha']) == fecha and tipo_de(f) == tipo)]
    if len(resto) == len(cola):
        sys.exit(f'el {fecha} no tiene {tipo} en la cola')
    archivo = IG / ('reels' if tipo == 'reel' else 'img') / f"{fecha}.{'mp4' if tipo == 'reel' else 'jpg'}"
    if archivo.exists():
        archivo.unlink()
    cola_path.write_text('# Cola publica de @insurancesoldc. Las filas con `origen: github` entraron desde GitHub.\n' +
                         yaml.safe_dump(resto, allow_unicode=True, sort_keys=False, width=1000), encoding='utf-8')
    print(f'{tipo} del {fecha} quitado de la cola')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--borrador', default='')
    ap.add_argument('--si-hay', action='store_true', help='si no hay borradores listos, terminar sin error')
    ap.add_argument('--quitar', default='', help='fecha (AAAA-MM-DD) de un post de la cola a eliminar')
    ap.add_argument('--tipo', default='', help='con --quitar: foto o reel, si ese dia hay los dos')
    ap.add_argument('--fecha', default='auto')
    ap.add_argument('--descartar', action='store_true')
    a = ap.parse_args()

    if a.quitar:
        quitar(a.quitar.strip(), a.tipo)
        return
    pedido = a.borrador.strip()
    if not pedido:
        sys.exit('falta --borrador (o --quitar)')
    if pedido.lower() in ('todos', 'todas', 'all'):
        nombres = disponibles()
        if not nombres:
            if a.si_hay:
                print('no hay borradores listos')
                return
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
    usadas = {(str(f['fecha']), tipo_de(f)) for f in cola}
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
        t0 = 'reel' if archivo_de(nombres[0]).suffix == '.mp4' else 'foto'
        if (fecha.isoformat(), t0) in usadas:
            sys.exit(f'el {fecha} ya tiene {t0} en la cola; elegir otra fecha o usar auto')

    (IG / 'reels').mkdir(exist_ok=True)
    (IG / 'img').mkdir(exist_ok=True)
    for n in nombres:
        serie = n.startswith('ep') or 'pasaría si' in str(fichas[n].get('caption', '')).lower()
        origen = archivo_de(n)
        reel = origen.suffix == '.mp4'
        tipo = 'reel' if reel else 'foto'
        if auto:
            fecha = hoy + datetime.timedelta(days=1)
            while (fecha.isoformat(), tipo) in usadas:
                fecha += datetime.timedelta(days=1)
        origen.rename(IG / ('reels' if reel else 'img') / f"{fecha}.{'mp4' if reel else 'jpg'}")
        fila = {'fecha': fecha.isoformat(), 'tipo': 'reel' if reel else 'foto',
                'caption': str(fichas[n]['caption']).strip(), 'origen': 'github'}
        if serie:
            fila['serie'] = 'que_pasaria_si'
        cola.append(fila)
        usadas.add((fecha.isoformat(), tipo))
        borrar(n, fichas[n])
        print(f'{n} aprobado: sale el {fecha} a las {HORA[tipo]} de Miami')
    cola.sort(key=lambda f: (str(f['fecha']), tipo_de(f)))     # del mismo dia, primero la imagen (12:00 pm)
    cola_path.write_text('# Cola publica de @insurancesoldc. Las filas con `origen: github` se aprobaron desde GitHub.\n' +
                         yaml.safe_dump(cola, allow_unicode=True, sort_keys=False, width=1000), encoding='utf-8')


if __name__ == '__main__':
    main()
