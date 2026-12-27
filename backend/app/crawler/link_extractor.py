from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse


def _normalize_domain(netloc: str) -> str:
    domain = netloc.lower().strip()
    if domain.startswith("www."):
        domain = domain[4:]
    return domain


def extract_links(html: str, base_url: str):
    """
    Extract all internal HTML page links from a webpage.
    """
    soup = BeautifulSoup(html, "html.parser")
    links = set()
    base_domain = _normalize_domain(urlparse(base_url).netloc)

    ignore_extensions = (
        ".pdf",
        ".jpg",
        ".jpeg",
        ".png",
        ".gif",
        ".svg",
        ".webp",
        ".bmp",
        ".ico",
        ".avif",
        ".zip",
        ".rar",
        ".doc",
        ".docx",
        ".xls",
        ".xlsx",
        ".ppt",
        ".pptx",
        ".mp4",
        ".mp3",
        ".avi",
        ".mov",
        ".exe",
    )

    for tag in soup.find_all("a", href=True):
        href = tag["href"].strip()
        if not href or href.startswith(("mailto:", "tel:", "javascript:", "#")):
            continue

        full_url = urljoin(base_url, href).replace("\\", "/")
        parsed = urlparse(full_url)

        if parsed.scheme not in ("http", "https"):
            continue

        if _normalize_domain(parsed.netloc) != base_domain:
            continue

        clean_url = parsed._replace(query="", fragment="").geturl()

        if clean_url.lower().endswith(ignore_extensions):
            continue

        clean_url = clean_url.rstrip("/")
        links.add(clean_url)

    return sorted(links)