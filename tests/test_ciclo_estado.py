import importlib.util
import json
import os
import sys

RUTA = os.path.join(os.path.dirname(__file__), "..", "09_AUTOMATION", "ciclo_estado.py")
spec = importlib.util.spec_from_file_location("ciclo_estado", RUTA)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def preparar(tmp_path, monkeypatch):
    monkeypatch.setattr(mod, "ESTADO", str(tmp_path / "estado.json"))
    monkeypatch.setattr(mod, "LOCK", str(tmp_path / "ciclo.lock"))
    monkeypatch.setattr(mod, "REPORTES", str(tmp_path / "reportes"))


def test_estado_atomico(tmp_path, monkeypatch):
    preparar(tmp_path, monkeypatch)
    mod.guardar_estado({"lote_id": "2026-11-24", "fase": "PREFLIGHT"})
    assert json.loads((tmp_path / "estado.json").read_text())["lote_id"] == "2026-11-24"
    assert not list(tmp_path.glob("*.tmp"))


def test_lock_activo_no_mata_proceso(tmp_path, monkeypatch):
    preparar(tmp_path, monkeypatch)
    (tmp_path / "ciclo.lock").write_text(json.dumps({"pid": 999999, "ts": mod.ahora()}))
    assert mod.lock_activo() is True


def test_lock_huerfano_mayor_a_dos_horas_se_recupera(tmp_path, monkeypatch):
    preparar(tmp_path, monkeypatch)
    (tmp_path / "ciclo.lock").write_text(
        json.dumps({"pid": 999999, "ts": "2026-11-24T00:00:00", "lote_id": "viejo"})
    )
    assert mod.claim("2026-11-25") is True
    datos = json.loads((tmp_path / "ciclo.lock").read_text())
    assert datos["lote_id"] == "2026-11-25"
    assert datos["ts"] != "2026-11-24T00:00:00"


def test_finish_libera_lock_creado_por_otro_proceso(tmp_path, monkeypatch):
    preparar(tmp_path, monkeypatch)
    assert mod.claim("2026-11-25") is True
    estado = json.loads((tmp_path / "estado.json").read_text())
    # `claim` y `finish` son dos invocaciones distintas de la CLI: el PID nunca
    # coincide. Solo debe importar el token del lote.
    (tmp_path / "ciclo.lock").write_text(json.dumps({
        "pid": 999999, "ts": mod.ahora(), "lote_id": "2026-11-25",
        "token": estado["token"],
    }))
    mod.finish("2026-11-25", "resumen")
    assert not (tmp_path / "ciclo.lock").exists()


def test_run_y_finish_registran_rc_y_ultimas_lineas(tmp_path, monkeypatch):
    preparar(tmp_path, monkeypatch)
    assert mod.claim("2026-11-25") is True
    rc = mod.run("PREFLIGHT", [sys.executable, "-c", "print('marca-qa')"])
    ruta = mod.finish("2026-11-25", "sin cambios")
    texto = open(ruta, encoding="utf-8").read()
    assert rc == 0
    assert "PREFLIGHT: rc=0" in texto
    assert "marca-qa" in texto


def test_claim_exclusivo_aunque_lock_activo_mentira(tmp_path, monkeypatch):
    preparar(tmp_path, monkeypatch)
    monkeypatch.setattr(mod, "lock_activo", lambda: False)
    assert mod.claim("2026-11-25") is True
    assert mod.claim("2026-11-25") is False
    assert json.loads((tmp_path / "ciclo.lock").read_text())["lote_id"] == "2026-11-25"


def test_run_sin_lock_propio_no_ejecuta(tmp_path, monkeypatch):
    preparar(tmp_path, monkeypatch)
    rc = mod.run("PREFLIGHT", [sys.executable, "-c", "print('NO_DEBE')"])
    assert rc == 3
    assert not (tmp_path / "estado.json").exists()


def test_cli_finish_acepta_modo_explicito(tmp_path, monkeypatch):
    preparar(tmp_path, monkeypatch)
    rc = mod.main(["finish", "2026-11-25", "resumen", "--modo", "al abrir la app"])
    texto = open(tmp_path / "reportes" / "ciclo_2026-11-25.md", encoding="utf-8").read()
    assert rc == 0
    assert "Modo: al abrir la app" in texto
