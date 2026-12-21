"""
sangaylikha/locales/__init__.py
Register all locales on import.
"""

from sangaylikha.i18n import register
from sangaylikha.locales import en, fil

register("en", en.STRINGS)
register("fil", fil.STRINGS)
