# Pagpapaunlad — Para sa mga Gustong Mag-ambag

Ang gabay sa development setup ng sangaylikha, kabilang ang tests,
code checks, CI, at pag-aambag.

## Setup — Paano magsimula sa development

Gumawa ng virtual environment:

### Windows (PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

Ang `-e ".[dev]"` ay mag-i-install ng `pytest` at `ruff` kasama ng
package.

## Tests — Paano patakbuhin

Patakbuhin ang tests:

```bash
python -m pytest -v
```

## Code checks — Lint at format

Patakbuhin ang Ruff lint check:

```bash
ruff check .
```

Suriin ang formatting:

```bash
ruff format --check .
```

Kung may formatting issues, i-fix gamit ang:

```bash
ruff format .
```

## Continuous Integration — Awtomatikong tests

Ang GitHub Actions workflow ay nagpapatakbo ng lint, format check, at
tests sa sumusunod na matrix (7 jobs):

| Operating system | Python |
|---|---|
| Ubuntu 24.04 | 3.11 |
| Ubuntu latest | 3.12 |
| Ubuntu latest | 3.13 |
| Ubuntu latest | 3.14 |
| Ubuntu latest | 3.15 |
| Windows latest | 3.12 |
| macOS latest | 3.12 |

Ang CI status ay makikita sa badge sa [README](../README.md).

## Project structure — Ano ang nasa loob

```text
sangaylikha/
├── .github/
│   └── workflows/
│       └── ci.yml
├── .vscode/
│   ├── launch.json
│   └── settings.json
├── docs/
│   ├── README.md
│   ├── balewala.md
│   ├── pagpapaunlad.md
│   ├── resulta.md
│   ├── sintaksis.md
│   ├── tatahakin.md
│   └── wika.md
├── sangaylikha/
│   ├── locales/
│   │   ├── en.py
│   │   └── fil.py
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   ├── core.py
│   ├── help.py
│   ├── i18n.py
│   ├── ignore.py
│   └── version.py
├── tests/
│   ├── test_cli.py
│   ├── test_core.py
│   ├── test_help.py
│   └── test_symlink.py
├── .gitignore
├── CHANGELOG.md
├── LICENSE
├── pyproject.toml
└── README.md
```

## Pag-aambag — Paano puwedeng tumulong?

Ang **sangaylikha** ay binuo bilang personal na tool para sa aking LNDH project, isang hiwalay na personal project. Bagama't bukas ako sa mga mungkahi at ambag,
**halos wala pa akong karanasan** sa pakikipagtulungan sa mga
external contributors. Kung may nais kang iambag:

- **Bug reports** — mag-file ng issue sa [GitHub Issues](https://github.com/LakanHaraya/sangaylikha/issues).
  Isama ang reproduction steps, expected behavior, at actual behavior.
- **Feature suggestions** — magsimula ng [GitHub Discussion](https://github.com/LakanHaraya/sangaylikha/discussions)
  bago mag-PR. Ito ay para mapag-usapan muna kung nasa scope ng proyekto.
- **Code contributions** — mag-open muna ng issue para mapag-usapan ang
  approach. Pagkatapos, mag-PR na may tests.
- **Documentation fixes** — malayang-malaya. Kung may typo, unclear section, o
  outdated info, mag-PR nang direkta.

**Kung may tanong ka** kung paano mag-ambag — huwag mag-atubiling
magtanong sa issue o discussion. **Mas mainam na magsimula sa maliit
at malinaw na PR** kaysa malaki at komplikado.

### Ano ang inaasahan ko sa isang PR

- May **tests** kung may code change.
- Sumusunod sa **Filipino-first** na identity ng proyekto (mga bagong
  flag ay Filipino; English alias ay optional).
- **Ruff format** at **ruff check** ay pumasa.
- May **CHANGELOG entry** sa `[Hindi pa nailalabas]` section.
- **Simpleng-simple** — hindi over-engineered.

Kung hindi ka sigurado sa isang bagay, magtanong muna. Ito ay personal
na proyekto — hindi kailangang maging perpekto, sapat na ang malinaw
at maayos.

---

**Naliligaw?** Tingnan ang [README](../README.md) para sa overview, o [Tatahakin](tatahakin.md) para sa direksiyon ng proyekto.