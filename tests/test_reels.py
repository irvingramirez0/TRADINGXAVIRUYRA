import importlib.util
import json
import os
import sqlite3
from datetime import datetime, timezone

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


def reel(code="XYZ789", fecha="2026-11-15", clas="RELEVANTE", cita="el FVG se valida en 5m", ts=34):
    return {
        "code": code, "url": f"https://instagram.com/reel/{code}/",
        "date_utc": fecha, "tono": "serio", "clasificacion": clas,
        "certainty": "EXPLICITO", "motivo": "",
        "evidencia": [{"timestamp_sec": ts, "quote": cita, "entity_name": "FVG"}],
    }


def con_transcripcion(con, datos, codigo, texto, texto_real=None):
    """Simula 02_TRANSCRIPTS/instagram/<code>.json con segmentos reales."""
    d = datos[codigo] if isinstance(datos, dict) else datos
    return d


def transcripcion(tmp_path, monkeypatch, code, segments, fecha="2026-11-15T10:00:00Z"):
    monkeypatch.setattr(mod, "TRANSCRIPCIONES", str(tmp_path))
    ruta = tmp_path / f"{code}.json"
    ruta.write_text(json.dumps({
        "code": code, "date_utc": fecha, "duration_sec": 90,
        "text": " ".join(s["text"] for s in segments), "segments": segments,
    }, ensure_ascii=False), encoding="utf-8")
    return ruta


def segmento(ts=34, texto="el FVG se valida en 5m"):
    return {"start": float(ts), "end": float(ts) + 5, "text": texto}


def test_relevantes_y_dudosos(tmp_path, monkeypatch):
    transcripcion(tmp_path, monkeypatch, "XYZ789", [segmento()])
    transcripcion(tmp_path, monkeypatch, "ABC123", [segmento(ts=12, texto="gana 10k")])
    datos = [{
        "code": "ABC123", "url": "https://instagram.com/reel/ABC123/",
        "date_utc": "2026-11-14", "tono": "dudoso", "clasificacion": "DUDOSO",
        "certainty": "NO CONFIRMADO", "motivo": "promesa de payout",
        "evidencia": [{"timestamp_sec": 12, "quote": "gana 10k", "entity_name": "FVG"}],
    }, reel()]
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


def test_reimportar_mantiene_relevante_y_evidencia(tmp_path, monkeypatch):
    transcripcion(tmp_path, monkeypatch, "XYZ789", [segmento()])
    con = bd()
    datos = [reel()]
    assert mod.importar_reels(con, datos)["relevantes"] == 1
    assert mod.importar_reels(con, datos)["relevantes"] == 1
    assert con.execute("SELECT clasificacion FROM reel_items WHERE code='XYZ789'").fetchone()[0] == "RELEVANTE"
    assert con.execute("SELECT COUNT(*) FROM reel_evidence").fetchone()[0] == 1


def test_corte_por_fecha_no_por_posicion(tmp_path, monkeypatch):
    # La transcripción del corte se lee del disco, no de una fila ya importada.
    transcripcion(tmp_path, monkeypatch, "DfrZdVCMVWC", [segmento()], "2026-11-13T10:17:43Z")
    con = bd()
    con.execute("INSERT INTO reel_items(code,url,clasificacion,certainty,date_utc) VALUES(?,?,?,?,?)",
                ("DfrZdVCMVWC", "u", "DESCARTADO", "OBSERVADO", "2026-11-13T10:17:43Z"))
    transcripcion(tmp_path, monkeypatch, "XYZ789", [segmento()], "2026-11-14T10:00:00Z")
    r = mod.importar_reels(con, [reel()])
    assert r["relevantes"] == 1
    assert con.execute("SELECT in_window FROM reel_items WHERE code='XYZ789'").fetchone()[0] == 1


def test_reel_anterior_al_corte_se_descarta(tmp_path, monkeypatch):
    transcripcion(tmp_path, monkeypatch, "DfrZdVCMVWC", [segmento()], "2026-11-13T10:17:43Z")
    transcripcion(tmp_path, monkeypatch, "OLD", [segmento()], "2026-11-12T10:00:00Z")
    con = bd()
    r = mod.importar_reels(con, [reel(code="OLD", fecha="2026-11-12T10:00:00Z")])
    assert r["descartados"] == 1
    assert con.execute("SELECT in_window FROM reel_items WHERE code='OLD'").fetchone()[0] == 0


def test_cita_debe_estar_en_el_tramo_contiguo(tmp_path, monkeypatch):
    transcripcion(tmp_path, monkeypatch, "XYZ789", [
        {"start": 10.0, "end": 14.0, "text": "el FVG"},
        {"start": 34.0, "end": 39.0, "text": "se valida en 5m"},
    ])
    con = bd()
    r = mod.importar_reels(con, [reel(cita="el FVG se valida en 5m")])
    assert r["descartados"] == 1
    assert con.execute("SELECT COUNT(*) FROM reel_evidence").fetchone()[0] == 0


def test_sin_transcripcion_no_se_importa():
    con = bd()
    r = mod.importar_reels(con, [reel(code="SINFICHERO")])
    assert r["descartados"] == 1
    assert "transcripción" in con.execute(
        "SELECT motivo FROM reel_items WHERE code='SINFICHERO'"
    ).fetchone()[0]


def test_cita_valida_conserva_timestamp_declarado(tmp_path, monkeypatch):
    transcripcion(tmp_path, monkeypatch, "XYZ789", [
        {"start": 30.0, "end": 34.5, "text": "el FVG se valida en 5m"},
    ])
    con = bd()
    mod.importar_reels(con, [reel(ts=34)])
    assert con.execute("SELECT timestamp_sec FROM reel_evidence").fetchone()[0] == 34.0


def test_cita_debe_aparecer_en_segmento_real(tmp_path, monkeypatch):
    transcripcion(tmp_path, monkeypatch, "XYZ789", [segmento(texto="otra cosa completamente distinta")])
    con = bd()
    r = mod.importar_reels(con, [reel()])
    assert r["descartados"] == 1
    assert con.execute("SELECT COUNT(*) FROM reel_evidence").fetchone()[0] == 0


def test_entidad_inexistente_no_deja_reel_relevante(tmp_path, monkeypatch):
    transcripcion(tmp_path, monkeypatch, "XYZ789", [segmento()])
    con = bd()
    datos = [reel()]
    datos[0]["evidencia"][0]["entity_name"] = "Concepto que no existe"
    r = mod.importar_reels(con, datos)
    assert r["descartados"] == 1
    assert con.execute("SELECT COUNT(*) FROM reel_evidence").fetchone()[0] == 0


def test_dudosos_por_riesgo_o_hiperbole_se_descartan(tmp_path, monkeypatch):
    transcripcion(tmp_path, monkeypatch, "XYZ789", [segmento()])
    con = bd()
    datos = [reel(code="R1"), reel(code="R2"), reel(code="R3")]
    datos[0]["riesgo"] = "alto"
    datos[1]["contenido"] = "promesas de ROI seguro 1:100 y hipérbole"
    datos[2]["motivo"] = "humor sin lección"
    r = mod.importar_reels(con, datos)
    assert r["descartados"] == 3
    assert r["relevantes"] == 0


def test_acepta_json_array_y_jsonl(tmp_path, monkeypatch):
    transcripcion(tmp_path, monkeypatch, "XYZ789", [segmento()])
    array = tmp_path / "lote.json"
    array.write_text(json.dumps([reel()], ensure_ascii=False), encoding="utf-8")
    assert mod.leer_datos(str(array)) == [reel()]
    jsonl = tmp_path / "lote.jsonl"
    jsonl.write_text(json.dumps(reel(), ensure_ascii=False) + "\n", encoding="utf-8")
    assert mod.leer_datos(str(jsonl)) == [reel()]


def test_crea_tablas_si_faltan(tmp_path, monkeypatch):
    transcripcion(tmp_path, monkeypatch, "XYZ789", [segmento()])
    con = sqlite3.connect(":memory:")
    mod.importar_reels(con, [reel()])
    assert con.execute("SELECT COUNT(*) FROM reel_items").fetchone()[0] == 1
