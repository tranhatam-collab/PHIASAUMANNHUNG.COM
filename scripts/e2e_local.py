#!/usr/bin/env python3
"""Local machine E2E: build dist, serve on loopback, probe release paths.

Does not touch Cloudflare, production, secrets, or deploy.
Exit 0 only when every probe passes.
"""
from __future__ import annotations

import argparse
import http.server
import socketserver
import sys
import tempfile
import threading
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.build import PUBLIC_FILES, build  # noqa: E402

REQUIRED_BODY = {
    "/": ("Phía Sau Màn Nhung", "https://www.phiasaumannhung.com/"),
    "/404.html": ("noindex", "Phía Sau Màn Nhung"),
    "/robots.txt": ("User-agent: *", "Sitemap: https://www.phiasaumannhung.com/sitemap.xml"),
    "/sitemap.xml": ("https://www.phiasaumannhung.com/",),
}


def fetch(url: str) -> tuple[int, bytes]:
    request = urllib.request.Request(url, method="GET")
    try:
        with urllib.request.urlopen(request, timeout=5) as response:
            return response.status, response.read()
    except urllib.error.HTTPError as error:
        return error.code, error.read()


def asset_path(name: str) -> str:
    if name == "index.html":
        return "/"
    return f"/{name}"


def run_probes(base: str) -> list[str]:
    failures: list[str] = []
    for name in PUBLIC_FILES:
        if name == "_headers":
            continue
        path = asset_path(name)
        status, body = fetch(base + path)
        if status != 200:
            failures.append(f"{path} expected 200 got {status}")
            continue
        expected_bits = REQUIRED_BODY.get(path)
        if expected_bits:
            text = body.decode("utf-8", errors="replace")
            for bit in expected_bits:
                if bit not in text:
                    failures.append(f"{path} missing {bit!r}")
    status, _ = fetch(base + "/no-such-page-lich30")
    if status != 404:
        failures.append(f"/no-such-page-lich30 expected 404 got {status}")
    return failures


def serve(directory: Path, port: int) -> socketserver.TCPServer:
    handler = type(
        "QuietHandler",
        (http.server.SimpleHTTPRequestHandler,),
        {
            "directory": str(directory),
            "log_message": lambda self, format, *args: None,
        },
    )
    server = socketserver.TCPServer(("127.0.0.1", port), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args(argv)
    with tempfile.TemporaryDirectory(prefix="psmn-e2e-") as directory:
        destination = Path(directory)
        build(destination)
        server = serve(destination, args.port)
        try:
            failures = run_probes(f"http://127.0.0.1:{args.port}")
        finally:
            server.shutdown()
            server.server_close()
    if failures:
        for item in failures:
            print(f"FAIL {item}", file=sys.stderr)
        print(f"{len(failures)} probe(s) failed", file=sys.stderr)
        return 1
    print(f"e2e:local OK ({len(PUBLIC_FILES) - 1} assets + homepage + 404 probe)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
