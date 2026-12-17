"""We choose the name and the folder. The user's filename never becomes a path."""
import uuid
from pathlib import Path


class FileRepository:
    def __init__(self, folder: Path):
        self._folder = folder.resolve()
        self._folder.mkdir(parents=True, exist_ok=True)

    def save(self, data: bytes, ext: str) -> tuple[str, Path]:
        doc_id = uuid.uuid4().hex
        path = self._folder / f"{doc_id}{ext}"
        path.write_bytes(data)
        return doc_id, path
