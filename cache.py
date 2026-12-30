from models.tr import DownloadResult, Repository
import logging
import coloredlogs
import hashlib
import tempfile
import requests
import shutil
from pathlib import Path
from typing import Optional

def load_pdf_links_from_cache(tr_file, grundschutz_file) -> tuple:
    logger = logging.getLogger("Cache")
    coloredlogs.install(
        level="DEBUG", fmt="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    # Read the PDF links from the file
    tr_pdf_links = []
    grundschutz_pdf_links = []
    tr_repository = load_repository_from_file(tr_file)

    for tr in tr_repository.trs:
        for doc in tr.documents:
            pdf_link = doc.url_pdf
            if (
                "bundesgesundheitsministerium.de" in pdf_link
                or "bgbl.de" in pdf_link
            ):
                # Skip links that are not from BSI
                continue
            tr_pdf_links.append((pdf_link, doc.title, doc.filename))
    logger.debug(f"Found {len(tr_pdf_links)} TR PDFs to download")

    grundschutz_repository = load_repository_from_file(grundschutz_file)
    for grundschutz in grundschutz_repository.grundschutz_bausteine:
        for doc in grundschutz.documents:
            pdf_link = doc.url_pdf
            if (
                "bundesgesundheitsministerium.de" in pdf_link
                or "bgbl.de" in pdf_link
            ):
                # Skip links that are not from BSI
                continue
            grundschutz_pdf_links.append((pdf_link, doc.title, doc.filename))
    logger.debug(f"Found {len(grundschutz_pdf_links)} Grundschutz PDFs to download")

    return tr_pdf_links, grundschutz_pdf_links

def load_repository_from_file(file) -> Repository:
    # Read the PDF links from the file
    repository = None
    with open(file, "r") as f:
        repository = Repository.model_validate_json(f.read())
    return repository

def write_repository_to_file(repository: Repository, file):
    import os
    content = repository.model_dump_json(indent=2)
    tmp_path = str(file) + ".tmp"
    with open(tmp_path, "w") as f:
        f.write(content)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, file)

def hash_file(file) -> str:
    # Create a hash object
    sha256_hash = hashlib.sha256()

    # Open the file in binary mode
    with open(file, "rb") as f:
        # Read and update hash string value in blocks of 4K
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

def download_file(
    url: str,
    session: Optional[requests.Session] = None,
    etag: Optional[str] = None,
    last_modified: Optional[str] = None,
) -> DownloadResult:
    # Download the file from the URL using conditional headers when available
    headers = {}
    if etag:
        headers["If-None-Match"] = etag
    if last_modified:
        headers["If-Modified-Since"] = last_modified

    client = session or requests
    with client.get(url, stream=True, timeout=(10, 60), headers=headers) as response:
        resp_etag = response.headers.get("ETag")
        resp_last_modified = response.headers.get("Last-Modified")

        if response.status_code == 304:
            # Consume empty body so requests releases the keep-alive socket back to the pool
            _ = response.content
            return DownloadResult(
                temp_file=None,
                sha256=None,
                etag=resp_etag or etag,
                last_modified=resp_last_modified or last_modified,
                not_modified=True,
            )

        response.raise_for_status()
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
        try:
            hashsum = hashlib.sha256()
            # keep track of whether we've seen the PDF magic bytes
            seen_magic_pdf_bytes = False
            for chunk in response.iter_content(chunk_size=8192):
                if not chunk:
                    continue
                if not seen_magic_pdf_bytes:
                    if not chunk.startswith(b"%PDF"):
                        raise ValueError(f"not a PDF (missing %PDF magic bytes): {url}")
                    seen_magic_pdf_bytes = True
                temp_file.write(chunk)
                hashsum.update(chunk)
            if not seen_magic_pdf_bytes:
                raise ValueError(f"empty download: {url}")
            temp_file.flush()
            return DownloadResult(
                temp_file=temp_file,
                sha256=hashsum.hexdigest(),
                etag=resp_etag,
                last_modified=resp_last_modified,
                not_modified=False,
            )
        except Exception:
            temp_file.close()
            Path(temp_file.name).unlink(missing_ok=True)
            raise

def move_temp_file_to_final_location(temp_file, final_file_path):
    temp_file.close()
    shutil.move(temp_file.name, final_file_path)
    Path(temp_file.name).unlink(missing_ok=True)

