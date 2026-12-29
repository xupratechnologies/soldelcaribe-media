#!/usr/bin/env python3
"""publicar_tiktok.py — manda a TikTok el video del dia de Instagram.

Pedido de Luis el 2026-12-29: los videos animados que salen en @insurancesoldc
tambien van a TikTok (cuenta "Seguros Sol del Caribe"). Se publican a traves de
Revid, que tiene la cuenta conectada: aqui solo se le pasa la direccion publica
del video (GitHub Pages) y la hora.

La cola es la misma de Instagram, ig/posts.yaml: cada fila `tipo: reel` sale en
TikTok el mismo dia a las 7:00 pm de Miami. No se publica "ahora": se PROGRAMA
en Revid con un dia de adelanto, asi que un cron de GitHub que llegue tarde no
cambia la hora. Lo ya programado se anota en ig/tiktok_enviados.yaml para no
mandarlo dos veces.

Ojo: si se quita un reel de la cola de Instagram cuando ya estaba programado
aqui, hay que borrarlo tambien en Revid (revid.ai, cola de publicaciones).

Uso:
  python ig/publicar_tiktok.py              # programa hoy y manana
  python ig/publicar_tiktok.py --dry-run    # muestra lo que mandaria
"""
import argparse
import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

import yaml

AQUI = Path(__file__).resolve().parent
COLA = AQUI / "posts.yaml"
ENVIADOS = AQUI / "tiktok_enviados.yaml"
ZONA = ZoneInfo("America/New_York")
HORA = 19           # la misma hora del Reel en Instagram
# La ruta v3 responde 307 hacia la v2 y urllib no sigue un POST redirigido.
API = "https://www.revid.ai/api/public/v2/add-to-queue"
# Cloudflare rechaza el User-Agent por defecto de urllib (403, error 1010).
AGENTE = "publicador-videos/1.0"
# Id de la cuenta de TikTok "Seguros Sol del Caribe" conectada en Revid (no es secreto).
TIKTOK_ID = "045a8151-bcb7-5e9c-8015-5dc0edd874b1"
TOPE = 2150         # TikTok admite 2200 caracteres en el texto


def cargar(ruta, defecto):
    if not ruta.exists():
        return defecto
    return yaml.safe_load(ruta.read_text(encoding="utf-8")) or defecto


def texto_tiktok(caption):
    """El pie de Instagram, adaptado: en TikTok no hay mensaje privado automatico
    al comentar SEGURO, asi que el llamado es al WhatsApp."""
    parrafos = []
    for p in str(caption).strip().split("\n\n"):
        lineas = [" ".join(l.split()) for l in p.splitlines() if l.strip()]
        lineas = [l for l in lineas if "mensaje privado" not in l.lower()]
        lineas = ["📲 Escríbenos por WhatsApp al 305-221-7100." if l.lower().startswith("también por whatsapp") else l
                  for l in lineas]
        if lineas:
            parrafos.append("\n".join(lineas))
    # Si no cabe, se quitan parrafos del medio: se conservan el gancho y el cierre
    # (aviso medico, WhatsApp, fuente y hashtags).
    cola = [p for p in parrafos[1:] if p.startswith(("Información general", "📲", "Fuente", "#"))]
    medio = [p for p in parrafos[1:] if p not in cola]
    while medio and len("\n\n".join(parrafos[:1] + medio + cola)) > TOPE:
        medio.pop()
    return "\n\n".join(parrafos[:1] + medio + cola)[:TOPE]


def esperar_url(url, intentos=40):
    """Pages tarda en servir lo recien empujado: se espera hasta 10 minutos."""
    for i in range(intentos):
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": AGENTE})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                if r.status == 200 and (r.headers.get("Content-Type") or "").startswith("video/"):
                    return True
        except (urllib.error.URLError, OSError):
            pass
        if i < intentos - 1:
            time.sleep(15)
    return False


def programar(key, url, cuando, texto):
    cuerpo = {
        "videoUrl": url,
        "scheduledTime": cuando.isoformat(timespec="seconds"),
        "tiktok": {"id": TIKTOK_ID, "title": texto, "privacy_level": "PUBLIC_TO_EVERYONE"},
    }
    datos = json.dumps(cuerpo).encode("utf-8")
    destino = API
    for _ in range(3):
        req = urllib.request.Request(
            destino, data=datos, method="POST",
            headers={"key": key, "Content-Type": "application/json", "User-Agent": AGENTE})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                d = json.loads(r.read().decode("utf-8"))
            break
        except urllib.error.HTTPError as e:
            nuevo = e.headers.get("Location") if e.code in (301, 302, 307, 308) else None
            if nuevo:
                destino = urllib.parse.urljoin(destino, nuevo)
                continue
            return None, f"HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:300]}"
        except (urllib.error.URLError, OSError) as e:
            return None, str(e)
    else:
        return None, f"demasiadas redirecciones (ultima: {destino})"
    if not d.get("success") or not d.get("contentId"):
        return None, json.dumps(d)[:300]
    return d["contentId"], None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hoy", default=None, help="AAAA-MM-DD (por defecto, hoy en Miami)")
    ap.add_argument("--dias", type=int, default=1, help="dias de adelanto a programar")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    ahora = dt.datetime.now(ZONA)
    hoy = dt.date.fromisoformat(a.hoy) if a.hoy else ahora.date()
    base = os.environ.get("IG_BASE_URL", "").strip().rstrip("/")
    key = os.environ.get("REVID_API_KEY", "").strip()
    if not base:
        sys.exit("falta IG_BASE_URL")
    if not key and not a.dry_run:
        sys.exit("falta REVID_API_KEY")

    cola = [f for f in cargar(COLA, []) if f.get("tipo") == "reel"]
    enviados = cargar(ENVIADOS, {})
    fallos = 0

    for fila in sorted(cola, key=lambda f: str(f["fecha"])):
        fecha = dt.date.fromisoformat(str(fila["fecha"]))
        if not (hoy <= fecha <= hoy + dt.timedelta(days=a.dias)):
            continue
        dia = fecha.isoformat()
        if dia in enviados:
            continue
        cuando = dt.datetime(fecha.year, fecha.month, fecha.day, HORA, tzinfo=ZONA)
        if cuando < ahora - dt.timedelta(hours=4):
            # Demasiado tarde para el video de hoy: no se publica de madrugada.
            print(f"{dia}: la hora ya paso hace rato; no se manda")
            continue
        if cuando < ahora + dt.timedelta(minutes=5):
            cuando = ahora + dt.timedelta(minutes=10)
        if not (AQUI / "reels" / f"{dia}.mp4").exists():
            print(f"::error::{dia}: falta ig/reels/{dia}.mp4 en el repo")
            fallos += 1
            continue
        url = f"{base}/reels/{dia}.mp4"
        texto = texto_tiktok(fila["caption"])
        print(f"{dia}: {url} -> {cuando:%F %H:%M %Z} | {len(texto)} caracteres | {texto.splitlines()[0][:80]}")
        if a.dry_run:
            continue
        if not esperar_url(url):
            print(f"::error::{dia}: Pages no sirve {url}")
            fallos += 1
            continue
        cid, error = programar(key, url, cuando, texto)
        if error:
            print(f"::error::{dia}: Revid rechazo el video: {error}")
            fallos += 1
            continue
        enviados[dia] = {"contentId": cid, "hora": cuando.isoformat(timespec="seconds")}
        print(f"  programado: {cid}")
        # Se guarda tras cada envio: si el siguiente falla, este no se repite.
        with open(ENVIADOS, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("# Lo escribe publicar_tiktok.py: videos ya programados en Revid para TikTok.\n")
            yaml.safe_dump(enviados, fh, allow_unicode=True, sort_keys=True)

    sys.exit(1 if fallos else 0)


if __name__ == "__main__":
    main()
