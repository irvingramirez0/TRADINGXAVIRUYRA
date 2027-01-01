import importlib.util
import os
import sqlite3
import sys

AUTOMATION = os.path.join(os.path.dirname(__file__), "..", "09_AUTOMATION")
sys.path.insert(0, AUTOMATION)
RUTA = os.path.join(AUTOMATION, "paginas_sitio.py")
spec = importlib.util.spec_from_file_location("paginas_sitio", RUTA)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def bd(tiempo, duracion):
    con = sqlite3.connect(":memory:")
    con.row_factory = sqlite3.Row
    con.executescript("""
    CREATE TABLE videos(id TEXT PRIMARY KEY, duration_sec INTEGER, upload_date TEXT, title TEXT, transcript_path TEXT);
    CREATE TABLE curriculum(order_num INTEGER, lesson TEXT, video_id TEXT, concepts TEXT, status TEXT, notes TEXT);
    CREATE TABLE evidence(id INTEGER, entity_type TEXT, entity_id INTEGER, video_id TEXT, timestamp_sec REAL, source_type TEXT);
    CREATE TABLE frames(id INTEGER, video_id TEXT, timestamp_sec REAL, path TEXT, description TEXT);
    CREATE TABLE concepts(id INTEGER, name TEXT);
    CREATE TABLE rules(id INTEGER, name TEXT, first_seen_video TEXT);
    CREATE TABLE frame_vetos(frame_id INTEGER, concept_id INTEGER);
    """)
    con.execute("INSERT INTO videos VALUES('ABC',?, '20260101','Clase','t.txt')", (duracion,))
    con.execute("INSERT INTO curriculum VALUES(1,'Día 1 — X','ABC','','catalogado','')")
    if tiempo is not None:
        con.execute("INSERT INTO evidence VALUES(1,'concept',1,'ABC',?,'EXPLICITO')", (tiempo,))
    return con


def test_minuto_real_desde_evidencia():
    assert mod.minuto_clase(bd(754.0, 3600), "ABC") == "12:34"


def test_sin_evidencia_no_da_cero():
    assert mod.minuto_clase(bd(None, 3600), "ABC") == ""


def test_duracion_desconocida_no_inventa_cero():
    fila = mod.datos_bootcamp(bd(754.0, None))[0]
    assert mod.duracion_clase(fila) == "duración desconocida"
    assert fila["duracion"] == 0 or fila["duracion"] is None


def test_a_segundos_convierte_minutos_y_horas():
    assert mod.a_segundos("0:38") == 38
    assert mod.a_segundos("12:34") == 754
    assert mod.a_segundos("1:02:03") == 3723


def test_indice_bootcamp_enlaza_al_timestamp_de_la_ficha(tmp_path, monkeypatch):
    monkeypatch.setattr(mod, "VAULT", str(tmp_path))
    con = bd(754.0, 3600)
    mod.generar_bootcamp(con, {1: "fvg"})
    indice = (tmp_path / "bootcamp" / "index.md").read_text(encoding="utf-8")
    nota = (tmp_path / "bootcamp" / "dia-01.md").read_text(encoding="utf-8")
    assert "&t=754s" in indice
    assert 'timestamp: "12:34"' in nota


def bd_reels():
    con = sqlite3.connect(":memory:")
    con.row_factory = sqlite3.Row
    con.executescript("""
    CREATE TABLE reel_items(code TEXT PRIMARY KEY, url TEXT, date_utc TEXT,
        duration_sec INTEGER, tono TEXT, clasificacion TEXT, certainty TEXT,
        motivo TEXT, estado_sitio TEXT, in_window INTEGER);
    CREATE TABLE reel_evidence(id INTEGER PRIMARY KEY AUTOINCREMENT,
        reel_code TEXT, timestamp_sec REAL, quote TEXT, entity_tipo TEXT,
        entity_id INTEGER, certainty TEXT);
    CREATE TABLE concepts(id INTEGER, name TEXT);
    CREATE TABLE rules(id INTEGER, name TEXT);
    INSERT INTO concepts VALUES(1,'FVG');
    INSERT INTO rules VALUES(1,'Regla de riesgo');
    """)
    con.execute("INSERT INTO reel_items VALUES('ABC123','https://instagram.com/reel/ABC123/',"
                "'2026-11-15',90,'serio','RELEVANTE','EXPLICITO','',NULL,1)")
    con.execute("INSERT INTO reel_evidence VALUES(1,'ABC123',34,'el FVG se valida',"
                "'concept',1,'EXPLICITO')")
    return con


def test_reels_enlazan_por_slug_y_llevan_fuente(tmp_path, monkeypatch):
    monkeypatch.setattr(mod, "VAULT", str(tmp_path))
    mod.generar_reels(bd_reels())
    nota = (tmp_path / "reels" / "ABC123.md").read_text(encoding="utf-8")
    assert "[[fvg|FVG]]" in nota
    assert 'fuente_url: "https://instagram.com/reel/ABC123/"' in nota
    assert 'confianza: "explícito"' in nota
    assert 'video: "IG:ABC123"' in nota


def test_reels_no_borra_indice_ni_notas_manuales(tmp_path, monkeypatch):
    monkeypatch.setattr(mod, "VAULT", str(tmp_path))
    (tmp_path / "reels").mkdir(parents=True)
    (tmp_path / "reels" / "VIEJO.md").write_text('---\ntipo: "reel"\n---\n', encoding="utf-8")
    (tmp_path / "reels" / "nota.md").write_text('---\ntipo: "apunte"\n---\n', encoding="utf-8")
    mod.generar_reels(bd_reels())
    assert not (tmp_path / "reels" / "VIEJO.md").exists()
    assert (tmp_path / "reels" / "nota.md").exists()
    assert (tmp_path / "reels" / "index.md").exists()
    assert (tmp_path / "reels" / "ABC123.md").exists()


def test_reels_elimina_nota_de_reel_descartado(tmp_path, monkeypatch):
    monkeypatch.setattr(mod, "VAULT", str(tmp_path))
    con = bd_reels()
    mod.generar_reels(con)
    con.execute("UPDATE reel_items SET clasificacion='DESCARTADO' WHERE code='ABC123'")
    mod.generar_reels(con)
    assert not (tmp_path / "reels" / "ABC123.md").exists()


def test_indice_preguntas_usa_estado_real(tmp_path, monkeypatch):
    monkeypatch.setattr(mod, "VAULT", str(tmp_path))
    d = tmp_path / "preguntas"
    d.mkdir()
    (d / "pregunta-1.md").write_text(
        '---\ntipo: pregunta\ntitulo: "Abierta"\nconfianza: "no confirmado"\nvideo: ""\n---\n\n'
        '**Estado de la pregunta:** ABIERTO. Sin cerrar.\n',
        encoding="utf-8")
    n = mod.generar_indice_preguntas(sqlite3.connect(":memory:"))
    texto = (d / "index.md").read_text(encoding="utf-8")
    assert n == 1
    assert 'data-estado="abierto"' in texto
    assert 'data-estado="obsoleta"' not in texto
