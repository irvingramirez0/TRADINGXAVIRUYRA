#!/usr/bin/env python3
"""Importa reels citados a tablas propias. Nunca escribe en videos/evidence."""
import argparse
import datetime as dt
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(BASE, "07_KNOWLEDGE_BASE", "xavi_ruyra.db")
CATALOGO = os.path.join(BASE, "01_CATALOG", "instagram_reels_tono.jsonl")
TRANSCRIPCIONES = os.path.join(BASE, "02_TRANSCRIPTS", "instagram")
CORTE = "DfrZdVCMVWC"  # 2026-11-13, decisión del usuario 2026-11-24

CREAR = """
CREATE TABLE IF NOT EXISTS reel_items (
    code TEXT PRIMARY KEY,
    url TEXT NOT NULL,
    date_utc TEXT,
    duration_sec INTEGER,
    tono TEXT,
    clasificacion TEXT NOT NULL CHECK(clasificacion IN ('RELEVANTE','IRRELEVANTE','DESCARTADO')),
    certainty TEXT NOT NULL,
    motivo TEXT,
    estado_sitio TEXT NOT NULL DEFAULT 'pendiente',
    in_window INTEGER NOT NULL DEFAULT 1,
    creado_en TEXT DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS reel_evidence (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    reel_code TEXT NOT NULL,
    timestamp_sec REAL NOT NULL,
    quote TEXT NOT NULL,
    entity_tipo TEXT NOT NULL CHECK(entity_tipo IN ('concept','rule')),
    entity_id INTEGER NOT NULL,
    certainty TEXT NOT NULL,
    FOREIGN KEY(reel_code) REFERENCES reel_items(code),
    UNIQUE (reel_code, timestamp_sec, quote)
);
-- Las entidades citadas viven en la BD real; solo se crean si faltan en un
-- sandbox. Nunca se insertan filas nuevas: sin entidad existente se descarta.
CREATE TABLE IF NOT EXISTS concepts (id INTEGER PRIMARY KEY, name TEXT);
CREATE TABLE IF NOT EXISTS rules (id INTEGER PRIMARY KEY, name TEXT);
"""

# Señales que el spec manda descartar, no listar para revisión.
RIESGO_ALTO = ("alto", "extremo", "engañoso")
PROMESAS = ("payout", "roi", "rentabilidad garantizada", "1:100", "1:50",
            "船", "hípérbole", "hipérbole", "humor sin lección",
            "broma sin lección")
CERTEZAS = ("EXPLICITO", "OBSERVADO", "INFERIDO", "NO CONFIRMADO")


def normaliza(s):
    return " ".join((s or "").lower().split())


def fecha(texto):
    """Fecha ISO en UTC; sin fecha válida no se puede aplicar el corte."""
    try:
        s = (texto or "").strip()
        d = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
        if d.tzinfo is None:
            d = d.replace(tzinfo=dt.timezone.utc)
        return d.astimezone(dt.timezone.utc)
    except (ValueError, TypeError, AttributeError):
        return None


def fecha_corte():
    """Lee la fecha del reel de corte; si no hay transcripción, usa el ISO del spec."""
    ruta = os.path.join(TRANSCRIPCIONES, CORTE + ".json")
    try:
        with open(ruta, encoding="utf-8") as fh:
            f = fecha(json.load(fh).get("date_utc"))
        if f:
            return f
    except (OSError, ValueError, json.JSONDecodeError):
        pass
    # El corte es una decisión del usuario (spec 2026-11-24), no una invención:
    # 2026-11-13 UTC. No depender de que su transcripción exista evita que un
    # directorio incompleto desactive la ventana.
    return dt.datetime(2026, 11, 13, tzinfo=dt.timezone.utc)


def segmentos(code):
    """Segmentos reales de 02_TRANSCRIPTS/instagram/<code>.json; None si no hay archivo."""
    ruta = os.path.join(TRANSCRIPCIONES, code + ".json")
    try:
        with open(ruta, encoding="utf-8") as fh:
            datos = json.load(fh)
        return [s for s in datos.get("segments") or [] if normaliza(s.get("text"))]
    except (OSError, ValueError, json.JSONDecodeError, AttributeError):
        return None


def cita_verificable(code, evidencia, segs=None):
    """La cita debe aparecer en un tramo CONTIGUO que cubra el timestamp.

    La transcripción parte el habla en frases; una cita que cruza dos segmentos
    consecutivos es legítima. Un salto entre segmentos no lo es: convertiría
    dos frases separadas en una cita inventada. El timestamp declarado se
    conserva; nunca se reescribe al inicio del segmento.
    """
    try:
        ts = float(evidencia["timestamp_sec"])
    except (ValueError, TypeError, KeyError):
        return False
    quote = normaliza(evidencia.get("quote"))
    if not quote:
        return False
    segs = segmentos(code) if segs is None else segs
    if not segs:
        return False
    normalizados = []
    for seg in segs:
        try:
            ini, fin = float(seg["start"]), float(seg.get("end") or seg["start"])
        except (ValueError, TypeError, KeyError):
            return False
        normalizados.append((ini, fin, normaliza(seg.get("text"))))
    cubre = False
    for ini, fin, _ in normalizados:
        if ini <= ts <= fin:
            cubre = True
            break
    if not cubre:
        return False
    for ini, fin, _ in normalizados:
        if ini > ts:
            break
        tramo = ""
        for ini2, fin2, texto in normalizados:
            if ini2 < ini - 1e-6:
                continue
            if texto:
                tramo = (tramo + " " + texto).strip() if tramo and ini2 <= fin + 1e-6 else texto
                fin = fin2
            if quote in tramo:
                return True
    return False


def motivable(datos):
    """El spec descarta dudosos por señal, no por una sola palabra literal."""
    razones = " ".join(str(datos.get(k) or "") for k in ("motivo", "contenido", "nota", "tono")).lower()
    if str(datos.get("riesgo") or "").lower() in RIESGO_ALTO:
        return "riesgo alto"
    if any(p in razones for p in PROMESAS):
        return "promesa/hipérbole sin lección verificable"
    if str(datos.get("tono") or "").lower() in ("dudoso", "sin_habla"):
        return "tono dudoso"
    return ""


def entidad(con, nombre):
    nombre = (nombre or "").strip()
    if not nombre:
        return None, None
    fila = con.execute("SELECT id FROM concepts WHERE name=?", (nombre,)).fetchone()
    if fila:
        return "concept", fila[0]
    fila = con.execute("SELECT id FROM rules WHERE name=?", (nombre,)).fetchone()
    if fila:
        return "rule", fila[0]
    return None, None


def importar_reels(con, datos):
    con.executescript(CREAR)
    out = {"relevantes": 0, "descartados": 0, "irrelevantes": 0}
    corte = fecha_corte()
    for d in datos:
        code = str(d.get("code") or "")
        razon = motivo = str(d.get("motivo") or "")
        clas = str(d.get("clasificacion") or "DESCARTADO")
        f = fecha(d.get("date_utc"))
        en_ventana = bool(corte and f and f >= corte)

        if clas not in ("RELEVANTE", "IRRELEVANTE", "DESCARTADO"):
            # DUDOSO se convierte en DESCARTADO por decisión del usuario; no se
            # lista para revisión ni se cuenta como irrelevante.
            clas = "DESCARTADO"
        segs = segmentos(code) if code else None
        if not code or not f:
            clas, razon = "DESCARTADO", "sin código o fecha verificable"
        elif not en_ventana:
            clas, razon = "DESCARTADO", f"anterior al corte {CORTE}"
        elif not segs:
            clas, razon = "DESCARTADO", "sin transcripción verificable"

        if clas != "RELEVANTE":
            razon = razon or "clasificación " + clas
            motivo = ""

        evidencias = []
        if clas == "RELEVANTE":
            motivo = motivable(d)
            if motivo:
                clas, razon = "DESCARTADO", motivo
            else:
                for e in d.get("evidencia") or []:
                    if not cita_verificable(code, e, segs):
                        continue
                    tipo, eid = entidad(con, e.get("entity_name"))
                    if not tipo:
                        continue
                    certeza = str(e.get("certainty") or "OBSERVADO")
                    if certeza not in CERTEZAS:
                        certeza = "NO CONFIRMADO"
                    evidencias.append((code, float(e["timestamp_sec"]), e["quote"],
                                       tipo, eid, certeza))
                if not evidencias:
                    clas, razon = "DESCARTADO", "sin cita verificable o entidad existente"

        con.execute(
            "INSERT INTO reel_items(code,url,date_utc,duration_sec,tono,clasificacion,"
            "certainty,motivo,in_window) VALUES(?,?,?,?,?,?,?,?,?) "
            "ON CONFLICT(code) DO UPDATE SET url=excluded.url, "
            "date_utc=excluded.date_utc, duration_sec=excluded.duration_sec, "
            "tono=excluded.tono, clasificacion=excluded.clasificacion, "
            "certainty=excluded.certainty, motivo=excluded.motivo, "
            "in_window=excluded.in_window",
            (code, d.get("url") or "", d.get("date_utc") or "", d.get("duration_sec"),
             d.get("tono") or "", clas, d.get("certainty") or "NO CONFIRMADO",
             razon or motivo, int(en_ventana)),
        )
        if clas == "RELEVANTE":
            # Reimportar el mismo lote no duplica ni degrada las citas.
            con.execute("DELETE FROM reel_evidence WHERE reel_code=?", (code,))
            con.executemany(
                "INSERT INTO reel_evidence(reel_code,timestamp_sec,quote,entity_tipo,entity_id,certainty) "
                "VALUES(?,?,?,?,?,?)", evidencias,
            )
            out["relevantes"] += 1
        else:
            con.execute("DELETE FROM reel_evidence WHERE reel_code=?", (code,))
            out["descartados" if clas == "DESCARTADO" else "irrelevantes"] += 1
    con.commit()
    return out


def leer_datos(ruta):
    """Acepta un array JSON o un JSONL, con o sin extensiones .json/.jsonl."""
    with open(ruta, encoding="utf-8") as fh:
        texto = fh.read()
    try:
        datos = json.loads(texto)
        if isinstance(datos, list):
            return datos
        if isinstance(datos, dict):
            return [datos]
    except json.JSONDecodeError:
        pass
    datos = [json.loads(linea) for linea in texto.splitlines() if linea.strip()]
    if not all(isinstance(d, dict) for d in datos):
        raise ValueError("el archivo debe contener una lista de reels")
    return datos


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--import", dest="ruta", default=CATALOGO)
    args = ap.parse_args(argv)
    try:
        datos = leer_datos(args.ruta)
    except (OSError, ValueError, json.JSONDecodeError) as e:
        print(f"FALLO al leer el lote: {e}")
        return 1
    import sqlite3
    con = sqlite3.connect(DB)
    try:
        print(json.dumps(importar_reels(con, datos), ensure_ascii=False))
    finally:
        con.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
