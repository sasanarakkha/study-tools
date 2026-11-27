# Handoff: make the pali-class word tables and sutta links pass verification

**Created:** 2026-11-25
**Status:** open — data correction only. The verifier scripts are finished and must not be weakened.
**Scope:** `docs/6-pali-class/sbs-per-analysis/`, `docs/6-pali-class/suttas/`, `docs/6-pali-class/bhikkhu-patimokkha/`, `data/patimokkha_word_by_word.tsv`, and the six DN links listed below.

## Goal

Make both verifiers exit 0 without changing what they accept:

```bash
uv run python scripts/verify_key.py           # currently 357 findings
uv run python scripts/check_sutta_links.py    # currently 6 failed anchors
```

`scripts/verify_key.py --dpd` is advisory and is **not** part of the exit code. Its report is written to `temp/key_dpd_report.tsv`; use it to decide doubtful forms, not as a second gate.

## Ground rules

- Never remove data from `docs/`. Rearrange and correct; do not drop derivations, alternative readings, or glosses.
- `docs/6-pali-class/bhikkhu-patimokkha/` is generated. Fix `data/patimokkha_word_by_word.tsv`, then run `bash scripts/pat_preprocessing.sh` and commit the TSV and the regenerated pages together.
- `scripts/verify_key.py` and `scripts/check_sutta_links.py` are the contract. Do not add a token to a vocabulary list just to silence a finding; fix the cell or, if the check itself is wrong, say so in the thread before changing it.
- No two findings edit the same source cell. A POS finding and a Grammar finding on one row are two cells, so they are fine; the script suppresses the letter part of a `stray` finding when a `word` finding owns that cell.
- Line numbers drift after edits. Use the word and the current cell text to locate each row.
- For any suspicious Pāḷi form, grammar tag, root or compound type, check DPD before changing it: `uv run python kamma/edits/scripts/dpd_lookup.py <lemma>`, or sqlite on `/Users/deva/Documents/dpd-db/dpd.db`.
- Re-run both verifiers after each batch. The acceptance condition is the pair of commands above exiting 0, plus `uv run pytest tests/ -q`.

## Baseline

| Source | Path | Findings |
| --- | --- | ---: |
| `per` | `docs/6-pali-class/sbs-per-analysis/` | 163 |
| `sutta` | `docs/6-pali-class/suttas/` | 143 |
| `pat` | `docs/6-pali-class/bhikkhu-patimokkha/` (generated) | 23 |
| `tsv` | `data/patimokkha_word_by_word.tsv` (source of `pat`) | 28 |
| **Total** | | **357** |

Most `pat` and `tsv` rows describe the same data, but not all: the three double-space grammar cells, the `√ar  (move, attain)` root and the short row exist only in the TSV (the page generator collapses whitespace), so a TSV fix can leave a page row behind until the pages are regenerated.

## Main defect classes and the likely fix

1. **English gloss in the Grammar column (`per`).** A row such as `| dukkha- | noun | discomfort, suffering, pain, unease | something unsatisfactory |` has the gloss in the Grammar cell; the real tag is gone. Restore POS + Grammar from DPD and the surrounding rows, and keep the gloss in English (merge with the existing English cell if both are glosses).
2. **Abbreviation drift in POS (`per`, `sutta`, `pat`, `tsv`).** Examples: `v.caus` → `verb` (put `caus` in the Grammar tag), `v.pass` → `verb` (put `pass` in the Grammar tag), `n. abstr` → `noun`, `verbinf` → `verb`, `pt` → `pp`, `pn` → `pron`, `idioṃ` → `idiom`, `prom` → `pron`, `nou` → `noun`, `veerb` → `verb`, `insd` → `ind`, `?` → the actual POS.
   Cells such as `m.n.s`, `m.ac.s`, `nt.n.s` are POS findings with an empty Grammar cell: fix the POS to the part of speech (`noun`, `adj`, …) and move the tag to Grammar. `f.n.sg` is a Grammar finding in the right column: fix it to `fem.nom.sg`. `per-19-anupubba-sikkha.md:618` is a merged row — `| evameva | kho | ind | in the same way |` has `kho` in the POS column. Replace the POS cell with `ind` (and set Grammar to `adv` if intended), then add a separate `| kho | ind | emph | indeed |` row. The `nt.acc.ag` cell (not `masc.acc.ag`) is a typo for `nt.acc.sg`.
3. **Malformed grammar tags (`sutta`, `per`).** Examples: `masc.nomsg` → `masc.nom.sg`, `masc.acc.g` / `masc.acc.ag` → `masc.acc.sg` or `nt.acc.sg` as the row requires, `masc.gensg` → `masc.gen.sg`, `masc.genb.sg` → `masc.gen.sg`, `masc. nom.sg` / `nt. loc.sg` → no space, `abs.` / `adv.` / `interr.` / `fem.gen.sg.` → no trailing dot, `masc.nompl` → `masc.nom.pl`, `x.pl` → `x.nom.pl`, `masc.voc` / `masc.voc,sg` → `masc.voc.sg` (DPD decides sg/pl), bare `abl` → add the case and number, `opt.reflex.3rd.sg` is already accepted (normalise to `opt.reflx.3rd.sg` only if you want consistency), `opt.3rd.sg\`` and `fem.instr.sg\*` → remove the stray backslash/backtick. For a cell that stacks alternatives with a dot (`masc.fem.nom`, `fem.nom.acc`, `masc.x.pl`), replace the dot between alternatives with a slash: `masc/fem.nom.sg`, `fem.nom/acc.sg`. A trailing `?` is accepted (`masc.voc.sg?`).
4. **POS gender instead of a part of speech (`pat`, `tsv`, a few `sutta`).** `masc`, `fem`, `nt` in the POS column are grammar values in the wrong column. Use DPD (`noun`, `adj`, `pp`, …); the Grammar cell already carries the gender for these rows.
5. **Root format (`pat`, `tsv`).** `√sad` needs a gloss: `√sad (… )`. `√ar  (move, attain)` has a double space.
6. **Compound type (`pat`, `tsv`).** `fem acc sg of seyyā` is grammar text in `compound_type`; move it to `grammar` and leave the compound cell empty. `comp verb` is not a compound type; clear the cell. `kāraya + māna` is a construction, not a compound; clear it. `unelided accusative tappurisa` is allowed and stays.
7. **Short TSV row.** The row at `tsv:6919` has 19 cells, expected 21. Restore the two missing trailing cells from the sheet.
8. **English translation rows inside tables (`per`, `pubbakicca-analysis.md`).** 24 rows hold a full English sentence in the Pāḷi column with empty POS and Grammar, one per table. Do not fill POS/Grammar — that would invent analysis. Move each translation out of the table as a bold line, the pattern `generate_patimokkha.py` uses (`**translation**`). The new `word` check catches the three of them that the old stray check missed, and one genuinely empty lemma cell at `per-55-karaniya-metta-sutta.md:20` (add the missing word).
9. **DN link anchors.** The six links below use `#dn16.21`-style fragments, but the page ids are `16.21`, `22.4.5.4`, `33.8` — no `dn` prefix. The page JS (`extra.js` → `applyIndependentHighlight`) looks up `document.getElementById(id)` with no prefix stripping, so the fragment does not resolve. Drop the `dn` prefix in the links and update `kamma/tech.md` → Sutta Reference Links, which currently states the prefixed form.

`abs.caus` and `ger.caus` are accepted; only the spaced spellings `abs. caus` / `abs caus` need normalising.

## Link failures

`uv run python scripts/check_sutta_links.py`: 178 links, 42 pages, 6 failed.

| Link | Used in |
| --- | --- |
| `https://s.dhamma.gift/dn/dn16/index.html#dn16.21` | `per-20-requisites-for-awakening.md`, `per-30-the-buddhas-final-instruction.md` |
| `https://s.dhamma.gift/dn/dn16/index.html#dn16.27` | `per-74-the-highest-honour-and-aspirations.md` |
| `https://s.dhamma.gift/dn/dn16/index.html#dn16.36` | `per-30-the-buddhas-final-instruction.md` |
| `https://s.dhamma.gift/dn/dn16/index.html#dn16.37` | `per-38-recollection-of-impermanence.md`, `per-69-pamsu-kula.md` |
| `https://s.dhamma.gift/dn/dn22/index.html#dn22.4.5.4` | `per-22-the-noble-eightfold-path.md` |
| `https://s.dhamma.gift/dn/dn33/index.html#dn33.8` | `per-66-vipassana-bhumi-patho.md` |

## Full findings

Each row is one gating finding; no two findings edit the same source cell. `Location` is the file and physical line in the source. For `pat` it names the generated page — fix the matching row in the TSV. The `Finding` column is verbatim from the verifier.

## `per` — docs/6-pali-class/sbs-per-analysis

| Location | Check | Finding |
| --- | --- | --- |
| `docs/6-pali-class/sbs-per-analysis/per-06-salutation-to-the-triple-gem.md:14` | `pos` | 'idioṃ' in 'idioṃ' (ceva) |
| `docs/6-pali-class/sbs-per-analysis/per-06-salutation-to-the-triple-gem.md:301` | `pos` | 'm.ac.s' in 'm.ac.s' (yam-(p)-icchaṃ) |
| `docs/6-pali-class/sbs-per-analysis/per-06-salutation-to-the-triple-gem.md:329` | `pos` | 'm.n.s' in 'm.n.s' (upādānakkhandho) |
| `docs/6-pali-class/sbs-per-analysis/per-06-salutation-to-the-triple-gem.md:331` | `pos` | 'm.n.s' in 'm.n.s' (upādānakkhandho) |
| `docs/6-pali-class/sbs-per-analysis/per-06-salutation-to-the-triple-gem.md:333` | `pos` | 'm.n.s' in 'm.n.s' (upādānakkhandho) |
| `docs/6-pali-class/sbs-per-analysis/per-06-salutation-to-the-triple-gem.md:335` | `pos` | 'm.n.s' in 'm.n.s' (upādānakkhandho) |
| `docs/6-pali-class/sbs-per-analysis/per-06-salutation-to-the-triple-gem.md:337` | `pos` | 'm.n.s' in 'm.n.s' (upādānakkhandho) |
| `docs/6-pali-class/sbs-per-analysis/per-08-respect-for-the-dhamma.md:57` | `pos` | 'nt' in 'nt' (mahattam-) |
| `docs/6-pali-class/sbs-per-analysis/per-14-from-the-elder-parapariya.md:36` | `pos` | 'nt.n.s' in 'nt.n.s' (sītavātaparittāṇaṃ) |
| `docs/6-pali-class/sbs-per-analysis/per-14-from-the-elder-parapariya.md:40` | `pos` | 'nt.n.s' in 'nt.n.s' (hirikopīnachādanaṃ) |
| `docs/6-pali-class/sbs-per-analysis/per-16-miscellaneous-verses.md:77` | `pos` | 'v' in 'v+ind' (m'āhu) |
| `docs/6-pali-class/sbs-per-analysis/per-16-miscellaneous-verses.md:256` | `pos` | 'm', 'imp' in 'ind+m+imp' (mā pamād'attha) |
| `docs/6-pali-class/sbs-per-analysis/per-17-a-single-excellent-night.md:47` | `pos` | 'masc' in 'masc' (vidvā) |
| `docs/6-pali-class/sbs-per-analysis/per-18-setting-in-motion-the-wheel-of-dhamma.md:15` | `pos` | 'masc' in 'masc' (pabbajitena) |
| `docs/6-pali-class/sbs-per-analysis/per-18-setting-in-motion-the-wheel-of-dhamma.md:391` | `pos` | 'verbaor.1.s' in 'verbaor.1.s' (paccaññāsiṃ) |
| `docs/6-pali-class/sbs-per-analysis/per-19-anupubba-sikkha.md:95` | `pos` | 'idioṃ' in 'idioṃ' (aparena samayena) |
| `docs/6-pali-class/sbs-per-analysis/per-19-anupubba-sikkha.md:618` | `pos` | 'kho' in 'kho' (evameva) |
| `docs/6-pali-class/sbs-per-analysis/per-19-anupubba-sikkha.md:774` | `pos` | 'v', 'pn' in 'v + pn' (ehi tvaṃ) |
| `docs/6-pali-class/sbs-per-analysis/per-19-anupubba-sikkha.md:809` | `pos` | 'v.caus' in 'v.caus' (na-uppādessāmi) |
| `docs/6-pali-class/sbs-per-analysis/per-19-anupubba-sikkha.md:994` | `pos` | 'v.caus' in 'v.caus' (upaṭṭhapetvā) |
| `docs/6-pali-class/sbs-per-analysis/per-23-mindfulness-of-breathing.md:85` | `pos` | 'v.caus' in 'v.caus' (upaṭṭhapetvā) |
| `docs/6-pali-class/sbs-per-analysis/per-23-mindfulness-of-breathing.md:173` | `pos` | 'prp.caus' in 'prp.caus' (passambhayaṃ) |
| `docs/6-pali-class/sbs-per-analysis/per-23-mindfulness-of-breathing.md:183` | `pos` | 'prp.caus' in 'prp.caus' (passambhayaṃ) |
| `docs/6-pali-class/sbs-per-analysis/per-26-the-four-great-references.md:173` | `pos` | 'pn' in 'ind+pn' (h'etaṃ) |
| `docs/6-pali-class/sbs-per-analysis/per-27-principles-of-cordiality.md:12` | `pos` | 'idioṃ' in 'idioṃ' (ekaṃ samayaṃ) |
| `docs/6-pali-class/sbs-per-analysis/per-27-principles-of-cordiality.md:119` | `pos` | 'idioṃ' in 'idioṃ' (āvi ceva raho ca) |
| `docs/6-pali-class/sbs-per-analysis/per-27-principles-of-cordiality.md:142` | `pos` | 'idioṃ' in 'idioṃ' (āvi ceva raho ca) |
| `docs/6-pali-class/sbs-per-analysis/per-29-striving-according-to-the-dhamma.md:286` | `pos` | 'pt' in 'pt' (bhavissanti) |
| `docs/6-pali-class/sbs-per-analysis/per-31-the-four-requisites.md:63` | `pos` | 'v.caus' in 'v.caus' (na-uppādessāmi) |
| `docs/6-pali-class/sbs-per-analysis/per-40-anatta-lakkhana-sutta.md:52` | `pos` | 'idioṃ' in 'idioṃ' (h'idaṃ) |
| `docs/6-pali-class/sbs-per-analysis/per-40-anatta-lakkhana-sutta.md:59` | `pos` | 'v.pass' in 'v.pass' (labbhetha) |
| `docs/6-pali-class/sbs-per-analysis/per-40-anatta-lakkhana-sutta.md:83` | `pos` | 'v.pass' in 'v.pass' (no labbhati) |
| `docs/6-pali-class/sbs-per-analysis/per-40-anatta-lakkhana-sutta.md:188` | `pos` | 'verbinf' in 'verbinf' (samanupassituṃ) |
| `docs/6-pali-class/sbs-per-analysis/per-40-anatta-lakkhana-sutta.md:362` | `pos` | 'v.pass' in 'v.pass' (vimuccati) |
| `docs/6-pali-class/sbs-per-analysis/per-40-anatta-lakkhana-sutta.md:382` | `pos` | 'n.' in 'n. abstr' (itthattāyā'ti) |
| `docs/6-pali-class/sbs-per-analysis/per-41-aditta-pariyaya-sutta.md:52` | `pos` | 'idioṃ' in 'idioṃ' (yampidaṃ) |
| `docs/6-pali-class/sbs-per-analysis/per-41-aditta-pariyaya-sutta.md:63` | `pos` | 'idioṃ' in 'idioṃ' (tam'pi) |
| `docs/6-pali-class/sbs-per-analysis/per-41-aditta-pariyaya-sutta.md:177` | `pos` | 'idioṃ' in 'idioṃ' (yampidaṃ) |
| `docs/6-pali-class/sbs-per-analysis/per-41-aditta-pariyaya-sutta.md:220` | `pos` | 'v.pass' in 'v.pass' (vimuccati) |
| `docs/6-pali-class/sbs-per-analysis/per-54-ratana-sutta.md:49` | `pos` | 'v.caus' in 'v.caus' (nisāmetha) |
| `docs/6-pali-class/sbs-per-analysis/per-56-khandha-parittam.md:98` | `pos` | 'v.refl' in 'v.refl' (agamā) |
| `docs/6-pali-class/sbs-per-analysis/per-59-bojjhanga-parittam.md:134` | `pos` | 'masc' in 'masc' (anuppatti-) |
| `docs/6-pali-class/sbs-per-analysis/per-63-jaya-parittam.md:53` | `pos` | 'verbimp.reflx.2.s' in 'verbimp.reflx.2.s' (jayassu) |
| `docs/6-pali-class/sbs-per-analysis/per-66-vipassana-bhumi-patho.md:167` | `pos` | 'm.abl.s' in 'm.abl.s' (asesa-virāga-nirodhā) |
| `docs/6-pali-class/sbs-per-analysis/per-71-sharing-of-all-merits.md:112` | `pos` | '?' in '?' (tesāsāṃ) |
| `docs/6-pali-class/sbs-per-analysis/per-01-dedication-of-offerings.md:46` | `grammar` | '1.nom.' in '1.nom.' (mayaṃ) |
| `docs/6-pali-class/sbs-per-analysis/per-01-dedication-of-offerings.md:126` | `grammar` | 'adv.' in 'adv.' (sammā-) |
| `docs/6-pali-class/sbs-per-analysis/per-02-preliminary-homage.md:19` | `grammar` | 'ref.imp.1.pl' in 'ref.imp.1.pl' (karomase) |
| `docs/6-pali-class/sbs-per-analysis/per-03-homage-to-the-buddha.md:13` | `grammar` | 'ref.pr.1.pl' in 'ref.pr.1.pl' (karomase) |
| `docs/6-pali-class/sbs-per-analysis/per-04-homage-to-the-dhamma.md:13` | `grammar` | 'imp.ref.pr.1.pl' in 'imp.ref.pr.1.pl' (karomase) |
| `docs/6-pali-class/sbs-per-analysis/per-05-homage-to-the-sangha.md:13` | `grammar` | 'imp.ref.pr.1.pl' in 'imp.ref.pr.1.pl' (karomase) |
| `docs/6-pali-class/sbs-per-analysis/per-06-salutation-to-the-triple-gem.md:178` | `grammar` | 'masc.instr.sg.' in 'masc.instr.sg.' (vandayatā) |
| `docs/6-pali-class/sbs-per-analysis/per-06-salutation-to-the-triple-gem.md:258` | `grammar` | 'f.n.sg' in 'f.n.sg' (jāti) |
| `docs/6-pali-class/sbs-per-analysis/per-06-salutation-to-the-triple-gem.md:269` | `grammar` | 'discomfort', 'suffering', 'pain', 'unease' in 'discomfort, suffering, pain, unease' (dukkha-) |
| `docs/6-pali-class/sbs-per-analysis/per-06-salutation-to-the-triple-gem.md:461` | `grammar` | 'opt.ref.3.sg' in 'opt.ref.3.sg' (paññāyethā'ti) |
| `docs/6-pali-class/sbs-per-analysis/per-07-the-buddhas-first-exclamation.md:35` | `grammar` | 'adv.' in 'adv.' (puna) |
| `docs/6-pali-class/sbs-per-analysis/per-07-the-buddhas-first-exclamation.md:50` | `grammar` | 'imper.3.sg' in 'imper.3.sg' (ajjhagā) |
| `docs/6-pali-class/sbs-per-analysis/per-09-going-to-true-and-false-refuges.md:80` | `grammar` | 'nom.acc.sg' in 'nom.acc.sg' (ariyaṃ-) |
| `docs/6-pali-class/sbs-per-analysis/per-15-on-protection.md:11` | `grammar` | 'emp' in 'emp' (handa) |
| `docs/6-pali-class/sbs-per-analysis/per-15-on-protection.md:14` | `grammar` | 'fem nom pl' in 'fem nom pl' (gāthāyo) |
| `docs/6-pali-class/sbs-per-analysis/per-16-miscellaneous-verses.md:72` | `grammar` | 'before', 'previously', 'formerly', 'in the past', 'in a' in 'before, previously, formerly, in the past, in a' (pubbe) |
| `docs/6-pali-class/sbs-per-analysis/per-16-miscellaneous-verses.md:79` | `grammar` | 'from loc. sg.' in 'from loc. sg.' (majjhe) |
| `docs/6-pali-class/sbs-per-analysis/per-16-miscellaneous-verses.md:150` | `grammar` | 'who has missed the chance', 'who lost the' in 'who has missed the chance, who lost the' (khaṇ'ātītā) |
| `docs/6-pali-class/sbs-per-analysis/per-16-miscellaneous-verses.md:205` | `grammar` | 'emph.' in 'emph.' (eva) |
| `docs/6-pali-class/sbs-per-analysis/per-16-miscellaneous-verses.md:239` | `grammar` | 'from ger' in 'from ger' (upādāya) |
| `docs/6-pali-class/sbs-per-analysis/per-17-a-single-excellent-night.md:34` | `grammar` | 'in each and every case', 'lit. there and there ind' in 'in each and every case, lit. there and there ind' (tattha tattha) |
| `docs/6-pali-class/sbs-per-analysis/per-17-a-single-excellent-night.md:68` | `grammar` | 'nt.nom.sg.' in 'nt.nom.sg.' (saṅgaran-) |
| `docs/6-pali-class/sbs-per-analysis/per-17-a-single-excellent-night.md:83` | `grammar` | 'nt.acc.sg.' in 'nt.acc.sg.' (ahorattam-) |
| `docs/6-pali-class/sbs-per-analysis/per-18-setting-in-motion-the-wheel-of-dhamma.md:136` | `grammar` | 'discomfort', 'suffering', 'pain', 'unease' in 'discomfort, suffering, pain, unease' (dukkha-) |
| `docs/6-pali-class/sbs-per-analysis/per-18-setting-in-motion-the-wheel-of-dhamma.md:168` | `grammar` | 'm.acc.sg' in 'm.acc.sg' (yam-(p)-icchaṃ) |
| `docs/6-pali-class/sbs-per-analysis/per-18-setting-in-motion-the-wheel-of-dhamma.md:248` | `grammar` | 'from loc.sg' in 'from loc.sg' (pubbe) |
| `docs/6-pali-class/sbs-per-analysis/per-18-setting-in-motion-the-wheel-of-dhamma.md:286` | `grammar` | 'nt.acc.sg.' in 'nt.acc.sg.' (dukkhaṃ) |
| `docs/6-pali-class/sbs-per-analysis/per-19-anupubba-sikkha.md:189` | `grammar` | 'imp.ref.2.sg' in 'imp.ref.2.sg' (sikkhassu) |
| `docs/6-pali-class/sbs-per-analysis/per-19-anupubba-sikkha.md:378` | `grammar` | 'timely', 'at the right moment', 'at a suitable time', 'at' in 'timely, at the right moment, at a suitable time, at' (kālena) |
| `docs/6-pali-class/sbs-per-analysis/per-19-anupubba-sikkha.md:421` | `grammar` | 'oil', 'unguent', 'ointment', 'cosmetics', 'make-up' in 'oil, unguent, ointment, cosmetics, make-up' (vilepana-) |
| `docs/6-pali-class/sbs-per-analysis/per-19-anupubba-sikkha.md:560` | `grammar` | 'taking bribes', 'bribery', 'corruption', 'crooked' in 'taking bribes, bribery, corruption, crooked' (ukkoṭana-) |
| `docs/6-pali-class/sbs-per-analysis/per-19-anupubba-sikkha.md:830` | `grammar` | 'imp.sg.sg' in 'imp.sg.sg' (viharāhi) |
| `docs/6-pali-class/sbs-per-analysis/per-19-anupubba-sikkha.md:1168` | `grammar` | 'exhaustion', 'extinction', 'depletion' in 'exhaustion (of), extinction (of), depletion (of)' (khaya-) |
| `docs/6-pali-class/sbs-per-analysis/per-22-the-noble-eightfold-path.md:47` | `grammar` | 'cessation of suffering', 'disappearance of' in 'cessation of suffering, disappearance of' (dukkhanirodha-) |
| `docs/6-pali-class/sbs-per-analysis/per-22-the-noble-eightfold-path.md:67` | `grammar` | 'goodwill', 'kindness', 'friendliness', 'benevolence' in 'goodwill, kindness, friendliness, benevolence' (abyāpāda-) |
| `docs/6-pali-class/sbs-per-analysis/per-22-the-noble-eightfold-path.md:359` | `grammar` | 'just in front of', 'just before', 'previous' in 'just in front of, just before, previous' (pubb'eva) |
| `docs/6-pali-class/sbs-per-analysis/per-22-the-noble-eightfold-path.md:363` | `grammar` | 'mental poise', 'mental balance', 'equanimity' in 'mental poise, mental balance, equanimity' (upekkhā-) |
| `docs/6-pali-class/sbs-per-analysis/per-22-the-noble-eightfold-path.md:364` | `grammar` | 'mindfulness', 'presence', 'recollection' in 'mindfulness, presence, recollection' (sati-) |
| `docs/6-pali-class/sbs-per-analysis/per-24-dependent-origination.md:45` | `grammar` | 'pain and stress', 'physical pain and mental' in 'pain and stress, physical pain and mental' (dukkhadomanass-) |
| `docs/6-pali-class/sbs-per-analysis/per-24-dependent-origination.md:84` | `grammar` | 'cessation of suffering', 'disappearance of' in 'cessation of suffering, disappearance of' (dukkhanirodha-) |
| `docs/6-pali-class/sbs-per-analysis/per-24-dependent-origination.md:383` | `grammar` | 'in two ways', 'as of two kinds', 'in a twofold' in 'in two ways; as of two kinds; in a twofold' (duvidhena –) |
| `docs/6-pali-class/sbs-per-analysis/per-24-dependent-origination.md:579` | `grammar` | 'view', 'belief', 'opinion', 'concept', 'theory' in 'view, belief, opinion, concept, theory' (diṭṭhi-) |
| `docs/6-pali-class/sbs-per-analysis/per-25-the-dhamma-in-brief.md:53` | `grammar` | 'opt.ref.1.sg' in 'opt.ref.1.sg' (vihareyyaṃ-) |
| `docs/6-pali-class/sbs-per-analysis/per-25-the-dhamma-in-brief.md:66` | `grammar` | 'fem.v.sg' in 'fem.v.sg' (gotamī) |
| `docs/6-pali-class/sbs-per-analysis/per-27-principles-of-cordiality.md:80` | `grammar` | 'even so much as', 'even with', 'even down to' in 'even so much as, even with, even down to' (antamaso) |
| `docs/6-pali-class/sbs-per-analysis/per-27-principles-of-cordiality.md:82` | `grammar` | 'gone completely into', '” included in' in 'gone completely into,” included in' (pariyāpanna-) |
| `docs/6-pali-class/sbs-per-analysis/per-27-principles-of-cordiality.md:89` | `grammar` | 'not for onself dividing', 'without reservations' in 'not for onself dividing, without reservations,' (appaṭivibhatta-) |
| `docs/6-pali-class/sbs-per-analysis/per-27-principles-of-cordiality.md:111` | `grammar` | 'perfect peace of mind', 'stability of mind' in 'perfect peace of mind, stability of mind' (samādhi-) |
| `docs/6-pali-class/sbs-per-analysis/per-27-principles-of-cordiality.md:138` | `grammar` | 'view', 'belief', 'opinion', 'concept', 'theory' in 'view, belief, opinion, concept, theory, opinion' (diṭṭhi-) |
| `docs/6-pali-class/sbs-per-analysis/per-27-principles-of-cordiality.md:157` | `grammar` | 'pl' in 'pl' (cha) |
| `docs/6-pali-class/sbs-per-analysis/per-28-principles-of-non-decline.md:82` | `grammar` | 'like', 'according to', 'on account of', 'because of' in 'like, as, according to, on account of, because of' (yathā-) |
| `docs/6-pali-class/sbs-per-analysis/per-28-principles-of-non-decline.md:174` | `grammar` | 'inter' in 'inter' (kinti) |
| `docs/6-pali-class/sbs-per-analysis/per-30-the-buddhas-final-instruction.md:52` | `grammar` | 'after the passing', 'after the lapse' in 'after the passing (of), after the lapse (of)' (accayena) |
| `docs/6-pali-class/sbs-per-analysis/per-31-the-four-requisites.md:28` | `grammar` | 'that which arouses shyness', 'private shameful' in 'that which arouses shyness, private shameful' (hirikopīna-) |
| `docs/6-pali-class/sbs-per-analysis/per-31-the-four-requisites.md:93` | `grammar` | 'inclement weather', 'harsh climate' in 'inclement weather, harsh climate' (utuparissaya-) |
| `docs/6-pali-class/sbs-per-analysis/per-31-the-four-requisites.md:95` | `grammar` | 'privacy', 'seclusion', 'solitude' in 'privacy, seclusion, solitude' (paṭisallāna-) |
| `docs/6-pali-class/sbs-per-analysis/per-31-the-four-requisites.md:96` | `grammar` | 'enjoyment', 'delight', 'pleasureenjoyment' in 'enjoyment, delight, pleasureenjoyment' (ārāma-) |
| `docs/6-pali-class/sbs-per-analysis/per-34-the-divine-abidings.md:13` | `grammar` | 'nt.i.sg' in 'nt.i.sg' (sahagatena) |
| `docs/6-pali-class/sbs-per-analysis/per-34-the-divine-abidings.md:14` | `grammar` | 'nt.i.sg' in 'nt.i.sg' (cetasā) |
| `docs/6-pali-class/sbs-per-analysis/per-36-ten-subjects-for-frequent-recollection-by-one-who-has-gone-forth.md:28` | `grammar` | 'state of having no caste', 'who change' in 'state of having no caste, who change' (vevaṇṇiya-) |
| `docs/6-pali-class/sbs-per-analysis/per-37-the-thirty-two-parts.md:33` | `grammar` | 'pres.3.pl' in 'pres.3.pl' (atthi) |
| `docs/6-pali-class/sbs-per-analysis/per-40-anatta-lakkhana-sutta.md:285` | `grammar` | 'masc.v.sg' in 'masc.v.sg' (bhikkhave) |
| `docs/6-pali-class/sbs-per-analysis/per-41-aditta-pariyaya-sutta.md:63` | `grammar` | 'that too', 'he too', 'even that', 'just that', 'that very' in 'that too, he too, even that, just that, that very' (tam'pi) |
| `docs/6-pali-class/sbs-per-analysis/per-43-ratanattayanubhavadi-gatha.md:19` | `grammar` | 'discomfort', 'suffering', 'pain', 'unease', 'something' in 'discomfort, suffering, pain, unease, something' (dukkha-) |
| `docs/6-pali-class/sbs-per-analysis/per-45-culla-mangala-cakka-vala.md:86` | `grammar` | 'discomfort', 'suffering', 'pain', 'unease', 'something' in 'discomfort, suffering, pain, unease, something' (dukkha-) |
| `docs/6-pali-class/sbs-per-analysis/per-47-kala-dana-sutta-gatha.md:15` | `grammar` | 'timely', 'at the right moment', 'at a suitable time', 'at the' in 'timely, at the right moment, at a suitable time, at the' (kālena) |
| `docs/6-pali-class/sbs-per-analysis/per-47-kala-dana-sutta-gatha.md:54` | `grammar` | 'with confidence', 'without regret', 'lit. not shrinking' in 'with confidence, without regret, lit. not shrinking' (appaṭivāna-) |
| `docs/6-pali-class/sbs-per-analysis/per-49-deva-aradhanai.md:66` | `grammar` | 'accomplishing', 'fulfilling', 'effecting', 'completing' in 'accomplishing, fulfilling, effecting, completing' (sādhavo) |
| `docs/6-pali-class/sbs-per-analysis/per-49-deva-aradhanai.md:67` | `grammar` | '1.imp.sg' in '1.imp.sg' (me) |
| `docs/6-pali-class/sbs-per-analysis/per-53-mangala-sutta.md:60` | `grammar` | 'fem.ins' in 'fem.ins' (gāthāya) |
| `docs/6-pali-class/sbs-per-analysis/per-53-mangala-sutta.md:257` | `grammar` | 'going out', 'extinguishment' in 'going out (of a lamp), extinguishment (of a fire)' (nibbāna-) |
| `docs/6-pali-class/sbs-per-analysis/per-54-ratana-sutta.md:48` | `grammar` | 'masc.v.pl' in 'masc.v.pl' (bhūtā) |
| `docs/6-pali-class/sbs-per-analysis/per-54-ratana-sutta.md:110` | `grammar` | 'safety', 'well-being', 'blessing' in 'safety, well-being, blessing' (suvatthi) |
| `docs/6-pali-class/sbs-per-analysis/per-54-ratana-sutta.md:203` | `grammar` | 'family name of the Buddha', 'lit. of the Gotama' in 'family name of the Buddha; lit. of the Gotama' (gotama-) |
| `docs/6-pali-class/sbs-per-analysis/per-54-ratana-sutta.md:394` | `grammar` | 'detached', 'without desire' in 'detached (from); without desire (for);' (viratta-) |
| `docs/6-pali-class/sbs-per-analysis/per-54-ratana-sutta.md:420` | `grammar` | 'safety', 'well-being', 'blessing' in 'safety, well-being, blessing' (suvatthi) |
| `docs/6-pali-class/sbs-per-analysis/per-55-karaniya-metta-sutta.md:207` | `grammar` | 'opt.3.sg refl' in 'opt.3.sg refl' (nikubbetha) |
| `docs/6-pali-class/sbs-per-analysis/per-55-karaniya-metta-sutta.md:213` | `grammar` | 'opt.3.sg refl' in 'opt.3.sg refl' (na-atimaññetha) |
| `docs/6-pali-class/sbs-per-analysis/per-55-karaniya-metta-sutta.md:232` | `grammar` | 'discomfort', 'suffering', 'pain', 'unease', 'probleṃ' in 'discomfort, suffering, pain, unease, probleṃ' (dukkhaṃ-) |
| `docs/6-pali-class/sbs-per-analysis/per-55-karaniya-metta-sutta.md:339` | `grammar` | 'pref.p.3.pl' in 'pref.p.3.pl' (āhu) |
| `docs/6-pali-class/sbs-per-analysis/per-62-jaya-mangala-attha-gatha.md:47` | `grammar` | 'impatient', 'intolerant', 'not able to' in 'impatient (with), intolerant (of), not able to' (akkhama-) |
| `docs/6-pali-class/sbs-per-analysis/per-62-jaya-mangala-attha-gatha.md:100` | `grammar` | 'measure of length', 'approximately twenty' in 'measure of length; approximately twenty' (yojana-) |
| `docs/6-pali-class/sbs-per-analysis/per-62-jaya-mangala-attha-gatha.md:125` | `grammar` | 'fem.inst.sg' in 'fem.inst.sg' (ciñcāya) |
| `docs/6-pali-class/sbs-per-analysis/per-62-jaya-mangala-attha-gatha.md:153` | `grammar` | 'put on top', 'placed', 'refuted' in 'put on top, placed, (of an argument) refuted' (abhiropita-) |
| `docs/6-pali-class/sbs-per-analysis/per-62-jaya-mangala-attha-gatha.md:157` | `grammar` | 'wisdom', 'knowledge', 'intelligence', 'intellect' in 'wisdom, knowledge, intelligence, intellect' (paññā-) |
| `docs/6-pali-class/sbs-per-analysis/per-65-dhamma-sangani-matika.md:46` | `grammar` | 'grasped', 'clung to', 'attached to', 'taken as mine”' in 'grasped, clung to, attached to, taken as mine”,' (upādinna-) |
| `docs/6-pali-class/sbs-per-analysis/per-65-dhamma-sangani-matika.md:48` | `grammar` | 'not grasped', 'not clung to', 'not attached to' in 'not grasped, not clung to, not attached to' (anupādinna-) |
| `docs/6-pali-class/sbs-per-analysis/per-71-sharing-of-all-merits.md:22` | `grammar` | 'masc.nom.p' in 'masc.nom.p' (bhāgino) |
| `docs/6-pali-class/sbs-per-analysis/per-71-sharing-of-all-merits.md:100` | `grammar` | 'rejoicing', 'satisfaction', 'thanks', 'appreciation' in 'rejoicing, satisfaction, thanks, appreciation' (anumodana-) |
| `docs/6-pali-class/sbs-per-analysis/per-72-sharing-of-merits-with-the-departed.md:18` | `grammar` | 'nom.dat.pl' in 'nom.dat.pl' (ñātinaṃ) |
| `docs/6-pali-class/sbs-per-analysis/per-74-the-highest-honour-and-aspirations.md:46` | `grammar` | '1.g.sg' in '1.g.sg' (me) |
| `docs/6-pali-class/sbs-per-analysis/post-patimokkha.md:19` | `grammar` | 'ref.imp.1.pl' in 'ref.imp.1.pl' (karomase) |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:414` | `grammar` | 'and' in 'and' (ca) |
| `docs/6-pali-class/sbs-per-analysis/per-55-karaniya-metta-sutta.md:20` | `word` | 'empty Pāḷi cell' in '' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:16` | `word` | 'English sentence in Pāḷi cell' in 'May the venerable elder give me permission to recite the disciplinary code.' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:27` | `word` | 'English sentence in Pāḷi cell' in 'Elder Monk: I give (lit: make) permission to the venerable one.' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:42` | `word` | 'English sentence in Pāḷi cell' in 'Before the performance of the observation day ceremony, the nine-fold preliminary duty is to be done.' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:73` | `word` | 'English sentence in Pāḷi cell' in 'The sweeping of that place; lighting the lamps there; preparing the seats (i.e. mats); preparing drinking water and water for rinsing; and [bringing] the consent of the monks who are entitled to [give their] consent by proxy;' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:108` | `word` | 'English sentence in Pāḷi cell' in 'and the bringing of purity of those monks who do not participate in the Observation Day ceremony; announcing the season; counting the monks; and the instruction of the nuns.”' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:137` | `word` | 'English sentence in Pāḷi cell' in 'Regarding the earlier four duties, because of the presence now of sunlight, there is not the duty of [the lighting of] the lamps; the three other [duties] were done, were fully accomplished, by monks knowing the customary practice of monks.' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:159` | `word` | 'English sentence in Pāḷi cell' in 'there is not the conveying consent [and] bringing purity because of the absence of [monks] [who] have left the hand’s reach of the seated monks in this boundary.' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:176` | `word` | 'English sentence in Pāḷi cell' in 'Announcing the season [is], namely, [announcing] “this many [observance days] have passed, this many are remaining”.' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:199` | `word` | 'English sentence in Pāḷi cell' in 'and so, in the dispensation here, there are three seasons, namely, winter, summer and rainy.' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:235` | `word` | 'English sentence in Pāḷi cell' in 'this [is] the winter season (hot season/rainy season) and in this season [there are] eight observance days; with this fortnight, one observance day has arrived, seven observance days have passed by, eight observance days are remaining (eight observance days have been completed).' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:250` | `word` | 'English sentence in Pāḷi cell' in 'thus, like this, the announcing of the season is to be remembered by all the venerables.' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:275` | `word` | 'English sentence in Pāḷi cell' in 'the [so-]called counting the monks in this observance day hall for the sake of this observance day, “this many monks are gathered together,” [is] the counting of the monks [thus]:' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:289` | `word` | 'English sentence in Pāḷi cell' in 'and so in this observance day hall there are four monks gathered together.' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:303` | `word` | 'English sentence in Pāḷi cell' in 'Thus, indeed, the counting of the monks should be remembered by all the venerables.' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:316` | `word` | 'English sentence in Pāḷi cell' in 'There is not instruction of the nuns because of the non-existence of them nearby.' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:349` | `word` | 'English sentence in Pāḷi cell' in 'Thus, of the opportunities of doing the preliminary duties, because of the opportunity of doing the preliminary duties, with no opportunities to do [those] because of [their] natural state, in this way the nine-fold preliminary duty is fully accomplished.' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:376` | `word` | 'English sentence in Pāḷi cell' in 'When the preliminary duty has been completed, if the day is either one of the fourteenth, fifteenth lunar fortnight, or of unity; as per today, the fifteenth day Uposatha;<br>(or)<br>since today is the fifteenth day of the lunar fortnight (then) there is Uposatha;' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:404` | `word` | 'English sentence in Pāḷi cell' in 'However many monks entitled to participate in the formal act, worthy of participating in the observance day ceremony of the community, four or more than [that], regular, [and] who have not [committed an act] involving defeat or have not been suspended by the community.' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:420` | `word` | 'English sentence in Pāḷi cell' in 'and, indeed, they, not having left hand’s reach, have remained in one legal boundary' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:442` | `word` | 'English sentence in Pāḷi cell' in 'and if among them (lit: for them) having offences in common, concerning the matter eating at the wrong time and so on, are not found,' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:465` | `word` | 'English sentence in Pāḷi cell' in 'and if among them in hand’s reach, there is not a person who should be excluded, who should be avoided by means of keeping [him] away from hand’s reach,' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:491` | `word` | 'English sentence in Pāḷi cell' in 'Thus, that performance of the observance day ceremony endowed with these four characteristics is called “[one that] has reached the suitable [time],” [and] it is proper to do.' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:510` | `word` | 'English sentence in Pāḷi cell' in 'having known the fact of the performance of the observance day ceremony being at the right time, it is to be permitted by the community [that] the observance day ceremony is being done now.' |
| `docs/6-pali-class/sbs-per-analysis/pubbakicca-analysis.md:535` | `word` | 'English sentence in Pāḷi cell' in 'Eldest monk: Having concluded the preliminary work and duties, I make the invitation to recite the disciplinary code with the approval of this seated community of monks.' |

## `sutta` — docs/6-pali-class/suttas

| Location | Check | Finding |
| --- | --- | --- |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:132` | `pos` | 'pn' in 'pn' (imesam’pi) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:219` | `pos` | 'pn' in 'pn' (mayaṃ) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:293` | `pos` | 'veerb' in 'veerb' (kāreti) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:428` | `pos` | 'pn' in 'pn' (tassa) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:566` | `pos` | 'pn' in 'pn' (imassa) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:738` | `pos` | 'pp.' in 'pp. (as noun)' (paṭikkante) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:1671` | `pos` | 'ind.' in 'ind.' (ettha) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:1956` | `pos` | 'insd' in 'insd' (ajja) |
| `docs/6-pali-class/suttas/sn-22/22-23.md:62` | `pos` | 'prom' in 'prom' (ime) |
| `docs/6-pali-class/suttas/sn-22/22-82.md:148` | `pos` | 'prom' in 'prom' (tvaṃ) |
| `docs/6-pali-class/suttas/sn-22/22-94.md:290` | `pos` | 'pron.' in 'pron.' (yo) |
| `docs/6-pali-class/suttas/sn-22/22-94.md:356` | `pos` | 'pron.' in 'pron.' (yo) |
| `docs/6-pali-class/suttas/sn-35/35-28.md:268` | `pos` | 'masc' in 'masc' (attano) |
| `docs/6-pali-class/suttas/sn-35/35-60.md:58` | `pos` | 'nou' in 'nou' (vedanāya+api) |
| `docs/6-pali-class/suttas/sn-35/35-60.md:105` | `pos` | 'nou' in 'nou' (vedanāya+api) |
| `docs/6-pali-class/suttas/sn-56/56-42.md:34` | `pos` | 'gen.' in 'gen. pron' (Ye hi keci) |
| `docs/6-pali-class/suttas/sn-56/56-44.md:51` | `pos` | 'nt' in 'nt' (ṭhānaṃ) |
| `docs/6-pali-class/suttas/sn-56/56-44.md:82` | `pos` | 'nt' in 'nt' (ṭhānaṃ) |
| `docs/6-pali-class/suttas/sn-56/56-44.md:108` | `pos` | 'nt' in 'nt' (ṭhānaṃ) |
| `docs/6-pali-class/suttas/sn-56/56-44.md:139` | `pos` | 'nt' in 'nt' (ṭhānaṃ) |
| `docs/6-pali-class/suttas/sn-56/56-44.md:164` | `pos` | 'nt' in 'nt' (ṭhānaṃ) |
| `docs/6-pali-class/suttas/sn-56/56-44.md:189` | `pos` | 'nt' in 'nt' (ṭhānaṃ) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:26` | `grammar` | 'fem.gen.sg.' in 'fem.gen.sg.' (migāramātuyā) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:156` | `grammar` | 'nt.instr.sg.' in 'nt.instr.sg.' (gaṇanena) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:232` | `grammar` | 'interr.' in 'interr.' (nu kho) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:286` | `grammar` | 'nt. loc.sg' in 'nt. loc.sg' (mukhe) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:318` | `grammar` | 'imp.2nd sg' in 'imp.2nd sg' (ehi) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:594` | `grammar` | 'masc. nom.sg' in 'masc. nom.sg' (phāsuvihāro) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:629` | `grammar` | 'imp.2nd.sg.' in 'imp.2nd.sg.' (viharāhi) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:890` | `grammar` | 'abs. caus' in 'abs. caus' (upaṭṭhapetvā) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:1013` | `grammar` | 'fen.gen.sg' in 'fen.gen.sg' (paññāya) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:1205` | `grammar` | 'masc.nom.pl.medium' in 'masc.nom.pl.medium' (patthayamānā) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:1289` | `grammar` | 'interr. part.' in 'interr. part.' (nu) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:1343` | `grammar` | 'interr. part.' in 'interr. part.' (nu) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:1430` | `grammar` | 'quotation' in 'quotation' (iti) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:1447` | `grammar` | 'quotation' in 'quotation' (iti) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:1490` | `grammar` | 'quotation' in 'quotation' (iti) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:1561` | `grammar` | 'fem.gen.pl.' in 'fem.gen.pl.' (bhūmīnaṃ) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:1567` | `grammar` | 'quotation' in 'quotation' (iti) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:1629` | `grammar` | 'interr. part.' in 'interr. part.' (nu) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:1663` | `grammar` | 'quotation' in 'quotation' (iti) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:1671` | `grammar` | 'adv.' in 'adv.' (ettha) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:1683` | `grammar` | 'quotation' in 'quotation' (iti) |
| `docs/6-pali-class/suttas/mn-107-ganakamoggallanasuttam.md:2053` | `grammar` | 'quotation' in 'quotation' (iti) |
| `docs/6-pali-class/suttas/sn-22/22-102.md:27` | `grammar` | 'masc.acc.g' in 'masc.acc.g' (sabbaṃ) |
| `docs/6-pali-class/suttas/sn-22/22-102.md:44` | `grammar` | 'masc.acc.g' in 'masc.acc.g' (sabbaṃ) |
| `docs/6-pali-class/suttas/sn-22/22-102.md:82` | `grammar` | 'masc.acc.g' in 'masc.acc.g' (sabbaṃ) |
| `docs/6-pali-class/suttas/sn-22/22-102.md:99` | `grammar` | 'masc.acc.g' in 'masc.acc.g' (sabbaṃ) |
| `docs/6-pali-class/suttas/sn-22/22-102.md:136` | `grammar` | 'masc.acc.g' in 'masc.acc.g' (sabbaṃ) |
| `docs/6-pali-class/suttas/sn-22/22-102.md:179` | `grammar` | 'masc.acc.g' in 'masc.acc.g' (sabbaṃ) |
| `docs/6-pali-class/suttas/sn-22/22-102.md:190` | `grammar` | 'masc.acc.g' in 'masc.acc.g' (sabbaṃ) |
| `docs/6-pali-class/suttas/sn-22/22-102.md:214` | `grammar` | 'masc.acc.g' in 'masc.acc.g' (sabbaṃ) |
| `docs/6-pali-class/suttas/sn-22/22-102.md:267` | `grammar` | 'masc.acc.g' in 'masc.acc.g' (sabbaṃ) |
| `docs/6-pali-class/suttas/sn-22/22-12.md:57` | `grammar` | 'nt. loc.sg' in 'nt.(or masc.) loc.sg' (vimuttasmiṃ) |
| `docs/6-pali-class/suttas/sn-22/22-23.md:67` | `grammar` | 'masc.fem.sg' in 'masc.fem.sg' (katamā) |
| `docs/6-pali-class/suttas/sn-22/22-26.md:115` | `grammar` | 'masc.gensg' in 'masc.gensg' (chandassa (ca)) |
| `docs/6-pali-class/suttas/sn-22/22-58.md:26` | `grammar` | 'fem.instr.sg\*' in 'fem.instr.sg\*' (nibbidā) |
| `docs/6-pali-class/suttas/sn-22/22-58.md:40` | `grammar` | 'fem.instr.sg\*' in 'fem.instr.sg\*' (nibbidā) |
| `docs/6-pali-class/suttas/sn-22/22-58.md:63` | `grammar` | 'fem.instr.sg\*' in 'fem.instr.sg\*' (nibbidā) |
| `docs/6-pali-class/suttas/sn-22/22-59.md:32` | `grammar` | 'abl' in 'abl' (tatra) |
| `docs/6-pali-class/suttas/sn-22/22-59.md:36` | `grammar` | 'x.pl' in 'x.pl' (pañca) |
| `docs/6-pali-class/suttas/sn-22/22-59.md:184` | `grammar` | 'masc.voc', 'sg' in 'masc.voc,sg' (bhante) |
| `docs/6-pali-class/suttas/sn-22/22-59.md:195` | `grammar` | 'masc.voc', 'sg' in 'masc.voc,sg' (bhante) |
| `docs/6-pali-class/suttas/sn-22/22-59.md:219` | `grammar` | 'masc.voc', 'sg' in 'masc.voc,sg' (bhante) |
| `docs/6-pali-class/suttas/sn-22/22-59.md:237` | `grammar` | 'masc.voc', 'sg' in 'masc.voc,sg' (bhante) |
| `docs/6-pali-class/suttas/sn-22/22-59.md:248` | `grammar` | 'masc.voc', 'sg' in 'masc.voc,sg' (bhante) |
| `docs/6-pali-class/suttas/sn-22/22-59.md:270` | `grammar` | 'masc.voc', 'sg' in 'masc.voc,sg' (bhante) |
| `docs/6-pali-class/suttas/sn-22/22-63.md:56` | `grammar` | 'abs.' in 'abs.' (sutvā) |
| `docs/6-pali-class/suttas/sn-22/22-63.md:60` | `grammar` | 'masc.nomsg' in 'masc.nomsg' (ātāpī) |
| `docs/6-pali-class/suttas/sn-22/22-63.md:156` | `grammar` | 'excl.' in 'excl.' (sādhu sādhu) |
| `docs/6-pali-class/suttas/sn-22/22-63.md:232` | `grammar` | 'masc.nomsg' in 'masc.nomsg' (ātāpī) |
| `docs/6-pali-class/suttas/sn-22/22-63.md:253` | `grammar` | 'nt.acc.ag' in 'nt.acc.ag' (anuttaraṃ) |
| `docs/6-pali-class/suttas/sn-22/22-71.md:30` | `grammar` | 'adv-interr' in 'adv-interr' (kathaṃ) |
| `docs/6-pali-class/suttas/sn-22/22-71.md:153` | `grammar` | 'adv-interr' in 'adv-interr' (kathaṃ) |
| `docs/6-pali-class/suttas/sn-22/22-78.md:136` | `grammar` | 'fem.\>masc.nom.sg' in 'fem.\>masc.nom.sg' (iddhi+ko) |
| `docs/6-pali-class/suttas/sn-22/22-78.md:185` | `grammar` | 'masc.gen.p' in 'masc.gen.p' (manussānaṃ) |
| `docs/6-pali-class/suttas/sn-22/22-82.md:58` | `grammar` | 'pr.3rd.sg\`' in 'pr.3rd.sg\`' (viharati) |
| `docs/6-pali-class/suttas/sn-22/22-82.md:103` | `grammar` | 'masc.nomm.sg' in 'masc.nomm.sg' (bhikkhu) |
| `docs/6-pali-class/suttas/sn-22/22-82.md:116` | `grammar` | 'abs caus' in 'abs caus' (paṇāmetvā) |
| `docs/6-pali-class/suttas/sn-22/22-82.md:127` | `grammar` | 'opt. reflex.1st.sg' in 'opt. reflex.1st.sg' (puccheyyaṃ) |
| `docs/6-pali-class/suttas/sn-22/22-82.md:393` | `grammar` | 'nt.no.sg' in 'nt.no.sg' (khandhādhivacanaṃ) |
| `docs/6-pali-class/suttas/sn-22/22-82.md:600` | `grammar` | 'abv' in 'abv (abl.sg)' (attato) |
| `docs/6-pali-class/suttas/sn-22/22-82.md:615` | `grammar` | 'abv' in 'abv (abl.sg)' (attato) |
| `docs/6-pali-class/suttas/sn-22/22-82.md:661` | `grammar` | 'abv' in 'abv (abl.sg)' (attato) |
| `docs/6-pali-class/suttas/sn-22/22-82.md:683` | `grammar` | 'abv' in 'abv (abl.sg)' (attato) |
| `docs/6-pali-class/suttas/sn-22/22-95.md:337` | `grammar` | 'fem.nom.sg\>adv' in 'fem.nom.sg\>adv' (pariyesana+ṃ) |
| `docs/6-pali-class/suttas/sn-22/22-95.md:356` | `grammar` | 'opt.3rd.sg\`' in 'opt.3rd.sg\`' (chindeyya) |
| `docs/6-pali-class/suttas/sn-22/22-95.md:358` | `grammar` | 'abs.' in 'abs.' (chetvā) |
| `docs/6-pali-class/suttas/sn-22/22-95.md:360` | `grammar` | 'opt.3rd.sg\`' in 'opt.3rd.sg\`' (chindeyya) |
| `docs/6-pali-class/suttas/sn-22/22-95.md:362` | `grammar` | 'abs.' in 'abs.' (chetvā) |
| `docs/6-pali-class/suttas/sn-22/22-95.md:370` | `grammar` | 'masc.nomsg' in 'masc.nomsg' (vinibbhujanto) |
| `docs/6-pali-class/suttas/sn-35/35-118.md:104` | `grammar` | 'nt.inst.sg' in 'nt.inst.sg' (cakkhunā) |
| `docs/6-pali-class/suttas/sn-35/35-118.md:208` | `grammar` | 'nt.inst.sg' in 'nt.inst.sg' (cakkhunā) |
| `docs/6-pali-class/suttas/sn-35/35-230.md:81` | `grammar` | 'masc.nompl' in 'masc.nompl' (ime) |
| `docs/6-pali-class/suttas/sn-35/35-232.md:56` | `grammar` | 'masc. nom.sg' in 'masc. nom.sg' (mahākoṭṭhiko) |
| `docs/6-pali-class/suttas/sn-35/35-232.md:65` | `grammar` | 'masc. nom.sg' in 'masc. nom.sg' (mahākoṭṭhiko) |
| `docs/6-pali-class/suttas/sn-35/35-232.md:76` | `grammar` | 'abs.' in 'abs.' (upasaṅkamitvā) |
| `docs/6-pali-class/suttas/sn-35/35-232.md:84` | `grammar` | 'abs.' in 'abs. (+acc)' (vītisāretvā) |
| `docs/6-pali-class/suttas/sn-35/35-232.md:91` | `grammar` | 'masc. nom.sg' in 'masc. nom.sg' (mahākoṭṭhiko) |
| `docs/6-pali-class/suttas/sn-35/35-232.md:190` | `grammar` | 'masc.nomsg' in 'masc.nomsg' (yo) |
| `docs/6-pali-class/suttas/sn-35/35-232.md:197` | `grammar` | 'masc.genb.sg' in 'masc.genb.sg' (balībaddassa) |
| `docs/6-pali-class/suttas/sn-35/35-232.md:202` | `grammar` | 'masc.genb.sg' in 'masc.genb.sg' (balībaddassa) |
| `docs/6-pali-class/suttas/sn-35/35-232.md:229` | `grammar` | 'masc.genb.sg' in 'masc.genb.sg' (balībaddassa) |
| `docs/6-pali-class/suttas/sn-35/35-232.md:235` | `grammar` | 'masc.genb.sg' in 'masc.genb.sg' (balībaddassa) |
| `docs/6-pali-class/suttas/sn-35/35-232.md:517` | `grammar` | 'masc.nomsg' in 'masc.nomsg' (citto) |
| `docs/6-pali-class/suttas/sn-35/35-232.md:535` | `grammar` | 'masc.nomsg' in 'masc.nomsg' (citto) |
| `docs/6-pali-class/suttas/sn-35/35-232.md:553` | `grammar` | 'masc.nomsg' in 'masc.nomsg' (citto) |
| `docs/6-pali-class/suttas/sn-35/35-232.md:571` | `grammar` | 'masc.nomsg' in 'masc.nomsg' (citto) |
| `docs/6-pali-class/suttas/sn-35/35-241.md:87` | `grammar` | 'abs.' in 'abs.' (disvāna) |
| `docs/6-pali-class/suttas/sn-35/35-241.md:230` | `grammar` | 'masc.fem.nom' in 'masc.fem.nom' (nibbānaninnā) |
| `docs/6-pali-class/suttas/sn-35/35-241.md:364` | `grammar` | 'masc.nomsg' in 'masc.nomsg' (ayaṃ) |
| `docs/6-pali-class/suttas/sn-35/35-241.md:408` | `grammar` | 'masc.nomsg' in 'masc.nomsg' (ayaṃ) |
| `docs/6-pali-class/suttas/sn-35/35-241.md:468` | `grammar` | 'masc.nomsg' in 'masc.nomsg' (ayaṃ) |
| `docs/6-pali-class/suttas/sn-35/35-241.md:631` | `grammar` | 'masc.nomsg' in 'masc.nomsg' (upasampanno) |
| `docs/6-pali-class/suttas/sn-35/35-241.md:634` | `grammar` | 'masc.nomsg' in 'masc.nomsg' (āyasmā) |
| `docs/6-pali-class/suttas/sn-35/35-241.md:657` | `grammar` | 'nt.acc.ag' in 'nt.acc.ag' (anuttaraṃ) |
| `docs/6-pali-class/suttas/sn-35/35-241.md:685` | `grammar` | 'masc.nomsg' in 'masc.nomsg' (āyasmā) |
| `docs/6-pali-class/suttas/sn-35/35-246.md:84` | `grammar` | 'masc.nomsg' in 'masc.nomsg' (so) |
| `docs/6-pali-class/suttas/sn-35/35-246.md:88` | `grammar` | 'masc.nomsg' in 'masc.nomsg' (so) |
| `docs/6-pali-class/suttas/sn-35/35-246.md:243` | `grammar` | 'fem.nom.acc' in 'fem.nom.acc' (doṇiṃ) |
| `docs/6-pali-class/suttas/sn-35/35-247.md:294` | `grammar` | 'masc.x.pl' in 'masc.x.pl' (cha) |
| `docs/6-pali-class/suttas/sn-35/35-247.md:475` | `grammar` | 'adv interr' in 'adv interr' (kathaṃ) |
| `docs/6-pali-class/suttas/sn-35/35-247.md:572` | `grammar` | 'masc.x.pl' in 'masc.x.pl' (cha) |
| `docs/6-pali-class/suttas/sn-35/35-28.md:55` | `grammar` | 'ind interr' in 'pron+ind interr' (kiñca) |
| `docs/6-pali-class/suttas/sn-35/35-28.md:250` | `grammar` | 'nt. nom.sg' in 'nt. nom.sg' (brahmacariyaṃ) |
| `docs/6-pali-class/suttas/sn-35/35-28.md:284` | `grammar` | 'nt.masc.pl' in 'nt.masc.pl' (cittāni) |
| `docs/6-pali-class/suttas/sn-35/35-53.md:48` | `grammar` | 'adv interr' in 'adv interr' (kathaṃ) |
| `docs/6-pali-class/suttas/sn-35/35-53.md:52` | `grammar` | 'adv interr' in 'adv interr' (kathaṃ) |
| `docs/6-pali-class/suttas/sn-35/35-70.md:45` | `grammar` | 'adv interr' in 'adv interr' (kittāvatā) |
| `docs/6-pali-class/suttas/sn-35/35-70.md:76` | `grammar` | 'masc.nomsg' in 'masc.nomsg' (paṭisaṃvedī) |
| `docs/6-pali-class/suttas/sn-35/35-70.md:235` | `grammar` | 'masc.nomsg' in 'masc.nomsg' (paṭisaṃvedī) |
| `docs/6-pali-class/suttas/sn-35/35-85.md:31` | `grammar` | 'adv interr' in 'adv interr' (kittāvatā) |
| `docs/6-pali-class/suttas/sn-35/35-93.md:112` | `grammar` | 'adv. interr' in 'adv. interr' (kuto) |
| `docs/6-pali-class/suttas/sn-35/35-93.md:160` | `grammar` | 'adv. interr' in 'adv. interr' (kuto) |
| `docs/6-pali-class/suttas/sn-56/56-1.md:107` | `grammar` | 'masc. nom.sg' in 'masc. nom.sg' (ayaṃ) |
| `docs/6-pali-class/suttas/sn-56/56-1.md:114` | `grammar` | 'masc. nom.sg' in 'masc. nom.sg' (ayaṃ) |
| `docs/6-pali-class/suttas/sn-56/56-13.md:67` | `grammar` | 'x.pl' in 'x.pl' (Pañca) |
| `docs/6-pali-class/suttas/sn-56/56-13.md:126` | `grammar` | 'masc.fem.sg' in 'masc.fem.sg' (tatratatrābhinandinī) |
| `docs/6-pali-class/suttas/sn-56/56-38.md:43` | `grammar` | 'nt.\*nom.sg' in 'nt.\*nom.sg' (tamaṃ) |
| `docs/6-pali-class/suttas/sn-56/56-38.md:100` | `grammar` | 'nt.\*nom.sg' in 'nt.\*nom.sg' (tamaṃ) |
| `docs/6-pali-class/suttas/sn-56/56-38.md:192` | `grammar` | 'nt.\*nom.sg' in 'nt.\*nom.sg' (tamaṃ) |
| `docs/6-pali-class/suttas/sn-56/56-44.md:78` | `grammar` | 'fut.caus.1st. sg' in 'fut.caus.1st. sg' (āropessāmi) |
| `docs/6-pali-class/suttas/sn-56/56-44.md:162` | `grammar` | 'fut.caus.1st. sg' in 'fut.caus.1st. sg' (āropessāmi) |

## `pat` — docs/6-pali-class/bhikkhu-patimokkha

| Location | Check | Finding |
| --- | --- | --- |
| `docs/6-pali-class/bhikkhu-patimokkha/037-np-10.md:20` | `pos` | 'masc' in 'masc' (dūtena) |
| `docs/6-pali-class/bhikkhu-patimokkha/037-np-10.md:47` | `pos` | 'masc' in 'masc' (dūto) |
| `docs/6-pali-class/bhikkhu-patimokkha/037-np-10.md:82` | `pos` | 'masc' in 'masc' (dūto) |
| `docs/6-pali-class/bhikkhu-patimokkha/037-np-10.md:117` | `pos` | 'masc' in 'masc' (dūto) |
| `docs/6-pali-class/bhikkhu-patimokkha/037-np-10.md:165` | `pos` | 'masc' in 'masc' (dūto) |
| `docs/6-pali-class/bhikkhu-patimokkha/037-np-10.md:319` | `pos` | 'masc' in 'masc' (dūto) |
| `docs/6-pali-class/bhikkhu-patimokkha/048-np-21.md:10` | `pos` | 'masc' in 'masc' (- patto) |
| `docs/6-pali-class/bhikkhu-patimokkha/049-np-22.md:31` | `pos` | 'masc' in 'masc' (patto) |
| `docs/6-pali-class/bhikkhu-patimokkha/049-np-22.md:57` | `pos` | 'masc' in 'masc' (patto) |
| `docs/6-pali-class/bhikkhu-patimokkha/170-se-11.md:8` | `pos` | 'fem' in 'fem' (ujjagghikāya) |
| `docs/6-pali-class/bhikkhu-patimokkha/171-se-12.md:8` | `pos` | 'fem' in 'fem' (ujjagghikāya) |
| `docs/6-pali-class/bhikkhu-patimokkha/224-se-65.md:9` | `root` | '√sad' (nisinnassa) |
| `docs/6-pali-class/bhikkhu-patimokkha/227-se-68.md:11` | `root` | '√sad' (nisinnassa) |
| `docs/6-pali-class/bhikkhu-patimokkha/228-se-69.md:13` | `root` | '√sad' (nisinnassa) |
| `docs/6-pali-class/bhikkhu-patimokkha/229-se-70.md:9` | `root` | '√sad' (nisinnassa) |
| `docs/6-pali-class/bhikkhu-patimokkha/001-ni.md:100` | `compound` | 'comp verb' in 'comp verb' (manasikaroma) |
| `docs/6-pali-class/bhikkhu-patimokkha/003-pa-1.md:19` | `compound` | 'comp verb' in 'comp verb' (anāvikatvā) |
| `docs/6-pali-class/bhikkhu-patimokkha/015-sa-7.md:11` | `compound` | 'kāraya + māna' in 'kāraya + māna' (kārayamānena) |
| `docs/6-pali-class/bhikkhu-patimokkha/042-np-15.md:36` | `compound` | 'sugatassa + vidatthi' in 'sugatassa + vidatthi' (sugatavidatthiṃ) |
| `docs/6-pali-class/bhikkhu-patimokkha/074-pc-15.md:12` | `compound` | 'fem acc sg of seyyā' in 'fem acc sg of seyyā' (seyyaṃ) |
| `docs/6-pali-class/bhikkhu-patimokkha/075-pc-16.md:18` | `compound` | 'fem acc sg of seyyā' in 'fem acc sg of seyyā' (seyyaṃ) |
| `docs/6-pali-class/bhikkhu-patimokkha/128-pc-69.md:28` | `compound` | 'fem acc sg of seyyā' in 'fem acc sg of seyyā' (seyyaṃ) |
| `docs/6-pali-class/bhikkhu-patimokkha/129-pc-70.md:181` | `compound` | 'fem acc sg of seyyā' in 'fem acc sg of seyyā' (seyyaṃ) |

## `tsv` — data/patimokkha_word_by_word.tsv

| Location | Check | Finding |
| --- | --- | --- |
| `data/patimokkha_word_by_word.tsv:6919` | `table` | 19 cells, expected 21 |
| `data/patimokkha_word_by_word.tsv:2195` | `pos` | 'masc' in 'masc' (dūtena) |
| `data/patimokkha_word_by_word.tsv:2212` | `pos` | 'masc' in 'masc' (dūto) |
| `data/patimokkha_word_by_word.tsv:2239` | `pos` | 'masc' in 'masc' (dūto) |
| `data/patimokkha_word_by_word.tsv:2265` | `pos` | 'masc' in 'masc' (dūto) |
| `data/patimokkha_word_by_word.tsv:2303` | `pos` | 'masc' in 'masc' (dūto) |
| `data/patimokkha_word_by_word.tsv:2418` | `pos` | 'masc' in 'masc' (dūto) |
| `data/patimokkha_word_by_word.tsv:2707` | `pos` | 'masc' in 'masc' (- patto) |
| `data/patimokkha_word_by_word.tsv:2735` | `pos` | 'masc' in 'masc' (patto) |
| `data/patimokkha_word_by_word.tsv:2757` | `pos` | 'masc' in 'masc' (patto) |
| `data/patimokkha_word_by_word.tsv:5920` | `pos` | 'fem' in 'fem' (ujjagghikāya) |
| `data/patimokkha_word_by_word.tsv:5929` | `pos` | 'fem' in 'fem' (ujjagghikāya) |
| `data/patimokkha_word_by_word.tsv:3990` | `grammar` | 'double space' in 'nt acc sg  of dvāra' (- dvāraṃ) |
| `data/patimokkha_word_by_word.tsv:4091` | `grammar` | 'double space' in 'nt loc sg  of sabhojana' (sabhojane 1) |
| `data/patimokkha_word_by_word.tsv:4092` | `grammar` | 'double space' in 'nt loc sg  of sabhojana, comp' (sabhojane 2) |
| `data/patimokkha_word_by_word.tsv:5047` | `root` | '√ar  (move, attain)' (- aṭṭhi) |
| `data/patimokkha_word_by_word.tsv:6539` | `root` | '√sad' (nisinnassa) |
| `data/patimokkha_word_by_word.tsv:6581` | `root` | '√sad' (nisinnassa) |
| `data/patimokkha_word_by_word.tsv:6597` | `root` | '√sad' (nisinnassa) |
| `data/patimokkha_word_by_word.tsv:6609` | `root` | '√sad' (nisinnassa) |
| `data/patimokkha_word_by_word.tsv:65` | `compound` | 'comp verb' in 'comp verb' (manasikaroma) |
| `data/patimokkha_word_by_word.tsv:249` | `compound` | 'comp verb' in 'comp verb' (anāvikatvā) |
| `data/patimokkha_word_by_word.tsv:766` | `compound` | 'kāraya + māna' in 'kāraya + māna' (kārayamānena) |
| `data/patimokkha_word_by_word.tsv:2586` | `compound` | 'sugatassa + vidatthi' in 'sugatassa + vidatthi' (sugatavidatthiṃ) |
| `data/patimokkha_word_by_word.tsv:3356` | `compound` | 'fem acc sg of seyyā' in 'fem acc sg of seyyā' (seyyaṃ) |
| `data/patimokkha_word_by_word.tsv:3404` | `compound` | 'fem acc sg of seyyā' in 'fem acc sg of seyyā' (seyyaṃ) |
| `data/patimokkha_word_by_word.tsv:4712` | `compound` | 'fem acc sg of seyyā' in 'fem acc sg of seyyā' (seyyaṃ) |
| `data/patimokkha_word_by_word.tsv:4861` | `compound` | 'fem acc sg of seyyā' in 'fem acc sg of seyyā' (seyyaṃ) |

## Acceptance

- `uv run python scripts/verify_key.py` exits 0 with no findings.
- `uv run python scripts/check_sutta_links.py` exits 0.
- `uv run pytest tests/ -q` passes.
- `git diff --check` is clean.
- `docs/` still contains every original analysis, gloss and alternative reading.
