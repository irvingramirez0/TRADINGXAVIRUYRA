#!/usr/bin/env python3
"""Importa reels citados a tablas propias. Nunca escribe en videos/evidence."""
import argparse
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(BASE, "07_KNOWLEDGE_BASE", "xavi_ruyra.db")
CATALOGO = os.path.join(BASE, "01_CATALOG", "instagram_reels_tono.jsonl")
CORTE = "DfrZdVCMVWC"  # 2026-11-13, decisión del usuario 2026-11-24


def normaliza(s):
    return " ".join((s or "").lower().split())


def importar_reels(con, datos):
    out = {"relevantes": 0, "descartados": 0, "irrelevantes": 0}
    orden = {c: i for i, c in enumerate(
        [r[0] for r in con.execute(
            "SELECT code FROM reel_items ORDER BY date_utc DESC")])}
    if CORTE not in orden:
        orden[CORTE] = -1
    for d in datos:
        code = d.get("code", "")
        clas = d.get("clasificacion", "DESCARTADO")
        razon = str(d.get("motivo", ""))
        ev = [e for e in d.get("evidencia", [])
              if normaliza(e.get("quote")) and e.get("timestamp_sec") is not None]
        if clas == "DUDOSO" or (clas == "RELEVANTE" and not ev):
            clas = "DESCARTADO"
        if d.get("tono") == "dudoso" or "payout" in razon.lower():
            clas = "DESCARTADO"
        if clas == "RELEVANTE" and orden.get(code, 10**6) < orden[CORTE]:
            clas = "DESCARTADO"
            razon = "anterior al corte " + CORTE
        con.execute(
            "INSERT OR REPLACE INTO reel_items(code,url,date_utc,duration_sec,tono,clasificacion,certainty,motivo,in_window) "
            "VALUES(?,?,?,?,?,?,?,?,?)",
            (code, d.get("url", ""), d.get("date_utc", ""), d.get("duration_sec"),
             d.get("tono", ""), clas, d.get("certainty", "NO CONFIRMADO"), razon,
             1 if orden.get(code, 10**6) <= orden[CORTE] else 0))
        if clas == "RELEVANTE":
            for e in ev:
                nombre = e.get("entity_name", "")
                fila = con.execute("SELECT id FROM concepts WHERE name=?", (nombre,)).fetchone()
                tipo = "concept"
                if not fila:
                    fila = con.execute("SELECT id FROM rules WHERE name=?", (nombre,)).fetchone()
                    tipo = "rule"
                if not fila:
                    continue
                con.execute(
                    "INSERT OR IGNORE INTO reel_evidence(reel_code,timestamp_sec,quote,entity_tipo,entity_id,certainty) "
                    "VALUES(?,?,?,?,?,?)",
                    (code, e["timestamp_sec"], e["quote"], tipo, fila[0],
                     e.get("certainty", "OBSERVADO")))
            out["relevantes"] += 1
        else:
            out["descartados" if clas == "DESCARTADO" else "irrelevantes"] += 1
    con.commit()
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--import", dest="ruta", default=CATALOGO)
    args = ap.parse_args(argv)
    with open(args.ruta, encoding="utf-8") as fh:
        datos = [json.loads(linea) for linea in fh if linea.strip()]
    if not isinstance(datos, list):
        ap.error("el archivo debe contener una lista de reels")
    import sqlite3
    con = sqlite3.connect(DB)
    try:
        print(json.dumps(importar_reels(con, datos), ensure_ascii=False))
    finally:
        con.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
