import importlib.util
import json
import os

RUTA = os.path.join(os.path.dirname(__file__), "..", "09_AUTOMATION", "ciclo_estado.py")
spec = importlib.util.spec_from_file_location("ciclo_estado", RUTA)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def test_estado_atomico(tmp_path, monkeypatch):
    monkeypatch.setattr(mod, "ESTADO", str(tmp_path / "estado.json"))
    mod.guardar_estado({"lote_id": "2026-11-24", "fase": "PREFLIGHT"})
    assert json.loads((tmp_path / "estado.json").read_text())["lote_id"] == "2026-11-24"
    assert not list(tmp_path.glob("*.tmp"))


def test_lock_activo_no_mata_proceso(tmp_path, monkeypatch):
    monkeypatch.setattr(mod, "LOCK", str(tmp_path / "ciclo.lock"))
    (tmp_path / "ciclo.lock").write_text(json.dumps({"pid": 999999, "ts": "2026-11-24T00:00:00"}))
    assert mod.lock_activo() is True
