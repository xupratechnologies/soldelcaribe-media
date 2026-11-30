#!/usr/bin/env python3
"""Responde a quien comenta la palabra SEGURO en un post de @insurancesoldc.

    python ig/responder.py             # responde
    python ig/responder.py --dry-run   # solo cuenta lo que responderia

Los videos de "Que pasaria si" piden: "escribe la palabra SEGURO en los comentarios". Por cada comentario
asi, este script:
  1. le manda un mensaje privado (una "respuesta privada" de Instagram, que solo se puede mandar una vez
     por comentario y dentro de los 7 dias siguientes), y
  2. deja una respuesta publica debajo del comentario.

La respuesta publica es tambien la MARCA de "ya atendido": un comentario que ya tiene una respuesta
nuestra no se vuelve a tocar, asi que no hace falta guardar ninguna lista (y nada de datos de personas
entra al repositorio). Si el mensaje privado no se puede mandar (falta el permiso
instagram_manage_messages, o la persona no acepta mensajes), la respuesta publica da el WhatsApp.

Este repositorio es PUBLICO y sus registros tambien: aqui NUNCA se imprime un usuario ni el texto de un
comentario, solo cantidades.

Variables: IG_TOKEN (de usuario o de pagina), IG_USER_ID.
"""
import argparse
import datetime
import os
import re
import sys
import time
import unicodedata

import requests

GRAPH = 'https://graph.facebook.com/v21.0'
PALABRA = re.compile(r'\bseguros?\b')
DIAS_VENTANA = 7          # Instagram solo deja mandar la respuesta privada hasta 7 dias despues
DIAS_POSTS = 45           # posts mas viejos que esto ya no se revisan
TOPE_POR_CORRIDA = 25     # freno: si algo sale mal, que no sean cientos de mensajes

MENSAJE_PRIVADO = ('¡Hola! 👋 Gracias por escribirnos. Somos Sol del Caribe Insurance.\n\n'
                   'Cuéntanos qué seguro necesitas (salud, auto, casa, vida o negocio) y te ayudamos por aquí. '
                   'Si prefieres WhatsApp: https://wa.me/13052217100\n\n'
                   'Un amanecer seguro ☀️')
PUBLICA_CON_PRIVADO = '¡Gracias! Te acabamos de escribir por mensaje privado 📩'
PUBLICA_SIN_PRIVADO = '¡Gracias! Escríbenos por WhatsApp al 305-221-7100 y te ayudamos 📲'


def limpiar(texto):
    for t in {os.environ.get('IG_TOKEN', '').strip(), TOKEN_PAGINA[0]}:
        if t:
            texto = str(texto).replace(t, '<TOKEN-OCULTO>')
    return str(texto)


TOKEN_PAGINA = ['']


def api(metodo, ruta, token=None, **params):
    params['access_token'] = token or os.environ['IG_TOKEN'].strip()
    r = getattr(requests, metodo)(f'{GRAPH}/{ruta}', params=params, timeout=60)
    d = r.json()
    if 'error' in d:
        e = d['error']
        raise RuntimeError(f"{limpiar(e.get('message'))} (code {e.get('code')}, sub {e.get('error_subcode')})")
    return d


def todo(ruta, **params):
    """Recorre las paginas de un listado."""
    d = api('get', ruta, **params)
    while True:
        yield from d.get('data', [])
        sig = (d.get('paging') or {}).get('cursors', {}).get('after')
        if not sig or not (d.get('paging') or {}).get('next'):
            return
        d = api('get', ruta, after=sig, **params)


def normal(texto):
    t = unicodedata.normalize('NFD', str(texto).lower())
    return ''.join(c for c in t if unicodedata.category(c) != 'Mn')


def fecha(ts):
    return datetime.datetime.strptime(ts[:19], '%Y-%m-%dT%H:%M:%S').replace(tzinfo=datetime.timezone.utc)


def token_de_pagina(ig):
    """Los mensajes privados se mandan con el token de la PAGINA. Si IG_TOKEN es de usuario, se busca el de
    la pagina enlazada a esta cuenta de Instagram; si ya es de pagina, se usa tal cual."""
    try:
        for p in api('get', 'me/accounts', fields='access_token,instagram_business_account', limit=50).get('data', []):
            if (p.get('instagram_business_account') or {}).get('id') == ig:
                return p['access_token']
    except RuntimeError:
        pass
    return os.environ['IG_TOKEN'].strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    ig = os.environ['IG_USER_ID'].strip()
    yo = api('get', ig, fields='username')['username'].lower()
    TOKEN_PAGINA[0] = token_de_pagina(ig)
    ahora = datetime.datetime.now(datetime.timezone.utc)

    pendientes = []
    for m in api('get', f'{ig}/media', fields='id,timestamp,comments_count', limit=25).get('data', []):
        if not m.get('comments_count') or (ahora - fecha(m['timestamp'])).days > DIAS_POSTS:
            continue
        for c in todo(f"{m['id']}/comments", fields='id,text,timestamp,username,replies{username}', limit=50):
            if str(c.get('username', '')).lower() == yo:
                continue
            if not PALABRA.search(normal(c.get('text', ''))):
                continue
            if (ahora - fecha(c['timestamp'])).days >= DIAS_VENTANA:
                continue
            if any(str(r.get('username', '')).lower() == yo for r in (c.get('replies') or {}).get('data', [])):
                continue        # ya atendido
            pendientes.append(c['id'])

    print(f'comentarios con la palabra SEGURO sin atender: {len(pendientes)}')
    if a.dry_run or not pendientes:
        return
    privados = publicas = fallos = 0
    for cid in pendientes[:TOPE_POR_CORRIDA]:
        con_privado = False
        try:
            requests_json = {'recipient': {'comment_id': cid}, 'message': {'text': MENSAJE_PRIVADO}}
            r = requests.post(f'{GRAPH}/me/messages', params={'access_token': TOKEN_PAGINA[0]}, json=requests_json, timeout=60).json()
            if 'error' in r:
                e = r['error']
                print(f"::warning::mensaje privado no enviado: {limpiar(e.get('message'))[:140]} (code {e.get('code')}, sub {e.get('error_subcode')})")
            else:
                con_privado = True
                privados += 1
        except Exception as e:                                   # red caida, respuesta rara
            print(f'::warning::mensaje privado no enviado: {limpiar(e)[:140]}')
        for intento in range(3):
            try:
                api('post', f'{cid}/replies', message=PUBLICA_CON_PRIVADO if con_privado else PUBLICA_SIN_PRIVADO)
                publicas += 1
                break
            except RuntimeError as e:
                if intento == 2:
                    fallos += 1
                    print(f'::error::respuesta publica no enviada: {str(e)[:160]}')
                time.sleep(3)
        time.sleep(2)
    print(f'mensajes privados: {privados} | respuestas publicas: {publicas} | fallos: {fallos}')
    if len(pendientes) > TOPE_POR_CORRIDA:
        print(f'quedan {len(pendientes) - TOPE_POR_CORRIDA} para la siguiente corrida')
    sys.exit(1 if fallos else 0)


if __name__ == '__main__':
    main()
