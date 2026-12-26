# Mga Tuntunin sa Pagbalewala — Ignore Rules

Ang gabay sa kung paano tinutukoy ng sangaylikha ang mga file at
folder na babalewalain. Mahalaga ito kung may mga directory na
hindi mo nais ipakita sa tree documentation.

## Priority — Alin ang mas nananaig

Kung may conflict sa pagitan ng sources, ito ang priority (pinakamataas
sa pinakamababa):

1. **`-i/--isama`** — force-include (nananaig sa lahat)
2. **`-w/--balewala`** — custom exclude patterns
3. **`.gitignore`** — root file lang
4. **Built-in defaults** — pinakamababa

Ang `-i` ay palaging nananaig — kung tumugma ang pattern, isasama ang
entry kahit nasa `DEFAULT_IGNORE`, `.gitignore`, o `-w` pa.

## Built-in defaults — Mga automatic na babalewalain

Ito ang mga pattern na awtomatikong babalewalain, kahit walang
configuration:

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

## Custom patterns (`-w`) — Paano magdagdag ng sariling rules

Dalawang paraan para gamitin ang `-w`:

### Basename match — Pangalan lang

```bash
sangaylikha -w build dist "*.log"
```

Ito ay tumutugma sa **kahit saan** sa tree. Halimbawa, ang `*.log` ay
babalewalain ang lahat ng `.log` files kahit saang depth.

### Path-based match — Specific location

```bash
sangaylikha -w "assets/img/logo.png"
sangaylikha -w "src/lib"
sangaylikha -w "src/*.log"
```

Ito ay **Git-like semantics**:

- **May slash** → root-relative path match
- **Leading slash** (`/file.txt`) → root-only (hindi kasama ang subdirectory)
- **Single-level `*`** → hindi tumutugma sa `/` (hindi kasama ang subdirectory)
- **Backslash** (`\`) → normalized sa `/` (Windows-friendly)

## Force-include (`-i`) — Paano isama ang nasa ignore

Kung may pattern na nasa `DEFAULT_IGNORE` o `.gitignore` pero gusto
mong isama sa output:

```bash
sangaylikha -i .vscode
sangaylikha -i .pio .vscode
sangaylikha -i "src/lib"
```

Ang `-i` ay tumatanggap ng maramihang patterns (space-separated).

### Limitasyon ng `-i`

Ang `-i` ay **per-entry filter**, hindi path traversal. Kung ignored
ang parent directory, hindi narating ang child — kaya hindi ito
ma-force-include ng `-i` nang mag-isa.

**Workaround:** i-include din ang parent:

```bash
sangaylikha -i .vscode -i .vscode/settings.json
```

## Quote ang patterns na may espasyo

Kung may espasyo sa filename o folder name, i-quote:

```bash
sangaylikha -w "spaces in names" "my file.txt"
sangaylikha -l "C:\Users\dima\Documents\My Folder"
```

I-quote din ang glob patterns (`*.log`) upang ang sangaylikha ang
tumugma sa mga pangalan, sa halip na ang shell ang mag-expand.

## Limitasyon — Ano ang hindi pa kayang gawin

Ang kasalukuyang ignore system ay simpleng pattern reader — hindi
ganap na implementasyon ng Git ignore specification:

- **Nested `.gitignore`** — hindi pa binabasa ang `.gitignore` sa subdirectories
- **`**/` wildcards** — hindi pa sinusuportahan (single-level lang)
- **Negation patterns** (`!important.log`) — hindi pa sinusuportahan
- **`--isama` per-entry** — hindi path traversal (kung ignored ang parent, hindi narating ang child)

Tingnan ang [Tatahakin](tatahakin.md) para sa mga pinaplanong pagpapahusay.

---

**Naliligaw?** Tingnan ang [Sintaksis](sintaksis.md) para sa flag details, o [README](../README.md) para sa overview.