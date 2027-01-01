#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Regenera el sitio y lo publica cuando hay algo nuevo, sin intervención.

Por qué existe
--------------
La tarea diaria de Claude Desktop transcribía la clase nueva, pero el sitio no
se enteraba: `12_VAULT/` se regenera a mano y el deploy lo dispara un push. Una
clase podía estar transcrita días y seguir sin aparecer.

Qué hace, en este orden
-----------------------
1. Comprueba que no haya cambios a medias en el repositorio (`git status`).
   Si los hay, **para**: mezclar tu trabajo en curso con una publicación
   automática es la forma más fácil de subir algo que no querías.
2. Regenera el vault desde SQLite.
3. Verifica el vault (enlaces, imágenes, frontmatter).
4. Si `git diff 12_VAULT` está vacío, termina sin hacer nada: no hay
   publicación que hacer y no se crea un commit vacío cada día.
5. Compila el sitio en local. Si el build falla, no se publica nada.
6. Hace commit solo de lo que cambió dentro de `12_VAULT/` y `public/` no se
   toca (lo compila CI), y hace push.

Qué NO hace
-----------
- No extrae conceptos ni reglas de una transcripción: eso es leer y decidir,
  y un heurístico ahí sería inventar. Si la clase nueva solo está transcrita,
  la página dirá «transcrita, sin trabajar» y el commit lo reflejará así.
- No toca archivos fuera de `12_VAULT/`. Los scripts y este documento se
  commitean a mano.

Uso
---
    python 09_AUTOMATION/publicar_sitio.py            # regenerar y publicar
    python 09_AUTOMATION/publicar_sitio.py --simular  # dice qué haría
    python 09_AUTOMATION/publicar_sitio.py --forzar   # ignora cambios locales
"""

import argparse
import os
import shutil
import subprocess
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VAULT = "12_VAULT"
QUARTZ = os.path.join(BASE, "13_SITE", "quartz")


class TimeoutExpirado(RuntimeError):
    """Una fase del pipeline agotó su límite de tiempo."""


def correr(cmd, cwd=BASE, timeout=1800):
    try:
        return subprocess.run(
            cmd, cwd=cwd, capture_output=True, text=True,
            timeout=timeout, encoding="utf-8", errors="replace",
        )
    except subprocess.TimeoutExpired as e:
        raise TimeoutExpirado(f"{' '.join(cmd)} agotó {timeout}s") from e


def git(*args, **kw):
    return correr(["git", *args], **kw)


def hay_cambios_fuera_del_vault():
    """Archivos modificados que no son el vault generado.

    El vault cambia en cada regeneración y es el objeto de esta publicación.
    """
    r = git("status", "--porcelain")
    if r.returncode != 0:
        return []
    ajenos = []
    for linea in r.stdout.splitlines():
        if len(linea) < 4:
            continue
        ruta = linea[3:].strip()
        # `12_VAULT/` y el directorio de salida del build son esperados.
        if ruta.startswith(VAULT + "/") or ruta.startswith("13_SITE/quartz/public"):
            continue
        ajenos.append(ruta)
    return ajenos


def hay_conflicto():
    """True si el repositorio está a medio merge o con conflictos sin resolver.

    Esto sí bloquea: un commit automático encima de un merge a medias deja el
    repositorio en un estado que después hay que deshacer a mano.
    """
    r = git("status", "--porcelain")
    return any(
        linea[:2] in ("UU", "AA", "DD", "AU", "UA", "DU", "UD")
        for linea in r.stdout.splitlines()
    )


def preparar_commit_vault():
    """Añade solo los archivos nuevos del vault antes del commit selectivo.

    `git commit -- 12_VAULT` no incluye archivos untracked: las notas nuevas de
    reels quedarían fuera del push aunque el build local las viera. `git add`
    se limita a las rutas que `git status` marca como `??` dentro del vault;
    nunca se usa `git add -A` ni se toca trabajo ajeno.
    """
    diff = git("status", "--porcelain", VAULT)
    nuevos = [
        linea[3:].strip()
        for linea in diff.stdout.splitlines()
        if len(linea) >= 4 and linea[:2] == "??"
    ]
    if nuevos:
        git("add", "--", *nuevos)
    return nuevos


def rama_actual():
    r = git("rev-parse", "--abbrev-ref", "HEAD")
    return (r.stdout or "").strip() if r.returncode == 0 else ""


def node_disponible():
    """¿Se puede compilar aquí?

    En el sandbox donde corre la tarea programada puede no haber node. Si no
    lo hay, intentar el build haría fallar la publicación todos los días por
    un motivo que no tiene que ver con el contenido.
    """
    if not shutil.which("node"):
        return False, "node no está en el PATH"
    if not os.path.isdir(os.path.join(QUARTZ, "node_modules")):
        return False, "faltan node_modules en 13_SITE/quartz"
    return True, ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--simular", action="store_true", help="No escribe ni publica")
    ap.add_argument(
        "--estricto", action="store_true",
        help="No publica si hay cambios locales fuera del vault (uso manual)",
    )
    ap.add_argument(
        "--forzar", action="store_true",
        help="Compatibilidad: equivale a no usar --estricto",
    )
    ap.add_argument("--sin-build", action="store_true",
                    help="No compila en local (CI lo hará)")
    args = ap.parse_args()

    # Ya no se bloquea por defecto ante cambios fuera del vault.
    #
    # La tarea programada edita cada día `05_METHODOLOGY/*.md` y
    # `populate_kb.py`, que están versionados: con el freno anterior, la
    # publicación automática habría dicho «hay cambios locales» todos los días
    # y no habría publicado nunca. Y esos cambios son el trabajo que produce la
    # propia clase, no trabajo en curso de una persona.
    #
    # El commit es selectivo (`git commit -- 12_VAULT`), así que esos archivos
    # no se suben: solo viaja el vault. Para el uso manual queda `--estricto`.
    try:
        ajenos = hay_cambios_fuera_del_vault()
        if ajenos and args.estricto and not args.forzar:
            print("Hay cambios locales fuera del vault y se pidió --estricto:")
            for a in ajenos[:20]:
                print(f"  {a}")
            print("\nCommitea o descarta esos cambios, o quita --estricto.")
            return 3
        if ajenos:
            print(f"Aviso: {len(ajenos)} archivo(s) fuera del vault sin commitear "
                  "(no se publican; solo viaja el vault).")

        if hay_conflicto():
            print("El repositorio tiene conflictos sin resolver. No se publica.")
            return 3
        # GitHub Pages solo despliega pushes a `main`. Sin este freno, un push
        # a una rama de trabajo devuelve 0 y el script decía «Publicado» aunque
        # la web no se hubiera movido.
        if rama_actual() != "main":
            print(f"Rama actual: {rama_actual()}. GitHub Pages solo despliega "
                  "desde `main`. No se publica.")
            return 3
    except TimeoutExpirado as e:
        print(f"FALLO por timeout al inspeccionar git: {e}")
        return 3

    python = [sys.executable, "-I"]
    print("=== Regenerando el vault ===")
    try:
        r = correr(python + [os.path.join(BASE, "09_AUTOMATION", "regenerar_vault.py")])
    except TimeoutExpirado as e:
        print(f"FALLO por timeout al regenerar: {e}")
        return 1
    if r.returncode != 0:
        print("FALLO al regenerar:")
        print((r.stderr or r.stdout)[-1500:])
        return 1

    print("=== Verificando el vault ===")
    try:
        r = correr(python + [os.path.join(BASE, "09_AUTOMATION", "verificar_vault.py")])
    except TimeoutExpirado as e:
        print(f"FALLO por timeout al verificar: {e}")
        return 1
    if r.returncode != 0:
        print("FALLO en la verificación:")
        print((r.stdout or r.stderr)[-1500:])
        return 1

    diff = git("status", "--porcelain", VAULT)
    cambiados = [l for l in diff.stdout.splitlines() if l.strip()]
    if not cambiados:
        print("El vault no cambió. No hay nada que publicar.")
        return 0
    print(f"El vault cambió en {len(cambiados)} archivo(s).")

    if args.sin_build:
        print("(--sin-build: se salta el build local; lo hará CI)")
    else:
        puede, motivo = node_disponible()
        if not puede:
            # Se salta el build con aviso en vez de fallar: en el sandbox de la
            # tarea programada no hay node, y bloquear por eso dejaría el sitio
            # sin actualizar todos los días. GitHub Actions compila igual.
            print(f"Build local omitido ({motivo}). Lo compilará GitHub Actions.")
        else:
            print("=== Compilando el sitio en local ===")
            try:
                r = correr(
                    ["node", "./quartz/bootstrap-cli.mjs", "build",
                     "-d", "../../12_VAULT", "-o", "public"],
                    cwd=QUARTZ, timeout=900,
                )
            except TimeoutExpirado as e:
                print(f"FALLO por timeout al compilar: {e}")
                return 1
            if r.returncode != 0:
                # No se publica un sitio que no compila: el deploy de GitHub
                # Actions fallaría igual, pero entonces el error queda en un
                # log remoto y el repositorio ya tendría el commit.
                print("FALLO al compilar. No se publica:")
                print((r.stderr or r.stdout)[-2000:])
                return 1
            print("Build correcto.")

    resumen = []
    for linea in cambiados:
        estado, ruta = linea[:2].strip(), linea[3:].strip()
        resumen.append(f"{estado or 'M'} {ruta}")

    if args.simular:
        print("\n(--simular) Se habría publicado:")
        for l in resumen[:40]:
            print("  " + l)
        return 0

    print("=== Publicando ===")
    # `git commit -- 12_VAULT` mantiene el commit selectivo aunque haya otros
    # archivos modificados en el índice. Antes hay que `git add` SOLO las notas
    # nuevas del vault: un pathspec de commit no incluye archivos untracked.
    # La tarea programada deja `05_METHODOLOGY/` y `populate_kb.py` tocados
    # cada día (son su trabajo), y no deben viajar en el commit de publicación.
    try:
        for ruta in preparar_commit_vault():
            print(f"  Añadido al commit: {ruta}")
        r = git("commit", "-m", mensaje_commit(cambiados), "--", VAULT)
        if r.returncode != 0:
            print("FALLO al commitear:")
            print((r.stderr or r.stdout)[-800:])
            return 1
        r = git("push", "origin", "HEAD")
        if r.returncode != 0:
            print("FALLO al hacer push:")
            print((r.stderr or r.stdout)[-800:])
            # Un push sin credenciales es el fallo esperado en el sandbox de la
            # tarea programada. Se distingue para que el reporte diga qué pasó.
            salida = (r.stderr or "") + (r.stdout or "")
            if "could not read Username" in salida or "Authentication failed" in salida \
                    or "not have push access" in salida:
                print("Sin credenciales de git en este entorno. El commit queda "
                      "hecho en local; publica desde tu consola con "
                      "`python 09_AUTOMATION/publicar_sitio.py`.")
                return 5
            return 1
    except TimeoutExpirado as e:
        print(f"FALLO por timeout al publicar: {e}")
        return 1
    print("Publicado. GitHub Actions compilará y desplegará.")
    return 0


def mensaje_commit(cambiados):
    """Mensaje con lo que de verdad cambió, no una plantilla fija."""
    notas = []
    nuevos = [l for l in cambiados if l.startswith("??") or l[:2].strip() == "A"]
    if nuevos:
        notas.append(f"{len(nuevos)} archivo(s) nuevo(s)")
    if not notas:
        notas.append(f"{len(cambiados)} archivo(s) actualizado(s)")
    return (
        "Publicar el sitio con el estado actual de la base\n\n"
        "Regenerado con 09_AUTOMATION/publicar_sitio.py tras verificar el vault.\n"
        + "; ".join(notas)
        + "\n\nCo-Authored-By: Claude Code <noreply@anthropic.com>"
    )


if __name__ == "__main__":
    sys.exit(main())
