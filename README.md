# DirStructGen (`tangkay`)

[![CI](https://github.com/LakanHaraya/dirstructgen/actions/workflows/ci.yml/badge.svg)](https://github.com/LakanHaraya/dirstructgen/actions/workflows/ci.yml)

Matalinong tagalatag ng estruktura ng direktoryo sa Markdown. Zero dependencies.

## Mabilisang Simula

```bash
pip install -e .
dirstructgen                     # gumawa ng DIREKTORYO.md
dirstructgen --lang fil --tulong # Filipino help
tangkay --landas src/            # Filipino alias
```

## Mga Flag (English + Filipino aliases)

| English |	Filipino |	Gamit |
| --- | --- | --- |
| `-p`, `--path` |	`--landas` |	Target directory |
| `-o`, `--output` |	`--labas` |	Output file |
| `-i`, `--ignore` |	`--balewala` | Extra ignore patterns |
| `-t`, `--title` |	`--pamagat` |	Markdown title |
| `--no-gitignore` |	`--huwag-gitignore`	| Disable .gitignore |
| `--include-output` | `--isama-output` |	Include output file |
| `--lang` |	`--wika` |	Interface language
| `-v`, `--version` |	`--bersiyon` | Show version |
| `-h`, `--help` | 	`--tulong`	| Show help |

## Wika / Language

```bash
dirstructgen --lang en       # English
dirstructgen --lang fil      # Filipino
dirstructgen --wika auto     # Auto-detect (env vars)
```
Priyoridad sa auto-detection: `LNDH_LANG` → `LANGUAGE` → `LC_ALL` → `LC_MESSAGES` → `LANG` → `en`.

## Development

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e . && pip install ruff pytest
pytest
```

## Lisensiya
Tingnan ang [lisensiya](LICENSE).