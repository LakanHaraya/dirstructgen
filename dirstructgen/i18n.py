"""
dirstructgen/i18n.py
Simple dict-based i18n for dirstructgen — zero dependencies.
"""

from __future__ import annotations

import os

_LOCALES: dict[str, dict[str, str]] = {}
_current: str = "en"

_ALIASES = {
    "tl": "fil",
    "tl_ph": "fil",
    "fil_ph": "fil",
    "en_us": "en",
    "en_gb": "en",
}


def register(lang: str, strings: dict[str, str]) -> None:
    _LOCALES[lang] = strings


def available_languages() -> list[str]:
    return sorted(_LOCALES.keys())


def _normalize(code: str) -> str:
    code = code.lower().replace("-", "_").split(".")[0]
    return _ALIASES.get(code, code)


def set_language(code: str) -> bool:
    global _current
    normalized = _normalize(code)
    if normalized in _LOCALES:
        _current = normalized
        return True
    return False


def detect_language() -> str:
    """Filipino ang default; LNDH_LANG lang ang override.

    Hindi nito ginagamit ang system-level locale vars (LANG, LC_ALL,
    LC_MESSAGES, LANGUAGE) dahil Filipino-first na tool ito para sa
    personal na paggamit. Kung gusto ng English, i-set ang LNDH_LANG=en
    o gamitin ang -k en flag.
    """
    val = os.environ.get("LNDH_LANG")
    if val:
        normalized = _normalize(val)
        if normalized in _LOCALES:
            return normalized
    return "fil"


def get_language() -> str:
    return _current


def _(key: str, **kwargs: object) -> str:
    strings = _LOCALES.get(_current, _LOCALES.get("en", {}))
    text = strings.get(key) or _LOCALES.get("en", {}).get(key, key)
    if kwargs:
        try:
            return text.format(**kwargs)
        except KeyError:
            return text
    return text
