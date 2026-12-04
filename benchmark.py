#!/usr/bin/env python3
"""
Joomla 6 & 5 E-Commerce Storefront Lightweight Audit Script (Zero Dependencies)

Measures objective storefront signals on any live Joomla e-commerce URL:
- HTTP status & HTML TTFB / download time (ms)
- Uncompressed HTML payload size (KB)
- Whether jQuery is loaded in <script> tags
- External stylesheet (<link rel="stylesheet">) and script (<script src=...>) counts
- Schema.org JSON-LD types detected (Product, Offer, FAQPage, Organization, etc.)
- /llms.txt presence for AI Search / GEO discovery

Usage:
    python benchmark.py https://j6-demo.flexext.dev/
    python benchmark.py https://site-a.example/ https://site-b.example/
"""

from __future__ import annotations

import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser


class StorefrontParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.scripts: list[str] = []
        self.stylesheets: list[str] = []
        self.jsonld_blocks: list[str] = []
        self._in_jsonld = False
        self._jsonld_buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        t = tag.lower()
        if t == "script":
            src = attr_map.get("src", "").strip()
            if src:
                self.scripts.append(src)
            if attr_map.get("type", "").lower() == "application/ld+json":
                self._in_jsonld = True
                self._jsonld_buf = []
        elif t == "link":
            rel = attr_map.get("rel", "").lower()
            href = attr_map.get("href", "").strip()
            if "stylesheet" in rel and href:
                self.stylesheets.append(href)

    def handle_data(self, data: str) -> None:
        if self._in_jsonld:
            self._jsonld_buf.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "script" and self._in_jsonld:
            self.jsonld_blocks.append("".join(self._jsonld_buf).strip())
            self._in_jsonld = False
            self._jsonld_buf = []


def collect_schema_types(obj, out: set[str]) -> None:
    if isinstance(obj, dict):
        t = obj.get("@type")
        if isinstance(t, str):
            out.add(t)
        elif isinstance(t, list):
            for item in t:
                if isinstance(item, str):
                    out.add(item)
        for v in obj.values():
            collect_schema_types(v, out)
    elif isinstance(obj, list):
        for item in obj:
            collect_schema_types(item, out)


def check_llms_txt(url: str) -> bool:
    parsed = urllib.parse.urlparse(url)
    llms_url = f"{parsed.scheme}://{parsed.netloc}/llms.txt"
    req = urllib.request.Request(llms_url, headers={"User-Agent": "Joomla6-Ecommerce-Benchmark/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            body = r.read(2048).decode("utf-8", errors="ignore")
            return r.status == 200 and len(body.strip()) > 20 and "<html" not in body.lower()[:200]
    except Exception:
        return False


def audit_url(url: str) -> dict:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; Joomla6-Ecommerce-Benchmark/1.0)",
            "Accept": "text/html,application/xhtml+xml",
        },
    )
    t0 = time.perf_counter()
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw = resp.read()
        elapsed_ms = round((time.perf_counter() - t0) * 1000, 1)
        status = resp.status
        final_url = resp.geturl()

    html = raw.decode("utf-8", errors="replace")
    parser = StorefrontParser()
    parser.feed(html)

    jquery_scripts = [s for s in parser.scripts if re.search(r"jquery", s, re.IGNORECASE)]
    schema_types: set[str] = set()
    for block in parser.jsonld_blocks:
        try:
            data = json.loads(block)
            collect_schema_types(data, schema_types)
        except Exception:
            continue

    return {
        "url": final_url,
        "http_status": status,
        "html_load_ms": elapsed_ms,
        "html_kb": round(len(raw) / 1024, 1),
        "external_css_count": len(parser.stylesheets),
        "external_js_count": len(parser.scripts),
        "jquery_loaded": len(jquery_scripts) > 0,
        "jquery_scripts": jquery_scripts,
        "schema_types": sorted(schema_types),
        "has_llms_txt": check_llms_txt(final_url),
    }


def main(argv: list[str]) -> int:
    urls = argv[1:] or ["https://j6-demo.flexext.dev/"]
    results = []
    for u in urls:
        try:
            results.append(audit_url(u))
        except Exception as exc:
            results.append({"url": u, "error": str(exc)})

    print(json.dumps(results, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
