"""
dirstructgen/locales/__init__.py
Register all locales on import.
"""

from dirstructgen.i18n import register
from dirstructgen.locales import en, fil

register("en", en.STRINGS)
register("fil", fil.STRINGS)
