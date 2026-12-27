"""
app/builder/media_manager.py

Download and deduplicate college website images and extract PDF documents.
"""

from __future__ import annotations

import hashlib
import mimetypes
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from io import BytesIO
from pathlib import Path
from urllib.parse import urlparse

import requests
from pypdf import PdfReader
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


CONTENT_TYPE_TO_EXT = {
    "image/jpeg": ".jpg",
    "image/jpg": ".jpg",
    "image/png": ".png",
    "image/gif": ".gif",
    "image/webp": ".webp",
    "image/svg+xml": ".svg",
    "image/bmp": ".bmp",
    "image/x-icon": ".ico",
    "image/vnd.microsoft.icon": ".ico",
    "image/avif": ".avif",
}


def _build_session() -> requests.Session:
    session = requests.Session()
    retries = Retry(
        total=3,
        backoff_factor=0.5,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET", "HEAD"],
    )
    adapter = HTTPAdapter(max_retries=retries, pool_connections=16, pool_maxsize=16)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    session.headers.update({"User-Agent": "NNRG-SiteBuilder/2.0"})
    return session


def _safe_slug(name: str, max_len: int = 60) -> str:
    slug = re.sub(r"[^a-zA-Z0-9\-_]+", "_", name).strip("_")
    return (slug[:max_len] or "asset").lower()


class MediaManager:
    """
    Downloads unique images and optional PDFs discovered across crawled pages.
    """

    def __init__(
        self,
        images_dir: Path,
        pdfs_dir: Path,
        clean: bool = True,
        max_workers: int = 16,
    ) -> None:
        self.images_dir = Path(images_dir)
        self.pdfs_dir = Path(pdfs_dir)
        self.max_workers = max_workers
        self.session = _build_session()

        self.images_dir.mkdir(parents=True, exist_ok=True)
        self.pdfs_dir.mkdir(parents=True, exist_ok=True)

        if clean:
            self._clear_dir(self.images_dir)
            self._clear_dir(self.pdfs_dir)

    @staticmethod
    def _clear_dir(directory: Path) -> None:
        for item in directory.iterdir():
            if item.is_file():
                item.unlink(missing_ok=True)

    def _download_single_image(self, index: int, image_url: str) -> dict:
        result = {
            "url": image_url,
            "local_path": None,
            "filename": None,
            "content_type": None,
            "size_bytes": 0,
            "sha256": None,
            "status": "failed",
            "error": None,
        }
        try:
            resp = self.session.get(image_url, timeout=20, stream=True)
            resp.raise_for_status()
            content = resp.content
            content_type = resp.headers.get("Content-Type", "").split(";")[0].strip().lower()

            if content_type and not (
                content_type.startswith("image/") or content_type == "application/octet-stream"
            ):
                result["status"] = "skipped_non_image"
                result["content_type"] = content_type
                return result

            parsed = urlparse(image_url)
            orig_name = Path(parsed.path).name
            stem = _safe_slug(Path(orig_name).stem or f"image_{index}")
            ext = Path(orig_name).suffix.lower()
            if not ext or len(ext) > 6:
                ext = CONTENT_TYPE_TO_EXT.get(content_type) or mimetypes.guess_extension(content_type) or ".jpg"

            sha256 = hashlib.sha256(content).hexdigest()
            filename = f"img_{index:04}_{stem}{ext}"
            filepath = self.images_dir / filename
            filepath.write_bytes(content)

            result.update(
                {
                    "local_path": str(filepath),
                    "filename": filename,
                    "content_type": content_type or mimetypes.guess_type(filename)[0],
                    "size_bytes": len(content),
                    "sha256": sha256,
                    "status": "downloaded",
                }
            )
        except Exception as exc:
            result["error"] = str(exc)

        return result

    def download_images(self, image_records: dict[str, dict]) -> dict[str, dict]:
        """
        Download all unique images in parallel.
        `image_records` maps image_url -> aggregated metadata dict.
        """
        urls = list(image_records.keys())
        if not urls:
            return image_records

        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = {
                executor.submit(self._download_single_image, idx, url): url
                for idx, url in enumerate(urls, start=1)
            }
            for future in as_completed(futures):
                url = futures[future]
                res = future.result()
                image_records[url].update(
                    {
                        "local_path": res["local_path"],
                        "filename": res["filename"],
                        "content_type": res["content_type"],
                        "size_bytes": res["size_bytes"],
                        "sha256": res["sha256"],
                        "download_status": res["status"],
                        "error": res["error"],
                    }
                )

        return image_records

    def _download_and_extract_pdf(self, index: int, doc_url: str) -> dict:
        result = {
            "url": doc_url,
            "local_path": None,
            "filename": None,
            "size_bytes": 0,
            "num_pages": 0,
            "extracted_text": "",
            "status": "failed",
            "error": None,
        }
        try:
            resp = self.session.get(doc_url, timeout=30)
            resp.raise_for_status()
            content = resp.content
            parsed = urlparse(doc_url)
            orig_name = Path(parsed.path).name or f"doc_{index}.pdf"
            stem = _safe_slug(Path(orig_name).stem)
            ext = Path(orig_name).suffix.lower() or ".pdf"
            filename = f"doc_{index:04}_{stem}{ext}"
            filepath = self.pdfs_dir / filename
            filepath.write_bytes(content)

            extracted_text = ""
            num_pages = 0
            if ext == ".pdf":
                reader = PdfReader(BytesIO(content))
                num_pages = len(reader.pages)
                pages_text = []
                for page in reader.pages:
                    txt = page.extract_text() or ""
                    if txt.strip():
                        pages_text.append(txt.strip())
                extracted_text = "\n\n".join(pages_text)

            result.update(
                {
                    "local_path": str(filepath),
                    "filename": filename,
                    "size_bytes": len(content),
                    "num_pages": num_pages,
                    "extracted_text": extracted_text,
                    "status": "downloaded",
                }
            )
        except Exception as exc:
            result["error"] = str(exc)

        return result

    def download_documents(self, doc_records: dict[str, dict]) -> dict[str, dict]:
        """
        Download and extract text from unique PDF/document URLs.
        """
        urls = list(doc_records.keys())
        if not urls:
            return doc_records

        with ThreadPoolExecutor(max_workers=max(2, self.max_workers // 2)) as executor:
            futures = {
                executor.submit(self._download_and_extract_pdf, idx, url): url
                for idx, url in enumerate(urls, start=1)
            }
            for future in as_completed(futures):
                url = futures[future]
                res = future.result()
                doc_records[url].update(
                    {
                        "local_path": res["local_path"],
                        "filename": res["filename"],
                        "size_bytes": res["size_bytes"],
                        "num_pages": res["num_pages"],
                        "extracted_text": res["extracted_text"],
                        "download_status": res["status"],
                        "error": res["error"],
                    }
                )

        return doc_records
