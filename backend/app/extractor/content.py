"""
app/extractor/content.py

Extract meaningful structured content, images, tables, documents,
metadata, and contact details from HTML pages.
"""

from __future__ import annotations

import re
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup, Tag


REMOVE_TAGS = [
    "script",
    "style",
    "noscript",
    "svg",
    "canvas",
]

MAIN_SELECTORS = [
    "main",
    "article",
    '[role="main"]',
    ".content",
    "#content",
    ".main-content",
    "#main-content",
]

DOC_EXTENSIONS = (
    ".pdf",
    ".doc",
    ".docx",
    ".xls",
    ".xlsx",
    ".ppt",
    ".pptx",
)

IMAGE_EXTENSIONS = (
    ".jpg",
    ".jpeg",
    ".png",
    ".gif",
    ".webp",
    ".bmp",
    ".ico",
    ".avif",
)

EMAIL_REGEX = re.compile(r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}")
PHONE_REGEX = re.compile(r"(?:\+?\d[\d\s\-()]{7,16}\d)")
BG_IMAGE_REGEX = re.compile(r"url\(\s*['\"]?([^'\")]+)['\"]?\s*\)", re.IGNORECASE)


def _clean_text(text: str) -> str:
    lines = []
    for line in text.splitlines():
        line = re.sub(r"\s+", " ", line).strip()
        if line:
            lines.append(line)
    return "\n\n".join(lines)


def _extract_headings(soup: BeautifulSoup) -> list[dict]:
    headings = []
    for tag in soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"]):
        text = _clean_text(tag.get_text(" ", strip=True))
        if text:
            headings.append(
                {
                    "level": tag.name.upper(),
                    "text": text,
                }
            )
    return headings


def _find_main_content(soup: BeautifulSoup) -> Tag | BeautifulSoup:
    body = soup.body if soup.body else soup
    body_text_len = len(body.get_text(" ", strip=True))

    for selector in MAIN_SELECTORS:
        node = soup.select_one(selector)
        if node:
            node_text_len = len(node.get_text(" ", strip=True))
            # Only use selector if it captures a substantial share of the body
            if body_text_len == 0 or node_text_len >= body_text_len * 0.35:
                return node

    return body


def _nearest_heading(node: Tag) -> str:
    prev = node.find_previous(["h1", "h2", "h3", "h4", "h5", "h6"])
    if prev:
        return _clean_text(prev.get_text(" ", strip=True))
    return ""


def _resolve_img_src(img: Tag, base_url: str) -> str:
    for attr in ("data-src", "data-lazy-src", "data-original", "data-url", "src"):
        val = img.get(attr)
        if val and not str(val).strip().startswith("data:"):
            return urljoin(base_url, str(val).strip())

    srcset = img.get("srcset") or img.get("data-srcset")
    if srcset:
        first_candidate = str(srcset).split(",")[0].strip().split(" ")[0]
        if first_candidate and not first_candidate.startswith("data:"):
            return urljoin(base_url, first_candidate)

    return ""


def _extract_images(soup: BeautifulSoup, base_url: str) -> list[dict]:
    images = []
    seen_urls: set[str] = set()

    def _add_image(
        raw_url: str,
        alt: str = "",
        title: str = "",
        caption: str = "",
        width: str = "",
        height: str = "",
        section: str = "",
    ) -> None:
        if not raw_url or raw_url.startswith("data:"):
            return
        full_url = urljoin(base_url, raw_url).replace("\\", "/")
        parsed = urlparse(full_url)
        if parsed.scheme not in ("http", "https"):
            return
        if full_url in seen_urls:
            return
        seen_urls.add(full_url)
        images.append(
            {
                "url": full_url,
                "alt": _clean_text(alt),
                "title": _clean_text(title),
                "caption": _clean_text(caption),
                "width": width,
                "height": height,
                "section": section,
            }
        )

    for img in soup.find_all("img"):
        src = _resolve_img_src(img, base_url)
        if not src:
            continue
        caption = ""
        figure = img.find_parent("figure")
        if figure:
            figcaption = figure.find("figcaption")
            if figcaption:
                caption = figcaption.get_text(" ", strip=True)

        _add_image(
            raw_url=src,
            alt=str(img.get("alt", "") or ""),
            title=str(img.get("title", "") or ""),
            caption=caption,
            width=str(img.get("width", "") or ""),
            height=str(img.get("height", "") or ""),
            section=_nearest_heading(img),
        )

    # Also check OpenGraph / Twitter meta images
    for meta_prop in ("og:image", "twitter:image"):
        meta = soup.find("meta", attrs={"property": meta_prop}) or soup.find(
            "meta", attrs={"name": meta_prop}
        )
        if meta and meta.get("content"):
            _add_image(raw_url=str(meta["content"]).strip(), title=meta_prop)

    # Also check inline background-image URLs (common in Elementor / WordPress banners)
    for node in soup.find_all(style=True):
        style = str(node.get("style", ""))
        for match in BG_IMAGE_REGEX.findall(style):
            if any(match.lower().split("?")[0].endswith(ext) for ext in IMAGE_EXTENSIONS):
                _add_image(
                    raw_url=match.strip(),
                    section=_nearest_heading(node),
                )

    return images


def _extract_tables(node: Tag | BeautifulSoup) -> list[dict]:
    tables = []
    for table in node.find_all("table"):
        caption_tag = table.find("caption")
        caption = _clean_text(caption_tag.get_text(" ", strip=True)) if caption_tag else ""

        headers: list[str] = []
        thead = table.find("thead")
        if thead:
            header_cells = thead.find_all(["th", "td"])
            headers = [_clean_text(c.get_text(" ", strip=True)) for c in header_cells]

        rows: list[list[str]] = []
        for tr in table.find_all("tr"):
            if thead and tr.find_parent("thead"):
                continue
            cells = tr.find_all(["th", "td"])
            row_values = [_clean_text(c.get_text(" ", strip=True)) for c in cells]
            if any(row_values):
                if not headers and all(c.name == "th" for c in cells):
                    headers = row_values
                else:
                    rows.append(row_values)

        if headers or rows:
            tables.append(
                {
                    "caption": caption,
                    "headers": headers,
                    "rows": rows,
                }
            )
    return tables


def _extract_links_and_documents(
    node: Tag | BeautifulSoup, base_url: str
) -> tuple[list[dict], list[dict]]:
    links = []
    documents = []
    seen_docs: set[str] = set()

    for a in node.find_all("a", href=True):
        href = str(a["href"]).strip()
        if not href or href.startswith(("javascript:", "#")):
            continue
        full_url = urljoin(base_url, href).replace("\\", "/")
        text = _clean_text(a.get_text(" ", strip=True))

        links.append(
            {
                "text": text,
                "url": full_url,
            }
        )

        path_lower = urlparse(full_url).path.lower()
        for ext in DOC_EXTENSIONS:
            if path_lower.endswith(ext):
                if full_url not in seen_docs:
                    seen_docs.add(full_url)
                    documents.append(
                        {
                            "text": text or path_lower.split("/")[-1],
                            "url": full_url,
                            "extension": ext,
                        }
                    )
                break

    return links, documents


def _extract_meta(soup: BeautifulSoup, base_url: str) -> dict:
    def _meta_content(name: str | None = None, prop: str | None = None) -> str:
        tag = None
        if name:
            tag = soup.find("meta", attrs={"name": name})
        if not tag and prop:
            tag = soup.find("meta", attrs={"property": prop})
        if tag and tag.get("content"):
            return _clean_text(str(tag["content"]))
        return ""

    canonical_tag = soup.find("link", attrs={"rel": "canonical"})
    canonical = (
        urljoin(base_url, str(canonical_tag["href"]))
        if canonical_tag and canonical_tag.get("href")
        else ""
    )

    return {
        "description": _meta_content(name="description"),
        "keywords": _meta_content(name="keywords"),
        "og_title": _meta_content(prop="og:title"),
        "og_description": _meta_content(prop="og:description"),
        "og_image": _meta_content(prop="og:image"),
        "canonical": canonical,
        "last_modified": (
            _meta_content(prop="article:modified_time")
            or _meta_content(name="last-modified")
        ),
    }


def _extract_contact_info(soup: BeautifulSoup, text: str) -> dict:
    emails = set(EMAIL_REGEX.findall(text))
    phones = set()
    social_links = set()

    social_domains = (
        "facebook.com",
        "instagram.com",
        "linkedin.com",
        "youtube.com",
        "youtu.be",
        "twitter.com",
        "x.com",
    )

    for a in soup.find_all("a", href=True):
        href = str(a["href"]).strip()
        lower = href.lower()
        if lower.startswith("mailto:"):
            email = href[7:].split("?")[0].strip()
            if email:
                emails.add(email)
        elif lower.startswith("tel:"):
            phone = href[4:].strip()
            if phone:
                phones.add(phone)
        elif any(dom in lower for dom in social_domains):
            social_links.add(href)

    for match in PHONE_REGEX.findall(text):
        digits = re.sub(r"\D", "", match)
        if 10 <= len(digits) <= 13:
            phones.add(match.strip())

    return {
        "emails": sorted(emails),
        "phones": sorted(phones)[:15],
        "social_links": sorted(social_links),
    }


def extract_content(html: str, url: str) -> dict:
    """
    Extract structured text, headings, images, tables, documents,
    metadata, links, and contact details from an HTML page.
    """
    soup = BeautifulSoup(html, "lxml")

    for tag in REMOVE_TAGS:
        for node in soup.find_all(tag):
            node.decompose()

    title = ""
    if soup.title:
        title = _clean_text(soup.title.get_text())

    meta = _extract_meta(soup, url)
    headings = _extract_headings(soup)
    images = _extract_images(soup, url)

    main = _find_main_content(soup)
    content = _clean_text(main.get_text("\n", strip=True))
    tables = _extract_tables(main)
    links, documents = _extract_links_and_documents(soup, url)
    contact_info = _extract_contact_info(soup, content)

    return {
        "url": url,
        "title": title,
        "headings": headings,
        "content": content,
        "images": images,
        "tables": tables,
        "documents": documents,
        "contact_info": contact_info,
        "meta": meta,
        "links": links,
    }