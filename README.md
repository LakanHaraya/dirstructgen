# DirStructGen

[![CI](https://github.com/LakanHaraya/dirstructgen/actions/workflows/ci.yml/badge.svg)](https://github.com/LakanHaraya/dirstructgen/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue)](https://www.python.org/)
[![License:
MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**DirStructGen** (`tangkay`) ay isang magaan at zero-runtime-dependency
na command-line tool na bumubuo ng puno ng estruktura ng isang
direktoryo at nagsusulat nito bilang Markdown.

Dinisenyo ito para sa mabilis na pagdodokumento ng mga project folder,
source-code repository, at iba pang directory structure. May suporta ito
sa English at Filipino interface, custom ignore patterns, at pag-load ng
mga simpleng pattern mula sa root `.gitignore`.

## Mga tampok

-   Bumubuo ng nababasang directory tree sa Markdown.
-   May dalawang command name: `dirstructgen` at `tangkay`.
-   May English at Filipino na interface at mga alias ng CLI flags.
-   Awtomatikong kumukuha ng ignore patterns mula sa root `.gitignore`
    (maaaring patayin).
-   May built-in default ignore patterns para sa karaniwang development
    artifacts.
-   Tumatanggap ng karagdagang ignore patterns na may glob matching.
-   Maaaring piliting isama ang output file sa tree.
-   Ipinapakita ang symbolic links bilang `link -> target` nang hindi
    sinusundan ang mga ito.
-   Lumilikha ng output directory kung hindi pa ito umiiral.

## Mga kinakailangan

-   Python **3.9 o mas bago**.
-   `pip` para sa installation.

Walang third-party runtime dependency ang DirStructGen. Ginagamit lamang
nito ang Python standard library sa normal na paggamit.

## Installation

Kunin muna ang repository:

``` bash
git clone https://github.com/LakanHaraya/dirstructgen.git
cd dirstructgen
```

I-install sa editable mode:

``` bash
python -m pip install -e .
```

Pagkatapos, maaari nang gamitin ang alinman sa dalawang command:

``` bash
dirstructgen --help
tangkay --tulong
```

Ang editable installation ay kapaki-pakinabang habang nagde-develop
dahil ang mga pagbabago sa source package ay agad na magagamit nang
hindi muling nag-i-install.

### Opsyonal: development tools

Kung magpapatakbo ng tests at lint/format checks:

``` bash
python -m pip install pytest ruff
```

## Mabilisang paggamit

Bumuo ng `DIREKTORYO.md` mula sa kasalukuyang directory:

``` bash
dirstructgen
```

I-scan ang isang partikular na directory:

``` bash
dirstructgen --path ./src
```

Itakda ang output file at pamagat:

``` bash
dirstructgen --path ./src --output docs/PROJECT_TREE.md --title "Project Structure"
```

Gamitin ang Filipino aliases:

``` bash
tangkay --landas ./src --labas docs/ESTRUKTURA.md --pamagat "Estruktura ng Proyekto"
```

Ipakita ang Filipino help:

``` bash
dirstructgen --lang fil --help
```

Ipakita ang mabilisang tulong:

``` bash
dirstructgen ?
```

## Mga command-line option

  -------------------------------------------------------------------------------
  Short option      English option       Filipino alias        Paglalarawan
  ----------------- -------------------- --------------------- ------------------
  `-p`              `--path`             `--landas`            Directory na
                                                               i-scan. Default:
                                                               kasalukuyang
                                                               directory (`.`).

  `-o`              `--output`           `--labas`             Markdown output
                                                               file. Default:
                                                               `DIREKTORYO.md`.

  `-i`              `--ignore`           `--balewala`          Karagdagang
                                                               pangalan o pattern
                                                               na hindi isasama.

  `-t`              `--title`            `--pamagat`           Pamagat sa
                                                               Markdown. Default
                                                               ay nakabatay sa
                                                               napiling wika.

  ---               `--no-gitignore`     `--huwag-gitignore`   Huwag basahin ang
                                                               root `.gitignore`.

  ---               `--include-output`   `--isama-output`      Isama ang output
                                                               file sa tree.

  ---               `--lang`             `--wika`              Itakda ang
                                                               interface
                                                               language: `auto`,
                                                               `en`, o `fil`.

  ---               `--verbose`          ---                   Ipakita ang
                                                               context help bago
                                                               bumuo ng tree.

  `-v`              `--version`          `--bersyon`           Ipakita ang
                                                               bersyon.

  `-h`              `--help`             `--tulong`            Ipakita ang help.
  -------------------------------------------------------------------------------

### Mga halimbawa ng ignore patterns

Huwag isama ang ilang pangalan o file patterns:

``` bash
dirstructgen --ignore build dist "*.log" "*.tmp"
```

Maaari ring gamitin ang Filipino alias:

``` bash
tangkay --balewala build dist "*.log"
```

I-quote ang glob patterns upang ang DirStructGen ang tumugma sa mga
pangalan, sa halip na ang shell ang mag-expand sa mga ito.

## Wika / Language

May dalawang interface language:

``` bash
dirstructgen --lang en
dirstructgen --lang fil
```

Maaari ring gamitin ang Filipino alias:

``` bash
tangkay --wika fil
```

Sa `auto` mode, sinusuri ang mga sumusunod na environment variable ayon
sa pagkakasunod:

1.  `LNDH_LANG`
2.  `LANGUAGE`
3.  `LC_ALL`
4.  `LC_MESSAGES`
5.  `LANG`
6.  English (`en`) bilang fallback

Halimbawa sa PowerShell:

``` powershell
$env:LNDH_LANG = "fil"
dirstructgen
```

Halimbawa sa Linux o macOS shell:

``` bash
LNDH_LANG=fil dirstructgen
```

Sinusuportahan din ang mga language alias na `tl`, `tl_PH`, at `fil_PH`
para sa Filipino, at `en_US` at `en_GB` para sa English.

## Paano gumagana ang ignore rules

Pinagsasama ng DirStructGen ang mga sumusunod na source ng ignore
patterns:

1.  **Built-in defaults** --- karaniwang version-control, Python,
    Node.js, IDE, OS, at build artifacts.
2.  **Root `.gitignore`** --- binabasa bilang simpleng listahan ng
    patterns, maliban kung ginamit ang `--no-gitignore`.
3.  **Custom patterns** --- mga value na ipinasa sa `--ignore` o
    `--balewala`.

Kabilang sa built-in defaults ang:

``` text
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

**Tandaan:** Ang `--no-gitignore` ay hindi nag-aalis sa built-in
defaults o sa custom patterns. Pinipigilan lamang nito ang pag-load ng
`.gitignore`.

### Limitasyon ng `.gitignore` support

Sa kasalukuyang bersyon, simpleng pattern reader ito at hindi ganap na
implementasyon ng Git ignore specification:

-   Root `.gitignore` lamang ang binabasa; hindi pa sinusuportahan ang
    nested `.gitignore`.
-   Hindi pa ganap na sinusuportahan ang Git-specific wildcard semantics
    gaya ng `**/`.
-   Hindi pa sinusuportahan ang negation rules gaya ng `!important.log`.
-   Ginagamit ang `fnmatch` matching sa pangalan ng bawat directory
    entry.

Tingnan ang `CHANGELOG.md` para sa mga planadong pagpapahusay.

## Symbolic links

Ipinapakita ng DirStructGen ang nested symbolic links bilang link entry
na may target marker:

``` text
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

```` markdown
# Project Structure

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
ang output file batay sa basename nito. Gamitin ang `--include-output`
kung nais itong isama.

## Development

Gumawa ng virtual environment:

### Windows (PowerShell)

``` powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m pip install pytest ruff
```

### Linux / macOS

``` bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python -m pip install pytest ruff
```

### Tests at code checks

Patakbuhin ang tests:

``` bash
python -m pytest -v
```

Patakbuhin ang Ruff lint check:

``` bash
ruff check .
```

Suriin ang formatting:

``` bash
ruff format --check .
```

### Continuous Integration

Ang GitHub Actions workflow ay nagpapatakbo ng lint, format check, at
tests sa sumusunod na matrix:

  Operating system   Python
  ------------------ --------
  Ubuntu 24.04       3.9
  Ubuntu latest      3.11
  Ubuntu latest      3.12
  Windows latest     3.11

Ang CI status ay makikita sa badge sa itaas ng dokumentong ito.

## Project structure

``` text
dirstructgen/
├── .github/
│   └── workflows/
│       └── ci.yml
├── .vscode/
│   ├── launch.json
│   └── settings.json
├── dirstructgen/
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
│   ├── test_core.py
│   └── test_symlink.py
├── .gitignore
├── CHANGELOG.md
├── LICENSE
├── pyproject.toml
└── README.md
```

## Roadmap

Mga ideyang nakatala para sa mga susunod na bersyon:

-   Nested `.gitignore` support.
-   Mas malawak na wildcard at negation pattern support.
-   `--max-depth` option.
-   JSON at plain-text output formats.
-   `--dirs-only` at `--files-only` options.

Ang mga ito ay planado lamang at hindi bahagi ng kasalukuyang
functionality.

## Changelog

Tingnan ang [CHANGELOG.md](CHANGELOG.md) para sa tala ng mga pagbabago
sa bawat bersyon.

## Lisensiya

Ipinamamahagi ang DirStructGen sa ilalim ng **MIT License**. Tingnan ang
[LICENSE](LICENSE) para sa buong teksto ng lisensiya.
