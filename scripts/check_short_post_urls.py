#!/usr/bin/env python3
"""Validate generated short post URLs, canonical metadata, RSS, and redirects."""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path


if __package__:
    from .post_front_matter import parse_front_matter, legacy_aliases
else:
    from post_front_matter import parse_front_matter, legacy_aliases

ROOT = Path(__file__).resolve().parents[1]
POSTS_DIR = ROOT / "content" / "posts"
PUBLIC_DIR = ROOT / "public"


class CanonicalParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.canonical: str | None = None
        self.redirect: str | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if tag == "link" and values.get("rel") == "canonical":
            self.canonical = values.get("href")
        if tag == "meta" and (values.get("http-equiv") or "").lower() == "refresh":
            match = re.fullmatch(r"\s*0\s*;\s*url=(.*?)\s*", values.get("content") or "", re.I)
            if match:
                self.redirect = match.group(1).strip("\"'")


def main() -> int:
    if not PUBLIC_DIR.is_dir():
        print("Generated site is missing: run Hugo before this validator.")
        return 1

    issues: list[str] = []
    slugs: set[str] = set()
    checked = 0

    sources = list(sorted(POSTS_DIR.glob("*.md")))
    for sub in sorted(POSTS_DIR.iterdir()):
        if sub.is_dir() and re.fullmatch(r"\d{4}-\d{2}-\d{2}", sub.name):
            bundle_index = sub / "index.md"
            if bundle_index.is_file():
                sources.append(bundle_index)

    for source in sources:
        text = source.read_text(encoding="utf-8")
        try:
            fields = parse_front_matter(text)
        except ValueError as error:
            issues.append(f"{source.relative_to(ROOT)}: {error}")
            continue
        if fields.get("draft") is True:
            continue
        slug = str(fields.get("slug", ""))
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) or len(slug) > 32:
            issues.append(f"{source.relative_to(ROOT)}: missing valid short slug")
            continue

        if slug in slugs:
            issues.append(f"{source.relative_to(ROOT)}: duplicate slug {slug!r}")
            continue
        slugs.add(slug)
        checked += 1

        aliases = legacy_aliases(fields)
        if source.name != "index.md" and not aliases:
            issues.append(f"{source.relative_to(ROOT)}: missing valid legacy /posts/.../ alias")

        output = PUBLIC_DIR / "p" / slug / "index.html"
        if not output.is_file():
            issues.append(f"{source.relative_to(ROOT)}: missing generated /p/{slug}/ page")
            continue

        html = output.read_text(encoding="utf-8")
        canonical = f'https://mantou-blog.pages.dev/p/{slug}/'
        parser = CanonicalParser()
        parser.feed(html)
        if parser.canonical != canonical:
            issues.append(f"{output.relative_to(ROOT)}: incorrect canonical URL")

        for alias in aliases:
            redirect = PUBLIC_DIR / alias.strip("/") / "index.html"
            if not redirect.is_file():
                issues.append(f"{source.relative_to(ROOT)}: legacy alias {alias!r} did not generate a redirect page")
                continue
            redirect_parser = CanonicalParser()
            redirect_parser.feed(redirect.read_text(encoding="utf-8"))
            if redirect_parser.canonical != canonical:
                issues.append(f"{redirect.relative_to(ROOT)}: legacy redirect canonical must point to {canonical}")
            if redirect_parser.redirect != canonical:
                issues.append(f"{redirect.relative_to(ROOT)}: legacy redirect refresh must point to {canonical}")

    feed_path = PUBLIC_DIR / "index.xml"
    if not feed_path.is_file():
        issues.append("public/index.xml: RSS feed is missing")
    else:
        feed = feed_path.read_text(encoding="utf-8")
        post_links = re.findall(r"<link>(https://mantou-blog\.pages\.dev/[^<]+)</link>", feed)
        long_links = [link for link in post_links if "/posts/" in link]
        if long_links:
            issues.append(f"public/index.xml: contains {len(long_links)} legacy post links")

    if issues:
        print("Short post URL validation failed:\n")
        for issue in issues:
            print(f"- {issue}")
        return 1

    print(f"Short post URL validation passed: checked {checked} posts and RSS output.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
