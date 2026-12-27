"""
app/builder/site_builder.py

Complete college official website builder & extractor.
Crawls the entire official website, extracts full updated text, headings,
tables, contact info, metadata, documents, and images (with local downloads),
and builds structured JSON datasets + manifests.
"""

from __future__ import annotations

import json
import time
from collections import deque
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable
from urllib.parse import urlparse

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from app.builder.media_manager import MediaManager
from app.core.config import settings
from app.crawler.filters import has_ignored_extension, should_crawl
from app.crawler.link_extractor import extract_links
from app.extractor.cleaner import clean_text
from app.extractor.content import extract_content
from app.extractor.metadata import generate_metadata
from app.storage.json_writer import JSONWriter


def _normalize_domain(netloc: str) -> str:
    domain = netloc.lower().strip()
    if domain.startswith("www."):
        domain = domain[4:]
    return domain


def _canonical_url(url: str) -> str:
    parsed = urlparse(url.strip())
    scheme = parsed.scheme.lower() or "https"
    netloc = _normalize_domain(parsed.netloc)
    path = parsed.path.rstrip("/")
    return f"{scheme}://{netloc}{path}"


def _build_session() -> requests.Session:
    session = requests.Session()
    retries = Retry(
        total=3,
        backoff_factor=0.5,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"],
    )
    adapter = HTTPAdapter(max_retries=retries, pool_connections=10, pool_maxsize=10)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    session.headers.update(
        {
            "User-Agent": "NNRG-Campus-Navigator-Builder/2.0",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        }
    )
    return session


class CollegeSiteBuilder:
    """
    Full college website extractor and knowledge dataset builder.
    """

    def __init__(
        self,
        start_url: str | None = None,
        knowledge_dir: Path | None = None,
        images_dir: Path | None = None,
        pdfs_dir: Path | None = None,
        build_dir: Path | None = None,
        full_crawl: bool = True,
        download_images: bool = True,
        extract_pdfs: bool = False,
        max_pages: int = 0,
        delay_seconds: float = 0.25,
        clean: bool = True,
        progress_callback: Callable[[str], None] | None = None,
    ) -> None:
        base_data_dir = settings.DATA_DIRECTORY.parent
        self.start_url = (start_url or settings.WEBSITE_URL).rstrip("/")
        self.base_domain = _normalize_domain(urlparse(self.start_url).netloc)

        self.knowledge_dir = Path(knowledge_dir or settings.DATA_DIRECTORY)
        self.images_dir = Path(images_dir or (base_data_dir / "images"))
        self.pdfs_dir = Path(pdfs_dir or (base_data_dir / "pdfs"))
        self.build_dir = Path(build_dir or (base_data_dir / "site_build"))
        self.build_dir.mkdir(parents=True, exist_ok=True)

        self.full_crawl = full_crawl
        self.download_images = download_images
        self.extract_pdfs = extract_pdfs
        self.max_pages = max_pages
        self.delay_seconds = delay_seconds
        self.clean = clean
        self.log = progress_callback or print

        self.session = _build_session()
        self.media_manager = MediaManager(
            images_dir=self.images_dir,
            pdfs_dir=self.pdfs_dir,
            clean=clean,
        )

    def _should_visit(self, url: str) -> bool:
        if not url:
            return False
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https"):
            return False
        if _normalize_domain(parsed.netloc) != self.base_domain:
            return False
        if has_ignored_extension(url):
            return False
        if not self.full_crawl:
            return should_crawl(url)
        return True

    def _fetch_html(self, url: str) -> tuple[str, str]:
        resp = self.session.get(url, timeout=25)
        resp.raise_for_status()
        content_type = resp.headers.get("Content-Type", "").lower()
        if "text/html" not in content_type and "application/xhtml" not in content_type:
            raise ValueError(f"Non-HTML content-type: {content_type}")
        return resp.text, resp.url

    def build(self, reindex: bool = False) -> dict:
        """
        Run the complete website crawl, content & image extraction,
        manifest generation, and optional vector store re-indexing.
        """
        started_at = datetime.now(timezone.utc)
        self.log(f"Starting College Site Builder for {self.start_url}")
        self.log(
            f"Mode: {'FULL SITE' if self.full_crawl else 'FILTERED'} | "
            f"Download images: {self.download_images} | Extract PDFs: {self.extract_pdfs}"
        )

        queue = deque([self.start_url])
        queued_canonical = {_canonical_url(self.start_url)}
        visited_canonical: set[str] = set()

        extracted_pages: list[dict] = []
        failed_urls: list[dict] = []
        unique_images: dict[str, dict] = {}
        unique_docs: dict[str, dict] = {}

        while queue:
            if self.max_pages > 0 and len(extracted_pages) >= self.max_pages:
                self.log(f"Reached max_pages={self.max_pages}, stopping crawl.")
                break

            url = queue.popleft()
            canon = _canonical_url(url)
            if canon in visited_canonical:
                continue
            visited_canonical.add(canon)

            try:
                html, final_url = self._fetch_html(url)
                final_canon = _canonical_url(final_url)
                if final_canon != canon:
                    if final_canon in visited_canonical:
                        continue
                    visited_canonical.add(final_canon)

                page = extract_content(html, final_url)
                page["content"] = clean_text(page["content"])
                page["metadata"] = generate_metadata(page)

                # Aggregate unique images
                for img in page.get("images", []):
                    img_url = img["url"]
                    if img_url not in unique_images:
                        unique_images[img_url] = {
                            "url": img_url,
                            "alt": img.get("alt", ""),
                            "title": img.get("title", ""),
                            "caption": img.get("caption", ""),
                            "pages": [final_url],
                        }
                    else:
                        if final_url not in unique_images[img_url]["pages"]:
                            unique_images[img_url]["pages"].append(final_url)
                        if not unique_images[img_url]["alt"] and img.get("alt"):
                            unique_images[img_url]["alt"] = img["alt"]

                # Aggregate unique documents
                for doc in page.get("documents", []):
                    doc_url = doc["url"]
                    if doc_url not in unique_docs:
                        unique_docs[doc_url] = {
                            "url": doc_url,
                            "text": doc.get("text", ""),
                            "extension": doc.get("extension", ""),
                            "pages": [final_url],
                        }
                    else:
                        if final_url not in unique_docs[doc_url]["pages"]:
                            unique_docs[doc_url]["pages"].append(final_url)

                extracted_pages.append(page)
                self.log(
                    f"[{len(extracted_pages)}] {final_url} | "
                    f"words={page['metadata'].get('word_count', 0)} | "
                    f"images={len(page.get('images', []))} | "
                    f"docs={len(page.get('documents', []))}"
                )

                # Discover internal links
                for link in extract_links(html, final_url):
                    link_canon = _canonical_url(link)
                    if link_canon in visited_canonical or link_canon in queued_canonical:
                        continue
                    if self._should_visit(link):
                        queue.append(link)
                        queued_canonical.add(link_canon)

                if self.delay_seconds > 0:
                    time.sleep(self.delay_seconds)

            except Exception as exc:
                failed_urls.append({"url": url, "error": str(exc)})
                self.log(f"[ERROR] {url}: {exc}")

        # Download images
        if self.download_images and unique_images:
            self.log(f"Downloading {len(unique_images)} unique images...")
            self.media_manager.download_images(unique_images)
            for page in extracted_pages:
                for img in page.get("images", []):
                    record = unique_images.get(img["url"], {})
                    img["local_path"] = record.get("local_path")
                    img["download_status"] = record.get("download_status", "not_downloaded")

        # Download and extract PDFs
        if self.extract_pdfs and unique_docs:
            self.log(f"Downloading & extracting {len(unique_docs)} documents...")
            self.media_manager.download_documents(unique_docs)

        # Save clean updated knowledge JSONs
        writer = JSONWriter(output_dir=self.knowledge_dir, clean=self.clean)
        pages_index = []
        categories: dict[str, int] = {}
        departments: dict[str, int] = {}

        for page in extracted_pages:
            saved_path = writer.save(page)
            meta = page.get("metadata", {})
            cat = meta.get("category", "General")
            dept = meta.get("department", "General")
            categories[cat] = categories.get(cat, 0) + 1
            departments[dept] = departments.get(dept, 0) + 1

            pages_index.append(
                {
                    "id": writer.counter - 1,
                    "file": saved_path.name,
                    "url": page["url"],
                    "title": page["title"],
                    "category": cat,
                    "department": dept,
                    "word_count": meta.get("word_count", 0),
                    "image_count": len(page.get("images", [])),
                    "table_count": len(page.get("tables", [])),
                    "document_count": len(page.get("documents", [])),
                }
            )

        downloaded_images_count = sum(
            1 for img in unique_images.values() if img.get("download_status") == "downloaded"
        )
        finished_at = datetime.now(timezone.utc)

        summary = {
            "start_url": self.start_url,
            "full_crawl": self.full_crawl,
            "started_at": started_at.isoformat(),
            "finished_at": finished_at.isoformat(),
            "duration_seconds": round((finished_at - started_at).total_seconds(), 2),
            "total_pages_extracted": len(extracted_pages),
            "total_failed_urls": len(failed_urls),
            "total_unique_images": len(unique_images),
            "downloaded_images": downloaded_images_count,
            "total_unique_documents": len(unique_docs),
            "categories": categories,
            "departments": departments,
            "knowledge_dir": str(self.knowledge_dir),
            "images_dir": str(self.images_dir),
            "build_dir": str(self.build_dir),
            "failed_urls": failed_urls,
        }

        self._write_json(self.build_dir / "site_summary.json", summary)
        self._write_json(self.build_dir / "pages_index.json", pages_index)
        self._write_json(self.build_dir / "images_manifest.json", list(unique_images.values()))
        self._write_json(self.build_dir / "documents_manifest.json", list(unique_docs.values()))

        if reindex:
            self.log("Re-indexing knowledge base into ChromaDB...")
            from app.rag.indexer import KnowledgeIndexer

            indexed_chunks = KnowledgeIndexer().index_directory()
            summary["indexed_chunks"] = indexed_chunks
            self._write_json(self.build_dir / "site_summary.json", summary)

        self.log(
            f"Build complete: {len(extracted_pages)} pages, "
            f"{downloaded_images_count}/{len(unique_images)} images downloaded, "
            f"{len(unique_docs)} documents cataloged."
        )
        return summary

    @staticmethod
    def _write_json(path: Path, payload: object) -> None:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=4, ensure_ascii=False)
