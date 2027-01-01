#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Captura la lista completa de reels de un perfil usando un navegador real.

La página de Instagram carga los reels con la consulta GraphQL
`PolarisProfileReelsTabContentQuery_connection`. Este script abre la pestaña,
intercepta esa consulta para pedir más elementos por página, escucha las
respuestas y acumula los shortcodes. Guarda el progreso después de cada
respuesta, así que se puede cortar y volver a ejecutar sin perder lo obtenido.

Uso:
    LD_LIBRARY_PATH=/tmp/chromelibs/usr/lib/x86_64-linux-gnu \
    python3 09_AUTOMATION/instagram_reels_capture.py \
        --cookies www.instagram.com_cookies.txt \
        --max-steps 120 --wait-ms 1000

Salidas:
    - 01_CATALOG/instagram_reels_codes.txt  (un shortcode por línea)
    - reels_xaviruyra.txt                   (una URL por línea)
    - 10_REPORTS/instagram_reels_capture.txt (resumen de la ejecución)
"""

import argparse
import json
import os
import sys
import urllib.parse
from datetime import datetime

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODES_PATH = os.path.join(BASE, "01_CATALOG", "instagram_reels_codes.txt")
URLS_PATH = os.path.join(BASE, "reels_xaviruyra.txt")
REPORT_PATH = os.path.join(BASE, "10_REPORTS", "instagram_reels_capture.txt")
DEFAULT_PROFILE = "xaviruyra"
DEFAULT_USER_ID = "77867812474"
# Variante con sesión iniciada.
PAGINATION_DOC_ID = "28937525862583478"
# Variante logged-out: la sirve la web cuando las cookies no traen `sessionid`.
# Comprobada el 2026-11-16: pagina en `data.node.polaris_clips_connection`.
LOGGED_OUT_FRIENDLY = (
    "PolarisLoggedOutDesktopWWWProfileReelsTabContentQuery_connection"
)
# id numérico del perfil que espera la consulta logged-out.
LOGGED_OUT_USER_ID = "17841477894233476"


def load_cookie_dicts(path, domain_filter="instagram.com"):
    cookies = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if not line.strip():
                continue
            if line.startswith("#HttpOnly_"):
                line = line[len("#HttpOnly_"):]
            elif line.startswith("#"):
                continue
            parts = line.split("\t")
            if len(parts) < 7:
                parts = line.split()
            if len(parts) < 7:
                continue
            domain, _flag, cpath, secure, expiry, name, value = parts[:7]
            if domain_filter and domain_filter not in domain:
                continue
            try:
                expires = int(expiry)
            except ValueError:
                expires = -1
            cookies.append({
                "name": name,
                "value": value,
                "domain": domain if domain.startswith(".") else "." + domain,
                "path": cpath or "/",
                "secure": secure.upper() == "TRUE",
                "expires": expires if expires > 0 else -1,
            })
    return cookies


def load_codes():
    if not os.path.exists(CODES_PATH):
        return set()
    with open(CODES_PATH, encoding="utf-8") as fh:
        return {line.strip() for line in fh if line.strip()}


def save_codes(codes):
    os.makedirs(os.path.dirname(CODES_PATH), exist_ok=True)
    ordered = sorted(codes)
    with open(CODES_PATH, "w", encoding="utf-8") as fh:
        fh.write("\n".join(ordered) + ("\n" if ordered else ""))
    with open(URLS_PATH, "w", encoding="utf-8") as fh:
        for code in ordered:
            fh.write(f"https://www.instagram.com/reel/{code}/\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", default=DEFAULT_PROFILE)
    parser.add_argument("--user-id", default=DEFAULT_USER_ID)
    parser.add_argument("--cookies", required=True)
    parser.add_argument("--max-steps", type=int, default=120)
    parser.add_argument("--wait-ms", type=int, default=1000)
    parser.add_argument("--stable-limit", type=int, default=15)
    parser.add_argument(
        "--require-session", action="store_true",
        help="exigir sessionid (por defecto se admite la variante logged-out)",
    )
    args = parser.parse_args()

    from playwright.sync_api import sync_playwright

    cookies = load_cookie_dicts(args.cookies)
    has_session = any(c["name"] == "sessionid" for c in cookies)
    if not has_session and args.require_session:
        print("El archivo no contiene sessionid para instagram.com.")
        return 2
    if not has_session:
        print("Sin sessionid: se usa la variante logged-out de la pestaña de reels.")

    codes = load_codes()
    print(f"Shortcodes previos: {len(codes)}")
    responses = []
    last_page_info = {}

    def handle_route(route):
        req = route.request
        if "api/graphql" in req.url and req.post_data:
            q = urllib.parse.parse_qs(req.post_data, keep_blank_values=True)
            friendly = (q.get("fb_api_req_friendly_name") or [""])[0]
            is_session_query = (q.get("doc_id") or [""])[0] == PAGINATION_DOC_ID
            if is_session_query or friendly == LOGGED_OUT_FRIENDLY:
                try:
                    variables = json.loads((q.get("variables") or ["{}"])[0])
                    variables["first"] = 50
                    if is_session_query:
                        # La consulta con sesión espera el tamaño de página aquí.
                        variables.setdefault("data", {})["page_size"] = 50
                    else:
                        # La variante logged-out solo acepta after/first/id;
                        # cualquier clave extra hace que no devuelva reels.
                        variables.setdefault("id", LOGGED_OUT_USER_ID)
                    q["variables"] = [json.dumps(variables, separators=(",", ":"))]
                    route.continue_(post_data=urllib.parse.urlencode(q, doseq=True))
                    return
                except Exception:
                    pass
        route.continue_()

    def on_response(resp):
        nonlocal last_page_info
        if "api/graphql" not in resp.url:
            return
        try:
            data = resp.json()
        except Exception:
            return
        root = data.get("data") or {}
        # Con sesión: data.fetch__XDTUserDict.clips_connection
        # Logged-out:  data.node.polaris_clips_connection
        conn = (root.get("fetch__XDTUserDict") or {}).get("clips_connection") or {}
        if not conn:
            conn = (root.get("node") or {}).get("polaris_clips_connection") or {}
        edges = conn.get("edges") or []
        if not edges:
            return
        new = 0
        for edge in edges:
            node = edge.get("node") or {}
            media = node.get("media") or node
            code = media.get("code")
            if code and code not in codes:
                codes.add(code)
                new += 1
        page_info = conn.get("page_info") or {}
        if page_info:
            last_page_info = page_info
        responses.append((resp.status, len(edges), new, page_info.get("has_next_page")))
        if new:
            save_codes(codes)
            print(f"  +{new} -> {len(codes)} reels (has_next={page_info.get('has_next_page')})")

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=["--no-sandbox", "--disable-dev-shm-usage"],
        )
        context = browser.new_context(
            viewport={"width": 1366, "height": 900},
            locale="es-ES",
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/124.0 Safari/537.36"
            ),
        )
        context.add_cookies(cookies)
        page = context.new_page()
        page.route("**/api/graphql", handle_route)
        page.on("response", on_response)
        page.goto(
            f"https://www.instagram.com/{args.profile}/reels/",
            wait_until="domcontentloaded",
            timeout=60000,
        )
        page.wait_for_timeout(9000)

        stable = 0
        for step in range(args.max_steps):
            before = len(codes)
            # La pestaña de reels no se desplaza con window: el contenedor real
            # es un div interno. Se busca el de mayor scrollHeight y se baja.
            page.evaluate(
                "() => {"
                "  const els = [...document.querySelectorAll('*')]"
                "    .filter(e => e.scrollHeight > e.clientHeight + 300);"
                "  els.sort((a, b) => b.scrollHeight - a.scrollHeight);"
                "  const el = els[0];"
                "  if (el) { el.scrollTop = el.scrollHeight; }"
                "  else { window.scrollTo(0, document.body.scrollHeight); }"
                "}"
            )
            page.wait_for_timeout(args.wait_ms)
            if len(codes) == before:
                stable += 1
            else:
                stable = 0
            if step % 10 == 0:
                print(f"paso {step}: {len(codes)} reels, stable={stable}")
            if last_page_info.get("has_next_page") is False and not stable:
                print("Última página alcanzada (has_next_page=false); paro.")
                break
            if stable >= args.stable_limit:
                print(f"Sin novedades durante {stable} pasos; paro.")
                break

        browser.close()

    save_codes(codes)
    with open(REPORT_PATH, "w", encoding="utf-8") as fh:
        fh.write("CAPTURA DE REELS DE INSTAGRAM\n")
        fh.write(f"Fecha: {datetime.now().isoformat(timespec='seconds')}\n")
        fh.write(f"Perfil: @{args.profile} ({args.user_id})\n")
        fh.write(f"Reels únicos: {len(codes)}\n")
        fh.write(f"Última página: {json.dumps(last_page_info, ensure_ascii=False)}\n")
        fh.write("Respuestas GraphQL:\n")
        for status, edges, new, more in responses[-30:]:
            fh.write(f"  {status} edges={edges} nuevos={new} has_next={more}\n")
    print(f"TOTAL: {len(codes)} reels")
    print(f"Lista: {URLS_PATH}")
    print(f"Informe: {REPORT_PATH}")
    return 0 if codes else 1


if __name__ == "__main__":
    sys.exit(main())
