from typing import Protocol

class StoragePort(Protocol):
    def put(self, key: str, content: bytes, content_type: str = "application/json") -> str: ...
