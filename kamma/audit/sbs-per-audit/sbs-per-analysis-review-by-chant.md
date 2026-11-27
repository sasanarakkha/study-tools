# SBS Pāḷi–English chant analysis — merged review, in reading order

Date: 2026-11-09. Source of every suggestion: (1) the original audit `kamma/archive/audit/sbs-per-analysis-audit.md` Parts 1–8 (**A**), (2) the second review found in `temp/Chanting Book Analaysis*` (**B**, "Reviewer B"; the two folders are identical). Rebuilt here **per chant, in line order**, so that everything about one chant is read in one place. Line numbers refer to the current files in `docs/6-pali-class/sbs-per-analysis/` (pubbakicca line numbers renumbered 2026-11-25; match on the quoted text, not the line number alone).

## How to use

1. **Policies first** (next section): each policy affects many rows. Delete the policy line you reject, or for an A/B policy pair keep one. Rows belonging to a policy carry its tag in the *Source* column.
2. **Then read chant by chant.** Delete any row you disagree with. Rows marked ⚔ are conflicts: delete the option you do not want from inside the row (or the whole row to reject both). On 2026-11-25 every row already implemented or rejected (`done`, `drop`, `gone`, ✗) was removed, so the file lists only work still to apply or decide.
3. Hand the file to an implementing agent. **Agent rules:** match on quoted current text and grep before every edit; stop and report on mismatch; never change Pāḷi chant lines unless a row says so explicitly; implement nothing from a policy whose line was deleted; where two rows touch the same cell, the specific row beats the bulk-policy row; never implement a ✗ or ⚑ row; if a ⚔ row still lists both options, stop and ask. **The `Re-check` cell overrides the original suggestion:** a `drop` row is not implemented, an `adjust` row uses the re-check replacement, an `undecided` row waits for the owner, `gone` and `keep` leave the original suggestion as it stands. Rows in the Fresh look section follow the same rules; there, Conf. below 8 means "check before changing".

**Source column legend**

| Tag | Meaning |
|---|---|
| A1 / A2 / A3 | audit Part 1 (`ṃ` corruption) / Part 2 (shifted columns) / Part 3 (split glosses) |
| A4 | audit Part 4 grammar-tag correction |
| A5.n | audit Part 5 notation rule *n*, **computed per row** for this document (the audit gave only examples/counts) |
| A6 / A7 | audit Part 6 translation typos / Part 7 content errors |
| A8-Dn | audit decision Dn |
| B-Nxx | Reviewer B, specific new correction |
| B-Cn | conflict between audit and Reviewer B at this place |
| B-Pn, B-11.n | Reviewer B bulk policy (see policy list) |
| B-Qn | Reviewer B change to Pāḷi chant text (decision) |
| B-X2 ⚑ | `na` Grammar `neg` → ∅ — weak rejection, left for your decision; not implemented unless you remove the ⚑ |
| B=A | Reviewer B proposes the same as the audit (no extra action) |
| ✔ | appended to an audit row when Reviewer B proposes the identical change |

## Policies (decide once, applies to the tagged rows)

| Policy | From | Rule | Rows | Re-check |
|---|---|---|---| --- |
| **A5.1** | Audit 5.1 | `1st`/`2nd`/`3rd` → `1`/`2`/`3` in Grammar | 19 | undecided |
| **A5.2** | Audit 5.2 | `instr`/`inst` → `ins` | 17 | undecided |
| **A5.3** | Audit 5.3 | reflexive notation → `refl`, mood first (`imp.refl.1.pl`). **Pair with B-11.2 — keep one.** | 14 | undecided |
| **A5.4** | Audit 5.4 | `emphat`/`emph.`/`emp` → `emph` | 0 | undecided |
| **A5.5** | Audit 5.5 | `pres` → `pr` | 0 | undecided |
| **A5.6** | Audit 5.6 | compressed one-letter tags (`m.n.s`, `nt.i.sg` …) → full form | 0 | undecided |
| **A5.7** | Audit 5.7 | strip trailing periods in tags (bare `masc.`→`masc`; **keeps** bare gender on compound members — pair with B-11.3) | 45 | undecided |
| **A5.8** | Audit 5.8 | composite POS (`verbinf`, `verbaor.1.s`, …) → POS + Grammar | 1 | undecided |
| **A5.9** | Audit 5.9 | `v.pass`/`v.caus`/`v.refl`/`prp.caus` → `verb`/`prp` + tag in Grammar | 0 | undecided |
| **A5.10** | Audit 5.10 | `neg`/`conj`/`interr`/`prep`/`adv` in the POS column → POS `ind`, word moved to Grammar. *Caveat: the audit text also lists `card`; I did not compute `card` rows because audit D4 and B-P8 want POS `card` — confirm.* | 9 | undecided |
| **A5.11** | Audit 5.11 | `from loc.sg` → `adv`; `from ger` → `ger` | 0 | undecided |
| **A5.12** | Audit 5.12 | `fem nom pl` → `fem.nom.pl` | 0 | undecided |
| **D3** | Audit D3 | `<br>` inside tables: keep (document exception) or convert `A<br>(or)<br>B` → `A (or) B` | 6 | undecided |
| **D4** | Audit D4 | unify composite POS values (`pp as adj`, `adj (as noun)`, `v + pn`, …) — **decision needed which form**; Reviewer B's rows (B-N…) already propose one form for the `pp as adj` / `adj (as noun)` family | 17 | undecided |
| **D5** | Audit D5 | unbold Pāḷi chant lines that are bolded like translations | 19 | undecided |
| **D8** | Audit D8 | quote-style sweep (straight apostrophes, balanced pairs) | 22 | undecided |
| **B11.2** | Reviewer B 11.2 | **drop `refl`** (`imp.1.pl`) — *alternative to A5.3, keep one* | 7 | undecided |
| **B11.3** | Reviewer B 11.3 | **blank** Grammar of compound members (`word-`) that carry a bare gender — *alternative to the A5.7 keep-bare-gender stance; 531 of ~700 compound rows are already empty* | 34 | undecided |
| **B11.4** | Reviewer B 11.4 | POS `ger`/`abs` with empty Grammar instead of `verb`+`ger`/`abs` — *alternative to the corpus convention (130 rows keep `verb`); if chosen, extend to all rows* | 20 | undecided |
| **BP1** | Reviewer B P1 | `ind` rows: Grammar ∅ → `adv` (DPD sub-type) | 128 | undecided |
| **BP2** | Reviewer B P2 | `ca` etc: Grammar ∅ → `conj` | 114 | undecided |
| **BP3** | Reviewer B P3 | Grammar ∅ → `emph` | 44 | undecided |
| **BP4** | Reviewer B P4 | Grammar ∅ → `excl` (`handa`, `namo`, `vata`, `addhā`) | 21 | undecided |
| **BP5** | Reviewer B P5 | Grammar ∅ → `prep` | 5 | undecided |
| **BP6** | Reviewer B P6 | Grammar ∅ → `interr` | 8 | undecided |
| **BP7** | Reviewer B P7 | POS `ind` → `sandhi` for fused words (`kiñcāpi`, `yadidaṃ`, `n'eva` …); leave Grammar empty | 17 | undecided |
| **BP8** | Reviewer B P8 | numerals POS `adj` → `card` | 5 | undecided |

Note: P-tagged rows of the **BP** policies are written in the tables with source `B-Pn`; the **A5.n** rows with source `A5.n`.

---

## 01 — Dedication of Offerings

`per-01-dedication-of-offerings.md` — 9 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 01-03 | 13 | `sammā-` | Grammar ∅ → `adv` | B-P1 | keep (8) |
| 01-06 | 48 | `sa-` | POS `pron` → `prefix`; Eng `one's own, his own OR with` → `with, accompanied by` — *`sa-` as prefix = "with"* | B-N83 | keep (8) — DPD sa 5.1: prefix, abbreviation of saha, "with; having" |
| 01-07 | 50 | `sa-` | POS `pron` → `prefix`; Eng `one's own, his own OR with` → `with, accompanied by` — *same as 01:48* | B-N84 | keep (8) — DPD sa 5.1: prefix "with" (same as 01-06) |
| 01-08 | 73 | `sādhu` | Gr ∅ → `excl`; Eng `it is good, would be good, please` → `it is good (for); it would be good (if)` | B-N76 | keep (9) |
| 01-10 | 77 |  | **D3** `<br>` inside table cells (lines 77). Policy: keep (note the exception) or convert `A<br>(or)<br>B` → `A (or) B`. | A8-D3 | undecided — owner decision D3: whether to keep `<br>` in table cells. The `<br>` is still at per-01:77 (mech `gone` is a false negative). |
| 01-13 | 79 | `api` | ⚔ **C1 — keep ONE:** **Option A (audit)** Part 5.4: Grammar `emphat` → `emph`  ·  **Option B (reviewer)** Grammar `emphat` → ∅ (empty)  ·  *DPD lists `api` as plain `ind`.* | B-C1 | undecided |
| 01-16 | 91 | `mānasā` | Gr `nt.abl/instr.sg` → `nt.ins.sg`; Eng `from (with) a mind, intention` → `with a mind, intention` — *extends audit Part 5.2* | B-N21 | adjust: per-01:91 `\| mānasā \| noun \| nt.abl/instr.sg \| from (with) a mind, intention \|` → `\| mānasā \| adj \| masc.nom.sg \| having a mind, intention \|`. DPD mānasa 1 is adj in comps ("of such mind; having such intention"); the bahubbīhi `pacchimā-janatānukampa-mānasā` agrees with `bhagavā`, as the translation "having a mind full of compassion" shows. DPD silent on the form `mānasā`. (6) |
| 01-17 | 102 | `paṇṇākāra-` | Gr ∅ → `masc` — *adds bare gender — contradicts policy 11.3 (B)* | B-N22 | undecided — owner decision: bare gender on compound members (A5.7 keeps it, B11.3 blanks it). If the gender is kept, DPD confirms `paṇṇākāra` is masc. |
| 01-21 | 146 | `svākkhāto` | POS `pp as adj` → `adj` — *D4: unify `pp as adj`* | B-N86 | undecided — owner decision D4: one form for `pp as adj` (B proposes `adj`). DPD svākkhāta is adj, which supports B's form. |

## 02 — Preliminary Homage

`per-02-preliminary-homage.md` — 4 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 02-01 | 9 | `handa` | Grammar ∅ → `excl` | B-P4 | keep (9) |
| 02-05 | 19 | `karomase` | Grammar `ref.imp.1.pl` → `imp.refl.1.pl` | A5.3 | undecided — owner decision: A5.3 (`imp.refl.1.pl`) or B11.2 (`imp.1.pl`). DPD gives `karomase` as "imp, reflx 1st pl", which supports keeping refl. — interim 2026-11-25 verify_key pass: cell set to `imp.refl.1.pl` (A5.3 form, DPD reflx); A5.3/B11.2 still open |
| 02-06 | 19 | `karomase` | Grammar `ref.imp.1.pl` → `imp.1.pl` (reviewer drops `refl`; audit 5.3 keeps it: `imp.refl.1.pl`) — policy 11.2 | B-11.2 | undecided — same A5.3/B11.2 pair as 02-05. DPD marks `karomase` as reflx. — interim 2026-11-25 verify_key pass: see 02-05 |
| 02-07 | 27 | `namo` | Grammar ∅ → `excl` | B-P4 | keep (9) — DPD example checked (35781): does not decide this |

## 03 — Homage to the Buddha

`per-03-homage-to-the-buddha.md` — 8 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 03-01 | 9 | `handa` | Grammar ∅ → `excl` | B-P4 | keep (9) |
| 03-02 | 13 | `karomase` | Grammar `ref.pr.1.pl` → `imp.refl.1.pl` | A5.3 | undecided — A5.3/B11.2 choice on `refl`. Either way, per-03:13 must change `pr` → `imp` (DPD: imp, reflx 1st pl). — interim 2026-11-25 verify_key pass: cell set to `imp.refl.1.pl` (pr → imp applied); A5.3/B11.2 still open |
| 03-03 | 13 | `karomase` | Grammar `ref.pr.1.pl` → `imp.1.pl` (reviewer drops `refl`; audit 5.3 keeps it: `imp.refl.1.pl`) — policy 11.2 | B-11.2 | undecided — same A5.3/B11.2 pair as 03-02. The `pr` → `imp` change applies either way. — interim 2026-11-25 verify_key pass: see 03-02 |
| 03-04 | 25 | `sammā-` | Grammar ∅ → `adv` | B-P1 | keep (8) |
| 03-05 | 46 | `bhagavā` | POS `adj` → `noun`; Eng `fortunate, illustrious, sublime, blessed, happy glorious, auspicious` → `Sublime One, Blessed One, Fortunate One` — *DPD: bhagavant 1 = masc noun* | B-N88 | keep (9) |
| 03-06 | 71 | `abhiññā` | POS `verb` → `ger`, Grammar `ger` → ∅ (reviewer; audit/corpus keep `verb` + `ger`) — policy 11.4 | B-11.4 | undecided — owner decision B11.4: POS `ger` with empty Grammar, or the corpus form `verb` + `ger`. DPD: abhiññā 3 is ger. |
| 03-07 | 72 | `sacchikatvā` | POS `verb` → `abs`, Grammar `abs` → ∅ (reviewer; audit/corpus keep `verb` + `abs`) — policy 11.4 | B-11.4 | undecided — owner decision B11.4 (as 03-06). DPD: sacchikatvā is abs. |
| 03-09 | 90 |  | Pāḷi chant text: `sātthaṃ sabyañjaṇaṃ kevala-paripuṇṇaṃ …` → `sabyañjaṇaṃ` → `sabyañjanaṃ` — headword row per-03:95 is already `sabyañjanaṃ`; DPD spelling  *(decision; data-preservation rule)* | B-Q1 | keep (8) — DPD sabyañjana (and the idiom `sātthaṃ sabyañjanaṃ`) is spelt with dental n; the chant-line change still needs owner sign-off (data preservation) |

## 04 — Homage to the Dhamma

`per-04-homage-to-the-dhamma.md` — 4 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 04-01 | 9 | `handa` | Grammar ∅ → `excl` | B-P4 | keep (9) |
| 04-02 | 13 | `karomase` | Grammar `imp.ref.pr.1.pl` → `imp.refl.1.pl` | A5.3 | undecided — owner decision A5.3/B11.2 (DPD: imp, reflx 1st pl). — interim 2026-11-25 verify_key pass: cell set to `imp.refl.1.pl`; A5.3/B11.2 still open |
| 04-03 | 13 | `karomase` | Grammar `imp.ref.pr.1.pl` → `imp.1.pl` (reviewer drops `refl`; audit 5.3 keeps it: `imp.refl.1.pl`) — policy 11.2 | B-11.2 | undecided — same pair as 04-02. — interim 2026-11-25 verify_key pass: see 04-02 |
| 04-04 | 37 | `paccattaṃ` | POS `adv` → `ind`; Grammar `ind` → `adv`  ✔ *Reviewer B proposes the same.* | A5.10 | keep (9) |

## 05 — Homage to the Saṅgha

`per-05-homage-to-the-sangha.md` — 8 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 05-01 | 9 | `handa` | Grammar ∅ → `excl` | B-P4 | keep (9) |
| 05-02 | 13 | `karomase` | Grammar `imp.ref.pr.1.pl` → `imp.refl.1.pl` | A5.3 | undecided — owner decision A5.3/B11.2 (DPD: imp, reflx 1st pl). — interim 2026-11-25 verify_key pass: cell set to `imp.refl.1.pl`; A5.3/B11.2 still open |
| 05-03 | 13 | `karomase` | Grammar `imp.ref.pr.1.pl` → `imp.1.pl` (reviewer drops `refl`; audit 5.3 keeps it: `imp.refl.1.pl`) — policy 11.2 | B-11.2 | undecided — same pair as 05-02. — interim 2026-11-25 verify_key pass: see 05-02 |
| 05-04 | 58 | `yadidaṃ` | POS `adv` → `ind`; Grammar `ind` → `adv` | A5.10 | adjust: per-05:58 `\| yadidaṃ \| adv \| ind \|` → `\| yadidaṃ \| sandhi \| \|`. DPD gives yadidaṃ as sandhi (yad + idaṃ), so `ind` + `adv` is wrong. This is the same as BP7. (8) |
| 05-05 | 58 | `yadidaṃ` | ⚔ **same cells as the A5.10 row above — keep ONE:** **Option A (A5.10)** POS `adv` → `ind`, Grammar `ind` → `adv`  ·  **Option B (B-P7)** POS `adv` → `sandhi`, Grammar `ind` → ∅ (reviewer himself wrote `sandhi` in both POS and Grammar; I recommend Grammar empty)  ·  *Do not apply both.* | B-P7 | undecided |
| 05-07 | 59 | `cattāri` | POS `adj` → `card` | B-P8 | keep (9) |
| 05-08 | 61 | `aṭṭha` | POS `adj` → `card` | B-P8 | keep (9) |
| 05-09 | 76 |  | Pāḷi chant text: `āhuṇeyyo pāhuṇeyyo dakkhiṇeyyo …` → `āhuneyyo pāhuneyyo` — headword rows per-05:80/81 and per-57:68/69 already `āhuneyyo`/`pāhuneyyo`; per-57 chant line was not flagged  *(decision; data-preservation rule)* | B-Q2 | keep (8) — DPD headwords āhuneyya, pāhuneyya (dental n); the chant-line change still needs owner sign-off (data preservation) |

## 06 — Salutation to The Triple Gem

`per-06-salutation-to-the-triple-gem.md` — 24 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 06-01 | 9 | `handa` | Grammar ∅ → `excl` | B-P4 | keep (9) |
| 06-02 | 11 | `ratanattaya-` | Grammar `nt.` → `nt` | A5.7 | undecided — owner decision on bare gender on compound members (A5.7 `nt` or B11.3 blank). DPD: ratanattaya is nt. |
| 06-03 | 12 | `paṇāma-` | Grammar `masc.` → `masc` | A5.7 | undecided — same compound-member gender decision as 06-02. DPD: paṇāma is masc. |
| 06-04 | 14 | `ceva` | ⚔ **C12 — keep ONE:** **Option A (audit)** Part 1: POS `idioṃ` → `idiom`  ·  **Option B (reviewer)** POS `idioṃ` → `sandhi`  ·  *Also affects every other `idioṃ` row if B is taken as a principle (see Part 14 P7).* | B-C12 | undecided — interim 2026-11-25 verify_key pass: Option A applied (`idiom`); C12 still open |
| 06-05 | 15 | `saṃvega-` | Grammar `masc.` → `masc` | A5.7 | undecided — same compound-member gender decision as 06-02. DPD: saṃvega is masc. |
| 06-06 | 18 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 06-07 | 19 | `bhaṇāmase` | Grammar `imp.reflx.1.pl` → `imp.refl.1.pl` | A5.3 | undecided — owner decision A5.3/B11.2. DPD gives `bhaṇāmase` as "imp, reflx 1st pl", using DPD's own label `reflx`. |
| 06-08 | 19 | `bhaṇāmase` | Grammar `imp.reflx.1.pl` → `imp.1.pl` (reviewer drops `refl`; audit 5.3 keeps it: `imp.refl.1.pl`) — policy 11.2 | B-11.2 | undecided — same pair as 06-07. |
| 06-09 | 100 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1/2.2: ind, conj |
| 06-11 | 146 |  | **D3** `<br>` inside table cells (lines 146, 175). Policy: keep (note the exception) or convert `A<br>(or)<br>B` → `A (or) B`. | A8-D3 | undecided — owner decision D3 on `<br>` in table cells. `<br>` is still at per-06:146 and 175 (mech `gone` is a false negative). |
| 06-13 | 169 |  | **D5** Pāḷi chant line is bolded like a translation → unbold (policy D5; per-39's deva-refrain block is systematic — decide once) | A8-D5 | keep (8) |
| 06-14 | 174 | `evaṃ-` | Grammar ∅ → `adv` | B-P1 | keep (8) |
| 06-17 | 178 | `vandayatā` | POS `pp` → `prp`; Gr `masc.instr.sg.` → `masc.ins.sg`; Eng `by respected; revered; honoured` → `by one venerating, paying respect` — *extends audit Part 5.2 (`instr` → `ins`)* | B-N89 | keep (6) — DPD silent: vandayant — partly done 2026-11-25 verify_key pass: POS `prp` and Grammar `masc.ins.sg` applied; the English change is not applied (it would replace the existing gloss) — owner |
| 06-19 | 188 |  | **D5** Pāḷi chant line is bolded like a translation → unbold (policy D5; per-39's deva-refrain block is systematic — decide once) | A8-D5 | keep (8) |
| 06-20 | 194 | `yaṃ` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 06-21 | 199 |  | **D5** Pāḷi chant line is bolded like a translation → unbold (policy D5; per-39's deva-refrain block is systematic — decide once) | A8-D5 | keep (8) |
| 06-22 | 205 | `ve` | Grammar ∅ → `emph` | B-P3 | keep (9) — DPD ve: ind, emph |
| 06-23 | 221 | `sammā-` | Grammar ∅ → `adv` | B-P1 | keep (8) |
| 06-24 | 231 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 06-25 | 249 | `evaṃ` | Grammar ∅ → `adv` | B-P1 | keep (8) |
| 06-35 | 350 | `evaṃ` | Grammar ∅ → `adv` | B-P1 | keep (8) |
| 06-36 | 351 | `bahulaṃ` | POS `adv` → `ind`; Grammar `` → `adv` | A5.10 | keep (9) |
| 06-38 | 362 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 06-43 | 461 | `paññāyethā'ti` | Grammar `opt.ref.3.sg` → `opt.refl.3.sg` | A5.3 | undecided — owner decision A5.3/B11.2. `ref` is a typo either way: `opt.refl.3.sg` (A5.3) or `opt.3.sg` (B11.2). DPD paññāyetha: "opt, reflx 3rd sg", which supports keeping refl. — interim 2026-11-25 verify_key pass: cell set to `opt.refl.3.sg`; A5.3/B11.2 still open |

## 07 — The Buddha's First Exclamation

`per-07-the-buddhas-first-exclamation.md` — 1 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 07-02 | 50 | `ajjhagā` | ⚔ **C3 — keep ONE:** **Option A (audit)** Part 4: Grammar → `aor.3.sg`  ·  **Option B (reviewer)** Grammar → `imperf` (reviewer dropped person/number; if B is kept write `imperf.3.sg`)  ·  *Audit Part 4 has the same pair for `per-54:126`; use the same choice for both. Reviewer did not touch per-54:126.* | B-C3 | undecided — interim 2026-11-25 verify_key pass: cell set to `imperf.3.sg` (DPD ajjhagā = imperf); C3 still open, and per-54:126 is not changed |

## 08 — Respect for The Dhamma

`per-08-respect-for-the-dhamma.md` — 10 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 08-01 | 14 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 08-02 | 18 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 08-03 | 22 | `c'etarahi` | POS `ind` → `sandhi` (leave Grammar empty; reviewer also wrote `sandhi` in Grammar — not recommended) | B-P7 | keep (7) — DPD silent: c'etarahi (DPD etarahi: ind, adv; the parallel fusions cāpi, athāpi are sandhi) |
| 08-04 | 40 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 08-05 | 41 | `atha-api` | POS `ind` → `sandhi` (leave Grammar empty; reviewer also wrote `sandhi` in Grammar — not recommended) | B-P7 | keep (9) — DPD athāpi: sandhi |
| 08-07 | 55 | `hi` | Grammar ∅ → `emph` | B-P3 | keep (9) — DPD hi 1: ind, emph |
| 08-10 | 74 | `hi` | Grammar ∅ → `emph` | B-P3 | keep (9) — DPD hi 1: ind, emph |
| 08-11 | 77 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 08-14 | 98 | `have` | Grammar ∅ → `emph` | B-P3 | keep (9) |
| 08-15 | 102 | `suciṇṇo` | POS `pp as adj` — unify to one form (see policy D4) | A8-D4 | undecided — owner decision D4: one form for `pp as adj`. DPD suciṇṇa is adj. |

## 09 — Going to True and False Refuges

`per-09-going-to-true-and-false-refuges.md` — 10 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 09-01 | 14 | `ve` | Grammar ∅ → `emph` | B-P3 | keep (9) — DPD ve: ind, emph |
| 09-02 | 19 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 09-03 | 35 | `kho` | Grammar ∅ → `emph` | B-P3 | keep (9) |
| 09-04 | 43 | `āgamma` | POS `verb` → `ger`, Grammar `ger` → ∅ (reviewer; audit/corpus keep `verb` + `ger`) — policy 11.4 | B-11.4 | undecided — owner decision B11.4. DPD: āgamma 1 is ger. — DPD example checked (11224): does not decide this |
| 09-06 | 56 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.2: ind, conj ("but") |
| 09-07 | 62 | `cattāri` | POS `adj` → `card` | B-P8 | keep (9) — DPD example checked (26118): does not decide this |
| 09-08 | 78 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 09-10 | 81 | `ca-` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 09-11 | 96 | `kho` | Grammar ∅ → `emph` | B-P3 | keep (9) |
| 09-12 | 104 | `āgamma` | POS `verb` → `ger`, Grammar `ger` → ∅ (reviewer; audit/corpus keep `verb` + `ger`) — policy 11.4 | B-11.4 | undecided — owner decision B11.4. DPD: āgamma 1 is ger. |

## 10 — The Pāṭimokkha Exhortation

`per-10-the-patimokkha-exhortation.md` — 5 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 10-05 | 41 | `hi` | Grammar ∅ → `emph` | B-P3 | keep (9) — DPD hi 1: ind, emph |
| 10-07 | 61 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 10-08 | 64 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 10-09 | 67 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 10-10 | 70 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |

## 11 — The Three Characteristics

`per-11-the-three-characteristics.md` — 14 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 11-01 | 16 | `iti` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 11-02 | 18 | `paññāya` | POS `verb` → `noun`; Gr `abs` → `fem.ins.sg`; Eng `knowing, understanding (or) noun f.ins.s with understanding` → `with understanding, with wisdom` — *gloss held two alternative readings; reviewer chose the noun reading* | B-N93 | keep (8) |
| 11-03 | 21 |  | **D8** quote style: opening quote missing / unbalanced (policy D8: straight apostrophes, balanced pairs) | A8-D8 | undecided — owner decision D8. If applied: per-11:21 `**all conditioned things are impermanent'` → `**'all conditioned things are impermanent'`. |
| 11-05 | 45 |  | **D8** quote style: opening quote missing / unbalanced (policy D8: straight apostrophes, balanced pairs) | A8-D8 | undecided — owner decision D8. If applied: per-11:45 `**all conditioned things are unsatisfactory'` → `**'all conditioned things are unsatisfactory'`. |
| 11-07 | 58 |  | **D8** quote style: opening quote missing / unbalanced (policy D8: straight apostrophes, balanced pairs) | A8-D8 | undecided — owner decision D8. If applied: per-11:58 `**everything is void of self'` → `**'everything is void of self'`. |
| 11-08 | 78 | `eva-` | Grammar ∅ → `emph` | B-P3 | keep (8) |
| 11-09 | 90 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 11-10 | 91 | `kho` | Grammar ∅ → `emph` | B-P3 | keep (9) |
| 11-12 | 97 | `pāram-` | Grammar ∅ → `prep` | B-P5 | keep (9) — DPD pāraṃ: ind, prep |
| 11-13 | 112 | `vippahāya` | POS `verb` → `ger`, Grammar `ger` → ∅ (reviewer; audit/corpus keep `verb` + `ger`) — policy 11.4 | B-11.4 | undecided — owner decision B11.4. DPD: vippahāya is ger. — DPD example checked (68513): does not decide this |
| 11-14 | 118 | `āgamma` | POS `verb` → `ger`, Grammar `ger` → ∅ (reviewer; audit/corpus keep `verb` + `ger`) — policy 11.4 | B-11.4 | undecided — owner decision B11.4. DPD: āgamma 1 is ger. |
| 11-15 | 120 | `yattha` | Grammar ∅ → `adv` | B-P1 | keep (9) — DPD example checked (53542): does not decide this |
| 11-16 | 130 | `tatra-` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 11-17 | 133 | `hitvā` | POS `verb` → `abs`, Grammar `abs` → ∅ (reviewer; audit/corpus keep `verb` + `abs`) — policy 11.4 | B-11.4 | undecided — owner decision B11.4. DPD: hitvā is abs. |

## 12 — The Burdens

`per-12-the-burdens.md` — 5 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 12-01 | 14 | `have` | Grammar ∅ → `emph` | B-P3 | keep (9) |
| 12-02 | 17 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 12-03 | 33 | `nikkhipitvā` | POS `verb` → `abs`, Grammar `abs` → ∅ (reviewer; audit/corpus keep `verb` + `abs`) — policy 11.4 | B-11.4 | undecided — owner decision B11.4. DPD: nikkhipitvā is abs. — DPD example checked (36815): does not decide this |
| 12-04 | 38 | `anādiya` | POS `verb` → `ger`, Grammar `ger` → ∅ (reviewer; audit/corpus keep `verb` + `ger`) — policy 11.4 | B-11.4 | undecided — owner decision B11.4. DPD: anādiya is ger. — DPD example checked (3963): does not decide this |
| 12-05 | 41 | `abbuyha` | POS `verb` → `ger`, Grammar `ger` → ∅ (reviewer; audit/corpus keep `verb` + `ger`) — policy 11.4 | B-11.4 | undecided — owner decision B11.4. DPD: abbuyha is ger. — DPD example checked (7224): does not decide this |

## 13 — From the Elder Raṭṭhapāla

`per-13-from-the-elder-ratthapala.md` — 31 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 13-02 | 14 |  | **D3** `<br>` inside table cells (lines 14). Policy: keep (note the exception) or convert `A<br>(or)<br>B` → `A (or) B`. | A8-D3 | undecided — owner decision D3 on `<br>`. The `<br>` is still at per-13:14 (mech `gone` is a false negative). |
| 13-04 | 22 | `dhuvaṃ` | Grammar ∅ → `adv` | B-P1 | keep (9) — DPD example checked (35247): does not decide this |
| 13-08 | 37 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 13-09 | 38 | `aṭṭhiṃ` | Gr `nt.nom.sg` → `nt.acc.sg` — *acc., not nom.* | B-N37 | undecided — DPD aṭṭhi 1.1 is nt ("bone") but DPD silent on the form `aṭṭhiṃ`; the syntax choice is still open: the bold translation reads `aṭṭhiṃ` as the subject of `sobhati` (nom); B reads it as the object of `passa` (acc). |
| 13-10 | 40 | `onaddhaṃ` | Gr `nt.nom.sg` → `nt.acc.sg` — *acc., not nom.* | B-N38 | undecided — depends on 329 (`onaddhaṃ` agrees with `aṭṭhiṃ`). DPD onaddha is pp, so the POS is right. |
| 13-11 | 41 | `saha` | Grammar ∅ → `prep` | B-P5 | keep (9) |
| 13-13 | 52 | `alattaka-` | Grammar `masc` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision A5.7/B11.3. If the gender is kept, DPD gives alattaka as nt, so per-13:52 `masc` → `nt`. |
| 13-14 | 58 | `alaṃ` | Grammar ∅ → `emph` | B-P3 | keep (9) |
| 13-15 | 62 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.2: ind, conj ("but") |
| 13-17 | 72 | `aṭṭha-` | POS `adj` → `card` | B-P8 | keep (9) |
| 13-19 | 106 | `laddhāna` | POS `verb` → `abs`, Grammar `abs` → ∅ (reviewer; audit/corpus keep `verb` + `abs`) — policy 11.4 | B-11.4 | undecided — owner decision B11.4. DPD: laddhāna is abs. |
| 13-22 | 128 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 13-23 | 130 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 13-25 | 137 | `hutvāna` | POS `verb` → `abs`, Grammar `abs` → ∅ (reviewer; audit/corpus keep `verb` + `abs`) — policy 11.4 | B-11.4 | undecided — owner decision B11.4. DPD: hutvāna is abs. — DPD example checked (71386): does not decide this |
| 13-26 | 158 | `labhate` | Grammar `pr.refl.3.sg` → `pr.3.sg` (reviewer drops `refl`; audit 5.3 keeps it: `imp.refl.1.pl`) — policy 11.2 | B-11.2 | undecided — owner decision A5.3/B11.2. DPD gives labhate as "pr, reflx 3rd sg", which supports keeping refl. |
| 13-27 | 161 | `cāpi` | POS `ind` → `sandhi` (leave Grammar empty) | B-P7 | keep (10) |
| 13-29 | 183 | `hi` | Grammar ∅ → `emph` | B-P3 | keep (9) — DPD hi 1: ind, emph |
| 13-30 | 184 | `paññā-` | Grammar `fem.nom.sg` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision A5.7/B11.3; note `paññā-` is sandhi (paññ'eva), not a compound member, and fem.nom.sg fits DPD paññā fem as subject of seyyā |
| 13-31 | 185 | `eva` | Grammar ∅ → `emph` | B-P3 | keep (8) |
| 13-32 | 190 | `idha-` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 13-33 | 193 | `hi` | Grammar ∅ → `emph` | B-P3 | keep (9) — DPD hi 1: ind, emph |
| 13-34 | 210 | `hi` | Grammar ∅ → `emph` | B-P3 | keep (9) — DPD hi 1: ind, emph |
| 13-35 | 219 | `disvā` | POS `verb` → `abs`, Grammar `abs` → ∅ (reviewer; audit/corpus keep `verb` + `abs`) — policy 11.4 | B-11.4 | undecided — owner decision B11.4; DPD disvā pos abs |
| 13-36 | 222 | `pabbajito-` | POS `pp/noun` — unify to one form (see policy D4) | A8-D4 | undecided — owner decision D4 (POS `pp/noun`); DPD has pabbajita 1 masc "monk" and pabbajita 2 pp "ordained"; the gloss "(one) gone forth, a monk" fits pabbajita 1 |
| 13-37 | 222 | `pabbajito-` | POS `pp/noun` → `pp` — *drops `/noun`* | B-N95 | undecided — owner decision D4 (B proposes `pp`); same cell as 13-36; DPD pabbajita 1 (masc, "monk") fits this gloss better than `pp` |
| 13-38 | 241 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 13-39 | 243 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 13-40 | 247 | `disvā` | POS `verb` → `abs`, Grammar `abs` → ∅ (reviewer; audit/corpus keep `verb` + `abs`) — policy 11.4 | B-11.4 | undecided — owner decision B11.4; DPD disvā pos abs |
| 13-41 | 248 | `pabbajito-` | POS `pp/noun` — unify to one form (see policy D4) | A8-D4 | undecided — owner decision D4 (POS `pp/noun`); DPD has pabbajita 1 masc "monk" and pabbajita 2 pp "ordained"; the gloss "(one) gone forth, a monk" fits pabbajita 1 |
| 13-42 | 248 | `pabbajito-` | POS `pp/noun` → `pp` — *same* | B-N96 | undecided — owner decision D4 (B proposes `pp`); same cell as 13-41; DPD pabbajita 1 (masc, "monk") fits this gloss better than `pp` |
| 13-44 | 253 | `eva` | Grammar ∅ → `emph` | B-P3 | keep (8) |

## 14 — From the Elder Pārāpariya

`per-14-from-the-elder-parapariya.md` — 12 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 14-08 | 83 | `\>na-` | POS `neg` → `ind`; Grammar `` → `neg` | A5.10 | keep (8) — DPD na 1: ind, so POS `neg` → `ind` is right; Grammar `neg` vs ∅ follows owner decision B-X2⚑ |
| 14-09 | 94 | `parikkhāre` | Gr `masc.acc.pl` → `masc.loc.sg` — *locative* | B-N45 | keep (6) |
| 14-12 | 103 | `na` | ⚔ **C13 — keep ONE:** **Option A (audit)** Part 5.10: POS `neg` → `ind`, Grammar `neg` (audit lists per-14:83,103,148)  ·  **Option B (reviewer)** POS `neg` → `ind`, Grammar ∅  ·  *Corpus has 16 existing `ind` / `neg` rows; see X2. Reviewer changed only :103 of the three.* | B-C13 | undecided |
| 14-13 | 107 | `yathā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 14-16 | 122 | `ca` | POS `conj` → `ind`; Grammar `` → `conj`  ✔ *Reviewer B proposes the same.* | A5.10 | keep (9) — DPD ca 2.1: ind, conj |
| 14-19 | 148 | `\>na-` | POS `neg` → `ind`; Grammar `` → `neg` | A5.10 | keep (8) — DPD na 1: ind, so POS `neg` → `ind` is right; Grammar `neg` vs ∅ follows owner decision B-X2⚑ |
| 14-20 | 182 | `teladhārāva` | Rebuild row as `\| teladhārāva \| noun \| fem.nom.sg \| as stream of oil \|` — *POS empty* | B-N4 | undecided — owner decision: POS for the head row of a split word that has `\>` sub-rows (empty, as at per-14:82, or `noun`, or `sandhi` under BP7) |
| 14-21 | 196 | `yathā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 14-22 | 207 | `upaṭṭhapetvāna,` | POS `verb` → `abs`, Grammar `abs` → ∅ (reviewer; audit/corpus keep `verb` + `abs`) — policy 11.4 | B-11.4 | undecided — owner decision B11.4; DPD upaṭṭhapetvāna pos abs |
| 14-23 | 208 | `evaṃ` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 14-24 | 220 | `saritvā` | POS `verb` → `abs`, Grammar `abs` → ∅ (reviewer; audit/corpus keep `verb` + `abs`) — policy 11.4 | B-11.4 | undecided — owner decision B11.4; DPD saritvā pos abs — DPD example checked (61084): does not decide this |
| 14-26 | 231 | `kiñcāpi` | POS `ind` → `sandhi` (leave Grammar empty) | B-P7 | keep (9) |

## 15 — On Protection

`per-15-on-protection.md` — 9 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 15-01 | 11 | `handa` | ⚔ **C2 — keep ONE:** **Option A (audit)** Part 5.4: Grammar `emp` → `emph`  ·  **Option B (reviewer)** Grammar `emp` → `excl`  ·  *DPD: `handa` = ind, excl. Choosing B is consistent with P4 (all `handa` rows → `excl`).* | B-C2 | undecided — interim 2026-11-25 verify_key pass: Option B applied (`excl`, DPD handa = ind, excl); C2 still open |
| 15-05 | 15 | `bhaṇāmase` | Grammar `imp.reflx.3.pl` → `imp.1.pl` (reviewer drops `refl`; audit 5.3 keeps it: `imp.refl.1.pl`) — policy 11.2 | B-11.2 | undecided — owner decision A5.3/B11.2; DPD keeps reflx (imp, reflx 1st pl) |
| 15-06 | 27 | `parakkamma` | POS `verb` → `ger`, Grammar `ger` → ∅ (reviewer; audit/corpus keep `verb` + `ger`) — policy 11.4 | B-11.4 | undecided — owner decision B11.4; DPD parakkamma pos ger |
| 15-07 | 31 | `nappahāya` | POS `verb` → `ger`, Grammar `ger` → ∅ (reviewer; audit/corpus keep `verb` + `ger`) — policy 11.4 | B-11.4 | undecided — owner decision B11.4; DPD nappahāya pos ger — DPD example checked (35756): does not decide this |
| 15-09 | 53 | `hi` | Grammar ∅ → `emph` | B-P3 | keep (9) — DPD hi 1: ind, emph |
| 15-10 | 55 | `bhiyyo` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 15-13 | 76 | `katvā` | POS `verb` → `abs`, Grammar `abs` → ∅ (reviewer; audit/corpus keep `verb` + `abs`) — policy 11.4 | B-11.4 | undecided — owner decision B11.4; DPD katvā pos abs |
| 15-14 | 87 | `yathā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 15-15 | 90 | `eva-` | Grammar ∅ → `emph` | B-P3 | keep (8) |

## 16 — Miscellaneous Verses

`per-16-miscellaneous-verses.md` — 16 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 16-02 | 51 | `satīmanto` | POS `adj as noun` — unify to one form (see policy D4) | A8-D4 | undecided — owner decision D4 (POS `adj as noun`) |
| 16-04 | 72 | `pubbe` | ⚔ **C10 — keep ONE:** **Option A (audit)** Part 3: `pubbe / ind / (empty) / before, previously, … in a previous life`  ·  **Option B (reviewer)** Same row but Grammar `adv`  ·  *Audit leaves Grammar empty; reviewer (and audit 5.11 for per-18:248) use `adv` for `pubbe`.* | B-C10 | undecided — interim 2026-11-25 verify_key pass: Option B applied (Grammar `adv`, DPD pubbe = ind, adv) with the full merged gloss; C10 still open |
| 16-05 | 75 | `pacchā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 16-06 | 77 | `m'āhu` | POS `v+ind` → `verb`; Gr `aor.3.sg` → `aor.3.pl` — *POS `v+ind` is a D4 composite value* | B-N103 | undecided — owner decision D4 for POS `v+ind`; keep `aor.3.sg`: DPD ahu 1.1 is "aor of hoti, was" and the subject kiñcanaṃ is sg; DPD āhu (perf 3pl of āha, "they say") is a different word from m'āhu = mā ahu — interim 2026-11-25 verify_key pass: POS set to `ind+verb` (abbreviations only), `aor.3.sg` kept; D4 still open |
| 16-07 | 79 | `majjhe` | ⚔ **C8 — keep ONE:** **Option A (audit)** Part 5.11: Grammar `from loc. sg.` → `adv`  ·  **Option B (reviewer)** POS `ind` → `noun`, Grammar `from loc. sg.` → `nt.loc.sg` (gloss unchanged: `in the present, lit. in the middle`)  ·  *DPD `majjhe` is a locative of `majjha`; ‘adv’ vs real locative.* | B-C8 | undecided — interim 2026-11-25 verify_key pass: Option A applied (`adv`, DPD majjhe = ind, adv); C8 still open |
| 16-09 | 121 | `pamatte` | POS `pp as adj` — unify to one form (see policy D4) | A8-D4 | undecided — owner decision D4 (POS `pp as adj`) |
| 16-10 | 121 | `pamatte` | POS `pp as adj` → `pp` — *D4: `pp as adj` → `pp`* | B-N105 | undecided — owner decision D4 (B proposes `pp`); same cell as 16-09 |
| 16-11 | 122 | `viññāya` | POS `verb` → `ger`, Grammar `ger` → ∅ (reviewer; audit/corpus keep `verb` + `ger`) — policy 11.4 | B-11.4 | undecided — owner decision B11.4; DPD viññāya pos ger — DPD example checked (67791): does not decide this |
| 16-12 | 139 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 16-15 | 151 | `hi` | Grammar ∅ → `emph` | B-P3 | keep (9) — DPD hi 1: ind, emph |
| 16-20 | 239 | `upādāya` | ⚔ **C9 — keep ONE:** **Option A (audit)** Part 5.11: Grammar `from ger` → `ger`  ·  **Option B (reviewer)** Grammar `from ger` → `adv`  ·  *Reviewer: DPD upādāya 2/3 = ind, adv, used as postposition.* | B-C9 | undecided — interim 2026-11-25 verify_key pass: Option B applied (`adv`, DPD upādāya 2–5 = ind, adv); C9 still open |
| 16-23 | 256 | `mā pamād'attha` | POS `ind+m+imp` — unify to one form (see policy D4) | A8-D4 | undecided — owner decision D4 (POS `ind+m+imp`) — interim 2026-11-25 verify_key pass: POS set to `ind+verb` (abbreviations only); D4 still open |
| 16-24 | 256 |  | multi-word POS tag (`v + pn` / `ind+pn` / `ind+m+imp` / `adv+ind`): use `idiom` or `sandhi` per corpus convention (policy D4) | A8-D4 | undecided — owner decision D4; duplicate of 16-23 (same cell) — interim 2026-11-25 verify_key pass: see 16-23 |
| 16-25 | 258 | `pacchā` | Grammar ∅ → `adv` | B-P1 | keep (9) — DPD example checked (39600): does not decide this |
| 16-27 | 266 |  | `There are these foots of a tree` → `There are these roots of trees` (check the table rows above for the same wording) | A6 | adjust: per-16:266 `There are these foots of a tree` → `There are these roots of trees` (7) — DPD 2026-11-26: rukkhamūla = "foot of a tree; base of a tree", not "roots"; "feet of trees" would fit DPD |
| 16-28 | 266 |  | **D6** if a table row above glosses `rukkha-mūlāni` as "foots of a tree", align with the corrected translation ("roots of trees"). | A8-D6 | adjust: per-16:252 `foots of trees, bases of trees` → `roots of trees, bases of trees` (7) — DPD 2026-11-26: rukkhamūla = "foot of a tree; base of a tree", not "roots"; "feet of trees" would fit DPD |

## 17 — A single Excellent Night

`per-17-a-single-excellent-night.md` — 17 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 17-01 | 12 | `atītaṃ` | POS `adj (as noun)` — unify to one form (see policy D4) | A8-D4 | undecided — owner decision D4 (POS `adj (as noun)`); DPD atīta 1 is nt "past; what is past" (a noun), which fits `nt.acc.sg` here; DPD atītaṃ ind, adv is the adverb "in the past" |
| 17-02 | 12 | `atītaṃ` | POS `adj (as noun)` → `adj` — *D4: unify `adj (as noun)` → `adj`* | B-N106 | undecided — owner decision D4 (B proposes `adj`); same cell as 17-01; DPD atīta 1 is nt (noun), not adj |
| 17-03 | 21 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 17-04 | 31 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 17-06 | 44 | `asaṃhiraṃ` | POS `adj (or as noun)` — unify to one form (see policy D4) | A8-D4 | undecided — owner decision D4 (POS `adj (or as noun)`); DPD asaṃhira: ptp |
| 17-07 | 44 | `asaṃhiraṃ` | POS `adj (or as noun)` → `adj` — *same* | B-N107 | undecided — owner decision D4 (B proposes `adj`); same cell as 17-06; DPD gives asaṃhira as ptp, not adj |
| 17-08 | 45 | `asaṅkuppaṃ` | POS `adj (or as noun)` — unify to one form (see policy D4) | A8-D4 | undecided — owner decision D4 (POS `adj (or as noun)`); DPD asaṅkuppa: ptp |
| 17-09 | 45 | `asaṅkuppaṃ` | POS `adj (or as noun)` → `adj` — *same* | B-N108 | undecided — owner decision D4 (B proposes `adj`); same cell as 17-08; DPD gives asaṅkuppa as ptp, not adj |
| 17-11 | 57 | `ajja-` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 17-12 | 64 | `suve` | Grammar ∅ → `adv` | B-P1 | keep (9) — DPD example checked (64642): does not decide this |
| 17-14 | 80 | `evaṃ` | Grammar ∅ → `adv` | B-P1 | keep (8) — DPD evaṃ 1: ind, adv |
| 17-15 | 81 | `vihārim-` | POS `adj (as noun)` — unify to one form (see policy D4) | A8-D4 | undecided — owner decision D4 (`adj (as noun)` form); same decision as 17-16; DPD silent: vihārin |
| 17-16 | 81 | `vihārim-` | POS `adj (as noun)` → `adj` — *same* | B-N109 | undecided — owner decision D4 (B-N109 is one option of the D4 pair with 17-15); DPD silent: vihārin |
| 17-18 | 83 | `ahorattam-` | ⚔ **same cell as A5.7 row above — keep ONE:** **Option A (A5.7)** Grammar `nt.acc.sg.` → `nt.acc.sg`  ·  **Option B (B-P1)** Grammar `nt.acc.sg.` → `adv` (reviewer wrote `adv`; current cell is `nt.acc.sg.`, not empty) | B-P1 | undecided — interim 2026-11-25 verify_key pass: 17-17 adjust applied (`adv`) |
| 17-19 | 86 | `ve` | Grammar ∅ → `emph` | B-P3 | keep (9) — DPD ve: ind, emph |
| 17-20 | 90 | `ti –` | Grammar ∅ → `adv` | B-P1 | keep (7) — DPD iti: ind, adv |
| 17-21 | 92 | `ācikkhate` | Grammar `reflex.opt.3.sg` → `opt.refl.3.sg` | A5.3 | undecided — owner decision A5.3/B11.2; DPD writes reflexive as `reflx`; DPD silent: ācikkhate (DPD ācikkhati is pr only; `-te` is a pr reflx ending, so the `opt` mood may also be wrong) |

## 18 — Setting in Motion The Wheel of Dhamma

`per-18-setting-in-motion-the-wheel-of-dhamma.md` — 17 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 18-02 | 28 | `kāmasukhallikā-` | Grammar `fem` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision A5.7/B11.3; DPD kāmasukhallikā: fem, comp (the gender itself is right) |
| 18-03 | 56 | `kho` | Grammar ∅ → `emph` | B-P3 | keep (9) — DPD kho: ind, emph |
| 18-04 | 90 | `eva` | Grammar ∅ → `emph` | B-P3 | keep (8) — DPD eva 1: ind, emph ("only; just") |
| 18-07 | 158 | `piyehi` | POS `adj (as noun)` — unify to one form (see policy D4) | A8-D4 | undecided — owner decision D4 (`adj (as noun)` form); same decision as 18-08; DPD piya 1 is adj, with noun senses piya 3 (nt, "dear one") and piya 5 (masc) |
| 18-08 | 158 | `piyehi` | POS `adj (as noun)` → `adj` — *same* | B-N110 | undecided — owner decision D4 (B-N110 is one option of the D4 pair with 18-07); DPD piya 1: adj (noun senses piya 3 nt, piya 5 masc) |
| 18-10 | 171 | `na` | reviewer: Grammar `neg` → ∅ — **⚑ user decision, not implemented unless you remove the ⚑** (for the word `na` the corpus has 33 rows with empty Grammar vs 7 `neg`) | **B-X2⚑** | undecided — owner decision: Grammar for `na` (`neg` vs ∅, B-X2⚑); count 33/7 not re-checked; DPD na 1 is ind with no sub-type, which supports ∅ |
| 18-11 | 245 | `dukkhaṃ` | ⚔ **C4 — keep ONE:** **Option A (audit)** Part 2: rebuilt row `noun` / `nt.nom.sg` (subject of `idaṃ dukkhaṃ ariyasaccaṃ`)  ·  **Option B (reviewer)** Rebuilt row `noun` / `nt.acc.sg` (reviewer just fixed the `nt.ac.s` typo)  ·  *Row is column-shifted: both options rebuild the same row, only the case differs. Reviewer's meaning/POS fix is identical to A.* | B-C4 | undecided |
| 18-14 | 262 |  | **D8** quote style: opening quote missing / unbalanced (policy D8: straight apostrophes, balanced pairs) | A8-D8 | undecided — owner decision D8 (per-18:262 opening `“` missing before `This is`) |
| 18-15 | 269 | `kho` | Grammar ∅ → `emph` | B-P3 | keep (9) — DPD kho: ind, emph |
| 18-16 | 283 | `kho` | Grammar ∅ → `emph` | B-P3 | keep (9) — DPD kho: ind, emph |
| 18-17 | 286 | `dukkhaṃ` | Grammar `nt.acc.sg.` → `nt.acc.sg` | A5.7 | undecided — owner decision A5.7 (trailing period); `dukkhaṃ` at per-18:286 may be nom (subject), not acc — not judged — partly done 2026-11-25 verify_key pass: the trailing period is removed (`nt.acc.sg`); the nom/acc question (fresh row 1784) is still open |
| 18-18 | 294 |  | **D8** quote style: opening quote missing / unbalanced (policy D8: straight apostrophes, balanced pairs) | A8-D8 | undecided — owner decision D8 (per-18:294 opening `“` missing) |
| 18-19 | 314 |  | **D8** quote style: opening quote missing / unbalanced (policy D8: straight apostrophes, balanced pairs) | A8-D8 | undecided — owner decision D8 (per-18:314 opening `“` missing) |
| 18-22 | 335 |  | **D8** quote style: opening quote missing / unbalanced (policy D8: straight apostrophes, balanced pairs) | A8-D8 | undecided — owner decision D8 (per-18:335 opening `“` missing) |
| 18-25 | 364 | `dvādasa-` | POS `adj (num)` — unify to one form (see policy D4) | A8-D4 | undecided — owner decision D4; DPD dvādasa 1 = card (supports 517) |
| 18-26 | 364 | `dvādasa-` | POS `adj` → `card` | B-P8 | adjust: per-18:364 `\| dvādasa- \| adj (num) \| \|` → `\| dvādasa- \| card \| \|` (the current POS is `adj (num)`, not `adj`; DPD dvādasa 1: card) (9) |
| 18-29 | 400 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.2: ind, conj ("but") |

## 19 — Anupubba-Sikkhā

`per-19-anupubba-sikkha.md` — 12 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 19-02 | 46 | `iti` | Grammar ∅ → `adv` | B-P1 | keep (9) — DPD iti: ind, adv |
| 19-07 | 189 | `sikkhassu` | Grammar `imp.ref.2.sg` → `imp.refl.2.sg` | A5.3 | undecided — owner decision A5.3/B11.2; DPD sikkhassu: "imp, reflx 2rd sg" — interim 2026-11-25 verify_key pass: cell set to `imp.refl.2.sg`; A5.3/B11.2 still open |
| 19-08 | 190 |  | **D8** stray `”` inside the Pāḷi word `sikkhāpadesū'”ti` — remove `”` | A8-D8 | keep (8) — a stray `”` inside a Pāḷi cell is a plain error, not a style choice; the passage at L170 has `sikkhāpadesū'ti` |
| 19-10 | 316 | `iti` | Grammar ∅ → `adv` | B-P1 | keep (9) — DPD iti: ind, adv |
| 19-20 | 774 |  | multi-word POS tag (`v + pn` / `ind+pn` / `ind+m+imp` / `adv+ind`): use `idiom` or `sandhi` per corpus convention (policy D4) | A8-D4 | undecided — owner decision D4; DPD `ehi tvaṃ` = idiom (imp + pron) — interim 2026-11-25 verify_key pass: POS set to `verb + pron` (abbreviations only); D4 still open |
| 19-22 | 803 | `iti` | Grammar ∅ → `adv` | B-P1 | keep (9) — DPD iti: ind, adv |
| 19-24 | 811 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) — DPD ca 2.1: ind, conj |
| 19-35 | 1191 |  | **D8** quote style: opening quote missing / unbalanced (policy D8: straight apostrophes, balanced pairs) | A8-D8 | undecided — owner decision D8 (per-19:1191 opening quotes missing before each `This is`) |
| 19-36 | 1203 |  | **D8** quote style: opening quote missing / unbalanced (policy D8: straight apostrophes, balanced pairs) | A8-D8 | undecided — owner decision D8 (per-19:1203 opening quotes missing) |
| 19-37 | 1232 | `iti` | Grammar ∅ → `adv` | B-P1 | keep (9) — DPD iti: ind, adv, "this is" |
| 19-38 | 1245 |  | **D8** quote style: opening quote missing / unbalanced (policy D8: straight apostrophes, balanced pairs) | A8-D8 | undecided — owner decision D8 (per-19:1245 quotes not balanced) |
| 19-39 | 1255 | `kho` | Grammar ∅ → `emph` | B-P3 | keep (9) — DPD kho: ind, emph |

## 20 — Requisites for Awakening

`per-20-requisites-for-awakening.md` — 2 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 20-02 | 42 | `lokānukampāya` | Grammar `fem.instr.sg` → `fem.ins.sg` | A5.2 | keep (8) — DPD lokānukampā: fem, abstr, comp (the case was not checked) |
| 20-03 | 58 | `seyyathīdaṃ` | POS `ind` → `sandhi` (leave Grammar empty; reviewer also wrote `sandhi` in Grammar — not recommended) | B-P7 | keep (9) — DPD seyyathīdaṃ: sandhi |

## 21 — The Seven Factors of Awakening

`per-21-the-seven-factors-of-awakening.md` — 1 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 21-02 | 39 | `vimuttiñāṇadassana-` | Grammar `nt` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision A5.7/B11.3; DPD vimuttiñāṇadassana: nt, comp |

## 22 — The Noble Eightfold Path

`per-22-the-noble-eightfold-path.md` — 3 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 22-02 | 17 | `seyyathīdaṃ` | POS `ind` → `sandhi` (leave Grammar empty; reviewer also wrote `sandhi` in Grammar — not recommended) | B-P7 | keep (9) — DPD example checked (64955): does not decide this |
| 22-13 | 190 | `bhāvanāya` | Grammar `fem.instr.sg` → `fem.ins.sg` | A5.2 | keep (7) — DPD silent: case of bhāvanāya (DPD bhāvanā 1 confirms fem only; in `bhāvanāya pāripūriyā` it may be gen, not ins) |
| 22-16 | 218 | `abhijjhā-` | Grammar `fem` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision A5.7/B11.3; DPD abhijjhā is fem, so the current tag is factually right |

## 23 — Mindfulness of Breathing

`per-23-mindfulness-of-breathing.md` — 8 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 23-14 | 157 |  | **D8** quote style: opening quote missing / unbalanced (policy D8: straight apostrophes, balanced pairs) | A8-D8 | undecided — owner decision D8 (line ends with ” and has no opening quote) |
| 23-16 | 167 |  | **D8** quote style: opening quote missing / unbalanced (policy D8: straight apostrophes, balanced pairs) | A8-D8 | undecided — owner decision D8 |
| 23-18 | 174 | `kāya-` | Grammar `masc` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision A5.7/B11.3; DPD kāya is masc, so the current tag is factually right |
| 23-20 | 179 |  | **D8** quote style: opening quote missing / unbalanced (policy D8: straight apostrophes, balanced pairs) | A8-D8 | undecided — owner decision D8 |
| 23-22 | 184 | `kāya-` | Grammar `masc` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision A5.7/B11.3; DPD kāya is masc |
| 23-24 | 189 |  | **D8** quote style: opening quote missing / unbalanced (policy D8: straight apostrophes, balanced pairs) | A8-D8 | undecided — owner decision D8 |
| 23-25 | 195 | `pīti-` | Grammar `fem` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision A5.7/B11.3; DPD pīti 1.1 is fem |
| 23-28 | 229 | `citta-` | Grammar `masc` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision A5.7/B11.3; if the gender is kept, DPD citta is nt, so per-23:229 `masc` → `nt` |

## 24 — Dependent Origination

`per-24-dependent-origination.md` — 4 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 24-01 | 13 | `\>avijjā-` | Grammar `fem` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision A5.7/B11.3; DPD avijjā is fem |
| 24-02 | 14 | `\>paccayā` | Grammar `masc` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision A5.7/B11.3 (DPD paccayā is ind adv, abl sg of paccaya; paccaya itself is not in the dump) — DPD example checked (39376): does not decide this |
| 24-07 | 383 |  | Rebuild row: `\| duvidhena \| ind \| adv \| in two ways; as of two kinds; in a twofold way \|` (also drop the stray `–` after the Pāḷi word) | A3 | keep (8) — partly done 2026-11-25 verify_key pass: Grammar `adv` and the gloss merge applied; the stray `–` and the final `.` are left — owner |
| 24-09 | 579 |  | Rebuild row: `\| diṭṭhi- \| noun \| \| view, belief, opinion, concept, theory, attitude \|` (drop the duplicated "opinion") | A3 | keep (9) — partly done 2026-11-25 verify_key pass: gloss merged; the duplicated `opinion` is kept, not dropped — owner |

## 25 — The Dhamma in Brief

`per-25-the-dhamma-in-brief.md` — 1 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 25-03 | 53 | `vihareyyaṃ-` | Grammar `opt.ref.1.sg` → `opt.refl.1.sg` | A5.3 | undecided — owner decision A5.3/B11.2 (`ref` is a typo under either option: `opt.refl.1.sg` or `opt.1.sg`) — interim 2026-11-25 verify_key pass: cell set to `opt.refl.1.sg`; A5.3/B11.2 still open |

## 26 — The Four Great References

`per-26-the-four-great-references.md` — 1 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 26-06 | 173 | `h'etaṃ` | POS `ind+pn` — unify to one form (see policy D4) | A8-D4 | undecided — owner decision D4 (POS form for `ind+pn`; DPD has no h'etaṃ headword) — interim 2026-11-25 verify_key pass: POS set to `ind+pron` (abbreviations only); D4 still open |

## 27 — Principles of Cordiality

`per-27-principles-of-cordiality.md` — 3 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 27-05 | 82 |  | Rebuild row: `\| pariyāpanna- \| adj \| \| gone completely into, included in, belonging to, got into \|` (also drop the stray `”`)  ✔ *Reviewer B proposes the same.* | A3 | keep (9) — partly done 2026-11-25 verify_key pass: gloss merged; the stray `”` is kept — owner |
| 27-06 | 89 |  | Rebuild row: `\| appaṭivibhatta- \| adj \| \| not dividing for oneself, without reservations, not without sharing with others \|` (also fixes typo "onself")  ✔ *Reviewer B proposes the same row, but keeps the gloss "not for oneself dividing".* | A3 | keep (8) — partly done 2026-11-25 verify_key pass: gloss merged as written; the wording/typo change (`onself`) is not applied — owner |
| 27-09 | 138 |  | Rebuild row: `\| diṭṭhi- \| noun \| \| view, belief, opinion, concept, theory, attitude \|` (drop duplicated "opinion")  ✔ *Reviewer B proposes the same row but keeps the duplicated "opinion".* | A3 | keep (9) — partly done 2026-11-25 verify_key pass: gloss merged; the duplicated `opinion` is kept, not dropped — owner |

## 28 — Principles of Non-Decline

`per-28-principles-of-non-decline.md` — 2 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 28-01 | 30 | `sannipāta-` | Grammar `masc` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision B11.3/A5.7. DPD: sannipāta is masc |
| 28-06 | 187 |  | **D8** quote style: opening quote missing / unbalanced (policy D8: straight apostrophes, balanced pairs) | A8-D8 | undecided — owner decision D8. Line 187 ends in `”` with no opening quote in the line |

## 30 — The Buddha's Final Instruction

`per-30-the-buddhas-final-instruction.md` — 4 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 30-01 | 12 | `siyā` | Grammar `opt.3rd.sg` → `opt.3.sg` | A5.1 | keep (9) |
| 30-02 | 14 | `tumhākaṃ` | Grammar `2nd.dat.pl` → `2.dat.pl` | A5.1 | keep (9) |
| 30-03 | 29 | `no` | Grammar `1st.dat.pl` → `1.dat.pl` | A5.1 | keep (9) |
| 30-04 | 52 | `accayena` | ⚔ **C11 — keep ONE:** **Option A (audit)** Part 3: Grammar empty, full gloss incl. `lit. with gone past`  ·  **Option B (reviewer)** Grammar `adv`; reviewer's gloss is truncated (drops `, lit. with gone past`)  ·  *If B is chosen, apply only the Grammar `adv` and keep A's full gloss.* | B-C11 | undecided — interim 2026-11-25 verify_key pass: Grammar `adv` with A's full gloss (the combination the row describes); C11 still open |

## 31 — The Four Requisites

`per-31-the-four-requisites.md` — 10 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 31-01 | 21 | `ḍaṃsa-` | Grammar `masc` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision B11.3/A5.7. DPD: ḍaṃsa is masc |
| 31-02 | 22 | `makasa-` | Grammar `masc` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision B11.3/A5.7. DPD: makasa is masc |
| 31-03 | 23 | `vāt'ātapa-` | Grammar `masc` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision B11.3/A5.7. DPD: vātātapa is masc, comp |
| 31-04 | 24 | `siriṃsapa-` | Grammar `masc` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision B11.3/A5.7. DPD: siriṃsapa is masc (siriṃsapa 2 is nt) |
| 31-08 | 53 | `vihiṃsa-` | Grammar `fem` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision B11.3/A5.7. vihiṃsa is not in the DPD file |
| 31-09 | 55 | `brahmacariya-` | Grammar `nt` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision B11.3/A5.7. DPD: brahmacariya is nt |
| 31-12 | 86 | `ḍaṃsa-` | Grammar `masc` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision B11.3/A5.7. DPD: ḍaṃsa is masc |
| 31-13 | 87 | `makasa-` | Grammar `masc` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision B11.3/A5.7. DPD: makasa is masc |
| 31-14 | 88 | `vātātapa-` | Grammar `masc` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision B11.3/A5.7. DPD: vātātapa is masc |
| 31-15 | 89 | `siriṃsapa-` | Grammar `masc` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision B11.3/A5.7. DPD: siriṃsapa is masc |

## 34 — The Divine Abidings

`per-34-the-divine-abidings.md` — 1 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 34-03 | 43 | `sabbattatāya` | POS `adj` → `ind`; Gr `masc.dat.sg` → `adv`; Eng `to all encompassing, all pervading lit. all spread out` → `to all beings; encompassing all living beings` — Done 2026-11-26 in per-34: POS `ind`, Gr `adv`; left: English change (would delete "all pervading lit. all spread out") | B-N113 | keep (9) |

## 35 — Five Subjects for Frequent Recollection

`per-35-five-subjects-for-frequent-recollection.md` — 3 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 35-01 | 12 | `jarā-` | Grammar `fem` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision B11.3/A5.7. DPD: jarā is fem |
| 35-02 | 24 | `byādhi-` | Grammar `nt` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision B11.3/A5.7. DPD: byādhi is masc, so if the bare gender is kept, `nt` → `masc` |
| 35-06 | 90 | `evaṃ` | Grammar ∅ → `adv` | B-P1 | keep (9) |

## 36 — Ten Subjects for Frequent Recollection by One Who Has Gone Forth

`per-36-ten-subjects-for-frequent-recollection-by-one-who-has-gone-forth.md` — 10 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 36-02 | 28 | `vevaṇṇiya-` | ⚔ **C7 — keep ONE:** **Option A (audit)** Part 3: POS stays `adj`  ·  **Option B (reviewer)** POS `adj` → `noun`  ·  *Grammar empty in both; gloss merge identical.* | B-C7 | undecided — interim 2026-11-25 verify_key pass: Option A kept (`adj`), gloss merged; C7 still open |
| 36-03 | 60 | `kacci` | Grammar ∅ → `interr` | B-P6 | keep (9) |
| 36-04 | 61 | `nu kho` | Grammar ∅ → `interr` | B-P6 | keep (9) |
| 36-06 | 74 | `kacci` | Grammar ∅ → `interr` | B-P6 | keep (9) |
| 36-07 | 75 | `nu kho` | Grammar ∅ → `interr` | B-P6 | keep (9) |
| 36-10 | 110 | `kacci` | Grammar ∅ → `interr` | B-P6 | keep (9) |
| 36-11 | 111 | `nu kho` | Grammar ∅ → `interr` | B-P6 | keep (9) |
| 36-12 | 124 | `nu kho` | Grammar ∅ → `interr` | B-P6 | keep (9) |
| 36-13 | 125 | `me` | Grammar `1.instr.sg` → `1.ins.sg` | A5.2 | keep (9) |
| 36-14 | 126 | `uttari-` | Rebuild row as `\| uttari- \| adj \| \| over; beyond; further; moreover; additional \|` | B-N9 | adjust: per-36:126 `\| uttari- \| \| \| over; beyond; further; moreover; additional \|` → `\| uttari- \| adj \| \| superior; higher; beyond \|`. DPD uttari 1.1 is adj, "superior; supreme; better; higher"; the current gloss is the ind, adv sense (7) |

## 37 — The Thirty-Two Parts

`per-37-the-thirty-two-parts.md` — 2 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 37-04 | 55 |  | **D1** Delete this duplicate row `\| matthaluṅgaṃ \| noun \| nt.nom.sg \| the brain \|` (chant line lists it once, at the end), and delete the first "brain" in the translation line (L70). Needs approval (data-preservation rule).  ✔ *Reviewer B also deleted this row.* | A8-D1 | undecided — owner decision D1 (deleting a row falls under the data-preservation rule). The source confirms that chant line 29 has matthaluṅgan'ti only at the end and that row 68 already covers it |
| 37-06 | 70 |  | **D1** (part 2) remove the first "brain" from this translation line. | A8-D1 | undecided — owner decision D1, same as 37-04. "brain" really appears twice in L70 |

## 38 — Recollection of Impermanence

`per-38-recollection-of-impermanence.md` — 4 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 38-01 | 59 | `avassaṃ` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 38-03 | 100 | `vata` | Grammar ∅ → `excl` | B-P4 | adjust: per-38:100 `\| vata \| ind \| \|` → `\| vata \| ind \| emph \|`. The gloss `indeed` matches DPD vata 1.2 (ind, emph, "certainly; surely; indeed"), not 1.1 excl (7) |
| 38-04 | 103 | `aciraṃ` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 38-06 | 120 | `vata` | Grammar ∅ → `excl` | B-P4 | adjust: per-38:120 `\| vata \| ind \| \|` → `\| vata \| ind \| emph \|`. Same as 38-03: the gloss `indeed` is the DPD vata 1.2 emph sense (7) |

## 39 — DhammacakkappavattanaSutta

`per-39-dhammacakkappavattana-sutta.md` — 10 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 39-01 | 3 |  | **D9** Title `DhammacakkappavattanaSutta` → `Dhammacakkappavattana-Sutta` | A8-D9 | undecided — owner decision: title style. DPD headword is one word, `dhammacakkappavattanasutta`; the only defect is the capital S inside the word |
| 39-04 | 28 | `tatra` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 39-05 | 29 | `kho` | Grammar ∅ → `emph` | B-P3 | keep (9) |
| 39-07 | 89 |  | **D5** Pāḷi chant line is bolded like a translation → unbold (policy D5; per-39's deva-refrain block is systematic — decide once) | A8-D5 | undecided — owner decision D5 (line 89 is a word-breakdown label `>mahārājā + ikā`, not a chant line) |
| 39-08 | 97 |  | **D5** Pāḷi chant line is bolded like a translation → unbold (policy D5; per-39's deva-refrain block is systematic — decide once) | A8-D5 | undecided — owner decision D5 |
| 39-09 | 103 |  | **D5** Pāḷi chant line is bolded like a translation → unbold (policy D5; per-39's deva-refrain block is systematic — decide once) | A8-D5 | undecided — owner decision D5 |
| 39-10 | 109 |  | **D5** Pāḷi chant line is bolded like a translation → unbold (policy D5; per-39's deva-refrain block is systematic — decide once) | A8-D5 | undecided — owner decision D5 |
| 39-11 | 117 |  | **D5** Pāḷi chant line is bolded like a translation → unbold (policy D5; per-39's deva-refrain block is systematic — decide once) | A8-D5 | undecided — owner decision D5 |
| 39-12 | 129 |  | **D5** Pāḷi chant line is bolded like a translation → unbold (policy D5; per-39's deva-refrain block is systematic — decide once) | A8-D5 | undecided — owner decision D5 |
| 39-13 | 137 |  | **D5** Pāḷi chant line is bolded like a translation → unbold (policy D5; per-39's deva-refrain block is systematic — decide once) | A8-D5 | undecided — owner decision D5 |

## 40 — Anatta-Lakkhaṇa-Sutta

`per-40-anatta-lakkhana-sutta.md` — 14 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 40-01 | 11 | `evaṃ-` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 40-06 | 27 | `tatra` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 40-07 | 28 | `kho` | Grammar ∅ → `emph` | B-P3 | keep (9) |
| 40-11 | 60 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) |
| 40-12 | 62 | `evaṃ` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 40-13 | 66 | `evaṃ` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 40-16 | 78 | `yasmā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 40-17 | 79 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) |
| 40-18 | 80 | `kho` | Grammar ∅ → `emph` | B-P3 | keep (9) |
| 40-19 | 82 | `tasmā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 40-29 | 186 | `nu` | Grammar ∅ → `interr` | B-P6 | keep (9) |
| 40-31 | 205 | `hi-` | Grammar ∅ → `emph` | B-P3 | keep (9) |
| 40-33 | 283 | `tasmā-(t)` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 40-43 | 327 |  | **D8** quote style: `''` closers on lines 327–343 (policy D8) | A8-D8 | undecided — owner decision D8 |

## 41 — Āditta-Pariyāya-Sutta

`per-41-aditta-pariyaya-sutta.md` — 5 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 41-01 | 12 | `evaṃ-` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 41-04 | 21 | `saddhiṃ` | Grammar ∅ → `prep` | B-P5 | keep (9) |
| 41-05 | 23 | `tatra` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 41-06 | 24 | `kho` | Grammar ∅ → `emph` | B-P3 | keep (9) |
| 41-15 | 168 | `evaṃ` | Grammar ∅ → `adv` | B-P1 | keep (9) |

## 42 — Yathā Vāri-Vahā

`per-42-yatha-vari-vaha.md` — 10 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 42-01 | 10 | `yathā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 42-02 | 23 | `evam'eva` | Grammar ∅ → `adv` | B-P1 | adjust: per-42:23 `\| evam'eva \| ind \| \| …` → POS `sandhi`, Grammar stays ∅ (DPD evameva = sandhi, adv + ind; BP7 treatment, not BP1 `adv`) (6) |
| 42-03 | 24 | `ito` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 42-06 | 39 | `khippaṃ-` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 42-07 | 40 | `eva` | Grammar ∅ → `emph` | B-P3 | keep (9) |
| 42-10 | 61 | `yathā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 42-11 | 71 | `yathā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 42-15 | 121 | `abhivādana-` | Grammar `nt` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision B11.3/A5.7 (DPD abhivādana = nt) |
| 42-16 | 140 |  | **D5** Pāḷi chant line is bolded like a translation → unbold (policy D5; per-39's deva-refrain block is systematic — decide once) | A8-D5 | undecided — owner decision D5 |
| 42-18 | 153 | `sadā` | Grammar ∅ → `adv` | B-P1 | keep (9) |

## 43 — Ratanattayānubhāv'ādi-Gāthā

`per-43-ratanattayanubhavadi-gatha.md` — 7 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 43-01 | 11 |  | **D5** Pāḷi chant line is bolded like a translation → unbold (policy D5; per-39's deva-refrain block is systematic — decide once) | A8-D5 | undecided — owner decision D5 (unbold Pāḷi chant lines) |
| 43-04 | 30 | `asesato` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 43-05 | 48 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) |
| 43-06 | 50 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) |
| 43-07 | 53 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) |
| 43-09 | 57 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) |
| 43-10 | 59 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) |

## 44 — Bhojana-Dānānumodanā

`per-44-bhojana-dananumodana.md` — 2 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 44-02 | 55 | `yattha` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 44-03 | 56 | `yattha-` | Grammar ∅ → `adv` | B-P1 | keep (8) |

## 45 — Culla-Maṅgala-Cakka-Vāḷa

`per-45-culla-mangala-cakka-vala.md` — 7 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 45-02 | 78 | `sabbadā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 45-05 | 97 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) |
| 45-06 | 116 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) |
| 45-07 | 118 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) |
| 45-08 | 121 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) |
| 45-09 | 125 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) |
| 45-10 | 127 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) |

## 46 — Aggappasāda-Sutta-Gāthā

`per-46-aggappasada-sutta-gatha.md` — 3 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 46-01 | 11 | `ve` | Grammar ∅ → `emph` | B-P3 | keep (9) |
| 46-02 | 54 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) |
| 46-03 | 56 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) |

## 47 — Kāla-Dāna-Sutta-Gāthā

`per-47-kala-dana-sutta-gatha.md` — 6 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 47-01 | 10 | `kāle` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 47-03 | 16 | `dinnaṃ` | Gr `nt.acc.sg` → `nt.nom.sg`; Eng `given, offered` → `a gift given, what is given` — *pp is the subject: nt.nom; gloss changes to match* | B-N63 | keep (7) — DPD silent: case of dinnaṃ (DPD dinna 1 pp; dinna 2 nt "offering; gift" supports the new gloss) — DPD example checked (32583): does not decide this |
| 47-04 | 33 | `tattha` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 47-05 | 52 | `tasmā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 47-07 | 56 | `yattha` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 47-08 | 57 | `dinnaṃ` | Gr `masc.acc.sg` → `nt.nom.sg`; Eng `given, offered` → `gift, what is given` — *same as 47:16* — Done 2026-11-26 in per-47: Gr `nt.nom.sg`; left: English → `gift, what is given` (would drop "offered") | B-N64 | keep (8) |

## 48 — So Attha-Laddho

`per-48-so-attha-laddho.md` — 2 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 48-01 | 12 | `laddhā` | POS `verb` → `pp`; Gr `ger` → `masc.nom.pl`; Eng `getting, obtaining` → `having obtained, having gotten` — *reviewer: `laddha` is a past participle, not a gerund* | B-N117 | keep (7) — DPD 2026-11-26: laddhā is listed as abs "having got" (atthaladdha adj); the "not a gerund" claim is not supported |
| 48-02 | 19 | `saha` | Grammar ∅ → `prep` | B-P5 | keep (9) |

## 49 — Devā-ārādhanāi

`per-49-deva-aradhanai.md` — 7 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 49-02 | 27 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) |
| 49-03 | 32 | `c'antalikkhe` | POS `ind` → `sandhi` (leave Grammar empty; reviewer also wrote `conj + loc` in Grammar) | B-P7 | keep (8) |
| 49-04 | 36 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) |
| 49-05 | 61 | `santike` | Grammar ∅ → `adv` | B-P1 | adjust: per-49:61 santike Grammar ∅ → `prep` (not `adv`): DPD santike 1 = ind, prep "to; in the presence (of); near (to)…", the sense used in the row; santike 2 adv = "compared (to)" (8) |
| 49-06 | 66 |  | **D6** `sādhavo` tagged ind — looks like masc.nom.pl of `sādhu` ("good sirs"); verify against chant context. | A8-D6 | adjust: per-49:66 `\| sādhavo \| ind \| accomplishing, fulfilling, effecting, completing \| with approval \|` → `\| sādhavo \| noun \| masc.nom.pl \| good people, virtuous ones \|` (DPD sādhu 6 masc "good person"; the current row also has its gloss split into the Grammar column). The translation at per-49:70 ("with approval") would need owner review to match (6) DPD silent: sādhavo (form not a headword; the fix rests on sādhu 6) — interim 2026-11-25 verify_key pass: Option A of C6 applied instead (POS `ind` kept, gloss merged, nothing replaced); D6 noun reading still open |
| 49-07 | 66 | `sādhavo` | ⚔ **C6 — keep ONE:** **Option A (audit)** Part 3: keep `ind`, merge gloss: `accomplishing, fulfilling, effecting, completing, with approval` (D6 asks to verify)  ·  **Option B (reviewer)** POS `ind` → `adj`, Grammar → `masc.nom.pl`, Eng → `good ones, virtuous ones`  ·  *B answers D6 (reviewer: `sādhavo me suṇantu` = "may the virtuous ones hear from me").* | B-C6 | undecided — interim 2026-11-25 verify_key pass: Option A applied (gloss merged); C6 still open |
| 49-08 | 67 | `me` | ⚔ **C5 — keep ONE:** **Option A (audit)** Part 3: `me / pron / 1.dat.sg / for me`  ·  **Option B (reviewer)** `me / pron / 1.gen.sg / my, of me, by me`  ·  *Context `bhaṇantu me` / `suṇantu me`: dative-sense ("for me") vs genitive-sense.* | B-C5 | undecided — interim 2026-11-25 verify_key pass: Option A applied (`1.dat.sg`); C5 still open, gloss not changed |

## 50 — Saraṇa-Gamana-Pāṭho

`per-50-sarana-gamana-patho.md` — 2 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 50-01 | 18 | `dutiyam'pi` | POS `adv+ind` — unify to one form (see policy D4) | A8-D4 | undecided — owner decision D4 (one form for composite POS `adv+ind`); dutiyam'pi is not in the DPD file |
| 50-03 | 26 | `tatiyam'pi` | POS `adv+ind` — unify to one form (see policy D4) | A8-D4 | undecided — owner decision D4 (one form for composite POS `adv+ind`); tatiyam'pi is not in the DPD file |

## 51 — Nama-Kāra-Siddhi-Gāthā

`per-51-nama-kara-siddhi-gatha.md` — 6 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 51-01 | 15 | `sāmaṃ` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 51-02 | 16 | `va = eva` | Grammar ∅ → `emph` | B-P3 | keep (8) |
| 51-06 | 50 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) |
| 51-07 | 67 | `visuddhi-` | Grammar `fem` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision B11.3/A5.7 (blank or keep bare gender on compound members); DPD visuddhi = fem |
| 51-09 | 105 | `sayaṃ` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 51-10 | 108 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) |

## 52 — Namo-Kāra-Aṭṭhaka

`per-52-namo-kara-atthaka.md` — 14 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 52-01 | 10 | `namo` | Grammar ∅ → `excl` | B-P4 | keep (9) |
| 52-02 | 12 | `sammā-` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 52-03 | 15 | `namo` | Grammar ∅ → `excl` | B-P4 | keep (9) |
| 52-04 | 20 | `idha` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 52-05 | 28 | `namo` | Grammar ∅ → `excl` | B-P4 | keep (9) |
| 52-06 | 34 | `namo` | Grammar ∅ → `excl` | B-P4 | keep (9) |
| 52-07 | 35 |  | **D3** `<br>` inside table cells (lines 35). Policy: keep (note the exception) or convert `A<br>(or)<br>B` → `A (or) B`. | A8-D3 | undecided — owner decision D3 (`<br>` in table cells); `<br>(or)<br>` is still at per-52:35 although mech says gone |
| 52-08 | 36 | `omāti-` | Grammar `pr.3rd.sg` → `pr.3.sg` | A5.1 | keep (8) |
| 52-11 | 39 | `sādhukaṃ` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 52-13 | 47 | `namo` | Grammar ∅ → `excl` | B-P4 | keep (9) |
| 52-15 | 51 | `namo-` | Grammar ∅ → `excl` | B-P4 | keep (8) |
| 52-16 | 63 | `namo-` | Grammar ∅ → `excl` | B-P4 | keep (8) |
| 52-18 | 68 | `sabbadā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 52-19 | 69 | `namo-` | Grammar ∅ → `excl` | B-P4 | keep (8) |

## 53 — Maṅgala-Sutta

`per-53-mangala-sutta.md` — 47 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 53-01 | 10 | `evaṃ-` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 53-05 | 38 | `yena` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 53-06 | 40 | `tena-` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 53-07 | 52 | `ekaṃantaṃ` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 53-08 | 54 | `ekaṃantaṃ` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 53-09 | 56 | `kho` | Grammar ∅ → `emph` | B-P3 | keep (9) |
| 53-11 | 75 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) |
| 53-15 | 84 |  | **D8** quote style: opening quote missing / unbalanced (policy D8: straight apostrophes, balanced pairs) | A8-D8 | undecided — owner decision D8 (quote style); per-53:84 has a closing ” with no opening quote on that line |
| 53-16 | 94 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (9) |
| 53-17 | 95 | `bālānaṃ,` | Gr `masc.dat.pl` → `masc.gen.pl`; Eng `to ignorant; fools` → `of fools; ignorant ones` — *dat → gen (also changes gloss `to ignorant; fools` → `of fools; ignorant ones`)* | B-N69 | keep (7) — DPD silent on the case: DPD bāla 2 = masc only; dat vs gen of bālānaṃ is a syntax call |
| 53-18 | 96 | `paṇḍitānaṃ-` | Gr `masc.dat.pl` → `masc.gen.pl`; Eng `to wise people` → `of wise people` — *dat → gen (gloss `to wise people` → `of wise people`)* | B-N70 | keep (7) — DPD silent on the case: DPD paṇḍita 2 = masc only; dat vs gen of paṇḍitānaṃ is a syntax call |
| 53-19 | 97 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-20 | 100 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-21 | 101 | `pūjanīyānaṃ,` | POS `adj, ptp` → `ptp`; Gr `masc.dat.pl` → `masc.gen.pl`; Eng `to entitled to homage; should be venerated` → `of those worthy of veneration; who should be revered` — *same dat → gen fix as `bālānaṃ` / `paṇḍitānaṃ` / `ñātakānaṃ` in 12.2a* | B-N120 | keep (7) — DPD pūjanīya = ptp, which confirms POS `ptp`; DPD silent on dat vs gen of pūjanīyānaṃ — DPD example checked (47156): does not decide this |
| 53-23 | 117 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-24 | 119 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-25 | 122 | `sammā-` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 53-26 | 124 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-27 | 135 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-28 | 137 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-29 | 139 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-30 | 142 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-31 | 152 |  | **D5** Pāḷi chant line is bolded like a translation → unbold (policy D5; per-39's deva-refrain block is systematic — decide once) | A8-D5 | undecided — owner decision D5 (unbold Pāḷi chant lines) |
| 53-32 | 163 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-33 | 175 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-34 | 177 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-35 | 178 | `ñātakānaṃ-` | Gr `masc.dat.pl` → `masc.gen.pl`; Eng `to relations, relatives, kinsmans` → `of relations, relatives, kinsmen` — *dat → gen (gloss `to relations, relatives, kinsmans` → `of relations, relatives, kinsmen`)* | B-N72 | keep (7) — DPD silent on the case: DPD ñātaka 1 = masc only; dat vs gen of ñātakānaṃ is a syntax call |
| 53-36 | 179 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-37 | 196 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-38 | 199 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-39 | 211 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-40 | 213 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-41 | 215 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-42 | 217 | `kālena` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 53-43 | 230 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-44 | 233 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-45 | 235 | `kālena` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 53-46 | 247 |  | **D5** Pāḷi chant line is bolded like a translation → unbold (policy D5; per-39's deva-refrain block is systematic — decide once) | A8-D5 | undecided — owner decision D5 (unbold Pāḷi chant lines) |
| 53-47 | 252 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-48 | 254 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-50 | 259 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 53-51 | 273 | `na` | reviewer: Grammar `neg` → ∅ — **⚑ user decision, not implemented unless you remove the ⚑** (for the word `na` the corpus has 33 rows with empty Grammar vs 7 `neg`) | **B-X2⚑** | undecided — owner decision B-X2⚑ (`na`: Grammar `neg` or empty); DPD na 1 = plain `ind` |
| 53-52 | 287 |  | **D5** Pāḷi chant line is bolded like a translation → unbold (policy D5; per-39's deva-refrain block is systematic — decide once) | A8-D5 | undecided — owner decision D5 (unbold Pāḷi chant lines) |
| 53-53 | 295 | `sabbattha'm-` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 53-54 | 297 | `sabbattha` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 53-55 | 298 | `sotthiṃ` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 53-56 | 304 |  | **D8** quote style: opening quote missing / unbalanced (policy D8: straight apostrophes, balanced pairs) | A8-D8 | undecided — owner decision D8 (quote style); the row's English cell holds only `”` |

## 54 — Ratana-Sutta

`per-54-ratana-sutta.md` — 25 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 54-01 | 29 | `eva` | Grammar ∅ → `emph` | B-P3 | keep (9) |
| 54-02 | 35 | `sakkacca` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 54-03 | 46 | `tasmā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 54-04 | 47 | `hi` | Grammar ∅ → `emph` | B-P3 | keep (8) — DPD hi 1 = ind, emph "indeed" |
| 54-07 | 68 | `tasmā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 54-08 | 69 | `hi` | Grammar ∅ → `emph` | B-P3 | keep (8) — DPD hi 1 = ind, emph "indeed" |
| 54-10 | 91 | `na` | reviewer: Grammar `neg` → ∅ — **⚑ user decision, not implemented unless you remove the ⚑** (for the word `na` the corpus has 33 rows with empty Grammar vs 7 `neg`) | **B-X2⚑** | undecided — owner decision B-X2⚑ (`na`: Grammar `neg` or empty); DPD na 1 = plain `ind` |
| 54-14 | 129 | `na` | reviewer: Grammar `neg` → ∅ — **⚑ user decision, not implemented unless you remove the ⚑** (for the word `na` the corpus has 33 rows with empty Grammar vs 7 `neg`) | **B-X2⚑** | undecided — owner decision B-X2⚑ (`na`: Grammar `neg` or empty); DPD na 1 = plain `ind` |
| 54-15 | 144 |  | **D5** Pāḷi chant line is bolded like a translation → unbold (policy D5; per-39's deva-refrain block is systematic — decide once) | A8-D5 | undecided — owner decision D5 (unbold Pāḷi chant lines) |
| 54-16 | 160 | `na` | reviewer: Grammar `neg` → ∅ — **⚑ user decision, not implemented unless you remove the ⚑** (for the word `na` the corpus has 33 rows with empty Grammar vs 7 `neg`) | **B-X2⚑** | undecided — owner decision B-X2⚑ (`na`: Grammar `neg` or empty); DPD na 1 = plain `ind` |
| 54-17 | 202 | `nikkāmino` | `masc.ins.sg` → `masc.nom.pl` — nom. pl. agreeing with `ye … nikkāmino`; gloss stays | A4 | keep (6) — DPD silent: nikkāmin |
| 54-19 | 206 | `patti-` | Grammar `fem` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision B11.3 / A5.7 (bare gender on compound members); DPD patti 1.1 is fem, so `fem` is correct if kept |
| 54-20 | 211 | `mudhā` | Grammar ∅ → `adv` | B-P1 | keep (9) — DPD example checked (53019): does not decide this |
| 54-21 | 224 | `yathā-` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 54-22 | 232 | `tathā-` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 54-23 | 238 | `avecca` | Grammar ∅ → `adv` | B-P1 | keep (9) — DPD example checked (10771): does not decide this |
| 54-24 | 256 | `kiñcāpi` | POS `ind` → `sandhi` (leave Grammar empty) | B-P7 | keep (9) |
| 54-25 | 261 | `na` | reviewer: Grammar `neg` → ∅ — **⚑ user decision, not implemented unless you remove the ⚑** (for the word `na` the corpus has 33 rows with empty Grammar vs 7 `neg`) | **B-X2⚑** | undecided — owner decision B-X2⚑ (`na`: Grammar `neg` or empty); DPD na 1 = plain `ind` |
| 54-26 | 276 | `saha-` | Grammar ∅ → `prep` | B-P5 | keep (8) |
| 54-27 | 277 | `eva` | Grammar ∅ → `emph` | B-P3 | keep (9) |
| 54-28 | 306 | `ca-` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 54-29 | 320 | `kiñcāpi` | POS `ind` → `sandhi` (leave Grammar empty) | B-P7 | keep (9) |
| 54-30 | 350 | `yathā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 54-31 | 357 | `tathā-` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 54-34 | 404 | `yathā-` | Grammar ∅ → `adv` | B-P1 | keep (9) |

## 55 — Karaṇīya-Metta-Sutta

`per-55-karaniya-metta-sutta.md` — 24 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 55-01 | 11 |  | **D5** Pāḷi chant line is bolded like a translation → unbold (policy D5; per-39's deva-refrain block is systematic — decide once) | A8-D5 | undecided — owner decision D5 (unbold Pāḷi chant lines) |
| 55-02 | 33 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 55-03 | 36 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 55-04 | 51 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 55-05 | 53 | `ca,` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 55-06 | 55 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 55-07 | 63 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 55-08 | 65 | `ca,` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 55-09 | 79 | `na` | reviewer: Grammar `neg` → ∅ — **⚑ user decision, not implemented unless you remove the ⚑** (for the word `na` the corpus has 33 rows with empty Grammar vs 7 `neg`) | **B-X2⚑** | undecided — owner decision B-X2⚑ (`na`: Grammar `neg` or empty); DPD na 1 = plain `ind` |
| 55-10 | 80 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 55-13 | 176 | `dūre` | Grammar ∅ → `adv` | B-P1 | keep (8) |
| 55-14 | 178 | `avidūre` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 55-15 | 207 | `nikubbetha` | Grammar `opt.3.sg refl` → `opt.refl.3.sg` (reviewer did not touch this row; B-11.2 does not apply) | A5.3 | undecided — owner decision A5.3 / B11.2 (refl notation); DPD nikubbetha = opt, reflx 3rd sg — interim 2026-11-25 verify_key pass: cell set to `opt.refl.3.sg`; A5.3/B11.2 still open |
| 55-16 | 213 | `na-atimaññetha` | Grammar `opt.3.sg refl` → `opt.refl.3.sg` (reviewer did not touch this row; B-11.2 does not apply) | A5.3 | undecided — owner decision A5.3 / B11.2 (refl notation) — interim 2026-11-25 verify_key pass: cell set to `opt.refl.3.sg`; A5.3/B11.2 still open |
| 55-17 | 214 | `katthaci` | POS `adv` → `ind`; Grammar `` → `adv` | A5.10 | keep (9) |
| 55-22 | 257 | `evam-` | Grammar ∅ → `adv` | B-P1 | keep (8) |
| 55-24 | 280 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 55-25 | 284 |  | **D5** Pāḷi chant line is bolded like a translation → unbold (policy D5; per-39's deva-refrain block is systematic — decide once) | A8-D5 | undecided — owner decision D5 |
| 55-26 | 292 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 55-27 | 319 | `yāvatā-` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 55-30 | 351 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 / 2.2 = ind, conj ("and" / "but") |
| 55-31 | 370 | `hi` | Grammar ∅ → `emph` | B-P3 | keep (8) — DPD hi 1 = ind, emph "indeed" |
| 55-32 | 371 | `jātu` | Grammar ∅ → `emph` | B-P3 | keep (9) |
| 55-33 | 374 | `puna-` | Grammar ∅ → `adv` | B-P1 | keep (9) |

## 56 — Khandha-Parittaṃ

`per-56-khandha-parittam.md` — 3 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 56-01 | 25 | `ca;` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 56-02 | 90 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 56-04 | 149 | `sammā-` | Grammar ∅ → `adv` | B-P1 | keep (9) |

## 57 — Buddha-Dhamma-Saṅgha-Guṇā

`per-57-buddha-dhamma-sangha-guna.md` — 4 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 57-01 | 14 | `sammā-` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 57-02 | 43 | `paccattaṃ` | POS `adv` → `ind`; Grammar `ind` → `adv`  ✔ *Reviewer B proposes the same.* | A5.10 | keep (9) |
| 57-03 | 60 | `yadidaṃ` | POS `adv` → `ind`; Grammar `ind` → `adv` | A5.10 | adjust: per-57:60 `\| yadidaṃ \| adv \| ind \|` → `\| yadidaṃ \| sandhi \| \|`. DPD: yadidaṃ = sandhi (pron + pron), which matches BP7 (8) |
| 57-04 | 60 | `yadidaṃ` | ⚔ **same cells as the A5.10 row above — keep ONE:** **Option A (A5.10)** POS `adv` → `ind`, Grammar `ind` → `adv`  ·  **Option B (B-P7)** POS `adv` → `sandhi`, Grammar `ind` → ∅ (reviewer himself wrote `sandhi` in both POS and Grammar; I recommend Grammar empty)  ·  *Do not apply both.* | B-P7 | undecided |

## 58 — Yaṅ Kiñci Ratanaṃ Loke

`per-58-yan-kinci-ratanam-loke.md` — 2 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 58-01 | 16 | `puthu` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 58-02 | 21 | `tasmā` | Grammar ∅ → `adv` | B-P1 | keep (9) |

## 59 — Bojjh'aṅga-Parittaṃ

`per-59-bojjhanga-parittam.md` — 14 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 59-01 | 15 | `tathā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 59-02 | 20 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 59-03 | 21 | `tathā-` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 59-04 | 38 | `sammā-` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 59-05 | 45 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 59-07 | 56 |  | **D8** quote style: opening quote missing / unbalanced (policy D8: straight apostrophes, balanced pairs) | A8-D8 | undecided — owner decision D8 |
| 59-09 | 60 | `sabbadā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 59-10 | 80 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 59-11 | 85 | `taṅ'khaṇe` | POS `ind` → `sandhi` (leave Grammar empty) | B-P7 | undecided — DPD silent: taṅkhaṇe (no headword for taṅkhaṇe or taṅ'khaṇe; DPD has only the idiom tena khaṇena), so sandhi vs ind adv cannot be settled from DPD |
| 59-12 | 97 | `ekadā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 59-13 | 105 | `sādaraṃ` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 59-14 | 107 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 59-15 | 111 | `ṭhānaso` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 59-16 | 125 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |

## 60 — Abhaya-Parittaṃ

`per-60-abhaya-parittam.md` — *no suggestions from either review*

## 61 — Devatā-Uyyojana-Gāthā

`per-61-devata-uyyojana-gatha.md` — 8 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 61-01 | 11 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 61-02 | 14 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 61-03 | 17 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 61-04 | 30 | `ettāvatā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 61-05 | 31 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 61-06 | 54 | `sabbadā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 61-07 | 73 | `balaṃ` | Gr `nt` → `nt.acc.sg` — *grammar was only `nt`* | B-N73 | undecided — case of `yaṃ balaṃ` (nom in an elliptic relative clause vs acc) is a syntax call; nt.?.sg is certain |
| 61-08 | 78 | `sabbaso` | Grammar ∅ → `adv` | B-P1 | keep (9) |

## 62 — Jaya-Maṅgala-Aṭṭha-Gāthā

`per-62-jaya-mangala-attha-gatha.md` — 11 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 62-01 | 23 | `vidhinā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 62-03 | 52 | `vidhinā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 62-04 | 79 | `vidhinā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 62-08 | 128 | `janakāya-` | Grammar `masc` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision A5.7/B11.3 |
| 62-09 | 129 | `majjhe` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 62-10 | 132 | `vidhinā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 62-11 | 148 | `mati-` | Grammar `fem` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision A5.7/B11.3 |
| 62-12 | 151 |  | **D3** `<br>` inside table cells (lines 151). Policy: keep (note the exception) or convert `A<br>(or)<br>B` → `A (or) B`. | A8-D3 | undecided — owner decision D3 (the `<br>` is still at per-62:151, despite mech=gone) |
| 62-15 | 184 | `vidhinā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 62-16 | 211 | `vidhinā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 62-17 | 236 |  | **D6** `sarate-m'` tagged opt.3.sg — form is middle present (`sarate`); suggest `pr.refl.3.sg`; verify. | A8-D6 | adjust: per-62:236 `\| sarate-m' \| verb \| opt.3.sg \|` → `\| sarate-m' \| verb \| pr.refl.3.sg \|`. Write `pr.3.sg` instead if B11.2 is chosen over A5.3. DPD silent: sarate (no headword); DPD sarati 1.1 = pr "remembers", and the pattern follows labhate = pr reflx 3rd sg (6) |

## 63 — Jaya-Parittaṃ

`per-63-jaya-parittam.md` — 3 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 63-03 | 49 | `evaṃ` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 63-05 | 53 | `jayassu` | POS `verbimp.reflx.2.s` → `verb`; Grammar `` → `imp.refl.2.sg` | A5.8 | adjust: per-63:53 POS `verbimp.reflx.2.s` → `verb`; Grammar ∅ → `imp.refl.2.sg` (A5.3) or `imp.2.sg` (B11.2), pending owner decision A5.3/B11.2. The pattern follows sikkhassu = imp reflx 2nd sg; DPD silent: jayassu (DPD jayati = pr only) (7) — interim 2026-11-25 verify_key pass: Grammar set to `imp.refl.2.sg` (A5.3 form); A5.3/B11.2 still open |
| 63-06 | 88 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |

## 64 — Bhavatu-Sabba-Maṅgalaṃ

`per-64-bhavatu-sabba-mangalam.md` — 2 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 64-01 | 12 |  | **D5** Pāḷi chant line is bolded like a translation → unbold (policy D5; per-39's deva-refrain block is systematic — decide once) | A8-D5 | undecided — owner decision D5 |
| 64-02 | 25 | `sadā` | Grammar ∅ → `adv` | B-P1 | keep (9) |

## 65 — Dhamma-Saṅgaṇī-Mātikā

`per-65-dhamma-sangani-matika.md` — 3 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 65-01 | 38 | `n'eva` | POS `ind` → `sandhi` (leave Grammar empty) | B-P7 | keep (9) — DPD neva 1 = sandhi, ind + ind "neither; not" |
| 65-02 | 46 |  | Rebuild row: `\| upādinna- \| pp \| \| grasped, clung to, attached to, taken as "mine", acquired \|` | A3 | keep (8) — partly done 2026-11-25 verify_key pass: gloss merged as written; the quote normalisation (`"mine"`) is not applied — owner |
| 65-03 | 48 |  | Rebuild row: `\| anupādinna- \| pp \| \| not grasped, not clung to, not attached to, not taken as "mine", not acquired \|` | A3 | keep (8) — partly done 2026-11-25 verify_key pass: gloss merged as written; the quote normalisation (`"mine"`) is not applied — owner |

## 66 — Vipassanā-Bhūmi-Pāṭho

`per-66-vipassana-bhumi-patho.md` — 4 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 66-01 | 82 |  | **D8** quote style: opening quote missing / unbalanced (policy D8: straight apostrophes, balanced pairs) | A8-D8 | undecided — owner decision D8 |
| 66-05 | 109 | `\>avijjā-` | Grammar `fem` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision A5.7/B11.3 |
| 66-06 | 110 | `\>paccayā` | Grammar `masc` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision A5.7/B11.3 — DPD example checked (39376): does not decide this |
| 66-08 | 166 | `tv'eva` | POS `ind` → `sandhi` (leave Grammar empty) | B-P7 | keep (9) — DPD tveva 1 = sandhi, ind + ind "however; but; rather" |

## 68 — Adāsi-Me Ādi Gāthā

`per-68-adasi-me-adi-gatha.md` — 10 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 68-01 | 16 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 68-02 | 21 | `pubbe` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 68-03 | 25 |  | **D8** quote style: opening quote missing / unbalanced (policy D8: straight apostrophes, balanced pairs) | A8-D8 | undecided — owner decision D8 |
| 68-04 | 34 | `hi` | Grammar ∅ → `emph` | B-P3 | keep (8) — DPD hi 1 = ind, emph "indeed" |
| 68-06 | 47 | `evaṃ` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 68-07 | 58 | `kho` | Grammar ∅ → `emph` | B-P3 | keep (9) |
| 68-08 | 63 | `dīgharattaṃ` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 68-09 | 66 | `ṭhānaso` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 68-11 | 77 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 68-12 | 82 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |

## 69 — Paṃsu-Kūla for the Dead

`per-69-pamsu-kula.md` — 7 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 69-01 | 11 | `vata` | Grammar ∅ → `excl` | B-P4 | adjust: per-69-pamsu-kula.md:11 `\| vata \| ind \| \|` → `\| vata \| ind \| emph \|` (DPD vata 1.2 = emph "certainly; surely; indeed", which fits the gloss "indeed"; vata 1.1 excl = "oh!") (8) |
| 69-02 | 56 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 69-03 | 58 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 69-04 | 60 | `tatha'eva-` | POS `ind` → `sandhi` (leave Grammar empty) | B-P7 | keep (9) — DPD tatheva 1 = sandhi, adv + ind "likewise" |
| 69-05 | 65 | `ettha` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 69-06 | 79 | `aciraṃ` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 69-07 | 80 | `vata-` | Grammar ∅ → `excl` | B-P4 | adjust: per-69-pamsu-kula.md:80 `\| vata- \| ind \| \|` → `\| vata- \| ind \| emph \|` (gloss "indeed" = DPD vata 1.2 emph) (8) |

## 70 — Sharing and Aspirations

`per-70-sharing-and-aspirations.md` — 17 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 70-01 | 28 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 70-02 | 30 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 70-03 | 45 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 70-04 | 55 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 70-06 | 57 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 70-07 | 59 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 70-08 | 71 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 70-09 | 75 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 70-12 | 115 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 70-13 | 123 | `khippaṃ-` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 70-14 | 125 | `sulabhe` | Grammar `imp.reflx.1.sg` → `imp.refl.1.sg` | A5.3 | undecided — owner decision A5.3/B11.2 |
| 70-15 | 126 | `c'eva` | POS `ind` → `sandhi` (leave Grammar empty) | B-P7 | keep (7) — DPD silent: c'eva (no headword; DPD has only the idiom na ceva); DPD lists cāpi as sandhi |
| 70-16 | 141 | `yāva` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 70-17 | 152 | `sabbadā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 70-18 | 153 | `yeva` | POS `ind` → `sandhi` (leave Grammar empty) | B-P7 | keep (9) |
| 70-19 | 154 | `yattha` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 70-23 | 210 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |

## 71 — Sharing of All Merits

`per-71-sharing-of-all-merits.md` — 7 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 71-01 | 15 | `idāni` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 71-03 | 37 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |
| 71-05 | 82 | `sayaṃ` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 71-07 | 100 |  | Rebuild row: `\| anumodana- \| noun \| \| rejoicing, satisfaction, thanks, appreciation, blessing, thanksgiving \|` | A3 | keep (8) — partly done 2026-11-25 verify_key pass: gloss merged; the final `.` is kept — owner |
| 71-08 | 104 | `sadā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 71-09 | 112 |  | **D6** `\| tesāsāṃ \| ? \| \| \|` — empty analysis. Likely `tesāsā` = `tesaṃ` + `āsā` ("their wishes"); verify against chant line and DPD (covers L112–113). | A8-D6 | adjust: per-71:112 `\| tesāsāṃ \| ? \| \| \|` → two rows `\| tesaṃ- \| pron \| masc.gen.pl \| their \|` + `\| āsā \| noun \| fem.nom.sg \| wish, hope \|` (DPD tesaṃ 2 = gen pl "their"; DPD āsā = fem "wish; hope"; singular because sijjhataṃ is 3rd sg, see 71-10; DPD silent: sijjhataṃ) (6) — interim 2026-11-25 verify_key pass: POS `?` set to `sandhi` only; the two-row split is still open |
| 71-10 | 113 |  | **D6** `sijjhataṃ=sijjhanaṃ \| noun \| nt.acc.sg` should probably be `sijjhataṃ \| verb \| imp.3.sg (middle) \| may (they) succeed`; verify. | A8-D6 | adjust: per-71:113 `\| sijjhataṃ=sijjhanaṃ \| noun \| nt.acc.sg \| happening; success. \|` → `\| sijjhataṃ \| verb \| imp.3.sg \| may (it) succeed \|`, with refl marking per owner decision A5.3/B11.2. DPD sijjhati 1 = pr "succeeds", so the word is a verb, not a noun; DPD silent: sijjhataṃ (the imp 3rd sg parse rests on the -taṃ ending) (6) |

## 73 — Sharing of Merits with the Devas

`per-73-sharing-of-merits-with-the-devas.md` — 2 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 73-01 | 12 | `ettāvatā` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 73-02 | 13 | `ca` | Grammar ∅ → `conj` | B-P2 | keep (8) — DPD ca 2.1 = ind, conj "and" |

## 74 — The Highest Honour and Aspirations

`per-74-the-highest-honour-and-aspirations.md` — 4 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| 74-02 | 57 | `yāva` | Grammar ∅ → `adv` | B-P1 | keep (9) |
| 74-04 | 69 | `kho` | Grammar ∅ → `emph` | B-P3 | keep (9) |
| 74-05 | 123 | `addhā` | Grammar ∅ → `excl` | B-P4 | keep (9) |
| 74-06 | 140 | `āsavakkhayā-` | Grammar `masc` → ∅ (reviewer blanks bare gender on compound member; audit 5.7 keeps it) — policy 11.3 | B-11.3 | undecided — owner decision A5.7/B11.3 |

## Post Pātimokkha

`post-patimokkha.md` — 3 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| post-01 | 9 | `handa` | Grammar ∅ → `excl` | B-P4 | keep (9) |
| post-02 | 19 | `karomase` | Grammar `ref.imp.1.pl` → `imp.refl.1.pl` | A5.3 | undecided — owner decision A5.3/B11.2 — interim 2026-11-25 verify_key pass: cell set to `imp.refl.1.pl`; A5.3/B11.2 still open |
| post-03 | 27 | `namo` | Grammar ∅ → `excl` | B-P4 | keep (9) |

## Pubbakicca analysis

`pubbakicca-analysis.md` — 71 suggestion(s)

| ID | Line | Word | Suggestion | Source | Re-check |
|---|---|---|---|---| --- |
| pubbakicca-01 | 10 | `me` | Grammar `1st.acc.sg` → `1.acc.sg` | A5.1 | keep (8) |
| pubbakicca-02 | 13 | `detu` | Grammar `imp.3rd.sg` → `imp.3.sg` | A5.1 | keep (8) |
| pubbakicca-03 | 25 | `karomi` | Grammar `pr.1st.sg` → `pr.1.sg` | A5.1 | keep (8) |
| pubbakicca-04 | 43 | `hoti` | Grammar `pr.3rd.sg` → `pr.3.sg` | A5.1 | keep (8) |
| pubbakicca-05 | 53 | `\#taṃ` | Grammar `nt.` → `nt` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-06 | 54 | `\#ṭhāna` | Grammar `nt.` → `nt` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-07 | 59 | `\#padīpa` | Grammar `masc.` → `masc` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-08 | 63 | `\#āsana` | Grammar `nt.` → `nt` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-09 | 67 | `\#pānīya` | Grammar `nt.` → `nt` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-10 | 68 | `\#paribhojanīya` | Grammar `nt.` → `nt` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-11 | 88 | `\#akata` | Grammar `masc.` → `masc` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-12 | 125 | `\#padīpa` | Grammar `masc.` → `masc` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-13 | 132 | `n'atthi` | Grammar `pr.3rd.sg` → `pr.3.sg` | A5.1 | keep (8) |
| pubbakicca-15 | 137 | `jānantehi` | Grammar `masc.instr.pl` → `masc.ins.pl` | A5.2 | keep (8) |
| pubbakicca-16 | 138 | `bhikkhūhi` | Grammar `masc.instr.pl` → `masc.ins.pl` | A5.2 | keep (8) |
| pubbakicca-17 | 141 | `honti` | Grammar `pr.3rd.pl` → `pr.3.pl` | A5.1 | keep (8) |
| pubbakicca-18 | 149 | `chand'āharaṇa` | Grammar `nt.` → `nt` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-19 | 151 | `\#chanda` | Grammar `masc.` → `masc` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-20 | 152 | `\#āharaṇa` | Grammar `nt.` → `nt` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-21 | 154 | `\#pārisuddhi` | Grammar `fem.` → `fem` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-22 | 164 | `n'atthi` | Grammar `pr.3rd.sg` → `pr.3.sg` | A5.1 | keep (8) |
| pubbakicca-23 | 201 | `\#hemanta` | Grammar `masc.` → `masc` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-24 | 202 | `\#gimha` | Grammar `masc.` → `masc` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-25 | 203 | `\#vassāna` | Grammar `masc.` → `masc` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-26 | 206 | `honti` | Grammar `pr.3rd.pl` → `pr.3.pl` | A5.1 | keep (9) |
| pubbakicca-27 | 231 | `iminā` | Grammar `masc.instr.sg` → `masc.ins.sg` | A5.2 | keep (9) |
| pubbakicca-28 | 232 | `pakkhena` | Grammar `masc.instr.sg` → `masc.ins.sg` | A5.2 | keep (9) |
| pubbakicca-30 | 254 | `sabbehi` | Grammar `masc.instr.pl` → `masc.ins.pl` | A5.2 | keep (9) |
| pubbakicca-31 | 255 | `āyasmantehi` | Grammar `masc.instr.pl` → `masc.ins.pl` | A5.2 | keep (9) |
| pubbakicca-32 | 269 | `\#bhikkhu` | Grammar `masc.` → `masc` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-33 | 274 | `\#uposatha` | Grammar `masc.` → `masc` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-34 | 295 | `\#uposatha` | Grammar `masc.` → `masc` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-35 | 300 | `honti` | Grammar `pr.3rd.pl` → `pr.3.pl` | A5.1 | keep (9) |
| pubbakicca-36 | 308 | `sabbehi` | Grammar `masc.instr.pl` → `masc.ins.pl` | A5.2 | keep (9) |
| pubbakicca-37 | 309 | `āyasmantehi` | Grammar `masc.instr.pl` → `masc.ins.pl` | A5.2 | keep (9) |
| pubbakicca-38 | 312 | `\#\#bhikkhu` | Grammar `masc.` → `masc` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-39 | 329 | `n'atthi` | Grammar `pr.3rd.sg` → `pr.3.sg` | A5.1 | keep (9) |
| pubbakicca-40 | 341 | `\#karaṇa` | Grammar `masc.` → `masc` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-41 | 344 | `\#pubba` | Grammar `nt.` → `nt` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-42 | 348 | `\#nikkaraṇa` | Grammar `masc.` → `masc` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-43 | 350 | `\#\#karaṇa` | Grammar `masc.` → `masc` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-44 | 360 | `\#pubba` | Grammar `nt.` → `nt` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-45 | 363 | `hoti` | Grammar `pr.3rd.sg` → `pr.3.sg` | A5.1 | keep (9) |
| pubbakicca-46 | 386 |  | **D3** `<br>` inside table cells (lines 386, 393). Policy: keep (note the exception) or convert `A<br>(or)<br>B` → `A (or) B`. | A8-D3 | undecided — owner decision D3 (`<br>` is still present at pubbakicca-analysis.md:386 `as per<br>or<br>since` and :393 `<br>(or)<br>`) |
| pubbakicca-47 | 407 | `\#saṅgha` | Grammar `masc.` → `masc` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-48 | 408 | `\#uposatha` | Grammar `masc.` → `masc` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-49 | 418 | `saṅghena` | Grammar `masc.instr.sg` → `masc.ins.sg` | A5.2 | keep (9) |
| pubbakicca-50 | 450 | `\#vikāla` | Grammar `masc.` → `masc` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-51 | 451 | `\#bhojana` | Grammar `nt.` → `nt` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-52 | 456 | `\#sabhāga` | Grammar `fem.` → `fem` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-53 | 460 | `vijjanti` | Grammar `pr.pass.3rd.pl` → `pr.pass.3.pl` | A5.1 | keep (9) |
| pubbakicca-54 | 476 | `\#karaṇa` | Grammar `masc.` → `masc` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-55 | 481 | `\#vajjanīya` | Grammar `masc.` → `masc` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-56 | 484 | `n'atthi` | Grammar `pr.3rd.sg` → `pr.3.sg` | A5.1 | keep (9) |
| pubbakicca-57 | 499 | `imehi` | Grammar `nt.instr.pl` → `nt.ins.pl` | A5.2 | keep (9) |
| pubbakicca-58 | 500 | `catūhi` | Grammar `nt.instr.pl` → `nt.ins.pl` | A5.2 | keep (9) |
| pubbakicca-59 | 501 | `lakkhaṇehi` | Grammar `nt.instr.pl` → `nt.ins.pl` | A5.2 | keep (9) |
| pubbakicca-61 | 504 | `\#patta` | Grammar `masc.` → `masc` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-62 | 507 | `hoti` | Grammar `pr.3rd.sg` → `pr.3.sg` | A5.1 | keep (9) |
| pubbakicca-63 | 510 | `\#yutta` | Grammar `nt.` → `nt` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-64 | 521 | `\#uposatha` | Grammar `masc.` → `masc` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-65 | 524 | `\#patta` | Grammar `nt.` → `nt` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-66 | 530 | `saṅghena` | Grammar `masc.instr.sg` → `masc.ins.sg` | A5.2 | keep (9) |
| pubbakicca-67 | 541 | `pubbakaraṇa` | Grammar `nt.` → `nt` | A5.7 | undecided — owner decision A5.7/B11.3 (no `#` mark, but it is the first member of `pubbakaraṇa-pubbakiccāni` on chant line 537) |
| pubbakicca-68 | 542 | `\#pubba` | Grammar `nt.` → `nt` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-69 | 543 | `\#karaṇa` | Grammar `nt.` → `nt` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-70 | 545 | `\#pubba` | Grammar `nt.` → `nt` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-71 | 551 | `\#bhikkhu` | Grammar `masc.` → `masc` | A5.7 | undecided — owner decision A5.7/B11.3 |
| pubbakicca-72 | 553 | `anumatiyā` | Grammar `fem.instr.sg` → `fem.ins.sg` | A5.2 | keep (9) |
| pubbakicca-73 | 557 | `karomi` | Grammar `pr.1st.sg` → `pr.1.sg` | A5.1 | keep (9) |
| pubbakicca-74 | 561 |  | **D7** No footer nav (no `[index]` link) and not referenced from `docs/6-pali-class/sbs-per-analysis.md` (post-patimokkha.md is, at index line 114). Recommend: add a footer index link and an index entry. | A8-D7 | adjust: docs/6-pali-class/sbs-per-analysis.md:114, after the post-patimokkha line, add `In addition there is an analysis of [Dhammayuttika Pubba-kicca analysis](sbs-per-analysis/pubbakicca-analysis.md)` (link text = the page's H1). The footer `[index]` link stays undecided — owner decision: footer nav in the source or added by a script (CLAUDE.md says navigation goes in scripts) (7) |

## Fresh look (2026-11-16)

### Summary

| Category | per-01–05 | 06–09 | 10–15 | 16–18 | 19 | 20–22 | 23 | 24 | 25–27 | 28–31 | 32–39 | 40–42 | 43–52 | 53–54 | 55–59 | 60–65 | 66–73 | 74, post | pubbakicca | Anum. | Total | Conf. ≥ 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A. Pāli and grammar content errors | 1 | 5 | 1 | 4 | 3 | 6 | 1 | 1 | 8 | 8 | 0 | 1 | 8 | 2 | 12 | 12 | 8 | 1 | 8 | 5 | 95 | 17 |
| B. Tables, paradigms and lists that disagree with each other or themselves | 0 | 3 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 6 | 0 | 1 | 1 | 3 | 0 | 2 | 1 | 21 | 1 |
| C. Translation and gloss problems | 1 | 0 | 1 | 3 | 7 | 1 | 2 | 4 | 3 | 4 | 5 | 4 | 1 | 4 | 2 | 8 | 3 | 1 | 1 | 2 | 57 | 7 |
| D. English typos and grammar | 4 | 5 | 6 | 2 | 3 | 15 | 0 | 2 | 4 | 3 | 1 | 1 | 2 | 14 | 0 | 1 | 10 | 0 | 0 | 1 | 74 | 2 |
| E. Markdown defects that affect rendering | 0 | 4 | 0 | 0 | 3 | 0 | 0 | 1 | 0 | 0 | 2 | 7 | 0 | 0 | 1 | 2 | 1 | 0 | 0 | 0 | 21 | 1 |
| F. Convention drift | 5 | 1 | 5 | 2 | 5 | 3 | 1 | 13 | 21 | 0 | 7 | 13 | 5 | 0 | 1 | 4 | 4 | 0 | 4 | 0 | 94 | 0 |
| G. Links | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| H. Data to re-verify (forms, references, counts) | 1 | 1 | 5 | 4 | 9 | 0 | 0 | 11 | 0 | 2 | 5 | 4 | 1 | 0 | 0 | 2 | 3 | 3 | 3 | 2 | 56 | 5 |
| I. Further details on the material under review | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | **12** | **19** | **19** | **15** | **30** | **26** | **4** | **32** | **36** | **17** | **22** | **30** | **23** | **20** | **17** | **30** | **32** | **5** | **18** | **11** | **418** | **33** |

Counts recomputed 2026-11-26 after the apply pass (applied rows removed); the 19 a/b and Anum. a/b halves are merged.

Method: each of the 22 slices of `docs/6-pali-class/sbs-per-analysis/` was read line by line (Opus), every Pāḷi item was checked against DPD, and every excerpt was checked with `verify_rows.py`. Rows the old audit already has are left out. Open Policies pairs in the review-by-chant file are owner decisions; rows that depend on them say so.
Date: 2026-11-16. Location is `<file>.md:<line>` under `docs/6-pali-class/sbs-per-analysis/`; a row that cites several lines lists every line that carries the excerpt. Slice labels are the per-NN file numbers ("Anum." = the Ṭhanuttamo anumodana file, two halves).
Conf. below 8 means "check before changing". Rows with no concrete Suggested are in category H.

### A. Pāli and grammar content errors

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| per-03-homage-to-the-buddha.md:45 | `\| buddho \| adj \| masc.nom.sg \| awakened, woke up, understood \|` | Here `buddho` is the epithet (translation line 48: "Awakened One"), i.e. DPD buddha 1 (masc, "Buddha; Awakened One"), not buddha 2 (pp, "awakened; woke up; understood"). Known row 03-05 covers `bhagavā` on line 46 only | POS `noun`; English `Buddha, Awakened One` | 9 |
| per-06-salutation-to-the-triple-gem.md:206 | `\| tassa \| pron \| masc.gen.sg \| of this \|` | `tassa pabhāvasiddhiyā` refers back to `puññaṃ` (192, nt; DPD `puñña 1` nt), so the gender is neuter. | `nt.gen.sg` | 6 |
| per-06-salutation-to-the-triple-gem.md:302 | `\| \>yaṃ \| pron \| masc.acc.sg \|` | `yaṃ` is "what" (the thing not obtained), the object of `labhati`, so it is neuter (DPD `yaṃ 2`: masc fem & nt acc sg). Known 06-29 touches line 301 only. | `nt.acc.sg` | 6 |
| per-06-salutation-to-the-triple-gem.md:303 | `\| \>icchaṃ \| prp \| masc.acc.sg \|` | The participle goes with the implied subject of `labhati` ("one, wishing, does not get"). It is nominative, not accusative. | `masc.nom.sg` | 6 |
| per-06-salutation-to-the-triple-gem.md:402 | `\| sabbe \| adj \| masc.nom.pl \|` | DPD gives `sabbe` as pron, and per-08:35 uses `pron`. | POS `pron` | 8 |
| per-06-salutation-to-the-triple-gem.md:412 | `\| sabbe \| adj \| masc.nom.pl \|` | DPD gives `sabbe` as pron, and per-08:35 uses `pron`. | POS `pron` | 8 |
| per-14-from-the-elder-parapariya.md:181 | `\| siniddhā \| pp \| masc.nom.pl \|` | Plural is wrong: it qualifies `teladhārā` (fem.nom.sg) in the simile for `iriyāpatho` (sg); no masc pl referent; `-ā` sg form is fem | `\| siniddhā \| pp \| fem.nom.sg \|` | 6 |
| per-16-miscellaneous-verses.md:78 | `kiñcanaṃ \| noun \| nt.acc.sg` | `pacchā te m'āhu kiñcanaṃ`: `kiñcanaṃ` is the subject of `āhu` ("let there not be anything"), so nominative; DPD kiñcana 1.2 nt gives no case. Known 16-06 touches line 77 (`m'āhu`), not this row | Grammar `nt.acc.sg` → `nt.nom.sg` | 6 |
| per-17-a-single-excellent-night.md:89 | `ratto- \| noun \| \| night` | final member of `bhadd'eka-ratto` (nominative before `ti`) has empty Grammar; DPD bhaddekaratta 2 = adj (bahubbīhi) "having a single auspicious night", so masc nom sg agreeing with the sage described | Grammar ∅ → `masc.nom.sg` | 6 |
| per-18-setting-in-motion-the-wheel-of-dhamma.md:169 | `\>yaṃ \| pron \| masc.acc.sg` | `yampicchaṃ … tampi dukkhaṃ`: "what one wishes", neuter object (DPD yaṃ 2 = acc sg of any gender). Known 18-09 touches line 168 only | Grammar `masc.acc.sg` → `nt.acc.sg` | 7 |
| per-18-setting-in-motion-the-wheel-of-dhamma.md:170 | `\>icchaṃ \| adj \| masc.acc.sg \| wishing for, desiring, wanting` | `icchaṃ` is the present participle (nom sg) of `icchati`, agreeing with the unexpressed subject of `labhati`; DPD has no entry for the form (only `icchati` pr) | POS `adj` → `prp`; Grammar `masc.acc.sg` → `masc.nom.sg` | 7 |
| per-19-anupubba-sikkha.md:260 | `\| methunā \| noun \| masc.abl.sg \|` | in `methunā gāmadhammā` methuna qualifies gāmadhamma (masc), so it is DPD methuna 1 adj "sexual"; the noun methuna 2 is neuter and could not be masc.abl; the gloss `from sexual intercourse` follows the noun reading and would need adjusting too | `\| methunā \| adj \| masc.abl.sg \|` | 7 |
| per-19-anupubba-sikkha.md:898 | `parisodhehi, \| verb` | chant line 885 has `parisodhehī'ti`; row copied from the earlier tables (844, 860) | `parisodhehī'ti` | 6 |
| per-19-anupubba-sikkha.md:1230 | `vimuttasmiṃ \| pp \| masc.loc.sg` | qualifies citta (nt) understood from the preceding sentence (cittaṃ vimuccati, line 1205) | `nt.loc.sg` | 6 |
| per-20-requisites-for-awakening.md:42 | `lokānukampāya \| noun \| fem.instr.sg` | Known row 20-02 only renames `instr` → `ins`; the case itself is doubtful: in the `bahujanahitāya … lokānukampāya atthāya` series this is a dative of purpose ("out of compassion for the world", as the translation on line 48 says), not instrumental. DPD lokānukampā fem (case not given) | `fem.dat.sg` | 5 |
| per-21-the-seven-factors-of-awakening.md:194 | `samāhitaṃ \| adj \| masc.nom.sg` | Qualifies `cittaṃ` (neuter), the object of `ajjhupekkhitā` ("looks on at the mind thus composed"); a form in `-aṃ` cannot be masc.nom.sg | `nt.acc.sg` | 7 |
| per-21-the-seven-factors-of-awakening.md:195 | `cittaṃ \| noun \| nt.nom.sg \| mind, heart` | Subject is `so`; `cittaṃ` is the object of the agent noun `ajjhupekkhitā hoti` (DPD ajjhupekkhitar masc, agent) | `nt.acc.sg` | 6 |
| per-22-the-noble-eightfold-path.md:211 | `anupassī \| noun \| masc.nom.sg` | Second member of kāyānupassī, which DPD gives as adj (kāyānupassī adj, comp); bare `anupassī` not looked up separately | POS `adj` — DPD 2026-11-26: anupassī 2 is a masc noun "observer", matching the gloss; POS `noun` stands | 7 |
| per-22-the-noble-eightfold-path.md:303 | `ajjhattaṃ \| adj \| nt.nom.sg` | DPD ajjhattaṃ is ind, adv (acc sg of ajjhatta used adverbially, "internally"), not an adjective in the nominative; the commentary reading as a qualifier of `sampasādanaṃ` would still need acc., not nom. | POS `ind`, Grammar ∅ | 7 |
| per-22-the-noble-eightfold-path.md:304 | `sampasādanaṃ \| adj \| nt.nom.sg` | Agrees with or stands in apposition to `dutiyaṃ jhānaṃ` (nt.acc.sg, object of `upasampajja`), as lines 307–311 are tagged; nominative is wrong. (DPD has sampasādana only as nt noun; POS left as is here) — DPD example checked (60365): does not decide this | `nt.acc.sg` | 6 |
| per-23-mindfulness-of-breathing.md:229 | `\| citta- \| noun \| masc \| mind \|` | `citta` (mind) is neuter in DPD (citta 1.1 nt); `masc` is wrong whichever compound-member policy is chosen. Known 23-28 (B-11.3) blanks the same cell; this row is the gender error, which stands if A5.7 is kept | `nt` (or ∅ if B11.3 is chosen) | 9 |
| per-24-dependent-origination.md:592 | `cetaso \| noun \| masc.gen.sg` | ceto is neuter (mano-group); DPD lookup returned no headword for `ceto`, so unconfirmed | `nt.gen.sg` — DPD 2026-11-26: cetas is masc (mano group), so the current `masc.gen.sg` is right and `nt` is wrong | 7 |
| per-27-principles-of-cordiality.md:90 | `bhogī \| adj \| \| enjoying` | Final compound member left without case tag; it is the predicate nominative with `hoti` — DPD example checked (50370): does not decide this | Grammar `masc.nom.sg` | 6 |
| per-27-principles-of-cordiality.md:92 | `bhogī \| adj \| \| enjoying` | Final compound member left without case tag — DPD example checked (50370): does not decide this | Grammar `masc.nom.sg` | 6 |
| per-27-principles-of-cordiality.md:101 | `yāni \| pron \| nt.acc.pl` | Relative clause subject (parallel to nom `ye te lābhā`, line 70) is nominative | Grammar `nt.nom.pl` | 6 |
| per-27-principles-of-cordiality.md:102 | `tāni \| pron \| nt.acc.pl` | Nominative, as line 101 | Grammar `nt.nom.pl` | 6 |
| per-27-principles-of-cordiality.md:103 | `sīlāni \| noun \| nt.acc.pl` | Nominative, as line 101 | Grammar `nt.nom.pl` | 6 |
| per-27-principles-of-cordiality.md:104 | `akhaṇḍāni \| adj \| nt.acc.pl` | Nominative, as line 101 | Grammar `nt.nom.pl` | 6 |
| per-27-principles-of-cordiality.md:105 | `acchiddāni \| adj \| nt.acc.pl` | Nominative, as line 101 | Grammar `nt.nom.pl` | 6 |
| per-27-principles-of-cordiality.md:106, 107, 108, 109, 110, 112 | `nt.acc.pl` | Same defect on the remaining adjectives of the clause | Grammar `nt.nom.pl` | 6 |
| per-28-principles-of-non-decline.md:76 | `\| apaññattaṃ \| pp \| masc.acc.sg \|` | used substantively ("what has not been laid down"): neuter — DPD example checked (6115): does not decide this | `nt.acc.sg` | 6 |
| per-28-principles-of-non-decline.md:79 | `\| paññattaṃ \| pp \| masc.acc.sg \|` | used substantively ("what has been laid down"): neuter | `nt.acc.sg` | 6 |
| per-28-principles-of-non-decline.md:116 | `\| sotabbaṃ \| ptp \| masc.acc.sg \|` | impersonal ptp (`tesañca sotabbaṃ maññissanti`): neuter — DPD example checked (65214): does not decide this | `nt.acc.sg` | 6 |
| per-29-striving-according-to-the-dhamma.md:79 | `\| yaṃ \| pron \| masc.acc.sg \| whatever \|` | `yaṃ taṃ … pattabbaṃ`: subject of a passive ptp, neuter | `nt.nom.sg` | 6 |
| per-29-striving-according-to-the-dhamma.md:80 | `\| taṃ \| pron \| masc.acc.sg \| that \|` | correlative of `yaṃ … pattabbaṃ`, neuter nom | `nt.nom.sg` | 6 |
| per-29-striving-according-to-the-dhamma.md:87 | `\| pattabbaṃ \| ptp \| masc.acc.sg \|` | predicate ptp agreeing with neuter `yaṃ taṃ` — DPD example checked (41898): does not decide this | `nt.nom.sg` | 6 |
| per-29-striving-according-to-the-dhamma.md:89 | `\| taṃ \| pron \| masc.acc.sg \| that \|` | object of `apāpuṇitvā`, refers to the neuter `yaṃ` | `nt.acc.sg` | 6 |
| per-29-striving-according-to-the-dhamma.md:101 | `\| dukkhaṃ \| noun \| nt.acc.sg \|` | `dukkhaṃ viharati`: adverb (DPD dukkhaṃ ind, adv "badly; with difficulty; uncomfortably"); cf. `sukhaṃ` ind l. 138 | `\| dukkhaṃ \| ind \| \| badly, with difficulty, uncomfortably \|` | 8 |
| per-41-aditta-pariyaya-sutta.md:72 | `\| kena \| pron \| masc.ins.sg \|` | Interrogative "by what?" refers to a thing: nt (DPD `kena` instr sg of ka, gender not given) | `\| kena \| pron \| nt.ins.sg \|` | 7 |
| per-43-ratanattayanubhavadi-gatha.md:5 | `dukkha-roga-bhayā-verā` | The compound `dukkha-roga-bhayā` ends at `bhayā`; `verā` (DPD vera nt) is a separate word with its own case (table line 22), and the same chant in per-45:82 writes `bhayā verā`. Chant-line change: owner approves | `dukkha-roga-bhayā verā` | 6 |
| per-43-ratanattayanubhavadi-gatha.md:41 | `\| lābhaṃ \| noun \| nt.nom.sg \|` | DPD lābha 1 is masc only; the `-aṃ` nominative is a verse gender shift, so `nt` misstates the lemma's gender | `\| lābhaṃ \| noun \| masc.nom.sg \|` | 6 |
| per-45-culla-mangala-cakka-vala.md:109 | `\| lābhaṃ \| noun \| nt.nom.sg \|` | Same as per-43:41 (DPD lābha 1 masc) | `\| lābhaṃ \| noun \| masc.nom.sg \|` | 6 |
| per-44-bhojana-dananumodana.md:55-56 | `\| yattha- \| ind \| \| wherever, where \|` | Chant `yattha yatth'ūpapajjatī'ti` contains the DPD idiom `yattha yattha` (idiom, adv + adv, "wherever; wheresoever"); the split into `yattha` + `yattha-` hyphenates the second word as if compounded. Known 44-02/44-03 only fill the Grammar cells of these rows | Replace lines 55–56 with `\| yattha yattha \| idiom \| \| wherever, wheresoever \|` | 8 |
| per-45-culla-mangala-cakka-vala.md:18 | `saṅgha-ratanaṃtiṇṇaṃ` | Missing space between two words (table lines 27–28 list them separately) | `saṅgha-ratanaṃ tiṇṇaṃ` | 9 |
| per-45-culla-mangala-cakka-vala.md:34 | `piṭakattay'ānubhavena` | Misspelling: the word in the series is `ānubhāvena` (DPD ānubhāva 2 "power"), as in the two neighbouring compounds; DPD anubhava means "experience". Chant-line change: owner approves | `piṭakattay'ānubhāvena` | 8 |
| per-45-culla-mangala-cakka-vala.md:43 | `\| anubhavena \| noun \| masc.ins.sg \|` | Same misspelling in the table; the gloss is that of DPD ānubhāva | `\| ānubhāvena \| noun \| masc.ins.sg \|` | 8 |
| per-51-nama-kara-siddhi-gatha.md:51 | `\| vināsamentu \| verb \| imp.3.pl \| may they be destroyed \|` | Not one verb form: sandhi `vināsaṃ` (DPD vināsa masc) + `entu` (DPD eti 2 "goes (to)"), "may they go to destruction" | Split: `\| vināsaṃ \| noun \| masc.acc.sg \| destruction \|` + `\| entu \| verb \| imp.3.pl \| may they go \|` | 7 |
| per-54-ratana-sutta.md:132 | `\| sama- \| adj \| \|` | chant `sam-atthi` = samaṃ + atthi, an inflected word, not a compound member. DPD gives this as samaṃ 4 ind, adv `equal (to)`; note :93 tags the same word `adj \| nt.nom.sg` | `\| samaṃ- \| ind \| adv \|` | 6 |
| per-54-ratana-sutta.md:332 | `\| tassa \| pron \| masc.dat.sg \| to this \|` | refers to `kammaṃ` (nt), object of `paṭicchadāya` (DPD tassa: masc & nt dat or gen sg; case from context) | `\| tassa \| pron \| nt.gen.sg \| of it \|` | 5 |
| per-55-karaniya-metta-sutta.md:91 | `\| pare \| pron \| masc.acc.pl \| others \|` | In `yena viññū pare upavadeyyuṃ`, `viññū pare` ("other wise people") is the subject of upavadeyyuṃ, so nominative | `masc.nom.pl` | 6 |
| per-55-karaniya-metta-sutta.md:222 | `\| byārosanā \| noun \| fem.nom.sg \|` | In the verse `byārosanā paṭighasaññā` gives the means ("through anger…", as line 226 translates), i.e. instrumental (byārosanāya); DPD byārosanā fem gives the gender only | `fem.ins.sg` | 6 |
| per-55-karaniya-metta-sutta.md:224 | `\| saññā, \| noun \| fem.nom.sg \|` | Same instrumental use as `byārosanā` (line 222; translation line 226 "(through)"); DPD saññā fem gives the gender only | `fem.ins.sg` | 6 |
| per-55-karaniya-metta-sutta.md:300 | `\| asambādhaṃ, \| adj \| nt.nom.sg \|` | Qualifies `mānasaṃ` (object of bhāvaye, line 273), so accusative | `nt.acc.sg` | 6 |
| per-55-karaniya-metta-sutta.md:301 | `\| averaṃ \| adj \| nt.nom.sg \|` | Qualifies `mānasaṃ` (object of bhāvaye), so accusative | `nt.acc.sg` | 6 |
| per-55-karaniya-metta-sutta.md:302 | `\| asapattaṃ \| adj \| nt.nom.sg \|` | Qualifies `mānasaṃ` (object of bhāvaye), so accusative | `nt.acc.sg` | 6 |
| per-56-khandha-parittam.md:137 | `\| rakkhā \| noun \| fem.nom.pl \|` | Translation line 152 reads singular "Protection"; `katā me rakkhā` = "protection has been made by me" | `fem.nom.sg` | 5 |
| per-58-yan-kinci-ratanam-loke.md:74 | `\| āhuneyyaṃ \| adj \| masc.acc.sg \|` | In apposition to `saṅgha-ratanaṃ` / `osadhaṃ` (nt.acc.sg) | `nt.acc.sg` | 5 |
| per-58-yan-kinci-ratanam-loke.md:75 | `\| pāhuneyyaṃ \| adj \| masc.acc.sg \|` | In apposition to `saṅgha-ratanaṃ` / `osadhaṃ` (nt.acc.sg) | `nt.acc.sg` | 5 |
| per-59-bojjhanga-parittam.md:73 | `\| gilāne \| adj \| masc.loc.sg \| in sick, ill \|` | Object complement of `disvā` with Moggallāna and Kassapa ("having seen them sick", translation line 87): accusative plural | `\| gilāne \| adj \| masc.acc.pl \| sick, ill \|` | 6 |
| per-59-bojjhanga-parittam.md:74 | `\| dukkhite \| adj \| masc.loc.sg \| in when afflicted, miserable, suffering \|` | Same construction as `gilāne` (line 73): accusative plural after `disvā` | `\| dukkhite \| adj \| masc.acc.pl \| afflicted, miserable, suffering \|` | 6 |
| per-59-bojjhanga-parittam.md:102 | `\| cunda-ttherena \|` | Hyphen splits the doubled consonant; the member is `thera` (chant `cundattherena`); DPD has no headword `cundatthera` | `\| cunda-therena \|` | 7 |
| per-61-devata-uyyojana-gatha.md:59 | `devatā- \| noun \| \| deity, god` | `gacchantu devatā-gatā` is devatā + āgatā (DPD āgata 3 pp "come; arrived"), "may the deities who have come go"; devatā (DPD fem) is a free word, the subject of gacchantu | `devatā \| noun \| fem.nom.pl \| deities` | 7 |
| per-61-devata-uyyojana-gatha.md:60 | `gatā \| pp \| masc.nom.pl` | Wrong split: the word is āgatā "come, arrived" (DPD āgata 3), agreeing with devatā (fem) | `āgatā \| pp \| fem.nom.pl \| come, arrived` | 7 |
| per-61-devata-uyyojana-gatha.md:56 | `abhiratā \| pp \| masc.nom.pl` | Subject of this stanza is devatā (fem, line 45 `gacchantu devatā-gatā`), so masc does not agree | `abhiratā \| pp \| fem.nom.pl` | 5 |
| per-62-jaya-mangala-attha-gatha.md:39 | `māra- \| noun \| masc.acc.sg` | Compound member (`mār'ātirekam'`) with a full case tag; wrong under every option | `māra- \| noun \| ` (Grammar empty) | 7 |
| per-62-jaya-mangala-attha-gatha.md:74 | `sudāruṇan' \| adj \| \|` | Free inflected word with no Grammar; agrees with nāḷāgiriṃ / taṃ | `sudāruṇan' \| adj \| masc.acc.sg` | 6 |
| per-62-jaya-mangala-attha-gatha.md:96 | `sudāruṇan' \| adj \| \|` | Free inflected word with no Grammar; agrees with taṃ (Aṅgulimāla) | `sudāruṇan' \| adj \| masc.acc.sg` | 6 |
| per-62-jaya-mangala-attha-gatha.md:176 | `mah'iddhiṃ \| adj \| \|` | Free inflected word with no Grammar; agrees with bhujagaṃ (DPD has mahiddhi only as masc name of a god, so the adj reading is unconfirmed) | `mah'iddhiṃ \| adj \| masc.acc.sg` | 6 |
| per-62-jaya-mangala-attha-gatha.md:181 | `apayanto \| prp \| masc.nom.sg \| going away; is retreating.` | `dam'āpayanto` is damāpayanto, a causative prp of the dameti family (DPD dameti "makes tame"; translation line 188: "to tame him"), not dama- + apayanto "going away"; rows 180–181 split it wrongly. DPD has no headword damāpeti | Replace rows 180–181 with `dam'āpayanto \| prp \| caus.masc.nom.sg \| causing to tame, having tamed` (DPD lookup: damāpeti for tag and gloss) | 6 |
| per-62-jaya-mangala-attha-gatha.md:210 | `gadena \| noun \| masc.ins.sg \| by speech, sentence` | `ñāṇā-gadena` is ñāṇa + agada (DPD agada "medicine; drug; antidote", nt and masc), "with the antidote of knowledge" (the image follows the snake-bite of line 200); rows 209–210 split it wrongly | Row 209 `ñāṇa-`; row 210 `agadena \| noun \| masc.ins.sg \| by medicine, antidote` | 8 |
| per-62-jaya-mangala-attha-gatha.md:225 | `etā \| pron \| fem.nom.pl` | `etā … gāthā` is the object of sarate (yo … sarate), so acc | `etā \| pron \| fem.acc.pl` | 6 |
| per-62-jaya-mangala-attha-gatha.md:231 | `gāthā \| noun \| fem.nom.pl` | Object of sarate, so acc | `gāthā \| noun \| fem.acc.pl` | 6 |
| per-63-jaya-parittam.md:55 | `maṅgale \| noun \| nt.acc.pl` | `-e` is not a neuter acc.pl ending (DPD maṅgala nt); `jayassu jaya-maṅgale` is loc.sg | `maṅgale \| noun \| nt.loc.sg \| in what is auspicious, in the blessing` — Done 2026-11-26 in per-63: Gr `nt.loc.sg`; left: English rewrite (would drop "good omens, prosperities") | 8 |
| per-66-vipassana-bhumi-patho.md:53 | `\| aṭṭhārasa \| adj \| masc.nom.pl \|` | Qualifies `dhātuyo` (fem.nom.pl, L54); DPD aṭṭhārasa 1: card, x pl (same form in every gender), so the tag must follow the noun, not masc; POS adj/card is left to policy BP8 | `\| aṭṭhārasa \| adj \| fem.nom.pl \|` | 6 |
| per-68-adasi-me-adi-gatha.md:15 | `\| sakhā \| noun \| masc.nom.pl \|` | Translation L25 reads singular "my companion"; `sakhā` is the nom sg (DPD has sakhi masc only, no sakhā headword: number not confirmed by DPD) | `\| sakhā \| noun \| masc.nom.sg \|` | 6 |
| per-70-sharing-and-aspirations.md:53 | `\| brahmā- \| noun \| masc.nom.pl \|` | Chant `brahma-mārā` is a compound; member written with long ā and given a full case tag (DPD brahma 1: masc, stem brahma) | `\| brahma- \| noun \| \|` | 6 |
| per-70-sharing-and-aspirations.md:224 | `\| ānubhāvena \|` | Long ā comes from sandhi with `uttama` (chant `tes'ottam'ānubhāvena`); DPD headword is anubhāva (its construction notes anu > ānu, so ānubhāva is an attested variant: stem-convention choice) | `\| anubhāvena \|` | 6 |
| per-71-sharing-of-all-merits.md:21 | `\| tesañ'ca \| pron \| masc.gen.pl \|` | Refers back to the merits (`puññassa`, `yāni … katāni`, neuter); DPD tesaṃ 2 allows masc & nt gen pl, gender from context only | `\| tesañ'ca \| pron \| nt.gen.pl \|` | 6 |
| per-71-sharing-of-all-merits.md:58 | `\| te \| adj \| masc.nom.pl \| three \|` | Glossed "three" (translation L69 "three planes"), so it is the compound form te- (ti > te) of `tebhummā`, a member without case (DPD: no tebhumma headword) | `\| te- \| adj \| \| three \|` | 6 |
| per-71-sharing-of-all-merits.md:84 | `\| c'imaṃ \| pron \| masc.acc.sg \|` | Refers to the `pattidānaṃ` (neuter); DPD imaṃ allows masc, fem & nt acc sg, gender from context only | `\| c'imaṃ \| pron \| nt.acc.sg \|` | 6 |
| per-71-sharing-of-all-merits.md:114 | `\| subhā \| adj \| nt.nom.pl \|` | Qualifies `āsā` (DPD āsā: fem); with `sijjhataṃ` (3 sg, known row 71-10, which touches L113 only) it is fem nom sg | `\| subhā \| adj \| fem.nom.sg \|` | 7 |
| per-74-the-highest-honour-and-aspirations.md:97 | `apaciyati = apacayati,` | Chant line 87 reads apacayati (DPD apacayati, pr, "honours; pays respect to"); `apaciyati` is a wrong form, and the cell carries a trailing comma | `apacayati` — DPD 2026-11-26: `apaciyati` is a DPD headword, so it is not a wrong form; the fix would also delete cell text | 8 |
| pubbakicca-analysis.md:15 | `ud+ √dis･1 a (point out, explain)` | uddisati / uddesituṃ is √dis 2 a in DPD; √dis 1 is a different root. | `ud+ √dis･2 a (point out, explain)` — DPD 2026-11-26: √dis 2 (point out, explain) is root group 1, sign a in dpd_roots; the file notation is √root･group, so `･1` is correct | 8 |
| pubbakicca-analysis.md:555 | `ud√dis･1 a (point out, explain)` | Same root number error (DPD uddesituṃ: √dis 2 a). | `ud√dis･2 a (point out, explain)` — DPD 2026-11-26: same as pubbakicca-analysis.md:15 — √dis 2 is group 1; `･1` is correct | 8 |
| pubbakicca-analysis.md:74 | `\| chand'ārahānaṃ \| adj \| masc.gen.pl \| and [bringing] the consent of the monks entitled to vote by proxy \|` | Repeats the word of :71 instead of giving the member of chand'āharaṇañ'ca (DPD chandāharaṇa nt 'conveying consent', gloss as at :149). | `\| \#chand'āharaṇaṃ \| noun \| nt.nom.sg \| conveying consent \| \|` | 8 |
| pubbakicca-analysis.md:161 | `sīda (irreg)+na+ṃ` | Ending of nisinnānaṃ (masc.gen.pl) given as `+ṃ`; the gen.pl ending is -ānaṃ. (The sīda stem itself agrees with DPD nisinna: ni + sīda + na.) | `sīda (irreg)+na+ānaṃ` | 6 |
| pubbakicca-analysis.md:339 | `\| sakaraṇ'okāsānaṃ \| adj \| masc.gen.pl \|` | Bahubbīhi qualifying pubbakiccānaṃ (nt.gen.pl, :343), so neuter. DPD has no sakaraṇa headword. | `\| sakaraṇ'okāsānaṃ \| adj \| nt.gen.pl \|` | 6 |
| pubbakicca-analysis.md:354 | `\| pariniṭṭhitattā \| noun \| nt.nom.pl \| total accomplishment(s) \|` | abl.sg of pariniṭṭhitatta (DPD nt abstr), parallel to katattā. | `\| pariniṭṭhitattā \| noun \| nt.abl.sg \| because of being fully accomplished \|` — Done 2026-11-26 in pubbakicca: Gr `nt.abl.sg`; left: English `total accomplishment(s)` → `because of being fully accomplished` | 8 |
| pubbakicca-analysis.md:455 | `\| sabhāg'āpattiyo \| adj \| fem.nom.pl \|` | Kammadhāraya "common offences" (DPD sabhāga adj + āpatti fem noun), subject of vijjanti: a noun. The gloss "having offences in common" reads it as an adj, so check. | `\| sabhāg'āpattiyo \| noun \| fem.nom.pl \|` | 6 |
| pubbakicca-analysis.md:525 | `\| \#kallattaṃ \| adj \| nt.nom.sg \| proper \|` | `-tta` abstract noun (Root cell: kalla + tta), not adj. DPD has no kallatta headword. | `\| \#kallattaṃ \| noun \| nt.nom.sg \| properness; suitability \|` — Done 2026-11-26 in pubbakicca: POS `noun`; left: English `proper` → `properness; suitability` | 7 |
| word-by-word-analysis-of-sbs-anumodana-chants-by-a-thanuttamo.md:139 | `introducing the main clause` | *yathā* introduces the subordinate (comparison) clause; *evameva* (line 151) introduces the main clause. Line 199 treats the *yathā* clause as subordinate. Labels at 149, 159, 161 follow the same swap | `introducing the subordinate clause` | 6 |
| word-by-word-analysis-of-sbs-anumodana-chants-by-a-thanuttamo.md:151 | `conjunctive *nipāta* introducing the subordinate` | *evameva* introduces the main clause (correlative of *yathā*), see row for line 139 | `conjunctive *nipāta* introducing the main` | 6 |
| word-by-word-analysis-of-sbs-anumodana-chants-by-a-thanuttamo.md:179 | `– adv. compound` | *khippameva* is a sandhi of *khippaṃ* + *eva*, not a compound (cf. *evameva* line 151, DPD `sandhi`; DPD *khippaṃ* ind, adv); DPD has no headword for *khippameva* itself | `– adv. + emphatic *nipāta* (sandhi)` | 5 |
| word-by-word-analysis-of-sbs-anumodana-chants-by-a-thanuttamo.md:495 | `*piṭakattayānubhavena*` | Short `a`: the word is `ānubhāva` (DPD ānubhāva, masc; the 619 analysis itself gives `*ānubhāvena*`; every other compound in the chant has `-ānubhāvena`). | `*piṭakattayānubhāvena*` | 9 |
| word-by-word-analysis-of-sbs-anumodana-chants-by-a-thanuttamo.md:820 | `(“is realized” – pres. part. vb. [of *vijānati*] in agreement with *dhammaṃ*)` | `vijānataṃ` is a pres. part. gen. pl. ("of those who understand"), parallel with `pasannānaṃ`; it does not agree with the acc. sg. `dhammaṃ`, which is its object. DPD has the verb (vijānāti) but no entry for the participle form. | `(“of those who understand” – pres. part. vb. [of *vijānati*] functioning as m. n. gen. pl.; *dhammaṃ* is its object)` | 7 |

### B. Tables, paradigms and lists that disagree with each other or themselves

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| per-06-salutation-to-the-triple-gem.md:125 | `\| khetta- \| noun \| \| field, plot of land \|` | This row repeats the `khetta` already contained in `abhyatikhetta-` (124). The chant (`sukhettābhyatikhetta-saññito`) has only one `khetta` after `abhyati`. DPD has `khetta` (nt) but no headword `abhyatikhetta`. | Delete row 125 | 6 |
| per-08-respect-for-the-dhamma.md:44 | `\| buddhānaṃ \| noun \| masc.gen.pl \| of Buddhas \|` | The chant (31) reads the metrical `buddhāna`; the row gives a different form. | `buddhāna` | 5 |
| per-08-respect-for-the-dhamma.md:62 | `\| buddhānaṃ \| noun \| masc.gen.pl \| of Buddhas \|` | The chant (50) reads the metrical `buddhāna`; the row gives a different form. | `buddhāna` | 5 |
| per-14-from-the-elder-parapariya.md:150 | `\| \>mānasā \| noun \| masc.ins.sg \|` | Final member of the bahubbīhi `atthaddhamānasā` (DPD: kammadhāraya > bahubbīhi; known B-N49 tags the whole, line 147, masc.nom.pl); cf. line 134 `\>parāyanā` tagged like its whole | `\| \>mānasā \| noun \| masc.nom.pl \|` | 7 |
| per-21-the-seven-factors-of-awakening.md:18 | `ariyā \| adj \| fem.nom.sg` | Duplicate row: the chant line (8) has `ariyā` only once, already glossed on line 17 as masc.nom.pl | delete the row on line 18 | 8 |
| per-32-the-repulsiveness-of-food.md:52 | `jigucchanīyāni \| ptp \| nt.nom.pl` | Row does not match chant line 43 `jigucchanīyo` (agrees with `piṇḍapāto`); the plural looks copied from the robe reflection (`cīvarāni … jigucchanīyāni jāyanti`) | `jigucchanīyo \| ptp \| masc.nom.sg` (confirm chant against the SBS book) | 7 |
| per-32-the-repulsiveness-of-food.md:53 | `jāyanti \| verb \| pr.3.pl \| born; arises` | Row does not match chant line 43 `jāyati` | `jāyati \| verb \| pr.3.sg \| becomes; is born; arises` (confirm chant against the SBS book) | 7 |
| per-43-ratanattayanubhavadi-gatha.md:21 | `\| bhayā- \| noun \| nt.nom.pl \|` | Row carries a full case tag but is hyphenated as a bare compound member; as the inflected end of `dukkha-roga-bhayā` it needs no hyphen (per-45:56 writes `bhayā` without one). Tag agrees with DPD bhaya 2 nt | `\| bhayā \| noun \| nt.nom.pl \|` | 7 |
| per-43-ratanattayanubhavadi-gatha.md:24 | `\| sattu \| noun \| \| enemy, enmity \|` | Free-standing inflected word in a list of nominatives (`sokā sattu c'upaddavā`) but Grammar empty, unlike every neighbour. DPD sattu 2.1 is masc; DPD does not settle sg/pl here | `\| sattu \| noun \| masc.nom.pl \| enemy, enmity \|` (owner: sg or pl) | 5 |
| per-45-culla-mangala-cakka-vala.md:91 | `\| sattu \| noun \| \| enemy, enmity \|` | Same as per-43:24: Grammar empty on a free-standing nominative (DPD sattu 2.1 masc) | `\| sattu \| noun \| masc.nom.pl \| enemy, enmity \|` (owner: sg or pl) | 5 |
| per-43-ratanattayanubhavadi-gatha.md:58 | `\| āyū \| noun \| masc.nom.pl \|` | DPD āyu is nt only; same table tags `āyu` `nt.nom.sg` (line 47), and the translation reads one lifespan ("a lifespan of … years"), so `āyū` is the metrically lengthened nt nom sg | `\| āyū \| noun \| nt.nom.sg \|` | 7 |
| per-45-culla-mangala-cakka-vala.md:126 | `\| āyū \| noun \| masc.nom.pl \|` | Same as per-43:58 (DPD āyu nt; line 115 tags `āyu` `nt.nom.sg`) | `\| āyū \| noun \| nt.nom.sg \|` | 7 |
| per-44-bhojana-dananumodana.md:41 | `\| dātā \| adj \| masc.nom.sg \|` | Same word in the same phrase (`dātā medhāvī`) is POS `noun` in per-46:69; `dātu` is an agent noun (DPD has no `dātu` headword) | `\| dātā \| noun \| masc.nom.sg \|` | 6 |
| per-56-khandha-parittam.md:135 | `\| katā \| pp \| masc.nom.pl \|` | `katā` agrees with `rakkhā` (DPD rakkhā fem); masc does not agree; translation line 152 is singular ("Protection done by me") | `fem.nom.sg` | 6 |
| per-62-jaya-mangala-attha-gatha.md:124 | `gabbhiniyā \| adj \| fem.gen.sg` | Chant line 116 has `gabbhinīyā` (the metre needs long nī); table and chant disagree | `gabbhinīyā \| adj \| fem.gen.sg` | 6 |
| per-70-sharing-and-aspirations.md:212 | `\| nātha- \| noun \| masc.nom.sg \|` | Compound member (chant `nāth'ottaro`) carries a full case tag; every other member in the file (`buddha-`, `adhipa-`, `vara-` L193–199) has empty Grammar; wrong under both A5.7 and B11.3 | `\| nātha- \| noun \| \|` | 7 |
| per-71-sharing-of-all-merits.md:39 | `\| mātāpitā- \| noun \| masc.nom.pl \|` | Member of `mātāpit'ādayo` carries a full case tag; other members in the file (`satta-`, `majjhatta-`) have empty Grammar | `\| mātāpitā- \| noun \| \|` | 6 |
| per-73-sharing-of-merits-with-the-devas.md:22 | `\| sampatti \| noun \| fem.nom.sg \|` | Member of `sabba-sampatti-siddhiyā` treated as a free word with a case tag | `\| sampatti- \| noun \| \|` | 7 |
| pubbakicca-analysis.md:107 | `fem.dat.pl \| to the nuns` | Same compound parsed as gen at :323 (`fem.gen.pl \| of the nuns`). | `fem.gen.pl \| of the nuns` | 5 |
| pubbakicca-analysis.md:347 | `\| nikkaraṇ'okāsānaṃ \| adj \| \|` | Grammar cell empty; the parallel word at :339 is tagged. | `\| nikkaraṇ'okāsānaṃ \| adj \| nt.gen.pl \|` | 7 |
| word-by-word-analysis-of-sbs-anumodana-chants-by-a-thanuttamo.md:5 | `abs. absolute construction` | `abs.` is used for the absolutive *datvā* (line 457; DPD *datvā* pos `abs`, "having given"), not an absolute construction | `abs. absolutive` (verify use of `abs.` in lines 459–916 first) | 5 |

### C. Translation and gloss problems

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| per-03-homage-to-the-buddha.md:75 | `having realized it himself` … `higher understanding, proclaimed` | `abhiññā` (DPD abhiññā 3, ger, "directly knowing") is left without a connecting word, so the clause does not parse. Known row 03-08 only removes the double space here; this row adds the missing word | `having realized it himself through higher understanding, proclaimed` | 6 |
| per-13-from-the-elder-ratthapala.md:188 | `with which (woman)` | `yāya` is fem because it refers to `paññā`, not to a woman | `by which, with which` | 7 |
| per-16-miscellaneous-verses.md:136 | `by whichever, with which (woman)` | `yāya` refers to `visattikaṃ` (fem. noun "attachment"), not a woman; DPD yāya = "by whichever; by which; with which", DPD visattikā fem | `by whichever, with which` | 8 |
| per-16-miscellaneous-verses.md:156 | `Indeed, who has missed the chance sorrows, ended up in hell.` | `socanti` and `samappitā` are plural; translation is singular | `Indeed, those who have missed the chance sorrow, consigned to hell.` | 6 |
| per-16-miscellaneous-verses.md:103 | `for pierced by an arrow` | missing head noun; reads ungrammatically (DPD sallaviddha = "pierced by an arrow"; translation line 106 has "for those pierced") | `for those pierced by an arrow` | 6 |
| per-19-anupubba-sikkha.md:609 | `having one's wings as one's whole burden, just as` | `'va` here is eva "only", not iva "just as" (DPD sapattabhāra "carrying only one's wings"; translation line 612 says "only burden") | `having one's wings as one's only burden` | 8 |
| per-19-anupubba-sikkha.md:221 | `\| nihitadaṇḍo \| adj \| masc.nom.sg \| put down a stick \|` | adjective glossed as a bare verb phrase (DPD nihitadaṇḍa: adj "non-violent") | `who has put down the stick, non-violent` | 6 |
| per-19-anupubba-sikkha.md:222 | `\| nihitasattho \| adj \| masc.nom.sg \| put down a weapon \|` | adjective glossed as a bare verb phrase (DPD nihitasattha: adj "non-violent") | `who has put down the weapon, non-violent` | 6 |
| per-19-anupubba-sikkha.md:874 | `kappeyyāsi \| verb \| opt.2.sg \| could prepare; trim; make` | with sīhaseyyaṃ the sense is "adopt (a posture), lie down" (DPD kappeti 5); 2nd person missing | `you should adopt (a posture), lie down (in); lit. could prepare` | 7 |
| per-19-anupubba-sikkha.md:1171 | `he turned or directed` | past gloss for a present-tense verb (DPD abhininnāmeti: pr, inclines; directs) | `he directs, inclines` | 7 |
| per-19-anupubba-sikkha.md:1025 | `Giving up ill will and malevolence` | same compound rendered "ill will and anger" later in the sentence and in the gloss (line 1019) | `Giving up ill will and anger` | 6 |
| per-19-anupubba-sikkha.md:1048 | `cleansing the mind from restlessness and remorse` | same compound rendered "restlessness and worry" earlier in the sentence | `cleansing the mind from restlessness and worry` | 6 |
| per-22-the-noble-eightfold-path.md:248 | `removing greed and depression towards the world` | Same Pāḷi `abhijjhā-domanassaṃ` is "greed and dissatisfaction" in lines 221, 230, 239 and in the gloss (line 219); DPD abhijjhādomanassa allows both ("covetousness and depression; … greed and dist…"), so this is consistency only | `removing greed and dissatisfaction towards the world` | 6 |
| per-23-mindfulness-of-breathing.md:204 | `\| sukha- \| noun \| \| pleasure, ease, happiness \|` | The `sukha-paṭisaṃvedī` block (chant line 200) is the only block with no bold translation line after its table | add after the table (wording for owner approval): `**He trains: 'I will breathe in experiencing pleasure.' He trains: 'I will breathe out experiencing pleasure.'**` | 7 |
| per-23-mindfulness-of-breathing.md:261 | `impermanence, unsuitability` | `unsuitability` is not a meaning of `anicca`; DPD anicca 2 (nt): impermanence; inconstancy; instability; irregularity | `impermanence, instability` | 8 |
| per-24-dependent-origination.md:118 | `bodily formations, verbal formations, mental formation.` | number drift: all six Pāḷi words are singular | `bodily formation, verbal formation, mental formation.` | 5 |
| per-24-dependent-origination.md:236 | `the feeling, perceptions, intention, contact and attention.` | saññā is singular like the rest | `the feeling, perception, intention, contact and attention.` | 5 |
| per-24-dependent-origination.md:284 | `base of mental, mind` | gloss broken: "mental" without a noun (DPD manāyatana "field of the mind; mental sphere") | `mental base, mind` | 5 |
| per-24-dependent-origination.md:419 | `api \| ind \| \| just, only` | in `sabbam'pi` the sense is "even, also" (DPD api 1.2 "even"), not "just, only" (api 1.1) | `even, also` | 7 |
| per-26-the-four-great-references.md:56 | `including chiefs, first, excellents, eminents` | Ungrammatical plurals of adjectives; DPD sapāmokkha "with leaders; with eminent monks" | `with leaders, with eminent monks` | 7 |
| per-26-the-four-great-references.md:183 | `ceva \| ind \| \| only if, if just` | In `sutte ceva … vinaye ca` it reads as ca + eva "both … and" (DPD ceva 2), not ce + eva "only if" (DPD ceva 1); English line 199 "Only if" follows the current gloss | `and even, as well as; (ceva … ca) both … and` | 6 |
| per-27-principles-of-cordiality.md:191 | `'This is definitely not, Venerable Sir.'` | Literal rendering of `no h'etaṃ` is not idiomatic English | `'Definitely not, Venerable Sir.'` | 5 |
| per-28-principles-of-non-decline.md:217 | `\| bhikkhū \| noun \| masc.nom.pl \| monks, among monks \|` | nominative subject; "among monks" belongs to `bhikkhūsu` (l. 203) | `monks` | 8 |
| per-28-principles-of-non-decline.md:283 | `**Do not come to a stop midway because of some minor achievement of distinction**` | Pāḷi `na … āpajjissanti` is future, in the "as long as" frame, not an imperative | `**will not come to a stop midway because of some minor achievement of distinction**` | 6 |
| per-29-striving-according-to-the-dhamma.md:161 | `\| paripūreti \| verb \| pr.3.sg \| is swelling, is filling up, is increasing \|` | with `sadatthaṃ` the sense is DPD paripūreti 3 "fulfils; completes" (opposite of `parihāpeti`); current gloss is DPD paripūreti 2 | `fulfils, completes, accomplishes` | 6 |
| per-30-the-buddhas-final-instruction.md:55 | `**Ānanda, whatever Teaching` | `Ānanda` is not in the chant line (l. 36), which omits the vocative | `**Whatever Teaching` | 6 |
| per-32-the-repulsiveness-of-food.md:41 | `yet all this alms food should not be disgusted` | Food cannot "be disgusted"; DPD ajigucchanīya = not disgusting; not repulsive | `**yet all this alms food is not disgusting**` | 7 |
| per-32-the-repulsiveness-of-food.md:55 | `arise those what should be disgusted very much` | Broken English, built on the plural rows 52–53 | `**having reached this putrid body, it becomes extremely disgusting**` | 6 |
| per-39-dhammacakkappavattana-sutta.md:24 | `Thus was heard by me: on one occasion the Fortunate One staying in` | Translation stops mid-sentence; "Thus was heard by me" has no Pāḷi in line 11 | `**On one occasion the Fortunate One was staying near Bārāṇasī, at Isipatana in the Deer Park.**` | 7 |
| per-39-dhammacakkappavattana-sutta.md:63 | `while answer, explanation, exposition` | "while" belongs to the loc. absolute (row 64), not to the noun gloss | `answer, explanation, exposition` | 6 |
| per-39-dhammacakkappavattana-sutta.md:76 | `While this exposition has been preached,` | Translation stops mid-sentence; Koṇḍañña and the Dhamma-eye (line 57) are not translated | `**While this exposition was being preached, there arose in Venerable Koṇḍañña the dust-free, stainless eye of Dhamma.**` | 6 |
| per-40-anatta-lakkhana-sutta.md:70 | `but pr. - may it be,` | Garbled gloss for `ahosī'ti` (DPD `ahosi` aor of hoti; same defect as known D6 at line 122, not listed for 70) | `be (aor. with mā: may it not be)` | 7 |
| per-40-anatta-lakkhana-sutta.md:385 | `When liberated, there is understanding 'This is liberated'.` | Line 371 has no such clause; it repeats the translation of line 345 (already at 369) | delete this sentence; start with `He knows clearly:` | 7 |
| per-40-anatta-lakkhana-sutta.md:419 | `While this exposition has been preached` | `bhaññamāne` is a present participle (DPD `bhaññamāna` prp "being spoken"), loc abs: ongoing, past narrative; known 40-46 fixes only `throught` | `While this exposition was being spoken` | 7 |
| per-41-aditta-pariyaya-sutta.md:277 | `While this exposition has been preached` | `bhaññamāne` is a present participle (DPD `bhaññamāna` prp), loc abs; known 41-20 fixes only `throught` | `While this exposition was being spoken` | 7 |
| per-49-deva-aradhanai.md:52 | `and may they come from āyāti` | Derivation note inside the gloss | `and may they come` | 6 |
| per-53-mangala-sutta.md:231 | `eloquence, suavity, gentleness (in speech) obedience` | in the Maṅgala context sovacassatā is DPD sovacassatā 2 (docility; obedience; amenability to instruction); `eloquence` is not in DPD, and `suavity; gentleness` is DPD sense 1 | `docility, obedience, amenability to instruction` | 6 |
| per-53-mangala-sutta.md:239 | `gentleness in speech` | translation follows DPD sovacassatā 1 (suavity; gentleness); in this context sense 2 (docility; amenability to instruction) is meant | `amenability to instruction` | 6 |
| per-54-ratana-sutta.md:124 | `\| paṇītaṃ, \| adj \| nt.acc.sg \| excellent; delicious \|` | `delicious` is the food sense (DPD paṇīta 1, of food); here paṇīta 2 (refined; superior; sublime); same word at :90 and :107 glossed `superior, sublime, refined` | `superior, sublime, refined; lit. directed towards` | 7 |
| per-54-ratana-sutta.md:289 | `\| vā'pi \| ind \| \| definitely even \|` | written `vā'pi` = vā + api, `or even` (DPD vāpi 1); the current gloss is DPD vāpi 2 (ve + api), so the reading is a choice | `\| vā'pi \| ind \| \| or even \|` | 5 |
| per-55-karaniya-metta-sutta.md:94 | `because of which wise people might criticize others` | Follows the acc. reading of `pare` (row above); the others who are wise are the ones who criticize | `because of which other wise people might criticize (him)` | 6 |
| per-55-karaniya-metta-sutta.md:260 | `in born; nature as the result of becoming living beings` | Garbled gloss; DPD bhūta 03 "being; living being" (translation line 262 "toward all living beings"). Known 55-23 touches only the Grammar cell of this row | `in living beings, among beings` | 8 |
| per-61-devata-uyyojana-gatha.md:62 | `May they go the state of deity.` | Mistranslation from the wrong split (rows 59–60); the line sends off the deities who have come | `May the deities who have come (here) depart.` | 6 |
| per-61-devata-uyyojana-gatha.md:80 | `By all Buddhas attained the power` | Ungrammatical; balappattā (DPD balappatta adj "come into power") read as a verb; rakkhaṃ is the object of bandhāmi, not "for protection" | `By all the Buddhas who have attained power, by whatever power the solitary Buddhas have, and by the might of the worthy ones, I bind protection in every way.` | 7 |
| per-62-jaya-mangala-attha-gatha.md:131 | `soma- \| noun \| \| ? (nectar)` | Placeholder gloss; translation line 136 renders `soma-vidhinā` as "gracious means". DPD has soma only as masc ("moon"; "soma plant"), no adj "gentle", so the POS stays noun | `soma- \| noun \| \| moon; (here) moon-like, gentle` | 5 |
| per-62-jaya-mangala-attha-gatha.md:215 | `by means of his words of knowledge` | Follows the wrong split gadena "speech" (row 210); DPD agada "medicine; antidote" | `by means of the medicine of knowledge` | 8 |
| per-62-jaya-mangala-attha-gatha.md:236 | `could remember` | The known item 62-17 (D6) fixes the tag to present (sarate); this row is the English cell, whose gloss still uses optative wording (DPD sarati 1.1 "remembers") | `remembers` | 8 |
| per-63-jaya-parittam.md:37 | `may victory and blessing always be for you` | "always" has no Pāḷi word (`hotu te jaya-maṅgalaṃ`) | `may victory and blessing be for you` | 7 |
| per-65-dhamma-sangani-matika.md:40 | `Dhammas having consequence, subject to consequential dhammas` | Second and third items are garbled ("subject to consequential dhammas"); the triad is vipākā / vipāka-dhamma-dhammā / neither. The sense of the first item is for the owner to check: DPD vipāka 2 adj "with result; having consequence" supports the current first item, vipāka 1 masc "result" the reading below | `Dhammas that are results, dhammas productive of results, dhammas neither results nor productive of results.` | 5 |
| per-65-dhamma-sangani-matika.md:96 | `conditioned dhammas abandoned by seeing` | pahātabba-hetukā means "whose roots are to be abandoned" (DPD hetuka "having a cause; with a basis"), not "conditioned … abandoned"; same for the other two items | `dhammas whose roots are to be abandoned by seeing. dhammas whose roots are to be abandoned by development. dhammas whose roots are to be abandoned by neither seeing nor development.` | 6 |
| per-66-vipassana-bhumi-patho.md:18 | `the material form aggregate affected by clinging` | "affected by clinging" (×5) translates upādānakkhandhā (DPD upādāna 2: grasping; clinging); the chant L6 has plain `pañcakkhandhā` / `rūpakkhandho` | drop "affected by clinging" from all five items | 7 |
| per-66-vipassana-bhumi-patho.md:171 | `comes cessation of volitional formations` | Same terms rendered differently from the arising half of this chant (L123/145: formations, mind and body, becoming; here: volitional formations, name-and-form, existence) | at L171–172 use the L123/145 renderings: `volitional formations` → `formations`, `name-and-form` → `mind and body`, `existence` → `becoming` | 5 |
| per-68-adasi-me-adi-gatha.md:51 | `just as relatives persist in that way` | `evaṃ tiṭṭhanti ñātayo` means "yet the relatives keep on so (grieving)"; "just as" reverses the logic | `but the relatives keep on like this` | 5 |
| per-74-the-highest-honour-and-aspirations.md:50 | `may I not have a foolish assembly` | `mā me bāla-samāgamo` means "may I not meet/associate with fools" (DPD bāla 2 masc "fool"; samāgama 2 "association (with)"); bāla- names the people met, not a quality of the assembly | `may I not have association with fools` | 6 |
| pubbakicca-analysis.md:365 | `Thus, of the opportunities of doing the preliminary duties, because of the opportunity of doing the preliminary duties, with no opportunities to do [those] because of [their] natural state` | Garbled: does not render katattā / pariniṭṭhitattā; italic :367 has the sense. | `Thus, because the preliminary duties that had an opportunity of doing have been done, and because the preliminary duties that had no opportunity of doing are completed by [their] natural state` | 7 |
| word-by-word-analysis-of-sbs-anumodana-chants-by-a-thanuttamo.md:111 | `Prosper only fast,` | ungrammatical English for *khippameva samijjhatu* | `Quickly come to pass,` | 6 |
| word-by-word-analysis-of-sbs-anumodana-chants-by-a-thanuttamo.md:773 | `The supreme Dhamma is realized –` | `vijānataṃ` is "of those who understand" (pres. part. gen. pl. of DPD vijānāti, parallel with `pasannānaṃ`); `dhammaṃ` is its object. The passive "is realized" has no basis in the text. DPD has no entry for the participle form. | `Who understand the supreme Dhamma –` | 6 |

### D. English typos and grammar

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| per-01-dedication-of-offerings.md:81 | `**o lord! it is good for us` | Lower-case sentence start | `**O lord! it is good for us` | 7 |
| per-01-dedication-of-offerings.md:83 | `o lord! it is good for us, even though the Blessed One eventually` | Lower-case sentence start | `O lord! it is good for us, even though the Blessed One eventually` | 7 |
| per-03-homage-to-the-buddha.md:23 | `being in such a state such gone or such came` | Run-on list with no separator, and "such came" is ungrammatical | `being in such a state; such gone or such come` | 6 |
| per-03-homage-to-the-buddha.md:43 | `\| deva- \| noun \| \| deity(s), god(s) \|` | Plural of "deity" is "deities" | `deity(ies), god(s)` | 6 |
| per-06-salutation-to-the-triple-gem.md:239 | `the explained teaching which leading out` | The verb is missing. | `the explained teaching which is leading out` | 6 |
| per-08-respect-for-the-dhamma.md:60 | `should be respected. (adj), worthy of esteem.` | A stray POS note `(adj)` and full stops inside the gloss. | `should be respected, worthy of esteem` | 7 |
| per-08-respect-for-the-dhamma.md:88 | `both have not the same result` | Unidiomatic word order. | `do not both have the same result` | 6 |
| per-09-going-to-true-and-false-refuges.md:47 | `arriving to this refuge` | Wrong preposition. Known 09-05 on this line touches only `secure ,`. | `arriving at this refuge` | 6 |
| per-09-going-to-true-and-false-refuges.md:108 | `arriving to this refuge` | Wrong preposition. | `arriving at this refuge` | 6 |
| per-10-the-patimokkha-exhortation.md:58 | `not insulting, nor abusing` | `nor` without a preceding `neither`; breaks the parallel `not …` list | `not insulting, not abusing` | 7 |
| per-11-the-three-characteristics.md:21 | `**all conditioned things are impermanent'` | Lower-case sentence start (the missing opening quote is known item 11-03, policy D8, not this row) | `**All conditioned things are impermanent'` | 6 |
| per-11-the-three-characteristics.md:45 | `**all conditioned things are unsatisfactory'` | Lower-case sentence start (opening quote is known item 11-05, D8) | `**All conditioned things are unsatisfactory'` | 6 |
| per-11-the-three-characteristics.md:58 | `**everything is void of self'` | Lower-case sentence start (opening quote is known item 11-07, D8) | `**Everything is void of self'` | 6 |
| per-11-the-three-characteristics.md:93 | `in Dhamma, \|` | Stray trailing comma in gloss | `in Dhamma \|` | 6 |
| per-14-from-the-elder-parapariya.md:156 | `un-defiled` | Stray hyphen (translation line 163 has `undefiled`) | `undefiled` | 6 |
| per-17-a-single-excellent-night.md:3 | `**A single Excellent Night**` | title case inconsistent | `**A Single Excellent Night**` | 6 |
| per-18-setting-in-motion-the-wheel-of-dhamma.md:3 | `**Setting in Motion The Wheel of Dhamma**` | capital `The` mid-title | `**Setting in Motion the Wheel of Dhamma**` | 5 |
| per-19-anupubba-sikkha.md:187 | `one, realising the danger` | stray comma | `one realising the danger` | 6 |
| per-19-anupubba-sikkha.md:612 | `flies with its wings as its only burden**` | missing punctuation; the sentence continues at line 627 (`so too, …`) | `flies with its wings as its only burden,**` | 6 |
| per-19-anupubba-sikkha.md:627 | `with almsfood to maintain his stomach**` | missing final punctuation; the sentence continues in lower case at line 639 (`and wherever he goes …`), as line 627 itself continues line 612 | `with almsfood to maintain his stomach,**` | 6 |
| per-22-the-noble-eightfold-path.md:43 | `source of unsatisfactory` | Adjective used as a noun | `source of unsatisfactoriness` | 6 |
| per-21-the-seven-factors-of-awakening.md:21 | `for who does that` | Missing antecedent | `for one who does that` | 6 |
| per-22-the-noble-eightfold-path.md:126 | `Here disciple of the noble ones` | Missing article | `Here a disciple of the noble ones` | 6 |
| per-22-the-noble-eightfold-path.md:280 | `monk separating oneself from sensual pleasures` | Missing article; `oneself` does not agree with `monk` | `a monk, separating himself from sensual pleasures` | 6 |
| per-22-the-noble-eightfold-path.md:371 | `as from earlier disappearance satisfaction and dissatisfaction` | Missing `of`; garbled connective (known 22-36 on this line covers only `he attaining and remains`) | `and from the earlier disappearance of satisfaction and dissatisfaction` | 6 |
| per-21-the-seven-factors-of-awakening.md:71 | `**even listening to (them)` | Translation sentence starts lower-case | `**Even listening to (them)` | 6 |
| per-21-the-seven-factors-of-awakening.md:81 | `**what's the reason for that? why is that?**` | Lower-case sentence starts | `**What's the reason for that? Why is that?**` | 6 |
| per-22-the-noble-eightfold-path.md:27 | `**this is the noble eightfold path, as follows` | Lower-case sentence start | `**This is the noble eightfold path, as follows` | 6 |
| per-22-the-noble-eightfold-path.md:197 | `**this monks is called right effort**` | Lower-case sentence start | `**This monks is called right effort**` | 6 |
| per-22-the-noble-eightfold-path.md:201 | `**and what monks is right mindfulness?**` | Lower-case sentence start | `**And what monks is right mindfulness?**` | 6 |
| per-22-the-noble-eightfold-path.md:252 | `**this moks is called right mindfulness**` | Lower-case sentence start (known 22-19 on this line covers only `moks` → `monks`) | `**This moks is called right mindfulness**` (capital only) | 6 |
| per-22-the-noble-eightfold-path.md:264 | `**and what monks is right stability of mind?**` | Lower-case sentence start | `**And what monks is right stability of mind?**` | 6 |
| per-22-the-noble-eightfold-path.md:295 | `**he attaining and remains` | Lower-case sentence start (known 22-23 on this line covers only `attaining` → `attains`) | `**He attaining and remains` (capital only) | 6 |
| per-22-the-noble-eightfold-path.md:375 | `**this monks is called right stability of mind**` | Lower-case sentence start | `**This monks is called right stability of mind**` | 6 |
| per-22-the-noble-eightfold-path.md:379 | `**this is the noble eightfold path**` | Lower-case sentence start | `**This is the noble eightfold path**` | 6 |
| per-24-dependent-origination.md:442 | `non perception, non conception` | missing hyphens (cf. `non-perception` line 456) | `non-perception, non-conception` | 6 |
| per-24-dependent-origination.md:426 | `all action(s) that leads to existence` | verb agreement with optional plural | `all action that leads to existence` | 5 |
| per-27-principles-of-cordiality.md:46 | `that making friendship and respect, and conduce to collaboration` | No finite verb in the first clause | `that create affection and respect, and conduce to collaboration` | 7 |
| per-27-principles-of-cordiality.md:129 | `theory, opinion attitude` | Duplicated "opinion" and missing comma (known 27-09 covers line 138 only) | `theory, attitude` | 8 |
| per-27-principles-of-cordiality.md:137 | `theory opinion, attitude` | Duplicated "opinion" and missing comma in the `diṭṭhiyā` row (known 27-09 covers the `diṭṭhi-` row, line 138, only) | `theory, attitude` | 8 |
| per-27-principles-of-cordiality.md:149 | `that making friendship and respect, and conduce to collaboration` | No finite verb in the first clause | `that create affection and respect, and conduce to collaboration` | 7 |
| per-28-principles-of-non-decline.md:202 | `\| dhammā \| noun \| masc.nom.pl \| principles, law \|` | plural form glossed `law`; l. 16 has `principles, laws` | `principles, laws` | 6 |
| per-28-principles-of-non-decline.md:216 | `\| dhammesu \| noun \| masc.loc.pl \| in principles, law \|` | plural glossed `law` | `in principles, laws` | 6 |
| per-31-the-four-requisites.md:71 | `thus (should think) :` | space before colon (known 31-11 fixes other typos on this line, not this one) | `thus (should think):` | 6 |
| per-36-ten-subjects-for-frequent-recollection-by-one-who-has-gone-forth.md:144 | `Is there (any) superior human states` | Verb number with plural subject; moot if the H row at :128 (abl.sg reading) is accepted | `Are there (any) superior human states` | 6 |
| per-40-anatta-lakkhana-sutta.md:289 | `past; gone by. (m.), the past` | Stray dictionary residue `. (m.),` | `past; gone by; the past` | 6 |
| per-44-bhojana-dananumodana.md:27 | `Longevity, strength, ease, beauty and intelligence as fifth.**` | Mid-sentence capital after `five (things)` with no colon | `five (things): longevity, strength, ease, beauty and intelligence as fifth.**` | 6 |
| per-45-culla-mangala-cakka-vala.md:80 | `**increasing of longevity` | A new sentence (line 63 ends with a full stop) starts lower-case | `**Increasing of longevity` | 6 |
| per-53-mangala-sutta.md:274 | `\| shake, tremble, waver \|` | 3rd sg verb glossed as bare infinitive (cf. `viharati` `stays`) | `\| shakes, trembles, wavers \|` | 6 |
| per-53-mangala-sutta.md:126 | `directing oneself rightly**` | translation lacks final full stop | `directing oneself rightly.**` | 6 |
| per-53-mangala-sutta.md:184 | `blameless actions**` | translation lacks final full stop | `blameless actions.**` | 6 |
| per-53-mangala-sutta.md:239 | `discussing the Teaching**` | translation lacks final full stop | `discussing the Teaching.**` | 6 |
| per-53-mangala-sutta.md:261 | `realization of nibbāna**` | translation lacks final full stop | `realization of nibbāna.**` | 6 |
| per-54-ratana-sutta.md:24 | `or in the sky**` | translation lacks final full stop | `or in the sky.**` | 6 |
| per-54-ratana-sutta.md:39 | `(this) speech**` | translation lacks final full stop (in this file only 113, 215, 294 have one) | `(this) speech.**` | 6 |
| per-54-ratana-sutta.md:56 | `generation**` | translation lacks final full stop | `generation.**` | 6 |
| per-54-ratana-sutta.md:74 | `protect theṃ**` | translation lacks final full stop (the known A1 item at :74 fixes `theṃ` only) | `protect theṃ.**` | 6 |
| per-54-ratana-sutta.md:97 | `equal to the Thus-Gone One**` | translation lacks final full stop | `equal to the Thus-Gone One.**` | 6 |
| per-54-ratana-sutta.md:136 | `equal to that Dhamma**` | translation lacks final full stop | `equal to that Dhamma.**` | 6 |
| per-54-ratana-sutta.md:163, 189, 241, 267, 311, 339, 365, 380, 408, 423 | `can be found**`…`rich in result**`…`the noble truths**`…`eighth existence**`…`great crimes**`…`seen the way**`…`leading to Nibbāna**`…`excellent Doctrine**`…`as this lamp**`…`may there be well-being**` | translation lines lack final full stop (one excerpt per line, in line order) | add `.` before the closing `**` on each listed line | 6 |
| per-54-ratana-sutta.md:39 | `carefully listen intently (this) speech` | ungrammatical; `listen` needs `to` | `listen carefully to (this) speech` | 7 |
| per-54-ratana-sutta.md:56 | `the human's generation` | wrong possessive | `the human generation` | 6 |
| per-65-dhamma-sangani-matika.md:51 | `Dhammas clung and can be grasped to` | Ungrammatical throughout the line | `Dhammas clung to and able to be grasped, dhammas not clung to but able to be grasped, dhammas neither clung to nor able to be grasped` | 6 |
| per-66-vipassana-bhumi-patho.md:80 | `intellect understanding` | Missing separator between glosses | `intellect, understanding` | 6 |
| per-66-vipassana-bhumi-patho.md:117 | `six (internal sense) bases six sense organs` | Missing separator between glosses | `six (internal sense) bases, six sense organs` | 6 |
| per-66-vipassana-bhumi-patho.md:167 | `from complete fading away and ending from remainderless dispassion and cessation` | Two glosses run together without separator (known row 66-09 touches only the POS cell of this row) | `from complete fading away and ending; from remainderless dispassion and cessation` | 6 |
| per-67-patthana-matika-patho.md:11 | `prerequisite requirement` | Missing separator between glosses | `prerequisite, requirement` | 6 |
| per-67-patthana-matika-patho.md:16 | `equal in age coexistent` | Missing separator between glosses | `equal in age, coexistent` | 6 |
| per-67-patthana-matika-patho.md:19 | `assurance certainty` | Missing separator between glosses | `assurance, certainty` | 6 |
| per-68-adasi-me-adi-gatha.md:35 | `weeping, crying lamentation` | Missing separator between glosses | `weeping, crying, lamentation` | 6 |
| per-68-adasi-me-adi-gatha.md:69 | `benefits immediately**` | Prose sentence without final full stop (all other translations end with one); known row 68-10 fixes only `it is benefits` on this line | `benefits immediately.**` | 6 |
| per-69-pamsu-kula.md:13 | `constructions fabrications` | Missing separator between glosses | `constructions, fabrications` | 6 |
| per-69-pamsu-kula.md:92 | `Indeed soon, this body, will lie on the ground cast off` | Comma between subject and verb | `Indeed, soon this body will lie on the ground, cast off` | 6 |
| word-by-word-analysis-of-sbs-anumodana-chants-by-a-thanuttamo.md:315 | `Lifespans that are hundred years` | missing article, awkward | `Lifespans of a hundred years` | 7 |

### E. Markdown defects that affect rendering

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| per-06-salutation-to-the-triple-gem.md:180 | `**by venerating thus this perfect Triple Gem, which should be strongly venerated` | The bold translation runs over three hard-wrapped source lines (180–182), with the `(or)` line inside it. The opening `**` is on line 180 and the closing `**` on line 182 (mech check ODD `**`). Line 151 writes an `(or)` translation on one line. | `**by venerating thus this perfect Triple Gem, which should be strongly venerated (or) this Triple Gem, the only thing that should be highly worshiped**` (one line, replacing 180–182) | 7 |
| per-06-salutation-to-the-triple-gem.md:167 | `\| icc'evam-ekant-abhipūjaneyyakaṃ \| \| \| \|` | The first chant line of this verse appears only as a table with no word rows (165–167). Its words are glossed after the bolded second chant line 169, so the order chant line, table, translation breaks here. (Known 06-13 covers only the bold on line 169.) | Replace the table at 165–167 with the plain chant line `icc'evam-ekant-abhipūjaneyyakaṃ` | 7 |
| per-06-salutation-to-the-triple-gem.md:186 | `\| abhisaṅkhataṃ \| pp \|` | This word belongs to chant line 169 (`vandayatābhisaṅkhataṃ`) but sits in its own table after the translation (180–182), cut off from its line and from `vandayatā` (178). (Known 06-18 covers only the Grammar cell of this row.) | Move this row into the table at 171–178, after `vandayatā`, and delete the table at 184–186 | 7 |
| per-06-salutation-to-the-triple-gem.md:36 | `\| yo'ccanta-suddhabbara-ñāṇa-locano \| \| \| \|` | The chant line is missing as plain text before its table. Every other verse line has one (23, 46, 57). | Add the plain chant line `yo'ccanta-suddhabbara-ñāṇa-locano` before the table at line 34; keep the compound row | 6 |
| per-19-anupubba-sikkha.md:951 | `**Cultivating attention in eating, drinking, chewing and tasting.` | trailing space (mech check); a single space makes no line break, so the bold lines 951–953 run together | delete the trailing space (line breaks, if wanted, via build hook) | 6 |
| per-19-anupubba-sikkha.md:952 | `Cultivating attention in urinating and defecating.` | trailing space (mech check); no line break rendered | delete the trailing space (line breaks, if wanted, via build hook) | 6 |
| per-19-anupubba-sikkha.md:1245 | `There is nothing further than this existence.'` | trailing space (mech check); lines 1245–1246 render as one line | delete the trailing space (line breaks, if wanted, via build hook) | 6 |
| per-24-dependent-origination.md:432, 433 | `saññābhavo, asaññābhavo,` | chant line hard-wrapped across two lines, with a trailing space after `asaññābhavo,` (mech check) | join 432–433 into one line: `… asaññābhavo, nevasaññānāsaññābhavo; …` | 6 |
| per-38-recollection-of-impermanence.md:128 | `\| uppāda-vaya-dhammino \| \| \| \|` | The chant line is missing before this table; the phrase sits as an empty first table row | Move `uppāda-vaya-dhammino` out of the table as the chant line before line 126 (after line 124) | 7 |
| per-39-dhammacakkappavattana-sutta.md:89 | `**\>mahārājā + ikā**` | Sub-row of the cātummahārājikā table, cut off by a blank line and rendered as a bold paragraph | Make it a table row after line 87: `\| \>mahārājā + ikā \| \| \| \|` | 6 |
| per-40-anatta-lakkhana-sutta.md:213 | `**Monks, what do you think: 'Is feeling permanent or impermanent?'` | Bold spans a hard line break (trailing spaces) into line 214 | close bold at end of 213 (`…impermanent?'**`) and reopen at start of 214 (`**Impermanent`) | 5 |
| per-40-anatta-lakkhana-sutta.md:224 | `**'Is what is impermanent, unsatisfactory and subject to change` | Bold spans a hard line break into line 225 | close bold at end of 224 and reopen at start of 225 | 5 |
| per-40-anatta-lakkhana-sutta.md:230 | `**Monks, what do you think: 'Is perception permanent or impermanent?'` | Bold spans a hard line break into line 231 | close bold at end of 230 and reopen at start of 231 | 5 |
| per-40-anatta-lakkhana-sutta.md:241 | `**'Is what is impermanent, unsatisfactory and subject to change` | Bold spans a hard line break into line 242 | close bold at end of 241 and reopen at start of 242 | 5 |
| per-40-anatta-lakkhana-sutta.md:247 | `**Monks, what do you think: 'Are volitional formations permanent or impermanent?'` | Bold spans a hard line break into line 248 | close bold at end of 247 and reopen at start of 248 | 5 |
| per-40-anatta-lakkhana-sutta.md:258, 264, 276, 385 | `**` | Same bold-across-line-break pattern (remaining lines; pairs 258–259, 264–265, 276–277, 385–386) | close bold at end of each first line and reopen on the next | 5 |
| per-41-aditta-pariyaya-sutta.md:243 | `**He knows clearly: 'Birth is exhausted.` | Bold spans a hard line break into line 244 | close bold at end of 243 and reopen at start of 244 | 5 |
| per-55-karaniya-metta-sutta.md:9 | `\| karaṇīyam-attha-kusalena \| \| \| \|` | The first chant line is put in a one-row table (with its own header at lines 7–8) instead of standing as a chant line like lines 13–14 | Replace lines 7–9 with the plain chant line `karaṇīyam-attha-kusalena` | 7 |
| per-64-bhavatu-sabba-mangalam.md:10 | `sabba-buddh-ānubhāvena,` | The third chant line is rendered as a table row under a Pāli/POS/Grammar/English header (lines 8–10) | Replace lines 8–10 with the plain chant line `sabba-buddh'ānubhāvena,` — Done 2026-11-26 in per-64: chant line taken out of the table; left: `sabba-buddh-ānubhāvena,` → `sabba-buddh'ānubhāvena,` (chant notation change) | 8 |
| per-64-bhavatu-sabba-mangalam.md:30 | `**may every blessing come to be` | Trailing space (mech check); the two verse lines 30–31 run together on render with no comma between | `**may every blessing come to be, may all deities protect (you),**` (one line, no trailing space) | 6 |
| per-72-sharing-of-merits-with-the-departed.md:10 | `idaṃ me ñātinaṃ hotu sukhitā hontu ñātayo` | L10–12 are three verse lines with single newlines; Markdown renders them as one run-on line | separate the three lines (blank line or build-hook line break) | 6 |

### F. Convention drift

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| per-01-dedication-of-offerings.md:45 | `\| taṃ- \| pron \| masc.acc.sg \| that \|` | Chant line 41 has `tam'mayaṃ`; per-03:109, per-04:48, per-05:95 write the sandhi member `tam-` | `tam-` | 6 |
| per-01-dedication-of-offerings.md:61 | `\| yath'ārahaṃ \| ind \| adv \|` | Table spelling differs from chant line 55 `yathārahaṃ` (changing the chant line instead would be an owner decision) | `yathārahaṃ` | 6 |
| per-03-homage-to-the-buddha.md:67 | `\| sassamaṇabrāhmaṇiṃ \|` | Table drops the hyphen of chant line 63 `sassamaṇa-brāhmaṇiṃ`; rows 84–86 keep chant hyphens | `sassamaṇa-brāhmaṇiṃ` | 6 |
| per-03-homage-to-the-buddha.md:69 | `\| sadevamanussaṃ \|` | Table drops the hyphen of chant line 63 `sadeva-manussaṃ` | `sadeva-manussaṃ` | 6 |
| per-05-homage-to-the-sangha.md:64 | `**that is - four pairs of people` | Hyphen used as a dash | `**that is – four pairs of people` | 6 |
| per-06-salutation-to-the-triple-gem.md:40 | `vara\>bara` | This compound member has no trailing hyphen; the other members (`suddha-`, `ñāṇa-`) have one. | `vara\>bara-` | 6 |
| per-12-the-burdens.md:16 | `\| bhāra-hāro \| noun \|` | Row hyphenates a word the chant line 8 writes solid (`bhārahāro`; DPD headword bhārahāra) | `\| bhārahāro \| noun \|` | 7 |
| per-14-from-the-elder-parapariya.md:37 | `cool; cold. \|` | Stray full stop at end of gloss | `cool; cold \|` | 6 |
| per-14-from-the-elder-parapariya.md:121 | `in caves; caverns. \|` | Stray full stop at end of gloss | `in caves; caverns \|` | 6 |
| per-14-from-the-elder-parapariya.md:196 | `as; like; just as. \|` | Stray full stop at end of gloss | `as; like; just as \|` | 6 |
| per-15-on-protection.md:116 | `\| mahapphalan-ti \|` | Row uses hyphen where chant line 100 has `mahapphalan'ti` | `\| mahapphalan'ti \|` | 6 |
| per-17-a-single-excellent-night.md:37 | `any state which is presently arisen. (or)` | line ends with a trailing space after `(or)` (mech check) | delete the trailing space after `(or)` | 6 |
| per-18-setting-in-motion-the-wheel-of-dhamma.md:83 | `**And what bhikkhus is that middle way of practice?**` | `bhikkhave` rendered `bhikkhus` here, `Monks` everywhere else in the file | `**And what, monks, is that middle way of practice?**` | 6 |
| per-19-anupubba-sikkha.md:161 | `\| tathāgato \| noun \| masc.nom.sg \| the Tathagata \|` | diacritic missing (`Tathāgata`); line 33 uses "Such Become" | `the Tathāgata` | 7 |
| per-19-anupubba-sikkha.md:168 | `**The Tathagata, having taken on` | diacritic missing | `**The Tathāgata, having taken on` | 7 |
| per-19-anupubba-sikkha.md:151 | `\| anupubba-kiriyā \| noun \| fem.nom.sg \| gradual action \|` | same word glossed `gradual activity` at line 137 (DPD anupubbakiriyā "step-by-step activity") | `gradual activity` | 6 |
| per-19-anupubba-sikkha.md:659 | `tam'enaṃ tathāgato uttariṃ vineti:` | same phrase written `tamenaṃ` at 766, 819, 902, 955 | `tamenaṃ tathāgato uttariṃ vineti:` | 5 |
| per-19-anupubba-sikkha.md:650 | `ajjhattaṃ \| ind \| \|` | Grammar empty here, `adv` at line 1045 (DPD ajjhattaṃ: ind, adv; also covered by policy BP1) | `ajjhattaṃ \| ind \| adv \|` | 7 |
| per-22-the-noble-eightfold-path.md:37 | `katamā ca \| pron \| fem.nom.sg` | Two words in one row with one tag; elsewhere `katamo` and `ca` get separate rows (lines 258–259) | split into `katamā \| pron \| fem.nom.sg \| what?` and `ca \| ind \| \| and` | 6 |
| per-22-the-noble-eightfold-path.md:154 | `pahānāya chandaṃ janeti vāyamati` | Chant line hard-wrapped onto line 155; all other chant lines are single lines | join lines 154–155 with a space | 6 |
| per-22-the-noble-eightfold-path.md:178 | `ṭhitiyā asammosāya bhiyyobhāvāya vepullāya` | Chant line hard-wrapped onto line 179 | join lines 178–179 with a space | 6 |
| per-23-mindfulness-of-breathing.md:8, 290 | `bahulī-katā mahapphalā hoti mahā-nisaṃsā` … `bahulīkatā mahapphalā hoti mahānisaṃsā` | The same chant phrase is hyphenated at line 8 (and 21, 34, 48, 57) but unhyphenated at line 290; changing it alters a Pāḷi chant line | owner decision; simplest: line 290 → `bahulī-katā mahapphalā hoti mahā-nisaṃsā` | 5 |
| per-24-dependent-origination.md:111 | `abhisaṅkhāro, \| noun` | chant punctuation carried into the Pāḷi cell (most rows have none; may be corpus-wide) | `abhisaṅkhāro \| noun` | 6 |
| per-24-dependent-origination.md:113 | `abhisaṅkhāro; \| noun` | chant punctuation carried into the Pāḷi cell | `abhisaṅkhāro \| noun` | 6 |
| per-24-dependent-origination.md:131 | `rūpāvacarā; \| adj` | chant punctuation carried into the Pāḷi cell | `rūpāvacarā \| adj` | 6 |
| per-24-dependent-origination.md:194 | `cakkhuviññāṇaṃ, \| noun` | chant punctuation carried into the Pāḷi cell | `cakkhuviññāṇaṃ \| noun` | 6 |
| per-24-dependent-origination.md:583 | `samannāgatassa, \| adj` | chant punctuation carried into the Pāḷi cell | `samannāgatassa \| adj` | 6 |
| per-24-dependent-origination.md:196 | `ghānaviññāṇaṃ, \| noun` | chant punctuation carried into the Pāḷi cell | `ghānaviññāṇaṃ \| noun` | 6 |
| per-24-dependent-origination.md:197 | `jivhāviññāṇaṃ, \| noun` | chant punctuation carried into the Pāḷi cell | `jivhāviññāṇaṃ \| noun` | 6 |
| per-24-dependent-origination.md:199 | `manoviññāṇaṃ. \| noun` | chant punctuation carried into the Pāḷi cell | `manoviññāṇaṃ \| noun` | 6 |
| per-24-dependent-origination.md:279 | `cakkhāyatanaṃ, \| noun` | chant punctuation carried into the Pāḷi cell | `cakkhāyatanaṃ \| noun` | 6 |
| per-24-dependent-origination.md:280 | `sotāyatanaṃ, \| noun` | chant punctuation carried into the Pāḷi cell | `sotāyatanaṃ \| noun` | 6 |
| per-24-dependent-origination.md:300, 404, 406, 524, 588, 589, 593, 616, 617, 618, 619, 620, 621, 642, 646, 670, 674 | `cakkhusamphasso, \| noun`; `abhisaṅkhāro, \| noun`; `abhisaṅkhāro; \| noun`; `paripāko; \| noun`; `socanā, \| noun`; `socitattaṃ; \| noun`; `parijjhāyanā, \| noun`; `paridevitattaṃ; \| noun`; `vācā, \| noun`; `palāpo, \| noun`; `vippalāpo; \| noun`; `lālappo, \| noun`; `lālappanā, \| noun`; `dukkhaṃ; \| noun`; `vedayitaṃ; \| noun`; `dukkhaṃ; \| noun`; `vedayitaṃ; \| noun` | same: trailing `,` `;` `.` in the Pāḷi cell (remaining lines, in the order cited; 406 even has `;` where chant line 397 has `.`) | drop the trailing punctuation from each Pāḷi cell (e.g. `cakkhusamphasso \| noun`) | 6 |
| per-24-dependent-origination.md:321 | `cakkhu-samphassa-jā` | hyphenated, unlike chant line 317 and sibling rows 322–326 | `cakkhusamphassajā` | 7 |
| per-24-dependent-origination.md:484 | `satta-nikāye` | hyphenated, unlike chant line 474 `sattanikāye` | `sattanikāye` | 7 |
| per-25-the-dhamma-in-brief.md:81 | `sarāgāya;` | Chant punctuation copied into the Pāḷi cell; other cells are bare | `sarāgāya` | 6 |
| per-25-the-dhamma-in-brief.md:92 | `saṃyogāya;` | Chant punctuation copied into the Pāḷi cell | `saṃyogāya` | 6 |
| per-25-the-dhamma-in-brief.md:103 | `ācayāya;` | Chant punctuation copied into the Pāḷi cell | `ācayāya` | 6 |
| per-25-the-dhamma-in-brief.md:114 | `mahicchatāya;` | Chant punctuation copied into the Pāḷi cell | `mahicchatāya` | 6 |
| per-25-the-dhamma-in-brief.md:125 | `asantuṭṭhiyā;` | Chant punctuation copied into the Pāḷi cell | `asantuṭṭhiyā` | 6 |
| per-25-the-dhamma-in-brief.md:136 | `saṅgaṇikāya;` | Chant punctuation copied into the Pāḷi cell | `saṅgaṇikāya` | 6 |
| per-25-the-dhamma-in-brief.md:147 | `kosajjāya;` | Chant punctuation copied into the Pāḷi cell | `kosajjāya` | 6 |
| per-25-the-dhamma-in-brief.md:167 | `ekaṃsena,` | Chant punctuation copied into the Pāḷi cell | `ekaṃsena` | 6 |
| per-25-the-dhamma-in-brief.md:171 | `dhammo,` | Chant punctuation copied into the Pāḷi cell | `dhammo` | 6 |
| per-26-the-four-great-references.md:12 | `mah'āpadesā` | Chant spelling differs from line 224 `mahāpadesā` | `mahāpadesā` | 5 |
| per-26-the-four-great-references.md:44 | `has been learned - this is` | Hyphen used as a dash (known 26-01 on this line is only `a monks`) | `has been learned – this is` | 7 |
| per-26-the-four-great-references.md:60 | `sammukhā \| ind \| \| face to face (with)` | Lines 29 and 35 give Grammar `(+gen)` for the same word | Grammar `(+gen)` | 6 |
| per-26-the-four-great-references.md:62 | `sammukhā \| ind \| \| face to face (with)` | Lines 29 and 35 give Grammar `(+gen)` | Grammar `(+gen)` | 6 |
| per-26-the-four-great-references.md:86 | `sammukhā \| ind \| \| face to face (with)` | Lines 29 and 35 give Grammar `(+gen)` | Grammar `(+gen)` | 6 |
| per-26-the-four-great-references.md:88 | `sammukhā \| ind \| \| face to face (with)` | Lines 29 and 35 give Grammar `(+gen)` | Grammar `(+gen)` | 6 |
| per-26-the-four-great-references.md:108 | `neva \| ind \| \| neither` | Pāḷi cell differs from chant line 101 `n'eva` | `n'eva` | 5 |
| per-26-the-four-great-references.md:224 | `mahāpadesā ti` | Detached `ti`; elsewhere the quotative is `'ti` (line 97) | `mahāpadesā'ti` | 6 |
| per-26-the-four-great-references.md:38 | `dhammo,` | Chant punctuation copied into the Pāḷi cell | `dhammo` | 6 |
| per-26-the-four-great-references.md:56 | `sapāmokkho.` | Chant punctuation copied into the Pāḷi cell | `sapāmokkho` | 6 |
| per-26-the-four-great-references.md:167 | `sammāsambuddhassa;` | Chant punctuation copied into the Pāḷi cell | `sammāsambuddhassa` | 6 |
| per-26-the-four-great-references.md:197 | `sammāsambuddhassa;` | Chant punctuation copied into the Pāḷi cell | `sammāsambuddhassa` | 6 |
| per-32-the-repulsiveness-of-food.md:39 | `a'jigucchanīyo` | Apostrophe inside the word; chant line 31 has `ajigucchanīyo` (DPD ajigucchanīya) | `ajigucchanīyo` | 7 |
| per-33-universal-well-being.md:100 | `good or bad – of that` | En dash and hyphen mixed in one sentence (`- good or bad –`); per-35:84 uses `-` both times | `good or bad - of that` | 7 |
| per-34-the-divine-abidings.md:73 | `pharitvā viharati …` | `…` here; parallel lines 65 and 81 use `...` | `pharitvā viharati ...` | 6 |
| per-36-ten-subjects-for-frequent-recollection-by-one-who-has-gone-forth.md:86 | `vinābhāvo' ti` | Space after the elision apostrophe; line 24 writes `'ti` | `vinābhāvo'ti` | 6 |
| per-36-ten-subjects-for-frequent-recollection-by-one-who-has-gone-forth.md:146 | `paccavekkhitabbā' ti` | Space after the elision apostrophe; line 24 writes `'ti` | `paccavekkhitabbā'ti` | 6 |
| per-39-dhammacakkappavattana-sutta.md:9 | `**[SN 56.11]**` | Reference bolded; other chants write it plain (`[AN 7.49]`, `[DN 13.8]`) | `[SN 56.11]` | 6 |
| per-39-dhammacakkappavattana-sutta.md:45 | `idamavoca \| verb` | Row drops the apostrophe of chant line 41 `idam'avoca` | `idam'avoca` | 6 |
| per-40-anatta-lakkhana-sutta.md:113 | `saṅkhārā ca hidaṃ` | Lines 45, 87, 100 write `h'idaṃ` | `saṅkhārā ca h'idaṃ` | 6 |
| per-40-anatta-lakkhana-sutta.md:130 | `viññāṇañ'ca hidaṃ` | Lines 45, 87, 100 write `h'idaṃ` | `viññāṇañ'ca h'idaṃ` | 6 |
| per-41-aditta-pariyaya-sutta.md:89 | `tam pi ādittaṃ` | Same word is `tampi` (43) and `tam'pi` (table 63) | `tam'pi ādittaṃ` | 6 |
| per-41-aditta-pariyaya-sutta.md:104 | `tam pi ādittaṃ` | Spelling drift (see 43, 63) | `tam'pi ādittaṃ` | 6 |
| per-41-aditta-pariyaya-sutta.md:119 | `tam pi ādittaṃ` | Spelling drift (see 43, 63) | `tam'pi ādittaṃ` | 6 |
| per-41-aditta-pariyaya-sutta.md:134 | `tam pi ādittaṃ` | Spelling drift (see 43, 63) | `tam'pi ādittaṃ` | 6 |
| per-41-aditta-pariyaya-sutta.md:149 | `tam pi ādittaṃ` | Spelling drift (see 43, 63) | `tam'pi ādittaṃ` | 6 |
| per-41-aditta-pariyaya-sutta.md:193 | `saddesu pi nibbindati, sotaviññāṇe pi nibbindati` | Detached `pi`; line 164 writes `rūpesu'pi`, `cakkhuviññāṇe'pi` | `saddesu'pi nibbindati, sotaviññāṇe'pi nibbindati` | 6 |
| per-41-aditta-pariyaya-sutta.md:197 | `gandhesu pi nibbindati, ghānaviññāṇe pi nibbindati` | Detached `pi` (cf. 164) | `gandhesu'pi nibbindati, ghānaviññāṇe'pi nibbindati` | 6 |
| per-41-aditta-pariyaya-sutta.md:201 | `jivhāya pi nibbindati, rasesu pi nibbindati, jivhāviññāṇe pi nibbindati` | Detached `pi` (cf. 164) | `jivhāya'pi nibbindati, rasesu'pi nibbindati, jivhāviññāṇe'pi nibbindati` | 6 |
| per-41-aditta-pariyaya-sutta.md:205 | `phoṭṭhabbesu pi nibbindati, kāyaviññāṇe pi nibbindati` | Detached `pi` (cf. 164) | `phoṭṭhabbesu'pi nibbindati, kāyaviññāṇe'pi nibbindati` | 6 |
| per-41-aditta-pariyaya-sutta.md:209 | `dhammesu pi nibbindati, manoviññāṇe pi nibbindati, manosamphasse pi nibbindati` | Detached `pi` (cf. 164) | `dhammesu'pi nibbindati, manoviññāṇe'pi nibbindati, manosamphasse'pi nibbindati` | 6 |
| per-42-yatha-vari-vaha.md:152 | `\| ānubhāvena, \|` | Comma in the word cell, not in the Pāḷi line 140 | `\| ānubhāvena \|` | 6 |
| per-44-bhojana-dananumodana.md:22 | `\| vaṇṇaṃ, \|` | Chant punctuation copied into the Pāli cell | `\| vaṇṇaṃ \|` | 7 |
| per-44-bhojana-dananumodana.md:39 | `\| paṭibhānado. \|` | Chant punctuation copied into the Pāli cell | `\| paṭibhānado \|` | 7 |
| per-44-bhojana-dananumodana.md:51 | `\| paṭibhānakaṃ. \|` | Chant punctuation copied into the Pāli cell | `\| paṭibhānakaṃ \|` | 7 |
| per-44-bhojana-dananumodana.md:23 | `\| paṭibhānaṃ ca \|` | Pāli cell does not match the chant spelling `paṭibhānañ'ca` (line 7); line 50 keeps the chant form `sukhañ'ca` | `\| paṭibhānañ'ca \|` | 6 |
| per-44-bhojana-dananumodana.md:63 | `Having given longevity, strength, beauty, happiness and understanding` | The only translation line in this slice that is not bold | `**Having given longevity, … wherever he is reborn.**` | 6 |
| per-58-yan-kinci-ratanam-loke.md:5 | `yaṅ'kiñci ratanaṃ loke` | Apostrophe here; the same chant lines 28 and 32 write `yaṅ kiñci` | `yaṅ kiñci ratanaṃ loke` | 7 |
| per-60-abhaya-parittam.md:27 | `yo cāmanāpo` | Same chant line has `yo c'āmanāpo` on line 5 and in table row 14; elision mark dropped here | `yo c'āmanāpo` | 7 |
| per-60-abhaya-parittam.md:31 | `yo cāmanāpo` | Same as line 27 (line 5 and row 14 have `c'āmanāpo`) | `yo c'āmanāpo` | 7 |
| per-62-jaya-mangala-attha-gatha.md:89 | `mālavantaṃ. iddhī'bhisaṅkhata-mano` | Full stop inside the verse; the other stanzas put a comma before the `… jitavā mun'indo` line | `mālavantaṃ, iddhī'bhisaṅkhata-mano` | 6 |
| per-62-jaya-mangala-attha-gatha.md:236 | `sarate-m'` | Chant line 221 has `sarate'm'atandī`; hyphen marks a compound member, which this is not (the known item 62-17 covers only the tag) | `sarate'm'` | 6 |
| per-68-adasi-me-adi-gatha.md:25 | `**He gave to me, he made for me` | Hard-wrapped translation (trailing space, continues on L26) | join L25 and L26 into one line | 6 |
| per-72-sharing-of-merits-with-the-departed.md:26 | `**may this (merit) be for my relatives, happy may the relatives be.` | Hard-wrapped translation (trailing space); renders run-on with L27 | join L26 and L27 (or separate lines via build hook) | 6 |
| per-66-vipassana-bhumi-patho.md:40 | `the form base` | Hyphen drift within the sentence: `eye-base`, `ear-base`, `sound-base` … but `form base`, `mind-object base` | `the form-base` … `the mind-object-base` | 6 |
| per-66-vipassana-bhumi-patho.md:160 | `nāma-rūpa-nirodho, … saḷ-āyatana-nirodho` | Compound spelling drift within the chant: arising half has `nāmarūpa`, `saḷāyatana`, `jarāmaraṇaṃ`, `dukkhadomanass'`; cessation half (L160–161) hyphenates them | `nāmarūpa-nirodho`, `saḷāyatana-nirodho` (and `jarāmaraṇaṃ`, `dukkhadomanass'` at L161) | 6 |
| pubbakicca-analysis.md:37 | `\| \#uposatha \| noun \| - \|` | Grammar `-` on a compound member; elsewhere the file has bare gender (`masc.` :274, :295; `masc` :277) or empty — a third form under either A5.7 or B11.3. | `\| \#uposatha \| noun \| masc \|` (A5.7 form; ∅ if B11.3 is chosen) | 7 |
| pubbakicca-analysis.md:109 | `“...and”` | `...` where the file also uses `…` (:13 `may…give`). | `“…and”` | 6 |
| pubbakicca-analysis.md:180 | `“... remaining”` | `...` vs `…`. | `“… remaining”` | 6 |
| pubbakicca-analysis.md:281 | `“...this many”` | `...` vs `…`. | `“…this many”` | 6 |

### G. Links

None.

### H. Data to re-verify (forms, references, counts)

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| per-03-homage-to-the-buddha.md:77 | `pariyosāṇa-kalyāṇaṃ` | Chant line has retroflex `ṇ`; DPD headword is pariyosāna (dental `n`), as is table row 86. Changing a Pāḷi chant line is an owner decision (data-preservation rule, like known B-Q1/B-Q2) | owner decision: change chant line to `pariyosāna-kalyāṇaṃ` (DPD pariyosāna 1) | 7 |
| per-08-respect-for-the-dhamma.md:67 | `[TH 8.195] dhammika-theragāthā` | The Dhammikattheragāthā (`na hi dhammo adhammo ca…`, `dhammo have rakkhati…`) is, from memory, Th 4.10 (Thag 303–306); `8.195` does not fit. Not checked against SuttaCentral. | Verify on SuttaCentral; probably `[Th 4.10]` | 6 |
| per-11-the-three-characteristics.md:13 | `\| sabbe \| adj \| masc.nom.pl \|` | DPD: sabba pos `pron` (grammar "pron, adj"); the corpus tags sabba `adj` (e.g. per-10:13 `sabba-`), so this is a corpus-wide POS choice for the owner (near D4), not a single-row fix | Owner decision: if DPD `pron` is adopted for sabba, `\| sabbe \| pron \| masc.nom.pl \|` | 7 |
| per-11-the-three-characteristics.md:41 | `\| sabbe \| adj \| masc.nom.pl \|` | Same as line 13 (DPD sabba `pron`; corpus-wide POS choice, near D4) | Owner decision: if DPD `pron` is adopted for sabba, `\| sabbe \| pron \| masc.nom.pl \|` | 7 |
| per-11-the-three-characteristics.md:54 | `\| sabbe \| adj \| masc.nom.pl \|` | Same as line 13 (DPD sabba `pron`; corpus-wide POS choice, near D4) | Owner decision: if DPD `pron` is adopted for sabba, `\| sabbe \| pron \| masc.nom.pl \|` | 7 |
| per-13-from-the-elder-ratthapala.md:230 | `pabbajito'mhi raja` | Chant line: the vocative is `rāja` elsewhere (chant line 205, rows 224, 250); a Pāḷi chant-text change is an owner decision (data-preservation rule); DPD silent (no `rājan` headword in saved output) | Owner decision: `pabbajito'mhi rāja` | 7 |
| per-14-from-the-elder-parapariya.md:22 | `\| iriyaṃ \| noun \| fem.acc.sg \|` | Subject of `āsi`, so cannot be acc; DPD has only iriyā fem (no `iriya` headword), so the gender is right and the `nt` alternative is ruled out, but `iriyaṃ` is not a regular fem nom form | Owner/verify: `fem.nom.sg` (metrical `-ṃ` for `iriyā`, per DPD fem) or keep `fem.acc.sg` with a note | 6 |
| per-16-miscellaneous-verses.md:169 | `rajo \| adj \| masc.nom.sg \| one with impurity, defiled` | `pamād'ānupatito rajo`: `rajo` is the same word as line 165 ("dust/defilement follows heedlessness"); DPD has only `raja` adj = "dusty; dirty; with dirt" (from `rajas`), not "one with impurity", and no entry for the form `rajo`; translation line 176 is built on the adj reading | owner decision / DPD lookup `rajas`: likely `rajo \| noun \| masc.nom.sg \| (mental) impurity, defilement, lit: dust` (as line 165) and line 176 retranslated | 5 |
| per-16-miscellaneous-verses.md:65 | `Snp 66 [v 949]` | Snp 66 is Jatukaṇṇimāṇavapucchā (verse 1099); v 949 is in Attadaṇḍasutta (Snp 53); the verse occurs in both, but the two numbers point to different suttas | verify; `Snp 66 [v 1099]` or `Snp 53 [v 949]` | 5 |
| per-16-miscellaneous-verses.md:88, 108, 129, 158 | `Snp 22 [v` | Uṭṭhānasutta (Snp 22) is believed to be vv 331–334 (Rāhulasutta starts at 335); labels 333–336 look shifted by 2 | verify; if confirmed, 333→331, 334→332, 335→333, 336→334 | 5 |
| per-17-a-single-excellent-night.md:16 | `yad \| pron \| nt.nom.sg \| whichever, whatever, that which (object)` | Grammar says nominative (subject of `pahīnaṃ`) but gloss says "(object)"; DPD `yad` is only nt acc sg, "which (object)", so DPD backs the gloss against the tag, while the syntax backs the tag | owner decision: keep `nt.nom.sg` and drop `(object)` from the gloss, or follow DPD `yad` and set Grammar `nt.acc.sg` | 5 |
| per-19-anupubba-sikkha.md:78 | `\| yannūnāhaṃ \| sandhi \| \| what if I` | Grammar empty; chant line 74 writes `yan'nūn'āhaṃ` | owner decision: whether to align the spelling with line 74 (DPD example settles yannūnāhaṃ: 53767) | 5 |
| per-19-anupubba-sikkha.md:770 | `paṭisankhā` | chant line uses `n` for `ṅ`; table line 778 has `paṭisaṅkhā` | owner decision (chant `n` vs `ṅ`): `paṭisaṅkhā` | 6 |
| per-19-anupubba-sikkha.md:785 | `paṭihankhāmi` | chant line uses `n` for `ṅ`; table line 806 has `paṭihaṅkhāmi` | owner decision (chant `n` vs `ṅ`): `paṭihaṅkhāmi` | 6 |
| per-19-anupubba-sikkha.md:834 | `cankamena` | chant line uses `n` for `ṅ`; table line 839 has `caṅkamena` | owner decision (chant `n` vs `ṅ`): `caṅkamena` | 6 |
| per-19-anupubba-sikkha.md:848 | `cankamena` | chant line uses `n` for `ṅ`; table line 855 has `caṅkamena` | owner decision (chant `n` vs `ṅ`): `caṅkamena` | 6 |
| per-19-anupubba-sikkha.md:885 | `cankamena` | chant line uses `n` for `ṅ`; table line 893 has `caṅkamena` | owner decision (chant `n` vs `ṅ`): `caṅkamena` | 6 |
| per-19-anupubba-sikkha.md:906 | `sanghāṭipattacīvaradhāraṇe` | chant line uses `n` for `ṅ`; table line 923 has `saṅghāṭi-` | owner decision (chant `n` vs `ṅ`): `saṅghāṭipattacīvaradhāraṇe` | 6 |
| per-19-anupubba-sikkha.md:979 | `pallankaṃ` | chant line uses `n` for `ṅ`; table line 987 has `pallaṅkaṃ` | owner decision (chant `n` vs `ṅ`): `pallaṅkaṃ` | 6 |
| per-19-anupubba-sikkha.md:1144 | `anangaṇe` | chant line uses `n` for `ṅ`; table line 1155 has `anaṅgaṇe` | owner decision (chant `n` vs `ṅ`): `anaṅgaṇe` | 6 |
| per-24-dependent-origination.md:62 | `**such is arising of this whole heap of suffering.**` | translation sentence starts lower-case; the file mostly uses lower-case starts (upper-case only at 27, 49, 72, 118, 526, 551), and this may be corpus-wide, so the direction is a convention decision | owner decision: capitalise translation starts (then `**Such is arising of this whole heap of suffering.**`) or lower-case the six upper-case lines | 5 |
| per-24-dependent-origination.md:89 | `**not knowing suffering` | lower-case translation start (convention decision, see :62) | owner decision; if capitalising: `**Not knowing suffering` | 5 |
| per-24-dependent-origination.md:102 | `**what are formations'` | lower-case translation start (convention decision, see :62) | owner decision; if capitalising: `**What are formations'` | 5 |
| per-24-dependent-origination.md:122 | `**what is wholesome practice'` | lower-case translation start (convention decision, see :62); the C row on this line is a separate problem | owner decision; if capitalising: `**What is wholesome practice'` | 5 |
| per-24-dependent-origination.md:136 | `**skillful intentions` | lower-case translation start (convention decision, see :62) | owner decision; if capitalising: `**Skillful intentions` | 5 |
| per-24-dependent-origination.md:98 | `**this is called ignorance'.**` | lower-case translation start (convention decision, see :62) | owner decision; if capitalising: `**This is called` | 5 |
| per-24-dependent-origination.md:140 | `**this is called wholesome practice'.**` | lower-case translation start (convention decision, see :62) | owner decision; if capitalising: `**This is called` | 5 |
| per-24-dependent-origination.md:152 | `**this is called unwholesome practice'.**` | lower-case translation start (convention decision, see :62) | owner decision; if capitalising: `**This is called` | 5 |
| per-24-dependent-origination.md:168 | `**this is called practice of imperturbability'.**` | lower-case translation start (convention decision, see :62) | owner decision; if capitalising: `**This is called` | 5 |
| per-24-dependent-origination.md:184 | `**these are called formations'` | lower-case translation start (convention decision, see :62) | owner decision; if capitalising: `**These are called` | 5 |
| per-24-dependent-origination.md:205, 240, 261, 269, 290, 311, 332, 353, 372, 412, 460, 468, 498, 559, 601, 628, 656, 684, 703 | `**this is called` | same lower-case translation start (remaining lines; the other lower-case `what is` / `therein` / `thus` lines follow the same pattern) | owner decision; if capitalising: `**This is called` | 5 |
| per-28-principles-of-non-decline.md:69, 85 | `yathāpaññattesu sikkhāpadesu vattissanti` … `\| samādāya \| verb \| ger \|` | table and translation (l. 88 "undertaking") have `samādāya`, the chant line does not (AN 7.23 reads `sikkhāpadesu samādāya vattissanti`) | verify SBS chant book: add `samādāya` to the chant line, or drop the table row | 8 |
| per-29-striving-according-to-the-dhamma.md:250, 260 | `avaṅkatā avaññā bhavissati` … `\| avañjhā \|` | chant line `avaññā` disagrees with table `avañjhā` (DPD avañjha adj "productive; profitable"; SN 12.22 `avañjhā`) | verify SBS chant book; if it reads `avañjhā`, correct the chant line to `avañjhā` (owner decision: chant-text change) | 7 |
| per-35-five-subjects-for-frequent-recollection.md:24 | `byādhi- \| noun \| nt` | DPD byādhi is masc; the bare gender is wrong only if A5.7 (keep bare gender) is chosen; known 35-02 (B11.3) blanks this cell instead | Owner decision A5.7/B11.3: under A5.7 Grammar `masc`; under B11.3 ∅ (known 35-02) | 8 |
| per-36-ten-subjects-for-frequent-recollection-by-one-who-has-gone-forth.md:128 | `dhammā \| noun \| masc.nom.pl \| mental states` | In the AN 10.48 phrase `uttarimanussadhammā alamariyañāṇadassanaviseso adhigato` (chant line 119), `viseso` is the subject and `uttarimanussadhammā` is usually read as masc.abl.sg ("beyond the human state"); the row and translation line 144 make it a plural subject. DPD uttarimanussadhamma masc gives no case | Verify against the SBS book / CST and a commentary; if abl.sg: row `dhammā \| noun \| masc.abl.sg \| (beyond) human states`, chant unchanged, translation 144 rebuilt | 5 |
| per-39-dhammacakkappavattana-sutta.md:65, 66, 67, 68, 69, 70, 71, 72, 73, 74 | `\| āyasmato \| \| \| \|` | Rows āyasmato … udapādi have no POS, Grammar or English; saved DPD output covers only koṇḍañña (masc) | Fill POS, Grammar and English for each row from DPD (lookup: āyasmant, viraja, vītamala, dhammacakkhu, uppajjati) | 8 |
| per-39-dhammacakkappavattana-sutta.md:86, 87, 95, 101, 107, 113, 114, 115, 121, 122, 123, 124, 125, 126, 127, 133, 134, 135 | `\| cātummahārājikā \| \| \| \|` | Deva-name tables have only the Pāḷi column filled | Fill POS, Grammar and English from DPD, or owner decision to drop the empty tables | 7 |
| per-39-dhammacakkappavattana-sutta.md:139, 140, 141 | `ayañca dasasahassilokadhātu saṅkampi` | Closing chant lines (and lines 78–82) have no table and no translation | Owner decision: add tables and translations, or mark the passage as untranslated | 5 |
| per-40-anatta-lakkhana-sutta.md:329 | `yā kiñci vedanā` | `kiñci` is nt (DPD `kiñci 2/3` nt nom, masc & nt acc) and cannot agree with fem `vedanā`; DPD `kāci` fem nom sg & pl. Chant-line change; the SN 22.59 reading `yā kāci vedanā` is from memory and must be checked | owner: check SN 22.59 / SBS chant book; if confirmed, `yā kāci vedanā` | 7 |
| per-40-anatta-lakkhana-sutta.md:333 | `yā kiñci saññā` | `kiñci` is nt; fem nom is `kāci` (DPD). Chant-line change, reading from memory | owner: check SN 22.59 / SBS chant book; if confirmed, `yā kāci saññā` | 7 |
| per-40-anatta-lakkhana-sutta.md:337 | `yā kiñci saṅkhārā … sabbā saṅkhārā` | `saṅkhārā` is masc pl (DPD `saṅkhāra` masc); relative and `sabba` must agree (DPD `keci` masc nom pl). Chant-line change; SN 22.59 reading from memory | owner: check SN 22.59 / SBS chant book; if confirmed, `ye keci saṅkhārā … ye dūre santike vā, sabbe saṅkhārā` | 7 |
| per-41-aditta-pariyaya-sutta.md:68 | `rāg'agginā, dos'agginā, moh'agginā ādittaṃ` | Refrain differs from lines 100, 115, 130, 145, 160 (`ādittaṃ rāgagginā dosagginā mohagginā, ādittaṃ`) in word order and apostrophes; chant-line change | owner: check SN 35.28 and unify the six refrains | 5 |
| per-45-culla-mangala-cakka-vala.md:54 | `\| te \| pron \| 2.gen.sg \| your, of you \|` | DPD has the idiom `sabbe te` "all of them" and te 1.1 masc nom pl "they; those"; `te` here may be "those", not "your" (translation line 63 follows "your"); te 2.4 "your" is also possible | Owner decision: `te` masc.nom.pl "those" (and line 63 "all those …") vs keep 2.gen.sg "your" | 5 |
| per-62-jaya-mangala-attha-gatha.md:26 | `tan' \| pron \| masc.acc.sg` | The refrain `tan'tejasā` means "by the power of that" (taṃ as compound member, = tassa tejasā); an acc tag does not fit that meaning. DPD has tejasā only as ind, adv ("powerfully"), which does not settle tan' | Owner decision / DPD lookup: Grammar empty (compound member `tan-`) | 5 |
| per-63-jaya-parittam.md:77 | `[AN 3.156]` | The verse is from the Pubbaṇhasutta, whose number differs between editions (SuttaCentral may number it AN 3.155) | Verify the sutta number against SuttaCentral | 4 |
| per-67-patthana-matika-patho.md:5 | `[Abhi-A Dh.s]` | The 24 conditions are the Paṭṭhāna mātikā (paccayuddesa of the Paṭṭhāna), not Dhammasaṅgaṇī (that is per-65) | verify the source and relabel to a Paṭṭhāna reference (owner picks the label form) | 7 |
| per-70-sharing-and-aspirations.md:161 | `viriyavā'minā. (?viriyamhinā)` | Editorial query left inside the chant line; DPD viriyavant adj (nom sg viriyavā) supports the table's reading `viriyavā- + iminā` (L170–171) | owner decision on the reading; if `viriyavā'minā` is kept, delete `(?viriyamhinā)` | 7 |
| per-70-sharing-and-aspirations.md:101 | `\| pāpetha \| verb \| opt.refl.3.sg \|` | Mood/person doubtful: subject is plural `puññāni` (L87) and the parallel `dentu` is imp.3.pl; DPD pāpeti 1.1 confirms caus "leads (to)" but has no pāpetha form, which may be pr/imp 2.pl or opt.refl.3.sg | DPD lookup: pāpeti inflection table for `pāpetha`, then fix mood/person (refl notation per A5.3/B11.2) | 4 |
| per-74-the-highest-honour-and-aspirations.md:133 | `āsavakkhayā-vahaṃ` | Chant hyphen falls inside the second member (DPD: āsavakkhaya + āvaha) | owner decision on chant text: `āsavakkhayāvahaṃ` or `āsavakkhaya-āvahaṃ` | 8 |
| per-74-the-highest-honour-and-aspirations.md:63 | `DN 16.27` | Reference format/number doubtful; the passage is in DN 16 (Mahāparinibbāna), SuttaCentral segment dn16:5.3 | verify reference and use the corpus citation style | 4 |
| post-patimokkha.md:40 | `\| saccakiriyāgāthāyo \| \| \| \|` | Every table in the file (lines 40–208) has empty POS, Grammar and English cells; the analysis is unfinished | owner decision: fill the cells from DPD or mark the page as draft | 9 |
| pubbakicca-analysis.md:23 | `masc.voc.sg?` | Open query `?` left in the Grammar cell; `thera` is the speaker label of the bracketed rubric, and :539 tags the same label `masc.voc.sg` without `?`. | owner decision: tag the label (`masc.voc.sg` as at :539, or stem only) and drop `?` | 6 |
| pubbakicca-analysis.md:380 | `\| cātuddasī \| noun \| fem.nom.sg \|` | In the chant (:371) cātuddasī is a member of the hyphenated compound `cātuddasī-paṇṇarasī-sāmaggīnam'aññataro`, not a free nom.sg word. | owner decision: re-tag as compound member (`\#cātuddasī`, stem gender) under one headword row | 5 |
| pubbakicca-analysis.md:381 | `\| paṇṇarasī \| noun \| fem.nom.sg \|` | Same: paṇṇarasī is a member of the hyphenated compound at :371. | owner decision: re-tag as compound member (`\#paṇṇarasī`, stem gender) under one headword row | 5 |
| word-by-word-analysis-of-sbs-anumodana-chants-by-a-thanuttamo.md:355 | `(“gain” – m. n. nom. sg.)` | *lābha* is masculine only in DPD (*lābha 1*, *lābha 2* masc; nom. sg. *lābho*); `lābhaṁ` with tag m. nom. sg. is self-contradictory | owner decision: tag as `neutr. n. nom. sg.` (masc. noun treated as nt. in the verse) or `m. n. acc. sg.` | 5 |
| word-by-word-analysis-of-sbs-anumodana-chants-by-a-thanuttamo.md:695 | `(“gain” – m. n. nom. sg.)` | `lābhaṃ` cannot be masc. nom. sg. (that is `lābho`). DPD lābha 1–2 is masc only, so the neuter reading is out; it stands as an acc. form in a nominative list. Same decision as slice 21 :355. | Owner confirms `(“gain” – m. n. acc. sg. used as nom.)`. | 6 |

### I. Further details on the material under review

None.
