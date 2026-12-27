#!/usr/bin/env python3
"""Check the generated portfolio paths and critical visitor journeys."""

from __future__ import annotations

import sys
from pathlib import Path

try:
    from scripts.validate_admin_config import parse_front_matter
except ModuleNotFoundError:
    from validate_admin_config import parse_front_matter

ROOT = Path(__file__).resolve().parents[1]
PUBLIC_DIR = ROOT / "public"
EXPECTED_FILES = {
    "homepage": PUBLIC_DIR / "index.html",
    "works index": PUBLIC_DIR / "works" / "index.html",
    "PWA work": PUBLIC_DIR / "works" / "mantou-checklist-pwa" / "index.html",
    "RSS feed": PUBLIC_DIR / "index.xml",
    "about and collaboration": PUBLIC_DIR / "about" / "index.html",
}


def require_text(label: str, text: str, fragments: tuple[str, ...], issues: list[str]) -> None:
    for fragment in fragments:
        if fragment not in text:
            issues.append(f"{label}: missing {fragment!r}")


def require_href(label: str, text: str, path: str, issues: list[str]) -> None:
    candidates = (f'href="{path}"', f"href='{path}'", f"href={path}")
    if not any(candidate in text for candidate in candidates):
        issues.append(f"{label}: missing link to {path!r}")


def forbid_text(label: str, text: str, fragments: tuple[str, ...], issues: list[str]) -> None:
    for fragment in fragments:
        if fragment in text:
            issues.append(f"{label}: unexpected {fragment!r}")


def main() -> int:
    issues: list[str] = []
    pages: dict[str, str] = {}
    for label, path in EXPECTED_FILES.items():
        if not path.is_file():
            issues.append(f"{label}: generated file is missing ({path.relative_to(ROOT)})")
            continue
        pages[label] = path.read_text(encoding="utf-8")

    if "homepage" in pages:
        require_text(
            "homepage",
            pages["homepage"],
            (
                'data-portfolio-home',
                'editorial-home__intro',
                'data-home-latest',
                'data-home-selected',
                'data-home-featured-work',
                'data-analytics-loader',
                'location.hostname',
                'blog.bymantou.com',
            ),
            issues,
        )
        forbid_text(
            "homepage",
            pages["homepage"],
            ('data-proof-strip', '5 / 5</strong>', '次失败被完整保留'),
            issues,
        )
        require_href("homepage", pages["homepage"], "/works/", issues)
        require_href("homepage", pages["homepage"], "/works/body-sculpting/", issues)
        require_href("homepage", pages["homepage"], "/works/mantou-checklist-pwa/", issues)
        require_href("homepage", pages["homepage"], "/works/codex-agents/", issues)
        require_href("homepage", pages["homepage"], "/posts/", issues)
        require_href("homepage", pages["homepage"], "/about/", issues)
        require_href("homepage", pages["homepage"], "/now/", issues)
    if "works index" in pages:
        require_text(
            "works index",
            pages["works index"],
            ('data-works-index', 'body-sculpting', 'mantou-checklist-pwa', 'codex-agents', '实验已结束', '短提示词和完整角色都得了 19/24 分', '约 4 倍的输入量', '已上线 · 可离线记录'),
            issues,
        )
    if "PWA work" in pages:
        require_text(
            "PWA work",
            pages["PWA work"],
            (
                'data-work-detail',
                'data-case-map',
                'data-verification-matrix',
                'work-detail__toc',
                'https://dca.bymantou.com/editor',
                'https://github.com/Maoxin1/mantou-checklist',
            ),
            issues,
        )
        require_text(
            "PWA work",
            pages["PWA work"],
            ('class=follow-card', 'href=/follow/'),
            issues,
        )
    preview_image = parse_front_matter(ROOT / "content/works/mantou-checklist-pwa.md").get("preview_image")
    if not isinstance(preview_image, str) or not preview_image.startswith("/images/"):
        issues.append("PWA work: preview_image must point to a local image")
    else:
        if not (PUBLIC_DIR / preview_image.lstrip("/")).is_file():
            issues.append(f"PWA work: preview image is missing from the build ({preview_image})")
        if "PWA work" in pages:
            require_text("PWA work", pages["PWA work"], (preview_image,), issues)
    if "RSS feed" in pages:
        require_text(
            "RSS feed",
            pages["RSS feed"],
            (
                "每天三件事：可离线使用的行动记录工具",
                "https://blog.bymantou.com/works/mantou-checklist-pwa/",
            ),
            issues,
        )
    if "about and collaboration" in pages:
        require_text(
            "about and collaboration",
            pages["about and collaboration"],
            ('data-about-collaboration', '工作原则', '目前可以交流的具体范围', '邮件说明你的问题'),
            issues,
        )

    if issues:
        print("Portfolio output validation failed:\n")
        for issue in issues:
            print(f"- {issue}")
        return 1

    print("Portfolio output validation passed: the complete visitor journey is connected.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
