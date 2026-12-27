"""Vietnamese text normalization helpers shared across routers and services."""

import re
import unicodedata


def normalize_vn(text: str) -> str:
    """Fold Vietnamese diacritics & lowercase for fast accent-insensitive search."""
    if not text:
        return ""
    text = text.replace("đ", "d").replace("Đ", "D")
    nfd = unicodedata.normalize("NFD", text)
    stripped = "".join(ch for ch in nfd if unicodedata.category(ch) != "Mn")
    return re.sub(r"\s+", " ", stripped).strip().lower()
