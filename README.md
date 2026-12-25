# sangaylikha

[![CI](https://github.com/LakanHaraya/sangaylikha/actions/workflows/ci.yml/badge.svg)](https://github.com/LakanHaraya/sangaylikha/actions/workflows/ci.yml)
[![Version](https://img.shields.io/github/v/tag/LakanHaraya/sangaylikha)](https://github.com/LakanHaraya/sangaylikha/tags)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-blue)](https://github.com/LakanHaraya/sangaylikha)
[![Dependencies](https://img.shields.io/badge/dependencies-zero-brightgreen)](https://github.com/LakanHaraya/sangaylikha)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Ang **sangaylikha** ay isang zero-runtime-dependency Python CLI na sumusuri ng directory at gumagawa ng Markdown tree structure.
Dinisenyo ito para sa mabilis na pagdodokumento ng mga project folder,
source-code repository, at iba pang directory structure. **Filipino-muna**
ang tool na ito: Filipino ang default na wika at ang mga pangunahing command.

## Mga tampok

- Bumubuo ng nababasang directory tree sa Markdown.
- Filipino ang default na wika; English ay available bilang explicit override.
- Awtomatikong kumukuha ng ignore patterns mula sa root `.gitignore`
  (maaaring hindi paganahin).
- May built-in default ignore patterns para sa karaniwang development
  artifacts.
- Tumatanggap ng karagdagang ignore patterns — basename o path-based
  (Git-like), may glob support.
- Maaaring force-include ang mga pattern na nasa ignore rules
  (`-i/--isama`).
- Maaaring piliting isama ang output file sa tree.
- Ipinapakita ang symbolic links bilang `link -> target` nang hindi
  sinusundan ang mga ito.
- Lumilikha ng output directory kung hindi pa ito umiiral.

## Mga kinakailangan

- Python **3.11 o mas bago**.
- `pip` para sa installation.

Walang third-party runtime dependency ang sangaylikha. Ginagamit lamang
nito ang Python standard library sa normal na paggamit.

## Installation

Kunin muna ang repository:

```bash
git clone https://github.com/LakanHaraya/sangaylikha.git
cd sangaylikha
```

I-install sa editable mode:

```bash
python -m pip install -e .
```

Pagkatapos, maaari nang gamitin ang `sangaylikha` command:

```bash
sangaylikha --tulong
```

Ang editable installation ay kapaki-pakinabang habang nagde-develop
dahil ang mga pagbabago sa source package ay agad na magagamit nang
hindi muling nag-i-install.

### Opsiyonal: development tools

Para sa tests at lint/format checks:

```bash
python -m pip install -e ".[dev]"
```

Ito ay mag-i-install ng `pytest` at `ruff` kasama ng package.

## Mabilisang paggamit

Bumuo ng `DIREKTORYO.md` mula sa kasalukuyang directory:

```bash
sangaylikha
```

I-scan ang isang partikular na directory:

```bash
sangaylikha -l ./src
```

Itakda ang output file at pamagat:

```bash
sangaylikha -l ./src -r docs/PROYEKTO_TREE.md -p "Estruktura ng Proyekto"
```

Force-include ang pattern na nasa ignore rules:

```bash
sangaylikha -i .vscode
```

Ipakita ang mabilisang tulong:

```bash
sangaylikha ?
```

Ipakita ang detalyadong tulong:

```bash
sangaylikha --tulong
```

Ipakita ang tulong para sa isang partikular na option:

```bash
sangaylikha --tulong landas
sangaylikha -t pamagat
```

## Sintaksis

```
sangaylikha [MGA OPSIYON]...
sangaylikha {? | (-t | -h | --tulong) [PAKSA]}
```

**Notasyon:** `[...]` = opsiyonal · `<...>` = kailangan · `|` = alternatibo · `...` = maaaring ulitin

### Mga anyo ng invocation

```bash
sangaylikha                        # default: i-scan ang ., DIREKTORYO.md
sangaylikha [MGA OPSIYON]...        # may flags
sangaylikha ?                      # quick help
sangaylikha --tulong               # full help
sangaylikha --tulong <PAKSA>       # option-specific help
sangaylikha -v                     # bersiyon
```

### Exit codes

| Code | Kahulugan |
|---|---|
| `0` | Success |
| `1` | Error (path not found, invalid flag, atbp.) |

## Mga command-line option

| Maikling flag | Filipino option | English alias | Paglalarawan |
|---|---|---|---|
| `-l` | `--landas` | `--path` | Target na direktoryo. Default: `.` |
| `-r` | `--resulta` | `--output` | Output markdown file. Default: `DIREKTORYO.md` |
| `-w` | `--balewala` | `--ignore` | Karagdagang pangalan o pattern na hindi isasama |
| `-i` | `--isama` | — | Force-include patterns (override lahat ng ignore) |
| `-p` | `--pamagat` | `--title` | Pamagat sa Markdown |
| `-t`, `-h` | `--tulong` | `--help` | Ipakita ang help |
| `-v` | `--bersiyon` | `--version` | Ipakita ang bersiyon |
| `-k` | `--wika` | `--lang` | Wika ng interface: `auto`, `en`, `fil` |
| — | `--huwag-gitignore` | `--no-gitignore` | Huwag basahin ang root `.gitignore` |
| — | `--isama-resulta` | `--include-output` | Isama ang output file sa tree |
| — | `--masalita` | `--verbose` | Ipakita ang context help bago bumuo ng tree |

### Mga halimbawa ng ignore patterns

**Basename match (anywhere):**

```bash
sangaylikha -w build dist "*.log" "*.tmp"
```

**Path-based match (Git-like):**

```bash
# Isang partikular na file
sangaylikha -w "assets/img/baybayin-lundayhangin.png"

# Isang partikular na directory
sangaylikha -w "src/lib"

# Single-level glob (* hindi tumutugma sa /)
sangaylikha -w "src/*.log"

# Root-only match (leading slash)
sangaylikha -w "/file.txt"
```

**Kung may espasyo sa filename o folder name, i-quote:**

```bash
sangaylikha -w "spaces in names" "my file.txt"
sangaylikha -l "C:\Users\pablo\Documents\My Folder"
```

I-quote ang glob patterns upang ang sangaylikha ang tumugma sa mga
pangalan, sa halip na ang shell ang mag-expand sa mga ito.

### Force-include patterns

Force-include ang pattern na nasa `DEFAULT_IGNORE`, `.gitignore`, o `-w`:

```bash
# Isang pattern
sangaylikha -i .vscode

# Maramihang pattern
sangaylikha -i .pio .vscode

# Path-based
sangaylikha -i "src/lib"

# --isama ay nananaig sa -w
sangaylikha -i file.txt -w file.txt
```

**Priority:** `--isama` > `-w` > `.gitignore` > `DEFAULT_IGNORE`.

## Wika

**Filipino** ang default na wika. Walang kailangang i-configure.

### Pagpapalit ng wika

Para sa isang invocation lang:

```bash
sangaylikha -k en --tulong
```

Para sa isang session:

**PowerShell:**

```powershell
$env:LNDH_LANG = "en"
sangaylikha --tulong
```

**Linux o macOS:**

```bash
LNDH_LANG=en sangaylikha --tulong
```

### Detection priority

Ang wika ay pinipili ayon sa sumusunod na priority:

1. `-k` / `--wika` / `--lang` flag (per-invocation)
2. `LNDH_LANG` environment variable (per-session)
3. Default: **Filipino**

**Tandaan:** Hindi ginagamit ang system-level locale vars (`LANG`,
`LC_ALL`, `LC_MESSAGES`, `LANGUAGE`). Ito ay Filipino-first na tool
para sa personal na paggamit — ang `LNDH_LANG` lamang ang explicit na
override. Kung may `LANG=en_US.UTF-8` sa system mo, Filipino pa rin
ang default ng sangaylikha.

### Mga language alias

Sinusuportahan din ang mga alias:

- Para sa Filipino: `fil`, `tl`, `tl_PH`, `fil_PH`
- Para sa English: `en`, `en_US`, `en_GB`

## Paano gumagana ang ignore rules

Priority (pinakamataas sa pinakamababa):

1. **`-i/--isama`** — force-include. Kung tumugma, isasama ang entry
   kahit nasa ignore rules pa.
2. **`-w/--balewala`** — custom exclude patterns.
3. **Root `.gitignore`** — binabasa bilang simpleng listahan ng patterns
   (maliban kung `--huwag-gitignore`).
4. **Built-in defaults** — karaniwang version-control, Python, Node.js,
   IDE, OS, at build artifacts.

Kabilang sa built-in defaults ang:

```text
.git
.svn
.hg
__pycache__
*.pyc
*.pyo
*.egg-info
.venv
venv
env
node_modules
.idea
.vscode
.DS_Store
Thumbs.db
.pio
build
dist
```

**Tandaan:** Ang `--huwag-gitignore` ay hindi nag-aalis sa built-in
defaults o sa custom patterns. Pinipigilan lamang nito ang pag-load ng
`.gitignore`. Kung gusto mong isama ang isang pattern na nasa defaults
(hal. `.vscode`), gamitin ang `-i .vscode`.

### Limitasyon ng `.gitignore` support

Sa kasalukuyang bersiyon, simpleng pattern reader ito at hindi ganap na
implementasyon ng Git ignore specification:

- Root `.gitignore` lamang ang binabasa; hindi pa sinusuportahan ang
  nested `.gitignore`.
- Hindi pa ganap na sinusuportahan ang Git-specific wildcard semantics
  gaya ng `**/`.
- Hindi pa sinusuportahan ang negation rules gaya ng `!important.log`.
- `-w` at `--isama`: single-level path matching (`src/*.log` ay hindi
  tumutugma sa `src/sub/app.log`).
- `--isama` ay per-entry, hindi path traversal — kung ignored ang parent
  directory, hindi narating ang child. Workaround: i-include din ang
  parent (hal. `-i .vscode -i .vscode/settings.json`).

Tingnan ang `CHANGELOG.md` para sa mga pinaplanong pagpapahusay.

## Symbolic links

Ipinapakita ng sangaylikha ang nested symbolic links bilang link entry
na may target marker:

```text
project/
├── src
│   └── main.py
└── shared -> ../shared
```

Hindi nito sinusundan ang nested symlinks. Nakaiiwas ito sa recursive
traversal ng circular links at sa hindi sinasadyang pagpasok sa ibang
directory tree.

Ang tahasang ibinigay na top-level scan path ay sinusundan pa rin kung
ito mismo ay symlink.

## Output format

Markdown file ang output. Naglalaman ito ng pamagat at fenced `text`
block na may directory tree, halimbawa:

````markdown
# Estruktura ng Direktoryo

```text
project/
├── docs
│   └── guide.md
└── src
    └── main.py
```
````

Kung ang output path ay nasa directory na hindi pa umiiral, awtomatikong
lilikhain ang parent directory. Bilang default, hindi isinasama sa tree
ang output file batay sa basename nito. Gamitin ang `--isama-resulta`
kung nais itong isama.

## Development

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

### Tests at code checks

Patakbuhin ang tests:

```bash
python -m pytest -v
```

Patakbuhin ang Ruff lint check:

```bash
ruff check .
```

Suriin ang formatting:

```bash
ruff format --check .
```

### Continuous Integration

Ang GitHub Actions workflow ay nagpapatakbo ng lint, format check, at
tests sa sumusunod na matrix (7 na jobs):

| Operating system | Python |
|---|---|
| Ubuntu 24.04 | 3.11 |
| Ubuntu latest | 3.12 |
| Ubuntu latest | 3.13 |
| Ubuntu latest | 3.14 |
| Ubuntu latest | 3.15 |
| Windows latest | 3.12 |
| macOS latest | 3.12 |

Ang CI status ay makikita sa badge sa itaas ng dokumentong ito.

## Project structure

```text
sangaylikha/
├── .github/
│   └── workflows/
│       └── ci.yml
├── .vscode/
│   ├── launch.json
│   └── settings.json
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
│   └── test_symlink.py
├── .gitignore
├── CHANGELOG.md
├── LICENSE
├── pyproject.toml
└── README.md
```

## Roadmap

### Planado

Mga ideyang malinaw nang naisip para sa mga susunod na bersiyon:

- Nested `.gitignore` support (subdirectory level).
- Mas malawak na wildcard at negation pattern support (`**/node_modules`, `!important.log`).
- `--lalim <N>` option.
- JSON at plain-text output formats.
- `--dirs-lang` at `--files-lang` options.

### Isinasaalang-alang

Mga ideyang naitala pero hindi pa naikakatuwiran sa aktuwal na pangangailangan:

- Project config (`.sangaylikha.toml`) — project-specific defaults.
- Dry-run at overwrite prompt — `--pasilip`, `-y`/`--opo`.
- Symlink target cleanup — alisin ang `\\?\` prefix sa Windows display.
- Mermaid output format — flowchart-style rendering.
- Cisco IOS-style help (`?` sa lahat ng posisyon, `tulong` keyword).
- PyPI publishing — para sa `pip install sangaylikha`.
- Lisensiya: talakayan para sa GPLv3 (kasalukuyang MIT).

### Wala sa Saklaw

Mga ideyang tinanggihan dahil labag sa LNDH engineering philosophy (*simple but technically sound*):

- Three-stage architecture (scanner/tree/renderer) — over-engineering para sa kasalukuyang sukat.
- Parallel scanning — walang performance issue sa kasalukuyang scale.
- Plugin system — walang third-party developers.
- Web UI — CLI-only ang tool.
- File-content analysis o AI integration.

Ang mga ito ay pinaplano lamang at hindi bahagi ng kasalukuyang functionality.

---

## Changelog

Tingnan ang [CHANGELOG.md](CHANGELOG.md) para sa tala ng mga pagbabago
sa bawat bersiyon.

## Lisensiya

Ipinamamahagi ang sangaylikha sa ilalim ng **MIT License**. Tingnan ang
[LICENSE](LICENSE) para sa buong teksto ng lisensiya.