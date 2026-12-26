# Spec: Format & Integrate 6-pali-class Study Materials

## Overview

Three Pāḷi study material directories added to `docs/6-pali-class/` at commit `71c840b` need formatting alignment with the project's canonical format (`docs/bpc_key/2_class.md`). This is a reformatting-only task — no content is to be created, removed, or changed in meaning.

## Directories in Scope

- `docs/6-pali-class/advanced/` (3 files — APC Key to Exercises)
- `docs/6-pali-class/suttas/` (10 files — sutta analysis)
- `docs/6-pali-class/sbs-per-analysis/` (74 files — SBS chant analysis)

## What It Should Do

Reformat all files to match canonical structure:
- Standalone 4-col tables per exercise: `Pāli | POS | Grammar | English`
- Grammar abbreviations: `masc.nom.sg` / `nt.acc.pl` — never `.s` alone for singular
- Bold English translation below each table
- No leading blank columns, no mega-tables, no blank headings

## Constraints

- **DATA PRESERVATION (CRITICAL)**: No data removed. Compare script (`scripts/compare_pali_sources.py`) must report "ok" after every change.
- All changes automated via scripts, not manual edits.
- Fish shell environment — no heredocs.

## How We'll Know It's Done

1. `compare_pali_sources.py` reports zero data loss vs commit `71c840b`
2. Spot-check files match canonical format
3. MkDocs site builds without errors

## What's Not Included

- Content creation (sutta files with no analysis tables are flagged, not filled)
- Navigation or mkdocs.yml changes beyond what's needed
- Linguistic corrections
