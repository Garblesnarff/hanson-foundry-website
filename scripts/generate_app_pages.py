#!/usr/bin/env python3
"""Generate Hanson Foundry app marketing pages from ASO JSON metadata."""

from __future__ import annotations

import html
import json
from pathlib import Path
from urllib.parse import urlparse

ASO_DIR = Path.home() / "Projects" / "foundry" / "_aso"
WEBSITE_DIR = Path.home() / "Projects" / "foundry" / "website"
APPS_DIR = WEBSITE_DIR / "apps"

PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang=\"en\">
<head>
  <meta charset=\"UTF-8\">
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">
  <title>{title}</title>
  <meta name=\"description\" content=\"{meta_description}\">
  <meta name=\"keywords\" content=\"{keywords}\">
  <meta property=\"og:title\" content=\"{title}\">
  <meta property=\"og:description\" content=\"{meta_description}\">
  <meta property=\"og:type\" content=\"product\">
  <meta property=\"og:url\" content=\"{marketing_url}\">
  <link rel=\"canonical\" href=\"{marketing_url}\">
  <style>
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
    :root {{
      --bg: #0f1720; --surface: #17212e; --border: #253042;
      --accent: #1d9bf0; --accent2: #62c8ff;
      --text: #e8f0fb; --muted: #9db0c8; --green: #4ade80;
    }}
    body {{ background: radial-gradient(circle at top right, #13263b 0%, var(--bg) 45%); color: var(--text); font-family: -apple-system, BlinkMacSystemFont, \"SF Pro Display\", \"Segoe UI\", sans-serif; line-height: 1.65; }}
    nav {{ display: flex; align-items: center; justify-content: space-between; padding: 1rem 2rem; border-bottom: 1px solid var(--border); }}
    .nav-brand {{ font-size: 1.1rem; font-weight: 700; color: var(--text); text-decoration: none; }}
    .nav-links {{ display: flex; gap: 2rem; list-style: none; }}
    .nav-links a {{ color: var(--muted); text-decoration: none; font-size: 0.9rem; }}
    .nav-links a:hover {{ color: var(--text); }}
    main {{ max-width: 980px; margin: 0 auto; padding: 3rem 1.5rem 4rem; }}
    .hero {{ display: grid; gap: 1.2rem; margin-bottom: 2.25rem; }}
    .pill {{ display: inline-flex; align-items: center; gap: 0.5rem; font-size: 0.78rem; letter-spacing: 0.07em; text-transform: uppercase; color: var(--accent2); }}
    h1 {{ font-size: clamp(2rem, 4vw, 3rem); letter-spacing: -0.04em; line-height: 1.1; }}
    .subtitle {{ color: var(--muted); font-size: 1.05rem; max-width: 70ch; }}
    .price-line {{ display: flex; flex-wrap: wrap; align-items: center; gap: 1rem; }}
    .price {{ font-size: 1.9rem; font-weight: 800; color: var(--green); letter-spacing: -0.03em; }}
    .badge {{ border: 1px solid var(--border); background: rgba(255,255,255,0.02); border-radius: 999px; padding: 0.25rem 0.7rem; color: var(--muted); font-size: 0.78rem; }}
    .cta-group {{ display: flex; flex-wrap: wrap; gap: 0.8rem; margin-top: 0.4rem; }}
    .btn {{ text-decoration: none; border-radius: 10px; padding: 0.72rem 1.15rem; font-size: 0.9rem; font-weight: 700; display: inline-flex; align-items: center; justify-content: center; }}
    .btn-primary {{ background: var(--accent); color: #fff; }}
    .btn-secondary {{ border: 1px solid var(--border); color: var(--text); }}
    .card {{ background: rgba(255,255,255,0.02); border: 1px solid var(--border); border-radius: 16px; padding: 1.25rem; margin-bottom: 1rem; }}
    .card h2 {{ font-size: 1.2rem; letter-spacing: -0.02em; margin-bottom: 0.8rem; }}
    .card h3 {{ font-size: 0.95rem; margin: 1rem 0 0.4rem; color: var(--accent2); }}
    .card p {{ color: var(--muted); margin-bottom: 0.7rem; }}
    .card ul {{ color: var(--muted); padding-left: 1.2rem; margin: 0.5rem 0; }}
    .card li {{ margin-bottom: 0.35rem; }}
    .chips {{ display: flex; flex-wrap: wrap; gap: 0.4rem; margin-top: 0.8rem; }}
    .chip {{ border: 1px solid var(--border); border-radius: 999px; padding: 0.25rem 0.65rem; font-size: 0.75rem; color: var(--muted); }}
    footer {{ border-top: 1px solid var(--border); padding: 2rem 1.5rem; text-align: center; color: var(--muted); font-size: 0.85rem; }}
    footer a {{ color: var(--muted); text-decoration: none; }}
    .footer-links {{ display: flex; justify-content: center; gap: 1.5rem; flex-wrap: wrap; margin-bottom: 0.9rem; }}
  </style>
</head>
<body>

<nav>
  <a href=\"/\" class=\"nav-brand\">Hanson Foundry</a>
  <ul class=\"nav-links\">
    <li><a href=\"/apps/\">Apps</a></li>
    <li><a href=\"{support_path}\">Support</a></li>
    <li><a href=\"/privacy/\">Privacy</a></li>
  </ul>
</nav>

<main>
  <section class=\"hero\">
    <span class=\"pill\">{platform} · {category_primary} · {category_secondary}</span>
    <h1>{app_name}</h1>
    <p class=\"subtitle\">{description_short}</p>
    <div class=\"price-line\">
      <span class=\"price\">{pricing}</span>
      <span class=\"badge\">{content_rating}</span>
      <span class=\"badge\">{subtitle}</span>
    </div>
    <div class=\"cta-group\">
      <a class=\"btn btn-primary\" href=\"{app_store_search_url}\">View on App Store</a>
      <a class=\"btn btn-secondary\" href=\"{support_url}\">Get Support</a>
    </div>
  </section>

  <section class=\"card\">
    <h2>Overview</h2>
    {description_long_html}
  </section>

  <section class=\"card\">
    <h2>App Store Metadata</h2>
    <p><strong>Bundle ID suffix:</strong> {bundle_id_suffix}</p>
    <p><strong>Pricing:</strong> {pricing}</p>
    <p><strong>In-App Purchases:</strong> {iap_description}</p>
    <p><strong>Support:</strong> <a href=\"{support_url}\">{support_url}</a></p>
    <p><strong>Privacy Policy:</strong> <a href=\"{privacy_policy_url}\">{privacy_policy_url}</a></p>
    <p><strong>What’s New:</strong> {what_is_new}</p>
  </section>

  <section class=\"card\">
    <h2>Screenshot Guidance</h2>
    <ul>
      {screenshots_html}
    </ul>
  </section>

  <section class=\"card\">
    <h2>Keywords</h2>
    <div class=\"chips\">{keyword_chips_html}</div>
  </section>
</main>

<footer>
  <div class=\"footer-links\">
    <a href=\"/\">Home</a>
    <a href=\"/apps/\">All Apps</a>
    <a href=\"{support_path}\">Support</a>
    <a href=\"/privacy/\">Privacy Policy</a>
    <a href=\"mailto:support@hanson-foundry.com\">Contact</a>
  </div>
  <p>&copy; 2026 Hanson Foundry. All rights reserved.</p>
</footer>

</body>
</html>
"""

APPS_INDEX_TEMPLATE = """<!DOCTYPE html>
<html lang=\"en\">
<head>
  <meta charset=\"UTF-8\">
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">
  <title>App Marketing Pages — Hanson Foundry</title>
  <meta name=\"description\" content=\"Browse all Hanson Foundry app marketing pages.\">
  <link rel=\"canonical\" href=\"https://hanson-foundry.com/apps/\">
  <style>
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
    :root {{ --bg: #0f1720; --surface: #17212e; --border: #253042; --text: #e8f0fb; --muted: #9db0c8; --accent: #1d9bf0; }}
    body {{ background: var(--bg); color: var(--text); font-family: -apple-system, BlinkMacSystemFont, \"SF Pro Display\", \"Segoe UI\", sans-serif; line-height: 1.6; }}
    main {{ max-width: 980px; margin: 0 auto; padding: 3rem 1.5rem 4rem; }}
    h1 {{ font-size: 2rem; margin-bottom: 0.6rem; letter-spacing: -0.03em; }}
    p {{ color: var(--muted); margin-bottom: 2rem; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 0.9rem; }}
    .card {{ border: 1px solid var(--border); background: var(--surface); border-radius: 12px; padding: 1rem; text-decoration: none; color: var(--text); }}
    .card:hover {{ border-color: var(--accent); }}
    .name {{ font-weight: 700; margin-bottom: 0.35rem; }}
    .meta {{ color: var(--muted); font-size: 0.85rem; }}
  </style>
</head>
<body>
<main>
  <h1>Hanson Foundry Apps</h1>
  <p>Marketing pages for all published and in-progress Foundry apps.</p>
  <div class=\"grid\">{cards_html}</div>
</main>
</body>
</html>
"""


def clean_text(value: str | None, fallback: str = "") -> str:
    if value is None:
        return fallback
    return html.escape(str(value).strip())


def format_long_description(raw: str) -> str:
    lines = raw.splitlines()
    chunks: list[str] = []
    in_list = False

    for line in lines:
        stripped = line.strip()
        if not stripped:
            if in_list:
                chunks.append("</ul>")
                in_list = False
            continue
        if stripped.startswith("**") and stripped.endswith("**") and len(stripped) > 4:
            if in_list:
                chunks.append("</ul>")
                in_list = False
            heading = clean_text(stripped.strip("*"))
            chunks.append(f"<h3>{heading}</h3>")
        elif stripped.startswith("•"):
            if not in_list:
                chunks.append("<ul>")
                in_list = True
            item = clean_text(stripped.lstrip("•").strip())
            chunks.append(f"<li>{item}</li>")
        else:
            if in_list:
                chunks.append("</ul>")
                in_list = False
            chunks.append(f"<p>{clean_text(stripped)}</p>")

    if in_list:
        chunks.append("</ul>")
    return "\n    ".join(chunks)


def slug_from_marketing_url(url: str) -> str:
    parsed = urlparse(url)
    path = parsed.path.rstrip("/")
    parts = [p for p in path.split("/") if p]
    if len(parts) < 2 or parts[0] != "apps":
        raise ValueError(f"Unexpected marketing_url path: {url}")
    return parts[1]


def make_keyword_chips(keywords: str) -> str:
    items = [k.strip() for k in keywords.split(",") if k.strip()]
    return "".join(f"<span class=\"chip\">{clean_text(item)}</span>" for item in items)


def main() -> None:
    APPS_DIR.mkdir(parents=True, exist_ok=True)

    pages: list[dict[str, str]] = []
    for json_path in sorted(ASO_DIR.glob("foundry-*.json")):
        data = json.loads(json_path.read_text(encoding="utf-8"))
        marketing_url = data.get("marketing_url")
        if not marketing_url:
            continue

        slug = slug_from_marketing_url(marketing_url)
        out_dir = APPS_DIR / slug
        out_dir.mkdir(parents=True, exist_ok=True)

        app_name = clean_text(data.get("app_name"), "Foundry App")
        subtitle = clean_text(data.get("subtitle"), "")
        platform = clean_text(data.get("platform"), "macOS")
        category_primary = clean_text(data.get("category_primary"), "Utilities")
        category_secondary = clean_text(data.get("category_secondary"), "Productivity")
        description_short = clean_text(data.get("description_short"), "")
        description_long = data.get("description_long") or ""
        pricing = clean_text(data.get("pricing"), "See App Store")
        content_rating = clean_text(data.get("content_rating"), "4+")
        bundle_id_suffix = clean_text(data.get("bundle_id_suffix"), slug)
        support_url = clean_text(data.get("support_url"), "https://hanson-foundry.com/support")
        privacy_policy_url = clean_text(data.get("privacy_policy_url"), "https://hanson-foundry.com/privacy")
        what_is_new = clean_text(data.get("what_is_new"), "Initial release")
        keywords = clean_text(data.get("keywords"), "")
        iap_description = clean_text(data.get("iap_description"), "None")

        title = clean_text(f"{data.get('app_name', 'Foundry App')} — {data.get('subtitle', 'Hanson Foundry')}")
        meta_description = description_short or clean_text(
            f"{data.get('app_name', 'Foundry App')} by Hanson Foundry."
        )

        screenshots = data.get("screenshots_requirements") or []
        screenshots_html = "\n      ".join(
            f"<li>{clean_text(item)}</li>" for item in screenshots
        ) or "<li>Screenshots coming soon.</li>"

        description_long_html = format_long_description(description_long)
        keyword_chips_html = make_keyword_chips(data.get("keywords") or "")
        app_store_search_url = clean_text(
            f"https://apps.apple.com/us/search?term={data.get('app_name', 'Hanson Foundry').replace(' ', '+')}"
        )

        support_path = "/support/"
        parsed_support = urlparse(data.get("support_url") or "")
        if parsed_support.path:
            support_path = clean_text(parsed_support.path if parsed_support.path.endswith("/") else f"{parsed_support.path}/")

        page = PAGE_TEMPLATE.format(
            title=title,
            meta_description=meta_description,
            keywords=keywords,
            marketing_url=clean_text(marketing_url),
            app_name=app_name,
            subtitle=subtitle,
            platform=platform,
            category_primary=category_primary,
            category_secondary=category_secondary,
            description_short=description_short,
            pricing=pricing,
            content_rating=content_rating,
            bundle_id_suffix=bundle_id_suffix,
            iap_description=iap_description,
            support_url=support_url,
            support_path=support_path,
            privacy_policy_url=privacy_policy_url,
            what_is_new=what_is_new,
            screenshots_html=screenshots_html,
            keyword_chips_html=keyword_chips_html,
            description_long_html=description_long_html,
            app_store_search_url=app_store_search_url,
        )

        (out_dir / "index.html").write_text(page, encoding="utf-8")
        pages.append(
            {
                "slug": slug,
                "app_name": app_name,
                "platform": platform,
                "category_primary": category_primary,
                "pricing": pricing,
            }
        )

    cards_html = "\n    ".join(
        (
            f"<a class=\"card\" href=\"/apps/{page['slug']}/\">"
            f"<div class=\"name\">{page['app_name']}</div>"
            f"<div class=\"meta\">{page['platform']} · {page['category_primary']} · {page['pricing']}</div>"
            "</a>"
        )
        for page in pages
    )
    (APPS_DIR / "index.html").write_text(APPS_INDEX_TEMPLATE.format(cards_html=cards_html), encoding="utf-8")

    print(f"Generated {len(pages)} app pages under {APPS_DIR}")


if __name__ == "__main__":
    main()
