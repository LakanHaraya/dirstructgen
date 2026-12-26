# Wika — Language ng Interface

Ang gabay sa kung paano pinipili ng sangaylikha ang wika ng interface
(help text, error messages, atbp).

## Default — Filipino

**Filipino** ang default na wika. Walang kailangang i-configure.

```bash
sangaylikha --tulong        # Filipino (default)
```

## Pagpapalit ng wika — Paano mag-English

### Para sa isang invocation lang

```bash
sangaylikha -k en --tulong
```

### Para sa isang session

**PowerShell:**

```powershell
$env:LNDH_LANG = "en"
sangaylikha --tulong
```

**Linux o macOS:**

```bash
LNDH_LANG=en sangaylikha --tulong
```

## Detection priority — Alin ang nananaig

Ang wika ay pinipili ayon sa sumusunod na priority:

1. `-k` / `--wika` / `--lang` flag (per-invocation)
2. `LNDH_LANG` environment variable (per-session)
3. Default: **Filipino**

## Tandaan tungkol sa system locale

**Hindi** ginagamit ang system-level locale vars (`LANG`, `LC_ALL`,
`LC_MESSAGES`, `LANGUAGE`). Ito ay Filipino-first na tool para sa
personal na paggamit — ang `LNDH_LANG` lamang ang explicit na
override.

Kung may `LANG=en_US.UTF-8` sa system mo, **Filipino pa rin** ang
default ng sangaylikha.

## Mga language alias — Mga katanggap-tanggap na code

Sinusuportahan din ang mga alias:

- Para sa Filipino: `fil`, `tl`, `tl_PH`, `fil_PH`
- Para sa English: `en`, `en_US`, `en_GB`

---

**Naliligaw?** Tingnan ang [Sintaksis](sintaksis.md) para sa `-k` flag, o [README](../README.md) para sa overview.