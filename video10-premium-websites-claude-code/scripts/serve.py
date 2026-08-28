"""
Simple local dev server for previewing the premium website.

Usage:
    python serve.py [port]
    python serve.py 3000
"""

import http.server
import socketserver
import sys
import os
from pathlib import Path


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
    site_dir = Path(__file__).parent.parent / "site"

    if not site_dir.exists():
        print(f"[ERROR] Site directory not found: {site_dir}")
        sys.exit(1)

    os.chdir(site_dir)

    handler = http.server.SimpleHTTPRequestHandler
    handler.extensions_map.update({
        ".js": "application/javascript",
        ".css": "text/css",
        ".html": "text/html",
        ".json": "application/json",
        ".webp": "image/webp",
        ".mp4": "video/mp4",
        ".webm": "video/webm",
    })

    with socketserver.TCPServer(("", port), handler) as httpd:
        print(f"\n  Premium Website Dev Server")
        print(f"  Serving: {site_dir}")
        print(f"  URL:     http://localhost:{port}")
        print(f"\n  Press Ctrl+C to stop.\n")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n  Server stopped.")


if __name__ == "__main__":
    main()
