# sangaylikha

[![CI](https://github.com/LakanHaraya/sangaylikha/actions/workflows/ci.yml/badge.svg)](https://github.com/LakanHaraya/sangaylikha/actions/workflows/ci.yml)
[![Version](https://img.shields.io/github/v/tag/LakanHaraya/sangaylikha)](https://github.com/LakanHaraya/sangaylikha/tags)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-purple)](https://github.com/LakanHaraya/sangaylikha)
[![Dependencies](https://img.shields.io/badge/dependencies-zero-brightgreen)](https://github.com/LakanHaraya/sangaylikha)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Ang **sangaylikha** ay isang zero-runtime-dependency Python CLI na sumusuri ng directory at gumagawa ng Markdown tree structure. Filipino-muna: Filipino ang default na wika at ang mga pangunahing command.

## Mga tampok

- Bumubuo ng nababasang directory tree sa Markdown.
- Filipino ang default na wika; English ay available bilang explicit override.
- Awtomatikong kumukuha ng ignore patterns mula sa root `.gitignore`.
- Path-based ignore patterns (Git-like), may glob support.
- Force-include patterns (`-i/--isama`).
- Ipinapakita ang symbolic links bilang `link -> target` (hindi sinusundan).
- Lumilikha ng output directory kung hindi pa ito umiiral.

## Mga kinakailangan

- Python **3.11 o mas bago**.
- `pip` para sa installation.

Walang third-party runtime dependency ang sangaylikha. Ginagamit lamang nito ang Python standard library.

## Installation

```bash
git clone https://github.com/LakanHaraya/sangaylikha.git
cd sangaylikha
python -m pip install -e .
```

Pagkatapos, maaari nang gamitin ang `sangaylikha` command:

```bash
sangaylikha --tulong
```

Para sa development setup (tests, lint), tingnan ang [Pagpapaunlad](docs/pagpapaunlad.md).

## Mabilisang paggamit

```bash
sangaylikha                        # default: i-scan ang ., DIREKTORYO.md
sangaylikha -l ./src               # i-scan ang ./src
sangaylikha -l src/ -r docs/TREE.md -p "Estruktura ng Proyekto"
sangaylikha -i .vscode             # force-include .vscode
sangaylikha ?                      # quick help
sangaylikha --tulong               # full help
```

## Dokumentasyon

Masusing gabay para sa bawat aspekto ng tool:

| Dokumento | Nilalaman |
|---|---|
| [Sintaksis](docs/sintaksis.md) | Paggamit, options table, exit codes, halimbawa |
| [Balewala](docs/balewala.md) | Ignore rules, priority, patterns, limitations |
| [Wika](docs/wika.md) | Language detection, override, aliases |
| [Resulta](docs/resulta.md) | Output format, symbolic links, output directory |
| [Pagpapaunlad](docs/pagpapaunlad.md) | Development setup, tests, CI, project structure, pag-aambag |
| [Tatahakin](docs/tatahakin.md) | Roadmap — planado, isinasaalang-alang, wala sa saklaw |

## Changelog

Tingnan ang [CHANGELOG.md](CHANGELOG.md) para sa tala ng mga pagbabago sa bawat bersiyon.

## Lisensiya

Ipinamamahagi ang sangaylikha sa ilalim ng **MIT License**. Tingnan ang [LICENSE](LICENSE) para sa buong teksto.