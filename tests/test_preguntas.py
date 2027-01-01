import importlib.util
import os

RUTA = os.path.join(os.path.dirname(__file__), "..", "09_AUTOMATION", "regenerar_vault.py")
spec = importlib.util.spec_from_file_location("regenerar_vault", RUTA)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def test_generate_preguntas_elimina_huerfanos(tmp_path, monkeypatch):
    monkeypatch.setattr(mod, "VAULT", str(tmp_path))
    d = tmp_path / "preguntas"
    d.mkdir()
    # Dos preguntas reales: la segunda es la huérfana que debe desaparecer.
    monkeypatch.setattr(mod, "PREGUNTAS_MD", str(tmp_path / "fuente.md"))
    (tmp_path / "fuente.md").write_text(
        "### 1. Pregunta vigente\n\n**Estado:** ABIERTO.\n",
        encoding="utf-8")
    mod.generate_preguntas()
    (d / "pregunta-2-audio.md").write_text(
        '---\ntipo: "pregunta"\n---\n', encoding="utf-8")
    (d / "nota-manual.md").write_text("nota manual", encoding="utf-8")

    mod.generate_preguntas()

    restantes = sorted(p.name for p in d.glob("*.md"))
    assert "nota-manual.md" in restantes
    assert not any(n.startswith("pregunta-2-") for n in restantes)
    assert any(n.startswith("pregunta-1-") for n in restantes)
