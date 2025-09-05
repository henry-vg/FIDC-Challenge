from __future__ import annotations
from pathlib import Path


class LocalStorage:
    def __init__(self, base_dir: str) -> None:
        self.base_dir = Path(base_dir).resolve()
        self.base_dir.mkdir(parents=True, exist_ok=True)

    def put(self, key: str, content: bytes, content_type: str = "application/json") -> str:
        path = (self.base_dir / key).resolve()
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "wb") as f:
            f.write(content)
        return f"file://{path}"
