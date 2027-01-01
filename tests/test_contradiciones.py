import importlib.util
import os
import sqlite3

RUTA = os.path.join(os.path.dirname(__file__), "..", "09_AUTOMATION", "regenerar_vault.py")
spec = importlib.util.spec_from_file_location("regenerar_vault", RUTA)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def test_regla_vigente_no_contradice_matiz_posterior():
    con = sqlite3.connect(mod.DB)
    filas = con.execute(
        "SELECT id, status, supersedes FROM rules WHERE id IN (166, 196) ORDER BY id"
    ).fetchall()
    assert filas == [(166, "obsoleto", 196), (196, "vigente", 166)]


def test_contradicciones_documentadas(tmp_path, monkeypatch):
    monkeypatch.setattr(mod, "VAULT", str(tmp_path))
    n = mod.generar_contradciones()
    # 7 originales + 3 tensiones añadidas con el análisis de los vídeos sueltos
    # (backtesting mínimo, true manipulation y break-even; ver §5 y §14).
    assert n == 10
    txt = (tmp_path / "contradicciones.md").read_text(encoding="utf-8")
    assert "9:30–10:30" in txt and "9:30–11:00" in txt
    assert "Vigente" in txt and "Histórica" in txt


def test_portada_incluye_contradiciones(tmp_path, monkeypatch):
    monkeypatch.setattr(mod, "VAULT", str(tmp_path))
    (tmp_path / "bootcamp").mkdir(exist_ok=True)
    notas, slugs = {}, {}
    mod.generate_index(notas, slugs, 0, 0, 0, 0, {})
    html = (tmp_path / "index.md").read_text(encoding="utf-8")
    assert "./contradicciones" in html
    
