from __future__ import annotations
import re
import unicodedata

_DIACRITICS = re.compile(r"[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED]")
_WHITESPACE = re.compile(r"\s+")

def normalize_arabic(
    text: str,
    *,
    normalize_alef: bool = True,
    normalize_yaa: bool = True,
    remove_diacritics: bool = True,
    remove_tatweel: bool = True,
) -> str:
    """Conservatively normalize Arabic text for matching; not translation/entity resolution."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    value = unicodedata.normalize("NFC", text)
    if remove_diacritics:
        value = _DIACRITICS.sub("", value)
    if remove_tatweel:
        value = value.replace("ـ", "")
    mapping = {"ک": "ك"}
    if normalize_alef:
        mapping.update({"أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا"})
    if normalize_yaa:
        mapping.update({"ى": "ي", "ی": "ي", "ئ": "ي"})
    return _WHITESPACE.sub(" ", value.translate(str.maketrans(mapping))).strip()
