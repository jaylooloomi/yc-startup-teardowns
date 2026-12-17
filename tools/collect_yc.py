#!/usr/bin/env python3
"""Collect one public YC company profile as raw source metadata, never a teardown."""
import argparse
import hashlib
import json
import re
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from typing import Protocol
from urllib.error import URLError
from urllib.parse import urljoin, urlsplit
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

HOST = "www.ycombinator.com"
MAX_BYTES = 2_000_000
SLUG = re.compile(r"[a-z0-9][a-z0-9-]{0,99}")


def company_url(slug):
    if not SLUG.fullmatch(slug):
        raise ValueError("Company slug must be 1–100 lowercase ASCII letters, digits or hyphens.")
    return f"https://{HOST}/companies/{slug}"


def check_url(url):
    parts = urlsplit(url)
    if (parts.scheme != "https" or parts.netloc != HOST or parts.query or parts.fragment
            or not re.fullmatch(r"/companies/[a-z0-9][a-z0-9-]{0,99}/?", parts.path)):
        raise ValueError("Refusing redirect outside official HTTPS YC company profiles.")
    return url


class SameCompanyHost(HTTPRedirectHandler):
    max_redirections = 3

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        check_url(urljoin(req.full_url, newurl))
        return super().redirect_request(req, fp, code, msg, headers, newurl)


@dataclass(frozen=True)
class SourceResponse:
    url: str
    content_type: str
    body: bytes
    transport: str
    charset: str = "utf-8"


class SourceAdapter(Protocol):
    def fetch(self, slug: str) -> SourceResponse: ...


class OfficialYC:
    def fetch(self, slug):
        url = company_url(slug)
        opener = build_opener(ProxyHandler({}), SameCompanyHost())
        request = Request(url, headers={
            "Accept": "text/html",
            "User-Agent": "YC-Startup-Teardowns/1.0 (public company profile reader)",
        })
        with opener.open(request, timeout=15) as response:
            final_url = check_url(response.geturl())
            content_type = response.headers.get_content_type()
            if response.status != 200 or content_type != "text/html":
                raise ValueError("Expected a successful HTML company profile.")
            if response.headers.get("Content-Encoding", "identity").lower() != "identity":
                raise ValueError("Unexpected transfer content encoding.")
            body = response.read(MAX_BYTES + 1)
            charset = response.headers.get_content_charset() or "utf-8"
        return SourceResponse(final_url, content_type, body, "live", charset)


@dataclass(frozen=True)
class OfflineFixture:
    path: Path

    def fetch(self, slug):
        with self.path.open("rb") as handle:
            body = handle.read(MAX_BYTES + 1)
        return SourceResponse(company_url(slug), "text/html", body, "fixture")


class PageMetadata(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.data = {}
        self.in_head = False
        self.in_title = False
        self.title = []

    def handle_starttag(self, tag, attrs):
        if tag == "head":
            self.in_head = True
        if not self.in_head:
            return
        attrs = dict(attrs)
        if tag == "title":
            self.in_title = True
        elif tag == "meta":
            key = attrs.get("property") or attrs.get("name")
            value = attrs.get("content")
            if key in {"description", "og:title", "og:description"} and value:
                self.data.setdefault(key, value[:2000])

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif tag == "head":
            self.in_head = self.in_title = False

    def handle_data(self, data):
        if self.in_title and sum(map(len, self.title)) < 2000:
            self.title.append(data[:2000])


def collect(slug, adapter: SourceAdapter):
    requested = company_url(slug)
    response = adapter.fetch(slug)
    check_url(response.url)
    if not response.body or len(response.body) > MAX_BYTES:
        raise ValueError("Empty or oversized HTML response.")
    parser = PageMetadata()
    parser.feed(response.body.decode(response.charset, "replace"))
    parser.close()
    title = "".join(parser.title).strip()[:2000]
    if not title and not parser.data:
        raise ValueError("No profile metadata found.")
    return {
        "schema_version": 1,
        "kind": "raw-source-metadata",
        "adapter": "yc-official-company",
        "transport": response.transport,
        "company_slug": slug,
        "requested_url": requested,
        "source_url": response.url,
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "content_type": response.content_type,
        "html_bytes": len(response.body),
        "html_sha256": hashlib.sha256(response.body).hexdigest(),
        "page_metadata": {"title": title, **parser.data},
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--live", action="store_true", help="Explicitly make one public YC HTTPS fetch.")
    mode.add_argument("--fixture", type=Path, help="Read a local HTML fixture; no network.")
    parser.add_argument("--output", type=Path, help="New JSON file only; default stdout.")
    args = parser.parse_args(argv)
    try:
        if args.output and args.output.suffix.lower() != ".json":
            raise ValueError("--output must name a new .json file.")
        adapter = OfficialYC() if args.live else OfflineFixture(args.fixture)
        output = json.dumps(collect(args.slug, adapter), ensure_ascii=True, indent=2) + "\n"
        if args.output:
            with args.output.open("x", encoding="utf-8") as handle:
                handle.write(output)
        else:
            sys.stdout.write(output)
        return 0
    except (OSError, ValueError, LookupError, URLError) as exc:
        parser.exit(1, f"collect_yc: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
