# Resulta — Output at Symbolic Links

Ang gabay sa output format ng sangaylikha, kabilang ang behavior ng
symbolic links at output directory.

## Output format — Ano ang nilalaman ng output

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

## Parent directory — Awtomatikong paglikha

Kung ang output path ay nasa directory na hindi pa umiiral, awtomatikong
lilikha ang sangaylikha ng parent directory.

Halimbawa:

```bash
sangaylikha -r docs/PROYEKTO_TREE.md
```

Kung wala pang `docs/` folder, lilikhain ito ng tool.

## Default exclusion — Hindi kasama sa tree

Bilang default, hindi isinasama sa tree ang output file batay sa
basename nito.

Halimbawa, kung ang output ay `DIREKTORYO.md`, hindi ito lalabas sa
tree kahit nasa current directory.

### Isama ang output file

Gamitin ang `--pati-resulta` / `--with-output`:

```bash
sangaylikha -r docs/TREE.md --pati-resulta
```

Ngayon, lalabas ang `TREE.md` sa tree.

## Symbolic links — Paano ipinapakita

Ipinapakita ng sangaylikha ang nested symbolic links bilang link entry
na may target marker:

```text
project/
├── src
│   └── main.py
└── shared -> ../shared
```

**Hindi** sinusundan ng tool ang nested symlinks. Ito ay para
maiwasan ang recursive traversal ng circular links at ang hindi
sinasadyang pagpasok sa ibang directory tree.

### Top-level symlink

Ang tahasang pagbibigay ng top-level scan path (`-l`) ay sinusundan pa
rin kung ito mismo ay symlink. Ito ay dahil tahasang hiniling ng user
na i-scan ang path na iyon.

---

**Naliligaw?** Tingnan ang [Sintaksis](sintaksis.md) para sa `-r` at `--pati-resulta` flags, o [README](../README.md) para sa overview.