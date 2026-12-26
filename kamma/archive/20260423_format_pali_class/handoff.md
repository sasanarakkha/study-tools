# Handoff: Audit of 6-pali-class Study Materials

Completed Phase 2 (Audit) of the thread. No content modifications were made.

## 1. `advanced/` Audit Results (3 files)

| File | Table type | Blank lead col | Col count | Headers? | `.s` count | `.sg` count | Blank headings | Exercise count |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `APC Key to Exercises 30-39.md` | standalone | Yes | 5 | No | 1211 | 10 | 0 | Classes 30-39 |
| `APC Key to Exercises 40-50.md` | standalone | No | 4 | No | 1417 | 0 | 1+ | Classes 40-50 |
| `APC key to idioms.md` | standalone | No | 4 | No | 459 | 0 | 0 | N/A |

*Note: Blank headings like `## ` (with trailing space) were found in `40-50.md`.*

## 2. `suttas/` Audit Results (9 files)

| File | Status | Col count | Headers? | `.s` count | `.sg` count | Wide first col? | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `Asaṅkhata Saṃyutta (SN 43).md` | incomplete | 6 | Yes | 0 | 1 | No | Empty tables |
| `Bojjhaṅgasaṃyutta Saṃyutta (SN 46).md` | incomplete | 6 | Yes | 0 | 1 | No | Empty tables |
| `Khandha Saṃyutta (SN 22).md` | complete | 6 | Yes | 0 | 2008 | No | Comprehensive |
| `Maggasaṃyutta Saṃyutta (SN 45).md` | incomplete | 6 | Yes | 0 | 1 | No | Empty tables |
| `MN 107 gaṇakamoggallānasuttaṃ.md` | complete | 5 | Yes | 1 | 809 | Yes | Blank lead |
| `Nidāna Saṃyutta (SN 12).md` | incomplete | 6 | Yes | 0 | 2 | No | Empty tables |
| `Sacca Saṃyutta (SN 56).md` | complete | 6 | Yes | 0 | 923 | No | Comprehensive |
| `Saḷāyatana Saṃyutta (SN 35).md` | complete | 6 | Yes | 0 | 2132 | No | Comprehensive |
| `Satipaṭṭhāna Saṃyutta (SN 47).md` | incomplete | 6 | Yes | 0 | 1 | No | Empty tables |

## 3. `sbs-per-analysis/` Summary (77 files)

- **Total files:** 77
- **Abbreviation Style:** Heavily favors `.s` (3554 occurrences) over `.sg` (173 occurrences).
- **Files with `.sg` (correct?):** 13 files. The rest are `.s` only.
- **Column count:** Majority have 5 pipes (4 columns). `Pubbakicca Analysis.md` has 6 pipes (5 columns).
- **Headers:** Present in most files.
- **Anomalies:** Google Docs "next chant" links at the end of every file.

## 4. Surprises & Questions
- The `suttas/` directory is split between high-quality complete analysis and totally empty tables.
- `advanced/` files are quite large and have many standalone tables.
- Mixed usage of `.s` vs `.sg` needs a definitive project-wide decision before Phase 5/6.

## 5. Recommended Next Steps
- Reviewer should decide on `.s` vs `.sg` standard.
- Decide whether to fill empty sutta tables now or just flag them.
- Standardize table headers across all directories.

## 6. Draft Future Plan Reference
Draft implementation phases have been written to:
`kamma/threads/20260423_format_pali_class/draft_future_plan.md`
