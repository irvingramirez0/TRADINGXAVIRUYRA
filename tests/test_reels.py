import importlib.util
import json
import os
import sqlite3

BASE = os.path.join(os.path.dirname(__file__), "..")
spec = importlib.util.spec_from_file_location("importar_reels", os.path.join(BASE, "09_AUTOMATION", "importar_reels.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def bd():
    con = sqlite3.connect(":memory:")
    con.row_factory = sqlite3.Row
    con.executescript("""
    CREATE TABLE reel_items(code TEXT PRIMARY KEY, url TEXT, date_utc TEXT, duration_sec INTEGER, tono TEXT, clasificacion TEXT, certainty TEXT, motivo TEXT, estado_sitio TEXT DEFAULT 'pendiente', in_window INTEGER DEFAULT 1);
    CREATE TABLE reel_evidence(id INTEGER PRIMARY KEY AUTOINCREMENT, reel_code TEXT, timestamp_sec REAL, quote TEXT, entity_tipo TEXT, entity_id INTEGER, certainty TEXT, UNIQUE(reel_code,timestamp_sec,quote));
    CREATE TABLE concepts(id INTEGER, name TEXT);
    CREATE TABLE rules(id INTEGER, name TEXT);
    CREATE TABLE segments(video_id TEXT, start_sec REAL, end_sec REAL, text TEXT);
    CREATE TABLE videos(id TEXT);
    INSERT INTO concepts VALUES(1,'FVG');
    INSERT INTO rules VALUES(1,'Regla');
    """)
    return con


def test_relevantes_y_dudosos():
    datos = [{
        "code": "ABC123", "url": "https://instagram.com/reel/ABC123/",
        "date_utc": "2026-11-14", "tono": "dudoso", "clasificacion": "DUDOSO",
        "certainty": "NO CONFIRMADO", "motivo": "promesa de payout",
        "evidencia": [{"timestamp_sec": 12, "quote": "gana 10k", "entity_name": "FVG"}],
    }, {
        "code": "XYZ789", "url": "https://instagram.com/reel/XYZ789/",
        "date_utc": "2026-11-15", "tono": "serio", "clasificacion": "RELEVANTE",
        "certainty": "EXPLICITO", "motivo": "",
        "evidencia": [{"timestamp_sec": 34, "quote": "el FVG se valida en 5m", "entity_name": "FVG"}],
    }]
    r = mod.importar_reels(bd(), datos)
    assert r["descartados"] == 1
    assert r["relevantes"] == 1


def test_reel_sin_cita_no_se_importa():
    datos = [{"code": "NOSI", "clasificacion": "RELEVANTE", "certainty": "EXPLICITO", "evidencia": []}]
    con = bd()
    r = mod.importar_reels(con, datos)
    assert r["relevantes"] == 0
    assert con.execute("SELECT COUNT(*) FROM reel_evidence").fetchone()[0] == 0
    assert con.execute("SELECT clasificacion FROM reel_items WHERE code='NOSI'").fetchone()[0] == "DESCARTADO"
