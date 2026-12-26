# Tatahakin — Ang Direksiyon ng Proyekto

Ang gabay sa mga plano, ideya, at direksiyon ng proyekto. Ito ay
nababago — walang garantiya na lahat ng nakalista ay matutupad.

## Pinaplano — Malinaw nang naisip

Mga ideyang malinaw nang naisip para sa mga susunod na bersiyon:

- Nested `.gitignore` support (subdirectory level).
- Mas malawak na wildcard at negation pattern support (`**/node_modules`, `!important.log`).
- `--lalim <N>` option (max depth).
- JSON at plain-text output formats.
- `--dirs-lang` at `--files-lang` options.

## Isinasaalang-alang — Hindi pa naikakatuwiran

Mga ideyang naitala pero hindi pa naikakatuwiran sa aktuwal na
pangangailangan:

- Project config (`.sangaylikha.toml`) — project-specific defaults.
- Dry-run at overwrite prompt — `--pasilip`, `-y`/`--opo`.
- Symlink target cleanup — alisin ang `\\?\` prefix sa Windows display.
- Mermaid output format — flowchart-style rendering.
- Cisco IOS-style help (`?` sa lahat ng posisyon, `tulong` keyword).
- PyPI publishing — para sa `pip install sangaylikha`.
- Lisensiya: talakayan para sa GPLv3 (kasalukuyang MIT).

## Wala sa Saklaw — Tinanggihan

Mga ideyang tinanggihan dahil labag sa LNDH engineering philosophy
(*simple but technically sound*):

- Three-stage architecture (scanner/tree/renderer) — over-engineering para sa kasalukuyang sukat.
- Parallel scanning — walang performance issue sa kasalukuyang scale.
- Plugin system — walang third-party developers.
- Web UI — CLI-only ang tool.
- File-content analysis o AI integration.

---

**Paalala:** Ang mga ito ay pinaplano lamang at hindi bahagi ng
kasalukuyang functionality. Para sa kasaysayan ng mga nagawa na,
tingnan ang [CHANGELOG.md](../CHANGELOG.md).

**Naliligaw?** Tingnan ang [README](../README.md) para sa overview, o baliktarin ang damit.