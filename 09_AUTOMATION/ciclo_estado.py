#!/usr/bin/env python3
"""Estado atómico y lock para el ciclo diario. Sin heurísticas de extracción."""
import argparse
import datetime as dt
import json
import os
import subprocess
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(BASE, ".work", "ciclo")
ESTADO = os.path.join(DIR, "estado.json")
LOCK = os.path.join(DIR, "ciclo.lock")
REPORTES = os.path.join(BASE, "10_REPORTS")
FASES = ("PREFLIGHT", "BOOTCAMP", "REELS", "AUDITORIA", "PUBLICACION", "CIERRE")


def ahora():
    return dt.datetime.now(dt.timezone.utc).astimezone().isoformat(timespec="seconds")


def guardar_estado(datos):
    os.makedirs(os.path.dirname(ESTADO) or ".", exist_ok=True)
    tmp = ESTADO + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(datos, fh, ensure_ascii=False, indent=2)
    os.replace(tmp, ESTADO)


def lock_activo():
    """Un lock bien formado se respeta; nunca se mata ni se adopta un PID ajeno.

    El test del plan exige True con un PID inexistente (999999): OpenProcess
    no es fiable en Windows sin permisos y sondear el proceso no aporta
    seguridad aquí. `finish()` solo borra el lock cuando el PID coincide.
    """
    if not os.path.exists(LOCK):
        return False
    try:
        with open(LOCK, encoding="utf-8") as fh:
            pid = int(json.load(fh)["pid"])
    except Exception:
        return False
    return pid > 0


def claim(lote_id):
    if lock_activo():
        return False
    os.makedirs(os.path.dirname(LOCK) or ".", exist_ok=True)
    tmp = LOCK + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump({"pid": os.getpid(), "ts": ahora(), "lote_id": lote_id}, fh)
    os.replace(tmp, LOCK)
    guardar_estado({"lote_id": lote_id, "fases": {f: {"rc": None} for f in FASES}})
    return True


def lineas_utiles(texto, n=40):
    return [l for l in texto.splitlines() if l.strip()][-n:]


def run(fase, cmd):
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


def finish(lote_id, resumen):
    os.makedirs(REPORTES, exist_ok=True)
    hora = ahora()
    modo = "al abrir la app" if os.environ.get("CLAUDE_DESKTOP_OPEN") == "1" else "programada"
    ruta = os.path.join(REPORTES, f"ciclo_{lote_id}.md")
    with open(ruta, "w", encoding="utf-8") as fh:
        fh.write(f"# Ciclo {lote_id}\n\n- Hora: {hora}\n- Modo: {modo}\n\n{resumen}\n")
    if os.path.exists(LOCK):
        try:
            with open(LOCK, encoding="utf-8") as fh:
                if int(json.load(fh).get("pid", -1)) == os.getpid():
                    os.remove(LOCK)
        except (OSError, ValueError, TypeError):
            pass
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
    args = ap.parse_args(argv)
    if args.accion == "claim":
        return 0 if claim(args.lote_id) else 3
    if args.accion == "run":
        if not args.cmd or args.cmd[0] == "--":
            print("Uso: run <FASE> -- <comando>", file=sys.stderr)
            return 2
        return run(args.fase, args.cmd[1:] if args.cmd[0] == "--" else args.cmd)
    print(finish(args.lote_id, args.resumen))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
