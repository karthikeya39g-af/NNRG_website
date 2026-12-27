"""
build_college_data.py

CLI entry point for the College Official Website Builder.
Extracts the complete official college website (pages, updated content,
images, tables, documents, contact details, and metadata) and builds
structured JSON datasets + manifests.

Usage:
    venv/bin/python build_college_data.py
    venv/bin/python build_college_data.py --extract-pdfs --reindex
    venv/bin/python build_college_data.py --max-pages 10 --no-images
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# Ensure `app` package is importable when run from `backend/` or repo root
BACKEND_DIR = Path(__file__).resolve().parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.builder.site_builder import CollegeSiteBuilder
from app.core.config import settings


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Extract complete details, images, and updated information from the official college website."
    )
    parser.add_argument(
        "--url",
        default=settings.WEBSITE_URL,
        help=f"Official college website URL (default: {settings.WEBSITE_URL})",
    )
    parser.add_argument(
        "--max-pages",
        type=int,
        default=0,
        help="Maximum number of pages to crawl (0 = unlimited / entire website).",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=0.25,
        help="Delay in seconds between page requests (default: 0.25).",
    )
    parser.add_argument(
        "--no-images",
        action="store_true",
        help="Skip downloading image files (still extracts image URLs and metadata).",
    )
    parser.add_argument(
        "--extract-pdfs",
        action="store_true",
        help="Download and extract text from linked PDFs/documents.",
    )
    parser.add_argument(
        "--filtered",
        action="store_true",
        help="Use crawler_config.json keyword filters instead of crawling the full website.",
    )
    parser.add_argument(
        "--no-clean",
        action="store_true",
        help="Append instead of clearing existing knowledge JSONs and images.",
    )
    parser.add_argument(
        "--reindex",
        action="store_true",
        help="Rebuild the ChromaDB vector store after extraction completes.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    builder = CollegeSiteBuilder(
        start_url=args.url,
        full_crawl=not args.filtered,
        download_images=not args.no_images,
        extract_pdfs=args.extract_pdfs,
        max_pages=args.max_pages,
        delay_seconds=args.delay,
        clean=not args.no_clean,
    )
    summary = builder.build(reindex=args.reindex)
    print("\n=== BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
