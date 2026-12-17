"""Every upload is a stranger's claim: check -> save -> load -> clean -> chunk."""
from pathlib import PurePath

from pypdf import PdfReader
from pypdf.errors import PdfReadError

from app.core.errors import UploadRejected
from app.repositories.files import FileRepository
from app.services.chunking import split_text
from app.services.cleaning import clean_text

ALLOWED = {".pdf", ".md", ".txt"}


def check_upload(name: str, data: bytes, max_bytes: int) -> str:
    ext = PurePath(name).suffix.lower()
    if ext not in ALLOWED:
        raise UploadRejected(f"'{name}': type '{ext or 'none'}' is not allowed", 415)
    if not data:
        raise UploadRejected(f"'{name}': file is empty")
    if len(data) > max_bytes:
        raise UploadRejected(f"'{name}': larger than {max_bytes // 2**20} MB", 413)
    if ext == ".pdf" and not data.startswith(b"%PDF-"):
        raise UploadRejected(f"'{name}': says PDF but isn't one")
    if ext != ".pdf":
        try:
            data.decode("utf-8")
        except UnicodeDecodeError:
            raise UploadRejected(f"'{name}': not UTF-8 text")
    return ext


def load(path, ext: str) -> list[tuple[str, str]]:
    """Return (location, text) pieces so each chunk knows its page or section."""
    if ext == ".pdf":
        try:
            return [(f"page {i}", p.extract_text() or "") for i, p in enumerate(PdfReader(path).pages, 1)]
        except PdfReadError as e:
            raise UploadRejected(f"PDF could not be read: {e}") from e
    pieces, title = [], "intro"
    for block in path.read_text("utf-8").split("\n#"):
        title = block.lstrip("# ").splitlines()[0] if block.strip() else title
        pieces.append((f"section: {title}", block))
    return pieces


class DocumentService:
    def __init__(self, files: FileRepository, max_bytes: int, size: int, overlap: int):
        self.max_bytes, self._files, self._size, self._overlap = max_bytes, files, size, overlap

    def ingest(self, filename: str | None, data: bytes) -> dict:
        name = PurePath(filename or "").name
        ext = check_upload(name, data, self.max_bytes)
        doc_id, path = self._files.save(data, ext)
        chunks = [{"location": loc, "text": c}
                  for loc, text in load(path, ext)
                  for c in split_text(clean_text(text), self._size, self._overlap)]
        return {"document_id": doc_id, "filename": name, "chunks": len(chunks)}
