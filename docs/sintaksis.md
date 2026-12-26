# Sintaksis — Paggamit ng CLI

Ito ang gabay sa CLI interface ng sangaylikha. Sakop nito ang pagtawag
ng tool, mga available na opsiyon, exit codes, at mga karaniwang
halimbawa. Kung bago ka sa tool, simulan sa
[Mabilisang paggamit](../README.md#mabilisang-paggamit) muna.

## Paggamit — Paano tumawag ng tool

Ang pangunahing paraan para tumawag ng sangaylikha:

```
sangaylikha [MGA OPSIYON]...
sangaylikha {? | (-t | -h | --tulong) [PAKSA]}
```

**Notasyon:**  
`[...]` = opsiyonal   
`<...>` = kinakailangan  
`|` = alternatibo   
`...` = mauulit

## Mga anyo ng invocation — Kailan gagamitin

Karaniwang paraan para tawagin ang tool:

```bash
sangaylikha                        # default: i-scan ang root, DIREKTORYO.md
sangaylikha [MGA OPSIYON]...       # may flags
sangaylikha ?                      # quick help
sangaylikha --tulong               # full help
sangaylikha --tulong <PAKSA>       # option-specific help
sangaylikha -v                     # bersiyon
```

## Mga opsiyon — Ano ang available

Lahat ng flag na tumatanggap ng value o umaakto bilang switch:

| Maikling flag | Filipino option | English alias | Paglalarawan |
|---|---|---|---|
| `-l` | `--landas` | `--path` | Target na direktoryo. Default: `.` |
| `-r` | `--resulta` | `--output` | Output markdown file. Default: `DIREKTORYO.md` |
| `-w` | `--balewala` | `--ignore` | Karagdagang pangalan o pattern na hindi isasama |
| `-i` | `--isama` | `--include` | Force-include patterns (override lahat ng ignore) |
| `-p` | `--pamagat` | `--title` | Pamagat sa Markdown |
| `-t`, `-h` | `--tulong` | `--help` | Ipakita ang help |
| `-v` | `--bersiyon` | `--version` | Ipakita ang bersiyon |
| `-k` | `--wika` | `--lang` | Wika ng interface: `auto`, `en`, `fil` |
| — | `--huwag-gitignore` | `--no-gitignore` | Huwag basahin ang root `.gitignore` |
| — | `--pati-resulta` | `--with-output` | Isama ang output file sa tree |
| — | `--masalita` | `--verbose` | Ipakita ang context help bago bumuo ng tree |

Para sa detalye ng bawat option, gamitin ang option-specific help:

```bash
sangaylikha --tulong landas
sangaylikha -t resulta
```

Para sa ignore patterns at priority, tingnan ang [Balewala](balewala.md).

## Exit codes — Ano ang ibig sabihin ng numero

| Code | Kahulugan |
|---|---|
| `0` | Success — nalikha ang output |
| `1` | Error — hindi natagpuan ang path, invalid flag, atbp. |

## Halimbawa — Mga karaniwang gamit

### Simpleng scan

```bash
sangaylikha
```

Gumagawa ng `DIREKTORYO.md` mula sa kasalukuyang directory.

### I-scan ang partikular na directory

```bash
sangaylikha -l ./src
```

### May custom title at output file

```bash
sangaylikha -l src/ -r docs/TREE.md -p "Estruktura ng Proyekto"
```

### I-ignore ang mga karagdagang pattern

```bash
sangaylikha -w build dist "*.log" "*.tmp"
```

### Force-include ang `.vscode` (nasa default ignore)

```bash
sangaylikha -i .vscode
```

### English mode

```bash
sangaylikha -k en --tulong
```

### Ipakita ang current setup (context help)

```bash
sangaylikha --masalita -l src/ -r out.md
```

---

**Naliligaw?** Tingnan ang [README](../README.md) para sa overview, o [Balewala](balewala.md) para sa ignore rules.