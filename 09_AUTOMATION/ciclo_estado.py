#!/usr/bin/env python3
"""Estado atómico y lock para el ciclo diario. Sin heurísticas de extracción."""
import argparse
import datetime as dt
import json
import os
import secrets
import subprocess
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(BASE, ".work", "ciclo")
ESTADO = os.path.join(DIR, "estado.json")
LOCK = os.path.join(DIR, "ciclo.lock")
REPORTES = os.path.join(BASE, "10_REPORTS")
FASES = ("PREFLIGHT", "BOOTCAMP", "REELS", "AUDITORIA", "PUBLICACION", "CIERRE")
MAX_HORAS_LOCK = 2


def ahora():
    return dt.datetime.now(dt.timezone.utc).astimezone().isoformat(timespec="seconds")


def guardar_estado(datos):
    os.makedirs(os.path.dirname(ESTADO) or ".", exist_ok=True)
    tmp = ESTADO + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(datos, fh, ensure_ascii=False, indent=2)
    os.replace(tmp, ESTADO)


def leer_lock():
    try:
        with open(LOCK, encoding="utf-8") as fh:
            datos = json.load(fh)
        return datos if int(datos["pid"]) > 0 else None
    except (OSError, ValueError, TypeError, KeyError, json.JSONDecodeError):
        return None


def lock_activo():
    """Respeta un lock fresco; recupera solo un huérfano con fecha > 2 h.

    No se matan procesos: en Windows OpenProcess no es fiable sin permisos y un
    PID reciclado convertiría un lock ajeno en un borrado peligroso. La edad del
    lock es la única señal que no inventa estado sobre el proceso.
    """
    datos = leer_lock()
    if not datos:
        return False
    try:
        ts = dt.datetime.fromisoformat(datos["ts"])
        if ts.tzinfo is None:
            ts = ts.replace(tzinfo=dt.timezone.utc)
        edad = dt.datetime.now(dt.timezone.utc) - ts.astimezone(dt.timezone.utc)
    except (ValueError, TypeError, KeyError):
        return True
    return edad <= dt.timedelta(hours=MAX_HORAS_LOCK)


def crear_lock(datos):
    """O_EXCL: dos claims concurrentes no pueden ganar el mismo lock."""
    os.makedirs(os.path.dirname(LOCK) or ".", exist_ok=True)
    fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(datos, fh, ensure_ascii=False)
            fh.flush()
            os.fsync(fh.fileno())
    except Exception:
        if os.path.exists(LOCK):
            os.remove(LOCK)
        raise


def lock_propio():
    """Solo la fase que hizo `claim` puede escribir estado o ejecutar pasos."""
    datos = leer_lock()
    if not datos:
        return False
    if not os.path.exists(ESTADO):
        return False
    try:
        with open(ESTADO, encoding="utf-8") as fh:
            return json.load(fh).get("token") == datos.get("token")
    except (OSError, ValueError, json.JSONDecodeError):
        return False


def claim(lote_id):
    if lock_activo():
        return False
    token = secrets.token_hex(16)
    viejo = leer_lock()
    if viejo and os.path.exists(LOCK):
        try:
            ts = dt.datetime.fromisoformat(viejo["ts"])
        except (ValueError, TypeError, KeyError):
            ts = None
        if ts is None:
            antiguo = True
        else:
            if ts.tzinfo is None:
                ts = ts.replace(tzinfo=dt.timezone.utc)
            antiguo = (dt.datetime.now(dt.timezone.utc)
                       - ts.astimezone(dt.timezone.utc)) > dt.timedelta(hours=MAX_HORAS_LOCK)
        if antiguo:
            # `lock_activo()` ya descartó un lock fresco: solo se retira un
            # huérfano >2 h o un archivo corrupto, nunca un lock en vigor.
            os.remove(LOCK)
    try:
        crear_lock({"pid": os.getpid(), "ts": ahora(), "lote_id": lote_id, "token": token})
    except FileExistsError:
        return False
    guardar_estado({
        "lote_id": lote_id,
        "token": token,
        "fases": {f: {"rc": None} for f in FASES},
    })
    return True


def lineas_utiles(texto, n=40):
    return [l for l in texto.splitlines() if l.strip()][-n:]


def run(fase, cmd):
    if not lock_propio():
        print("No hay lock propio del ciclo: ejecuta primero `claim`.", file=sys.stderr)
        return 3
    os.makedirs(REPORTES, exist_ok=True)
    try:
        p = subprocess.run(cmd, cwd=BASE, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=900)
        rc, salida = p.returncode, (p.stdout or "") + (p.stderr or "")
    except subprocess.TimeoutExpired as e:
        rc, salida = 1, f"FALLO por timeout en {fase}: {e}"
    estado = {}
    if os.path.exists(ESTADO):
        with open(ESTADO, encoding="utf-8") as fh:
            estado = json.load(fh)
    registro = {"rc": rc, "ultimas_lineas": lineas_utiles(salida), "hora": ahora()}
    estado.setdefault("fases", {})[fase] = registro
    guardar_estado(estado)
    for line in registro["ultimas_lineas"]:
        print(line)
    return rc


def finish(lote_id, resumen, modo=None):
    os.makedirs(REPORTES, exist_ok=True)
    hora = ahora()
    if modo is None:
        modo = "al abrir la app" if os.environ.get("CLAUDE_DESKTOP_OPEN") == "1" else "programada"
    estado = {}
    if os.path.exists(ESTADO):
        try:
            with open(ESTADO, encoding="utf-8") as fh:
                estado = json.load(fh)
        except (OSError, ValueError, json.JSONDecodeError):
            estado = {}
    lineas = [
        f"# Ciclo {lote_id}", "", f"- Hora: {hora}", f"- Modo: {modo}", "",
    ]
    for fase, reg in (estado.get("fases") or {}).items():
        lineas.append(f"- {fase}: rc={reg.get('rc')}")
        for linea in reg.get("ultimas_lineas") or []:
            lineas.append(f"    {linea}")
    lineas += ["", resumen, ""]
    ruta = os.path.join(REPORTES, f"ciclo_{lote_id}.md")
    with open(ruta, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lineas))

    # `claim` y `finish` son procesos distintos: el PID nunca coincide. El
    # token del lote es la única prueba de que este lock pertenece al ciclo
    # que se está cerrando. Cerrar el archivo antes de borrar evita WinError 32.
    datos = leer_lock()
    if datos and datos.get("token") == estado.get("token"):
        os.remove(LOCK)
    return ruta


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="accion", required=True)
    sub.add_parser("claim").add_argument("lote_id")
    runp = sub.add_parser("run")
    runp.add_argument("fase", choices=FASES)
    runp.add_argument("cmd", nargs=argparse.REMAINDER)
    fin = sub.add_parser("finish")
    fin.add_argument("lote_id")
    fin.add_argument("resumen", nargs="?", default="")
    fin.add_argument("--modo", choices=("programada", "al abrir la app"))
    args = ap.parse_args(argv)
    if args.accion == "claim":
        return 0 if claim(args.lote_id) else 3
    if args.accion == "run":
        if not args.cmd or args.cmd[0] == "--":
            print("Uso: run <FASE> -- <comando>", file=sys.stderr)
            return 2
        return run(args.fase, args.cmd[1:] if args.cmd[0] == "--" else args.cmd)
    print(finish(args.lote_id, args.resumen, args.modo))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
