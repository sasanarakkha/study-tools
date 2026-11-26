# Audit of `docs/6-pali-class/suttas/`

Date: 2026-11-10 (first pass and second-pass review on the same day). Scope: quality of the grammatical analysis, the English sentence translations, and consistency of file format. Review only; no file in `docs/` was edited.

The folder has three different problems: the format is not uniform across files, the grammatical analysis has a steady rate of real errors (though it is sound in the main), and the sentence translations have omissions and copy-paste slips.

Locations are given as `file:line`, where `22-94` means `sn-22/22-94.md` and `mn107` means `mn-107-ganakamoggallanasuttam.md`.

## What the second pass changed

The second pass re-checked every location and count in the first version against the source, then covered the parts the first pass had left open.

- **All cited rows exist as quoted.** Every `file:line` in the first version was printed from the source and matches.
- **Counts corrected:** `<br>` occurrences (71, not 82), the missing-ID figures (the denominators were mixed), and the SN 12 description (no row is analysed, and the bold blocks are Pāli, not translations).
- **One finding downgraded:** `labheyyaṃ` and `puccheyyaṃ` tagged reflexive is a convention matter, not a definite error. `vihareyyāmi` tagged reflexive remains an error.
- **Scope widened:** the instruction paragraph is also in MN 107; curly quotes are in more files than listed.
- **New material:** about 70 further grammatical errors, a table-against-text check, and a first review of the sentence translations.

## Coverage

- **Read in full, twice:** all 3,687 unique analyses (from 10,246 filled rows). The first pass read a– to nis– in full and the rest partly; the second pass had the whole list read again by three independent reviewers, and every item they raised was checked against the source row.
- **Read in full, once:** all 365 Pāli passage / English translation pairs in the SN 22, SN 35, SN 56 files and MN 107.
- **Checked by script only:** whether each table matches its Pāli passage word for word. The check is noisy because tables expand `... pe ...` and split sandhi, so only the mismatches confirmed by eye are listed.
- **Not reviewed:** the English gloss of each individual row, the DPD ID numbers, and the Pāli text against an external edition (CST).

## State of the corpus

| Group | Files | State |
|---|---|---|
| `sn-22/`, `sn-35/`, `sn-56/` | 49 | Fully analysed, 6 columns, sentence → table → bold translation |
| `mn-107-ganakamoggallanasuttam.md` | 1 | Fully analysed, but a different format (below) |
| SN 43, 45, 46, 47 combined files | 4 | Stubs: Pāli text plus ID/word lists, all analysis cells empty |
| `nidana-samyutta-sn-12.md` | 1 | Stub: Pāli text with 21 passages in bold, 643 ID/word rows, all analysis cells empty, no translations |
| SN 22 / 35 / 56 index files | 3 | Link lists |

## Format findings

### Structural (highest priority)

1. **MN 107 has no ID column** (5 columns against 6 everywhere else). It also uses `para N` markers, apostrophe sandhi (`ten’upasaṅkami`), and its own POS labels (`pn`, `ord`, `(pp as) adj`). — **re-check: undecided — owner decision: add an ID column to MN 107, or accept its 5-column layout. The `pn`/`ord`/apostrophe-sandhi drift is also an owner convention call. — interim 2026-11-25 verify_key pass: MN 107 POS `pn` → `pron` at :132, :219, :428, :566 (verify_key vocabulary); the layout decision is still open**
2. **The ID column is largely empty in many SN files.** Counting all filled rows:
   - Worst: `35-232` 430 of 531 rows without an ID, `35-247` 342 of 536, `22-82` 320 of 523, `35-241` 286 of 526, `35-70` 229 of 320, `22-59` 193 of 346. — **re-check: undecided — each missing ID must be looked up in DPD row by row; count not re-checked**
   - Every SN 35 file is affected (between 48% and 81% of rows). — **re-check: undecided — same as the "Worst" sub-bullet above; percentages not re-checked**
5. **The example row leaked in as a table header** at `nidana-samyutta-sn-12.md:371` and `sn-35/35-232.md:662`. The second sits under a duplicate of the preceding translation. — **re-check: adjust: delete the leaked example header and separator at `nidana-samyutta-sn-12.md:371–372` and `sn-35/35-232.md:662–663`. The duplicate translation claimed for 35-232 is not visible at 640–663. (7)**
6. **Raw `<br>` appears 71 times in table cells**, which the project's clean-Markdown rule forbids. The files with most are MN 107 (16), `35-247` (9) and `22-26` (6). — **re-check: undecided — owner decision: `<br>` in table cells (recurring owner item); count not re-checked**
7. **Link label and target disagree:** `maggasamyutta-samyutta-sn-45.md:11` says "SN45.49" but points to the heading "SN45.56". — **re-check: adjust: `maggasamyutta-samyutta-sn-45.md:11`: change `[SN45.49 kalyāṇamittasutta]` to `[SN45.56 kalyāṇamittasutta]` to match the heading. If the section text is really SN 45.49, rename the heading and anchor instead; check against the sutta text. DPD silent: kalyāṇamittasutta (no sutta number to settle it) (6)**
8. **The instruction paragraph** ("Please make line by line translation…") plus an example table is published in nine files: the three index files, the five combined files and MN 107. Seven say "in the last column", two "on the last column". — **re-check: undecided — owner decision: keep or remove the published instruction paragraph and example (data-preservation rule), and pick "in" or "on the last column"**
9. **Pāli passages are hard-wrapped in mid-sentence** in most SN 35 files and ten SN 56 files (worst: `35-247`, `35-241`, `35-232`, `35-246`). The other files keep one paragraph per line. — **re-check: undecided — owner decision: rejoin hard-wrapped Pāḷi lines (they do not change rendering); files not re-checked**
10. **One Pāli passage is split over several tables** without repeating the Pāli: MN 107 (the opening passage over five tables, and five more places) and `56-1` (twice). — **re-check: undecided — owner decision: repeat the Pāḷi passage above each split table or merge the tables**

### Convention drift

- **Sandhi:** MN 107 uses a `sandhi` row plus `#` sub-rows; the SN files mix inline `rūpasmim+api`, `sandhi` rows, and POS such as `noun+ind`, `pron+verb`. `etadavoca` is tagged three different ways (`pron+verb`, `sandhi` with `ind+aor.3rd.sg`, `sandhi` with `pron+aor.3rd.sg`); `etad` is a pronoun, so the `ind+` variants are also wrong. — **re-check: adjust: wherever `etadavoca` is a `sandhi` row tagged `ind+aor.3rd.sg`, change it to `pron+aor.3rd.sg` (DPD: etad pron; etadavoca "aor, comp vb", etad + avoca). Rows not located. The sandhi notation drift is an owner decision. (7)**
- **Compound members:** decorated inconsistently as `(ca)`, `+ke`, `(in comps)`, `<br>(ca)`, or a trailing `-`. — **re-check: undecided**
- **Multi-word cells:** `na madāya`, `bhavaṃ gotamo`, `ehi tvaṃ`; punctuation left in the Pāli cell (`vineti —`, `saṃvasati”`, `dasakā’ti`). — **re-check: undecided**
- **Headings:** `SN 43.1` against `SN46.1`; title case is mixed (`Aniccasutta` / `tatiyāssādasutta`); "Bojjhaṅgasaṃyutta Saṃyutta" and "Maggasaṃyutta Saṃyutta" are redundant; `56-28` lacks the `---` after the full text. — **re-check: undecided — owner decision: heading style (`SN 43.1`/`SN46.1`, title case). Plain fixes: `# Maggasaṃyutta Saṃyutta` → `# Maggasaṃyutta` (same for Bojjhaṅga), and add `---` after the full text in 56-28.**
- **Quotes:** curly quotes and apostrophes appear in MN 107, the SN 12, 43, 45 and 46 files and 15 of the 18 SN 56 files, and nowhere else. — **re-check: undecided**
- **Capitals:** 15 of the 18 SN 56 files capitalise the first word of each Pāli sentence, and the capital is carried into the table (`Appamattakāni`, `Āditte`, `Kiṃ`). All other files are lower case. — **re-check: undecided**
- **Stray characters:** 80 construction cells have an unbalanced `[` or `]`; there are escaped backticks (``opt.3rd.sg\` `` at `22-95:356`, `:360`, `22-82:58`), bold inside a cell (`aññathābhāv**ino**`), and a capital inside a word (`nibbindatI`, `22-59:397`, `:399`). — **re-check: adjust: `22-95:356`, `:360` `opt.3rd.sg\`` → `opt.3rd.sg`; `22-82:58` `pr.3rd.sg\`` → `pr.3rd.sg`; the `nibbindatI` → `nibbindati` fix is covered by the † typo item (`rūpasssa`, `##rajā`, `viharāti`, `nibbindatI`) — implement it there only. The bold `aññathābhāv**ino**` was not found by the excerpt check. The count of 80 brackets was not re-checked. (7) — partly done 2026-11-25 verify_key pass: the escaped backticks are fixed; the unbalanced brackets, the bold and `nibbindatI` remain — Done 2026-11-25 in 22-59 (nibbindatI); left: unbalanced brackets (count 80), bold `aññathābhāv**ino**`**

### Label vocabulary

- **POS has 66 distinct values.**
  - Typos: `veerb`, `insd`, `nou`, `prom`, `pron.`, `ind.`, `adj (app)`, `inf` for `ind` (`sace`, `22-82:133`). — **re-check: adjust: `22-82:133` `| sace | inf |` → `| sace | ind |` (DPD: sace ind). `veerb`/`insd`/`nou`/`prom`/`adj (app)` have no location and were not found. (7) — partly done 2026-11-25 verify_key pass: `veerb` (mn107:293), `insd` (mn107:1956), `nou` (35-60:58, :105), `prom` (22-23:62, 22-82:148), `pron.` (22-94:290, :356), `ind.` (mn107:1671) fixed; `22-82:133` and `adj (app)` not touched — Done 2026-11-25 in 22-82:133 (`sace` inf → ind); left: `adj (app)` (not located)**
  - Synonyms: `ptp` / `fpp` / `adj (ptp)`; `pp (adj)` / `pp/adj` / `pp(adj)` / `adj (pp)` / `(pp as) adj`. — **re-check: undecided**
  - Nine rows have no POS. — **re-check: undecided — the nine rows are not located; each POS must be read from DPD; count not re-checked**
- **Grammar has about 300 distinct values.**
  - Typos: `masc.nomsg` (18), `masc.acc.g` (9), `masc.voc,sg` (6), `masc.genb.sg` (4), `nt.acc.ag` (2), `nt.inst.sg` (2), `fen.gen.sg`, `nt.no.sg`, `masc.nomm.sg`, `masc.nom.pl.medium`. — **re-check: adjust: `masc.nomsg`→`masc.nom.sg`, `masc.acc.g`→`masc.acc.sg`, `masc.voc,sg`→`masc.voc.sg`, `masc.genb.sg`→`masc.gen.sg`, `nt.acc.ag`→`nt.acc.sg`, `nt.inst.sg`→`nt.instr.sg`, `fen.gen.sg`→`fem.gen.sg`, `nt.no.sg`→`nt.nom.sg`, `masc.nomm.sg`→`masc.nom.sg`. `masc.nom.pl.medium` stays undecided. Count not re-checked. (6) — partly done 2026-11-25 verify_key pass: every listed tag corrected as stated; `masc.nom.pl.medium` set to `masc.nom.pl (medium)` (mn107:1205), still undecided**
  - Impossible tags: `masc.fem.sg`, `masc.fem.nom`, `nt.masc.pl`, `fem.nom.acc`. — **re-check: undecided — each row's case and gender must be read from its passage. The located instances are handled at 134 and 147; the rest are not located.**
  - Variants: `abs` / `abs.` / `ger` / `ger/abs` / `abs/ger`; `reflex` / `reflx`; `loc abs` / `loc. abs` / `loc.abs`; `quotation mark` / `quotation` / `quote`. — **re-check: undecided — interim 2026-11-25 verify_key pass: `abs.` → `abs`, `abs caus`/`abs. caus` → `abs.caus`, MN 107 `quotation` → `quotation mark`; the convention is still open**
- **Compound types mix Pāli and English.**
  - `chaṭṭhī tappurisa` (155) sits beside `genitive tappurisa`, `accusative`, `locative`, `instrumental`, `dative`, `ablative tappurisa?`. — **re-check: undecided**
  - Misspellings: `chaṭṭa`, `chaṭṭha`, `chatti`, `dutiya`, `sattāni tappurisa (?)`, `kammādhāraya`, `avyayībhāva`. — **re-check: adjust: `chaṭṭa`/`chaṭṭha`/`chatti` → `chaṭṭhī`; `dutiya` → `dutiyā`; `sattāni tappurisa (?)` → `sattamī tappurisa`; `kammādhāraya` → `kammadhāraya` (DPD labels). Drop `avyayībhāva`: DPD headword spelling. (7)**
  - The bahubbīhi notation has seven spellings (`kammadhāraya\> bahubbīhi`, `kammadhāraya \> bahubbīhi`, `kammadhāraya\>bahubbīhi`, `kammadhāraya \>bahubbīhi`, `kammadhāraya\><br>bahubbīhi`, `kammadhāraya as bahubbīhi`, plain `bahubbīhi`). — **re-check: undecided**
- **The Construction column holds three kinds of content:** root derivation, compound type, and free commentary ("*probably truncated ablative (Bodhi)", "(the entire chain is a dvanda)"). — **re-check: undecided**
- **Two derivation notations:** MN 107 uses the full DPD style (`ni√sad･1 a (sink, sit, settle)+…`); the SN files use `ni + √sad + a + na`. — **re-check: undecided**
- **35 rows have a truncated construction** (11 distinct: `√vad`, `[√vad`, `vi + ā + √pad`, `nī + √sar`, `saṃ + √chid`, `√caj`, `nī + √yat`, `vi + √likh`, `ud + √i`, `upa + ni + √khip`, `vi + √takk`). — **re-check: undecided — only `22-94:54` `√vad` → `vada + āmi` is settled (DPD vadāmi). DPD silent on the other ten (√pad, √sar, √chid, √caj, √yat, √likh, √i, √khip, √takk); rows not located; count not re-checked.**

## Grammatical findings

### Definite errors

Rows marked † were added in the second pass.

**Verbs: person, number, voice**

| Location | Row | Problem | Re-check |
|---|---|---| --- |
| `22-94:54` (10 rows) | `vadāmi` pr.3rd.sg | 1st.sg | keep (6) — DPD: vadāmi pr 1st sg; count (10 rows) not re-checked |
| `35-118:100` (3 rows) | `santi` pr.3rd.sg | 3rd.pl | keep (6) — DPD: santi pr 3rd pl; count (3 rows) not re-checked |
| `22-63:62` | `vihareyyāmi` opt.reflex.1st.sg | active; and the text reads `vihareyyaṃ` (see table-against-text) | adjust: `22-63:62` `\| \| vihareyyāmi \| verb \| opt.reflex.1st.sg \|` → `\| \| vihareyyaṃ \| verb \| opt.1st.sg \|` (the text reads `vihareyyanti`). DPD silent: vihareyyaṃ (DPD viharati 1 confirms the verb only) (6) |

**Wrong POS**

| Location | Row | Problem | Re-check |
|---|---|---| --- |
| `22-12:74` (4 rows) | `karaṇīyaṃ` POS `prp` | ptp | keep (6) — POS `prp` → `ptp` (DPD karaṇīya 2: ptp of karoti, `√kar + aṇīya`); count (4 rows) not re-checked |

**Wrong case or number**

| Location | Row | Problem | Re-check |
|---|---|---| --- |
| † `22-95:76, 79, 82` | `rittakaṃ`, `tucchakaṃ`, `asārakaṃ` masc.nom.sg | nt.nom.sg | adjust: `22-95:79` `\| tucchakaṃ \| adj \| masc.nom.sg \|` → `\| tucchakaṃ \| ind \| adv \|`, and the same for every other `tucchakaṃ` row in 22-95 (`:127` … `:531`, e.g. `:392`, `:487`) (DPD tucchakaṃ: ind, adv, acc sg of tucchaka). `:76` rittakaṃ and `:82` asārakaṃ `masc.nom.sg` → `nt.nom.sg`; DPD silent: rittakaṃ, asārakaṃ (6) |

### Reclassified: not a definite error

- `labheyyaṃ` (`35-241:532`, 4 rows) and `puccheyyaṃ` (`22-82:127`) tagged reflexive. The first version called these "ordinary active optatives". In traditional grammar `-eyyaṃ` is the attanopada (reflexive) 1st.sg optative ending and `-eyyāmi` the active one, so the tag is defensible. Modern grammars list `-eyyaṃ` as active. Decide one convention in the schema and apply it; the gloss "I would obtain myself" should go either way. — **re-check: undecided — owner decision: one label for the -eyyaṃ 1st.sg optative (reflexive or active), then the gloss; also `opt.reflx.` vs `opt. reflex.` notation — interim 2026-11-25 verify_key pass: `opt. reflex.1st.sg` at 22-82:127 respaced to `opt.reflex.1st.sg`; the convention is still open**

### Wrong or doubtful compound analysis

- `bhikkhusahassena` given as "digu" (`35-28:45`, and `bhikkhusahassassa` at `:281`): chaṭṭhī tappurisa. `chappāṇake` given as "kammadhāraya" (`35-247:293`): this one is the digu. — **re-check: adjust: keep 35-28:45 and :281 `digu` (DPD bhikkhusahassa: nt, digu bhikkhū + sahassa); 35-247:293 `chappāṇake` `kammadhāraya` → `digu`. DPD silent: chappāṇaka (6)**
- `pātimokkhasaṃvarasaṃvuto` given as "sattamī tappurisa" (`mn107:323`): tatiyā. — **re-check: adjust: mn107:323 `sattamī tappurisa` → `tatiyā tappurisa`; :324 `#pātimokkhe | noun | masc.loc.sg` → `#pātimokkhasaṃvarena | noun | masc.instr.sg`; :325 → `#saṃvuto | pp | masc.nom.sg` (DPD pātimokkhasaṃvarasaṃvuta: tatiyā tappurisa pātimokkhasaṃvarena + saṃvuta) (9) — Done 2026-11-26 in mn107:323 (`sattamī tappurisa` → `tatiyā tappurisa`); left: members :324/:325 — the suggestion gives no glosses for the new `#pātimokkhasaṃvarena`/`#saṃvuto` rows and would orphan sub-members :326–327**
- † `savitakkaṃ`, `savicāraṃ` given as "kammadhāraya" (`mn107:1029, 1032`): bahubbīhi. — **re-check: adjust: DPD gives savitakka and savicāra as "adj, from vitakka/vicāra" with no compound type, so neither kammadhāraya nor bahubbīhi: mn107:1029 `kammadhāraya` → `sa + vi + √takk + a`; :1032 `kammadhāraya` → `sa + vi + cāre + a` (6)**

### Other doubtful rows (lower certainty, worth a second look)

- `#gayāyaṃ` as a member of `gayāsīse` tagged fem.gen.sg (`35-28:42`): the form is locative; the genitive member would be `gayāya`. — **re-check: keep (8) — DPD 2026-11-26: gayāsīsa = "chaṭṭhī tappurisa gayāyaṃ + sīsa"; DPD itself writes the member as `gayāyaṃ`, so the row matches DPD**
- `āvuso` POS ind with grammar `masc.voc.sg` (`35-232:97`). — **re-check: adjust: 35-232:97 grammar `masc.voc.sg` → `voc.sg` (DPD: ind, voc sg & pl) (6)**
- † `saddhā` fem.instr.sg (`mn107:1775`): ablative in "saddhā agārasmā anagāriyaṃ pabbajitā". — **re-check: adjust: mn107:1775 `fem.instr.sg` → `fem.abl.sg` (parallel to `agārasmā`; translation "not because of faith"). DPD silent: saddhā as an ablative form (DPD saddhā gives fem only) (5)**
- † `sugatā` masc.nom.sg (`22-63:90`), `upadhāraṇe` nt.acc.pl (`35-246:252`), `āyaṃ` pron fem.nom.sg (`35-246:333`), `asatī` prp fem.nom.sg (`35-246:331`): form and tag disagree; check against the sentence. — **re-check: adjust: 22-63:90 `sugatā | noun | masc.nom.sg` → `sugata | noun | masc.voc.sg` (sugata + iti, parallel to bhagavā at :88; DPD sugata 2 masc); 35-246:333 `āyaṃ` → `ayaṃ` (kira + ayaṃ; fem.nom.sg stays); 35-246:331 POS `prp` → `adj` and `na + √as + a + nta` → `na > a + sa + nta + tī` (DPD asatī); 35-246:252 `upadhāraṇe` keeps `nt.acc.pl` (DPD upadhāraṇa 1 nt), gloss `headstock(s)` → `tuning cords` (DPD "(of a vīṇā) tuning cords") (7) — Done 2026-11-26 in 22-63:90, 35-246:333 (ayaṃ), 35-246:331 POS adj, 35-246:252 gloss; left: 35-246:331 construction `na + √as + a + nta` → `na > a + sa + nta + tī` (replaces the existing derivation)**

### Pāli typos

**In the word column**

- † `thīnamiddhaṃ`, `vigatathīnamiddho` (`mn107:943–949`) against `thinamiddhaṃ` in the passage (`mn107:939`). — **re-check: undecided — owner decision: DPD's headword is `thīna`, the passage edition has `thina`; choose one spelling for both table and passage**

**In the Pāli passages**

- † `56-5`: the full text (line 5) reads `abhisambujjhanti`; the split passages and tables (`:65`, `:79`, `:87`, `:150`, `:159`) read `abhisambojjhanti`. One spelling should be chosen after checking the source edition. — **re-check: adjust: 56-5:65, :79, :87, :150, :159 `abhisambojjhanti` → `abhisambujjhanti` (DPD abhisambujjhati, `abhi + saṃ + bujjha + ti`; the full text at line 5 and :91 already read so) (7) — Checked 2026-11-26: CST s0305m has abhisambujjhanti/-iṃsu/-issanti; the file uses abhisambojjh- for the aorist and future too (:3, :9, :25, :33, :37, :53, :61), so changing only the present forms would mix spellings — owner decision on one spelling for the whole file**
- † `22-102:199`: the passage starts mid-sentence ("rūpassa samudayo…"); the opening "kathaṃ bhāvitā ca, bhikkhave, aniccasaññā…" is missing, though the table and the translation cover it. — **re-check: adjust: the old finding was wrong, not out of date: 22-102:198 holds the full sentence from `kathaṃ bhāvitā ca` (sources unchanged since before the audit), so no opening is missing. The real defect is that :199 repeats the tail of :198; remove line :199 `rūpassa samudayo, … viññāṇassa atthaṅgamoti.` (8)**
- † `mn107:1048–1160`: the pervasion simile ("so imameva kāyaṃ vivekajena pītisukhena abhisandeti…") and three passages addressed "puna caparaṃ, bhikkhave, bhikkhu" do not look like MN 107, which is spoken to a brahmin and gives the jhāna formulas without similes. Check against the source edition; if confirmed, the text was pasted from another sutta. — **re-check: undecided — compare mn107:1048–1160 with the CST text of MN 107 to see whether the similes and "puna caparaṃ, bhikkhave" passages belong there**

### Table against text †

Places where the table does not carry the words of its passage (confirmed by eye):

- `35-118:151`: the closing sentence "ayaṃ kho, devānaminda, hetu, ayaṃ paccayo yena-m-idhekacce sattā diṭṭheva dhamme no parinibbāyanti" is missing from the table and from the translation. — **re-check: adjust: after 35-118:195 add rows for "ayaṃ kho devānaminda hetu ayaṃ paccayo yena-m-idhekacce sattā diṭṭheva dhamme no parinibbāyanti" (copy them from the file's first table for this sentence if it exists), and append to :197 "This, lord of the gods, is the cause, this is the condition why some beings here do not attain final nibbāna in this very life." (6)**
- `56-31:166`: the passage includes the "Kasmā cetaṃ…" section, which is then repeated as its own passage at `:199`. — **re-check: adjust: 56-31:166 drop the trailing "Kasmā cetaṃ, bhikkhave, mayā akkhātaṃ? … tasmā taṃ mayā akkhātaṃ." It is the passage at :199, which has its own table and translation, so no text is lost (7)**

### Systematic inconsistencies

- Passive against active: `virajjati`, `vimuccati`, `nirujjhati` are `pr.pass` in some files and `pr` in others. — **re-check: undecided — owner decision: whether the grammar column marks passive. DPD: vimuccati and nirujjhati are "pr, pass"; virajjati is "pr, from rajjati" (not passive). Locations not listed in the finding**
- Causative marking: `deseti` / `desessāmi` appear both as `pr.caus` / `fut.caus` and plain `pr` / `fut`. — **re-check: undecided — owner decision: whether the grammar column marks causative. DPD: deseti is "pr, caus of disati". Locations not listed in the finding**
- Cardinal numbers: `x.nom.pl`, `masc.x.pl`, `(in comps)` and plain gender labels are all used. — **re-check: undecided — owner decision: one label for cardinals (DPD uses "card, x pl" for dve and "nt nom pl" for cattāri) — interim 2026-11-25 verify_key pass: `x.pl` → `x (pl)` (22-59:36, 56-13:67), `masc.x.pl` → `x (masc.pl)` (35-247:294, :572); the label is still open**

## Translation findings †

Line numbers are the first line of the table whose bold translation is affected. Stylistic roughness and literal renderings are not listed.

### Mistranslations

| Location | Pāli | Given | Problem | Re-check |
|---|---|---|---| --- |
| `22-78:256` | bho (4 times, devas to each other) | "Venerable Sir" | "sirs" / "friends" | keep (8) |

### Doubtful

- `35-230:131`, `:161`: `gilitabaḷiso mārassa` as "swallowed the bait of death"; `baḷisa` is "hook" elsewhere in the file. — **re-check: adjust: 35-230:156 "has swallowed the bait of death" → "has swallowed Māra's hook"; :203 "has not swallowed the bait of death" → "has not swallowed Māra's hook" (DPD gilitabaḷisa "swallowed the hook; taken the bait (of)": "bait" is also within DPD, so this is a consistency fix with baḷisa "hook" in the same file) (6)**
- `56-21:36`, `:70`, `:93`: "evamidaṃ dīghamaddhānaṃ sandhāvitaṃ saṃsaritaṃ mamañceva tumhākañca": the English has no main verb. — **re-check: adjust: 56-21:64, :86, :120 "thus this for a long time [that] has been running through [and] wandering on for you and me" → "thus for this long time there has been running on [and] wandering on by me and by you" (7)**

## Recommendation

Fix in this order:

1. **Decide the canonical schema**: 6 columns with ID, one sandhi convention, a closed POS/Grammar/compound vocabulary, one rule for `-eyyaṃ` optatives, one rule for capitals, quotes and line wrapping in Pāli passages. Write it down; everything else depends on it. — **re-check: undecided**
2. **Normalise the labels mechanically** with a script (typos, synonyms, brackets, `<br>`). This is low risk and removes most of the noise. — **re-check: undecided**
3. **Correct the Pāli text and table-against-text mismatches**, since tables and translations hang on them. Check the MN 107 passage at lines 1048–1160 against the source edition first. — **re-check: undecided**
4. **Correct the grammatical errors and the translations above by hand.** — **re-check: undecided**
5. **Backfill the missing IDs and convert MN 107**, which is the largest job. — **re-check: undecided**

Optional follow-up: turn the checks used for this audit into a permanent verifier script (new script plus README entry) so regressions are caught. Not started.

## Remaining work for a complete audit

- The Pāli text of every file against a source edition (CST). Only internal inconsistencies were caught here.
- The English gloss of each table row, and the DPD ID numbers.
- A full manual word-for-word check of tables against passages; the script check finds only gross mismatches.
- A second independent read of the translations. They were read once.

## Method

- All filled table rows were extracted by script (10,246 rows) and deduplicated to 3,687 unique analyses (word, POS, grammar, construction).
- Format counts (columns, headers, missing IDs, `<br>`, label vocabularies, brackets) come from scripts run over all 58 files. In the second pass they were recomputed with independently written scripts.
- First pass: grammatical findings came from reading the deduplicated list (first half in full), plus heuristic checks of ending against case/number, POS against construction suffix, and gender conflicts for the same word form.
- Second pass: every cited row was printed from the source; a new ending-against-tag heuristic was run over all rows; the full list of unique analyses was read by three independent reviewers and the 365 passage/translation pairs by three more. Each item they raised was checked against the source before it was listed, and items that rested on a different dictionary convention were dropped.
- The scripts were temporary and live in the session scratchpad, not in the repository.

## Confidence

- 9/10 on the format findings, which are counted by script and were recounted.
- 8/10 on the rows under "Definite errors" and "Wrong gender". The gender items assume the usual dictionary gender; a few may differ in DPD.
- 7/10 on the translation findings. The quoted English was confirmed in the files, but the judgement was made by one reader per file.
- 7/10 that the grammatical list is complete, and 5/10 for the translations and Pāli text, for the reasons under "Remaining work".

## Fresh look (2026-11-16)

### Summary

| Category | SN 22.12–28 | 22.33–59 | 22.63–78 | 22.82 | 22.94 | 22.95–102 | 35.24–60 | 35.70–93 | 35.118–230 | 35.232 | 35.241 | 35.246 | 35.247, 56.1 | 56.5–25 | 56.27–38 | 56.42–49 | MN 107 a | MN 107 b | MN 107 c | Total | Conf. ≥ 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A. Pāli and grammar content errors | 1 | 2 | 3 | 0 | 2 | 9 | 8 | 1 | 3 | 8 | 2 | 2 | 5 | 1 | 1 | 0 | 1 | 7 | 3 | 59 | 4 |
| B. Tables, paradigms and lists that disagree with each other or themselves | 1 | 0 | 2 | 2 | 10 | 0 | 0 | 0 | 6 | 3 | 0 | 2 | 2 | 1 | 2 | 5 | 0 | 4 | 6 | 46 | 18 |
| C. Translation and gloss problems | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 2 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 4 | 0 | 13 | 1 |
| D. English typos and grammar | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 8 | 0 | 3 | 0 | 15 | 0 |
| E. Markdown defects that affect rendering | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 |
| F. Convention drift | 4 | 0 | 6 | 2 | 2 | 0 | 0 | 2 | 0 | 7 | 0 | 0 | 5 | 1 | 4 | 3 | 4 | 13 | 2 | 55 | 10 |
| G. Links | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| H. Data to re-verify (forms, references, counts) | 1 | 6 | 1 | 2 | 1 | 0 | 0 | 5 | 0 | 2 | 1 | 2 | 11 | 9 | 12 | 1 | 4 | 0 | 2 | 60 | 10 |
| I. Further details on the material under review | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 0 | 5 | 0 |
| **Total** | **7** | **9** | **13** | **6** | **15** | **9** | **10** | **8** | **11** | **22** | **4** | **6** | **23** | **13** | **21** | **18** | **11** | **35** | **13** | **254** | **44** |

Method: each of the 19 slices of `docs/6-pali-class/suttas/` was read line by line (Opus; MN 107 read by Fable and finalised by Opus), every Pāḷi item was checked against DPD, and every excerpt was checked with `verify_rows.py`. Rows the old audit already has are left out.
Date: 2026-11-16. Location is `<file>.md:<line>` under `docs/6-pali-class/suttas/`; a row that cites several lines lists every line that carries the excerpt.
Conf. below 8 means "check before changing". Rows with no concrete Suggested are in category H. Slice labels are the SN/MN numbers of the files read.

### A. Pāli and grammar content errors

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| sn-22/22-12.md:75 | `\| 36370 \| nāparaṃ \| noun \| nt.nom.sg \|` | `nāparaṃ` is the sandhi `na + aparaṃ`, not a noun (DPD has `apara` but no `nāparaṃ` headword) | POS `sandhi`, Grammar `ind+adj`, Construction `na + aparaṃ` | 6 |
| sn-22/22-58.md:7 | `ko adhippayāso, adhippāyaso, kiṃ nānākaraṇaṃ` | Variant reading pasted into the text; DPD has only `adhippayāsa`, and :13, :88 and :172 have only `adhippayāso` | `ko adhippayāso, kiṃ nānākaraṇaṃ` | 8 |
| sn-22/22-59.md:415 | `nāparaṃ \| noun \| nt.nom.sg \| nothing more; no further state \| (na+ apa + ra)` | `nāparaṃ` is sandhi of `na + aparaṃ`, not a noun; the construction skips the sandhi step (its `apa + ra` matches DPD `apara`). DPD has no `nāparaṃ` headword | `nāparaṃ \| sandhi \| \| nothing more; no further state \| na + aparaṃ` | 6 |
| sn-22/22-63.md:211 | `uṭṭhāyāsanā \| verb \| ger \| rising from his seat \| verbal compound?` | `uṭṭhāyāsanā` is a sandhi of `uṭṭhāya` (DPD: ger of uṭṭhahati) + `āsanā` (as the `#` sub-rows :212–213 show), not a verb or a compound | POS `sandhi`, Grammar empty, Construction `uṭṭhāya+āsanā` | 7 |
| sn-22/22-63.md:249 | `anagāriyaṃ \| noun \| nt.acc.sg` | DPD `anagāriyā` is fem ("homelessness"); `anagāriyaṃ` is fem.acc.sg | `fem.acc.sg` — DPD 2026-11-26: the row's ID 3462 is anagāriya 1, nt ("homelessness"), so `nt.acc.sg` is correct; fem is only anagāriyā (id 3464) | 8 |
| sn-22/22-63.md:272 | `nāparaṃ \| noun \| nt.nom.sg` | `nāparaṃ` is the sandhi `na + aparaṃ` (sub-rows :273–274 follow the sandhi pattern), not a kammadhāraya noun; DPD has no headword `nāparaṃ` | POS `sandhi`, Grammar empty, Construction `na+aparaṃ` | 7 |
| sn-22/22-94.md:79 | `yaṃ \| pron \| nt.nom.sg \| which; that; that which` | In `yamahaṃ natthīti vadāmi` (line 69) `yaṃ` is the object of `vadāmi`; the parallel `taṃ` (line 51) is tagged nt.acc.sg. DPD ya 2.1 gives no case | `yaṃ \| pron \| nt.acc.sg \| which; that; that which` | 6 |
| sn-22/22-94.md:143 | `yaṃ \| pron \| nt.nom.sg \| which` | As line 79: object of `vadāmi` in `yamahaṃ atthīti vadāmi` | `yaṃ \| pron \| nt.acc.sg \| which` | 6 |
| sn-22/22-95.md:212 | `taṃ \| pron \| masc.acc.sg \| it` | Antecedent is `vedanā` (fem); line 205 tags the same `taṃ` nt.acc.sg; masc is wrong under either reading | `taṃ \| pron \| nt.acc.sg \| it` (or fem.acc.sg) | 7 |
| sn-22/22-95.md:258 | `taṃ \| pron \| masc.acc.sg \| it` | Antecedent is `marīcikā` (fem); masc is wrong | `taṃ \| pron \| nt.acc.sg \| it` (or fem.acc.sg) | 7 |
| sn-22/22-95.md:300 | `taṃ \| pron \| masc.acc.sg \| it` | Antecedent is `saññā` (fem); line 293 tags the same `taṃ` nt.acc.sg; masc is wrong | `taṃ \| pron \| nt.acc.sg \| it` (or fem.acc.sg) | 7 |
| sn-22/22-95.md:428, 479, 523 | `taṃ \| pron \| masc.acc.sg \| it` | Same defect: antecedents `saṅkhārā` (generic sg `taṃ`), `māyaṃ` (fem), `viññāṇaṃ` (nt); masc is wrong in each | `taṃ \| pron \| nt.acc.sg \| it` (479: or fem.acc.sg) | 7 |
| sn-22/22-95.md:573 | `nāparaṃ \| noun \| nt.nom.sg` | `nāparaṃ` is sandhi of `na + aparaṃ` (DPD apara 1 adj "further"), not a noun | `nāparaṃ \| sandhi \| ind+adj` with construction `na + aparaṃ` | 7 |
| sn-22/22-102.md:124 | `na + √aggh + a + ti` | Grammar is `pr.3rd.pl` but the construction gives the 3rd sg ending (DPD agghati `√aggh a`, aggha + ti) | `na + √aggh + a + nti` — DPD 2026-11-26: agghati = aggha + ti; the file's plural verbs all use the lemma's `+ ti`, so `+ nti` would add drift (cf. 56-33:61) | 8 |
| sn-22/22-102.md:165 | `√bhās + a + ti` | Grammar is `pr.reflex.3rd.sg` (form `bhāsate`) but the construction gives the active ending | `√bhās + a + te` | 6 |
| sn-22/22-102.md:167 | `√tap + a + ti` | Grammar is `pr.reflex.3rd.sg` (form `tapate`) but the construction gives the active ending | `√tap + a + te` | 6 |
| sn-22/22-102.md:169 | `vi + √ruc + \*a + ti` | Grammar is `pr.reflex.3rd.sg` (form `virocate`) but the construction gives the active ending; the `\*a` is right (DPD virocati `√ruc *a`) | `vi + √ruc + \*a + te` | 6 |
| sn-35/35-28.md:253 | `nāparaṃ \| noun \| nt.nom.sg \| nothing more` | `nāparaṃ` is a sandhi of `na + aparaṃ`, not a noun; the Construction cell is empty | POS `sandhi`; Construction `na + aparaṃ` | 7 |
| sn-35/35-28.md:274 | `abhinanduṃ \| verb \| aor.3rd.pl (+acc) … abhi + √nand + i` | Construction ends in the 3rd sg aorist ending `+ i`; the form is 3rd pl `-uṃ` | `abhi + √nand + a + uṃ` | 6 |
| sn-35/35-53.md:103 | `vedayitaṃ \| noun \| nt.acc.sg` | `vedayitaṃ` is the subject of `uppajjati` in the relative clause (nom.); 35-24 and 35-28 tag the same clause `nt.nom.sg` | Grammar `nt.nom.sg` | 6 |
| sn-35/35-53.md:154 | `vedayitaṃ \| noun \| nt.acc.sg` | Subject of `uppajjati`: nominative, not accusative | Grammar `nt.nom.sg` | 6 |
| sn-35/35-53.md:104 | `sukhaṃ \| adj \| nt.acc.sg` | Qualifies `vedayitaṃ`, the subject of `uppajjati`: nominative | Grammar `nt.nom.sg` | 6 |
| sn-35/35-53.md:106 | `dukkhaṃ \| adj \| nt.acc.sg` | Qualifies the nominative `vedayitaṃ` | Grammar `nt.nom.sg` | 6 |
| sn-35/35-53.md:108 | `adukkhamasukhaṃ \| adj \| nt.acc.sg` | Qualifies the nominative `vedayitaṃ` | Grammar `nt.nom.sg` | 6 |
| sn-35/35-53.md:155, 157, 159 | `adj \| nt.acc.sg` | Same accusative tag on `sukhaṃ`, `dukkhaṃ`, `adukkhamasukhaṃ` in the mind clause | Grammar `nt.nom.sg` | 6 |
| sn-35/35-70.md:13 | `viññūhī... .` | Closing `ti` missing; the same passage at line 222 reads `viññūhīti... .` | `viññūhīti... .` | 6 |
| sn-35/35-230.md:64 | `\| \| \#kāma \| adj \| masc. \| wishing to \|` | In `yathākāma` the member `kāma` is the noun "wish, desire", not an adjective "wishing to" (DPD has kāma 1 adj "wishing" in comps and kāma 3 masc, but does not say which sense yathākāmakaraṇīya uses) | `\| \| \#kāma \| noun \| masc. \| wish; desire \|` | 5 |
| sn-35/35-230.md:152 | `\| \| \#kāma \| adj \| masc. \| wishing to \|` | Same as :64 | `\| \| \#kāma \| noun \| masc. \| wish; desire \|` | 5 |
| sn-35/35-230.md:199 | `\| \| \#kāma \| adj \| masc. \| wishing to \|` | Same as :64 | `\| \| \#kāma \| noun \| masc. \| wish; desire \|` | 5 |
| sn-35/35-232.md:58 | `vi + √har + a + ti` | Construction of 3rd plural `viharanti` ends in the 3rd singular `ti` (DPD viharati: `vi + hara + ti` for the 3rd sg) | `vi + √har + a + nti` | 7 |
| sn-35/35-232.md:105 | `mano \| noun \| masc.nom.sg` | `mano` (manas stem) is neuter, not masculine; saved DPD has no `mano` headword, only `manindriya` with member `man<b>aso</b>` | `nt.nom.sg` — DPD 2026-11-26: manas is masc ("masc, mano group"), mano 1 masc — the current masc tag matches DPD | 7 |
| sn-35/35-232.md:109 | `manassa \| noun \| masc.gen.sg` | `mano` (manas stem) is neuter, not masculine; saved DPD silent on gender | `nt.gen.sg` — DPD 2026-11-26: manas is masc ("masc, mano group"), mano 1 masc — the current masc tag matches DPD | 7 |
| sn-35/35-232.md:146 | `mano \| noun \| masc.nom.sg` | `mano` (manas stem) is neuter, not masculine; saved DPD silent on gender | `nt.nom.sg` — DPD 2026-11-26: manas is masc ("masc, mano group"), mano 1 masc — the current masc tag matches DPD | 7 |
| sn-35/35-232.md:151 | `manassa \| noun \| masc.gen.sg` | `mano` (manas stem) is neuter, not masculine; saved DPD silent on gender | `nt.gen.sg` — DPD 2026-11-26: manas is masc ("masc, mano group"), mano 1 masc — the current masc tag matches DPD | 7 |
| sn-35/35-232.md:594 | `manasā \| noun \| masc.instr.sg` | `mano` (manas stem) is neuter, not masculine; saved DPD silent on gender | `nt.instr.sg` — DPD 2026-11-26: manas is masc ("masc, mano group"), mano 1 masc — the current masc tag matches DPD | 7 |
| sn-35/35-232.md:283, 382, 409, 474, 591, 637 | `mano \| noun \| masc.nom.sg` | Same masc-for-nt error as line 105 | `nt.nom.sg` — DPD 2026-11-26: manas is masc ("masc, mano group"), mano 1 masc — the current masc tag matches DPD | 7 |
| sn-35/35-232.md:288, 390, 415, 480, 643 | `manassa \| noun \| masc.gen.sg` | Same masc-for-nt error as line 109 | `nt.gen.sg` — DPD 2026-11-26: manas is masc ("masc, mano group"), mano 1 masc — the current masc tag matches DPD | 7 |
| sn-35/35-241.md:676 | `nāparaṃ \| noun \| nt.nom.sg \| nothing more; no further state \| kammadhāraya (na+ aparaṃ)` | `nāparaṃ` is the sandhi of two words `na` + `aparaṃ`, not a kammadhāraya compound or a noun (DPD has no headword `nāparaṃ`) | `nāparaṃ \| sandhi \| ind+adj \| nothing more; no further state \| ` (keep the `\#na` / `\#aparaṃ` sub-rows) | 6 |
| sn-35/35-241.md:560 | `vacchagiddhiniyo \| noun \| fem.nom.pl` | Qualifies `gāvo` ("longing for their calves"); its own head member is tagged `adj` (line 562), so the compound is an adjective; DPD has no headword `vacchagiddhinī` | `vacchagiddhiniyo \| adj \| fem.nom.pl` | 5 |
| sn-35/35-246.md:334 | `\| \| bho \| noun \| masc.voc.sg \| good man (men) \| \|` | Translation (line 353) has "good men"; tag says singular (DPD bho is voc sg & pl) | `\| \| bho \| noun \| masc.voc.pl \| good men \| \|` | 6 |
| sn-35/35-246.md:339 | `\| \| āyaṃ \| pron \| fem.nom.sg \| this \| \|` | `yathevayaṃ` = yathā + eva + ayaṃ; `āyaṃ` is not a pronoun form (DPD ayaṃ masc & fem nom sg); the known row covers only line 333; depends on the reading (H row :27, 285) | `\| \| ayaṃ \| pron \| fem.nom.sg \| this \| \|` | 7 |
| sn-35/35-247.md:169 | `\#gāmakaṇṭako \| sandhi` | `gāmakaṇṭaka` is a compound (sub-rows `##gāma`, `##kaṇṭako`), not a sandhi | `\#gāmakaṇṭako \| noun \| masc.nom.sg \| thorn of the village \| chaṭṭhī tappurisa` (DPD lookup: gāmakaṇṭaka, for the compound type; saved DPD has no headword) | 6 |
| sn-35/35-247.md:223 | `\#cetaso \| noun \| masc.gen.sg` | `ceto`/`cetas` is neuter (saved DPD has no `ceto` headword) | `\#cetaso \| noun \| nt.gen.sg` — DPD 2026-11-26: cetaso 2 is "masc, gen sg of cetas, mano group"; cetas masc — the current masc tag matches DPD | 7 |
| sn-35/35-247.md:227 | `\#cetaso \| noun \| masc.gen.sg` | `ceto`/`cetas` is neuter (saved DPD has no `ceto` headword) | `\#cetaso \| noun \| nt.gen.sg` — DPD 2026-11-26: cetaso 2 is "masc, gen sg of cetas, mano group"; cetas masc — the current masc tag matches DPD | 7 |
| sn-35/35-247.md:502 | `\#cetaso \| noun \| masc.gen.sg` | `ceto`/`cetas` is neuter (saved DPD has no `ceto` headword) | `\#cetaso \| noun \| nt.gen.sg` — DPD 2026-11-26: cetaso 2 is "masc, gen sg of cetas, mano group"; cetas masc — the current masc tag matches DPD | 7 |
| sn-35/35-247.md:506 | `\#cetaso \| noun \| masc.gen.sg` | `ceto`/`cetas` is neuter (saved DPD has no `ceto` headword) | `\#cetaso \| noun \| nt.gen.sg` — DPD 2026-11-26: cetaso 2 is "masc, gen sg of cetas, mano group"; cetas masc — the current masc tag matches DPD | 7 |
| sn-56/56-13.md:130 | `\| 7797 \| \#abhinandī \| noun \| fem.nom.sg \| delight \|` | The member of `tatratatrābhinandinī` is the adjective `abhinandinī` (fem. of `abhinandin`, "delighting in"), not a noun `abhinandī` "delight". DPD has no headword `abhinandin`. The known item at :126 concerns the parent's grammar, not this member row. | `\| 7797 \| \#abhinandinī \| adj \| fem.nom.sg \| delighting (in) \|` (ID: DPD lookup `abhinandin`) | 6 |
| sn-56/56-38.md:7 | `N’eva andhakāratamaṃ tadā hoti` | The parallel sentence at :11 and :170 reads `N’eva andhatamaṃ`, and the table for :73 has `Andhatamaṃ` (:98); DPD has `andhatama` nt "deep darkness" and no `andhakāratama`; `andhakāratamaṃ` looks like a slip (verify against CST) | `N’eva andhatamaṃ tadā hoti` | 6 |
| mn-107-ganakamoggallanasuttam.md:417 | `\#enaṃ \| pron \| nt. \| this, him` | `enaṃ` refers to the person (it agrees with `viharantaṃ` masc.acc.sg, line 420, and is masc.acc.sg at lines 377 and 615); DPD silent (`ena` no headword) | `masc.acc.sg` | 6 |
| mn-107-ganakamoggallanasuttam.md:904 | `\| \#abhijjhā \| noun \| fem.instr.sg \|` | Member of the bahubbīhi `vigatābhijjhena`; the form `abhijjhā` is nom.sg, not instr.sg (compare `\#thīnamiddho` nom.sg at :949, `\#citto` nom.sg at :971) | `fem.nom.sg` | 6 |
| mn-107-ganakamoggallanasuttam.md:905 | `\| cetasā \| noun \| masc.instr.sg \|` | `ceto` (mano group) is neuter; `vigatābhijjhena` at :902 (masc.instr.sg) agrees with it and changes too | `nt.instr.sg` (and :902 `nt.instr.sg`) | 6 |
| mn-107-ganakamoggallanasuttam.md:1011 | `\| cetaso \| noun \| masc.gen.sg \| of the mind \|` | `ceto` is neuter | `nt.gen.sg` | 6 |
| mn-107-ganakamoggallanasuttam.md:1100 | `\| cetaso \| noun \| masc.gen.sg \| of the mind \|` | `ceto` is neuter | `nt.gen.sg` | 6 |
| mn-107-ganakamoggallanasuttam.md:1074 | `\| apphuṭaṃ \| adj \| masc.acc.sg (+instr) \|` | Predicate of `kiñci … hoti` ("nothing … is not pervaded"), so neuter nominative, not masc accusative | `nt.nom.sg (+instr)` | 6 |
| mn-107-ganakamoggallanasuttam.md:1188, 1198 | `apattamānasā` | Pāḷi spelling: DPD has `appattamānasa` (na > a + patta + mānasa, with doubled p); also `\#apatta` at :1199 | `appattamānasā`; :1199 `\#appatta` — CST 2026-11-26: s0203m.mul.txt (MN 107) reads `apattamānasā` (single p; variant note only on `sekkhā`). DPD headword is `appattamānasa`. The passage follows CST; owner decision whether to respell | 8 |
| mn-107-ganakamoggallanasuttam.md:1200 | `\| \#mānasā \| adj \| nt.acc.pl \| of such a mind \|` | `nt.acc.pl` fits neither the stem-form member nor the compound (masc.nom.pl at :1198). DPD has `mānasa 1` adj in comps "of such mind" and `mānasa 2` nt "mind; intention"; the compound meaning ("not fulfilled one's intention") takes the noun | `\| \#mānasaṃ \| noun \| nt.nom.sg \| mind; intention \|` | 6 |
| mn-107-ganakamoggallanasuttam.md:1402 | `\#taṃ \| pron \| nt.nom.sg \| that` | In "taṃyevettha paṭipucchissāmi" `taṃ` is the object of the verb, so it cannot be nominative. DPD `taṃyevettha` (taṃ + eva + ettha, "about this matter") does not say which `taṃ`; it may also be the person asked (`taṃ` 2nd.acc.sg, as at line 1474). | `\#taṃ \| pron \| nt.acc.sg \| that` (or `\#taṃ \| pron \| 2nd.acc.sg \| you` if read as the person asked) | 6 |
| mn-107-ganakamoggallanasuttam.md:1873 | `\#ñūno \| noun \| masc.nom.pl \| knower` | Wrong form: the nominative plural of `-ññū` is `-ññuno` (short `u`), as in `mattaññuno` in the row above (line 1871). The gloss is singular. DPD `mattaññū` = matta + ñū; DPD has no headword `ññū`. | `\#ñuno \| noun \| masc.nom.pl \| knowers` | 6 |
| mn-107-ganakamoggallanasuttam.md:1930 | `\#aggaṃ \| adj \| masc.acc.sg \| highest; foremost; supreme` | With the passive `akkhāyati` ("is said to be") the predicate is nominative, not accusative; and a masculine nominative would be `aggo`. DPD `aggamakkhāyati` = aggaṃ + akkhāyati gives no case. | `\#aggaṃ \| adj \| nt.nom.sg \| highest; foremost; supreme` | 6 |

### B. Tables, paradigms and lists that disagree with each other or themselves

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| sn-22/22-28.md:124 | `\| 74149 \| idaṃ \| pron (or ind) \| nt.nom.sg \| this (here; in this case) \|` | The same ID and word (`nayidaṃ`) is tagged `ind`, `adv`, "here; in this case" at lines 25, 53, 81, 144 and 172, which is DPD `idaṃ 3` (ind, adv) | `\| 74149 \| idaṃ \| ind \| adv \| here; in this case \|` | 8 |
| sn-22/22-71.md:70 | `\#anāgata (ca) \| adj \| masc.` | three adjective members of one dvanda labelled `nt.` (:69), `masc.` (:70), `masc` (:71) | `nt.` as :69 | 6 |
| sn-22/22-71.md:71 | `\#paccuppanna (ca) \| adj \| masc` | as :70 | `nt.` as :69 | 6 |
| sn-22/22-82.md:580 | `\#ariyassa \| noun \| masc.gen.sg \| of the noble ones` | Singular tag with plural gloss; DPD ariyadhamma 2 resolves the member as `ariyassa` (sg), so the gloss is the wrong cell | `\#ariyassa \| noun \| masc.gen.sg \| of the noble one` | 7 |
| sn-22/22-82.md:584 | `\#ariyassa \| noun \| masc.gen.sg \| of the noble ones` | Singular tag with plural gloss; DPD ariyadhamma 2 resolves the member as `ariyassa` (sg), so the gloss is the wrong cell | `\#ariyassa \| noun \| masc.gen.sg \| of the noble one` | 7 |
| sn-22/22-94.md:57 | `atthisammataṃ \| adj \| nt.nom.sg \| agreed to be existent` | Same construction with `paṇḍitānaṃ` as `natthisammataṃ` (line 46), which is tagged `(+dat)` and glossed `(by)`; this row drops both. DPD atthisammata: "deemed existent (by)" | `atthisammataṃ \| adj \| nt.nom.sg (+dat) \| agreed to be existent (by)` (follow whatever case the owner settles for line 46) | 7 |
| sn-22/22-94.md:140 | `atthisammataṃ \| adj \| nt.nom.sg \| agreed to be existent` | As line 57: tagging differs from `natthisammataṃ` | `atthisammataṃ \| adj \| nt.nom.sg (+dat) \| agreed to be existent (by)` | 7 |
| sn-22/22-94.md:157 | `atthisammataṃ \| adj \| nt.nom.sg \| agreed to be existent` | As line 57: tagging differs from `natthisammataṃ` | `atthisammataṃ \| adj \| nt.nom.sg (+dat) \| agreed to be existent (by)` | 7 |
| sn-22/22-94.md:173 | `atthisammataṃ \| adj \| nt.nom.sg \| agreed to be existent` | As line 57: tagging differs from `natthisammataṃ` | `atthisammataṃ \| adj \| nt.nom.sg (+dat) \| agreed to be existent (by)` | 7 |
| sn-22/22-94.md:185 | `atthisammataṃ \| adj \| nt.nom.sg \| agreed to be existent` | As line 57: tagging differs from `natthisammataṃ` | `atthisammataṃ \| adj \| nt.nom.sg (+dat) \| agreed to be existent (by)` | 7 |
| sn-22/22-94.md:145 | `api \| ind \| \| too` | Row not in the text: the clause is `yamahaṃ atthīti vadāmi` (line 133), with no `api`; copied from the `ahampi taṃ` clause | Delete the row | 8 |
| sn-22/22-94.md:146 | `taṃ \| pron \| nt.acc.sg \| that` | Row not in the text: `yamahaṃ atthīti vadāmi` (line 133) has no `taṃ` | Delete the row | 8 |
| sn-22/22-94.md:240 | `taṃ \| pron \| masc.acc.sg \| that; it` | Row not in the text: line 226 reads `abhisambujjhitvā abhisametvā ācikkhati` with no `taṃ` | Delete the row | 8 |
| sn-22/22-94.md:258 | `taṃ \| pron \| masc.acc.sg \| that; it` | Row not in the text: the `rūpaṃ` clause of line 226 has no `taṃ` before `ācikkhati` | Delete the row | 8 |
| sn-22/22-94.md:266–282 | `rūpaṃ \| noun \| nt.nom.sg \| form` | Rows 266–282 repeat the whole `rūpaṃ … uttānīkaroti` block of rows 248–265; the clause occurs once in line 226 | Delete rows 266–282 | 8 |
| sn-35/35-118.md:165 | `\| \#rūpā \| noun \| masc.nom.pl \| forms \|` | Member noun `rūpa` of `piyarūpā` is neuter, as tagged at :112; masc copies the gender of `dhammā` (DPD piyarūpa: piya + rūpa; rūpa nt, but DPD also has rūpa 4 adj in comps, so check) | `\| \#rūpā \| noun \| nt.nom.pl \| forms \|` | 5 |
| sn-35/35-118.md:220 | `\| \#rūpā \| noun \| masc.nom.pl \| forms \|` | Same as :165 | `\| \#rūpā \| noun \| nt.nom.pl \| forms \|` | 5 |
| sn-35/35-230.md:120 | `\| \#rūpā \| noun \| masc.nom.pl \| forms \|` | Same as 35-118:165: member noun `rūpa` is neuter | `\| \#rūpā \| noun \| nt.nom.pl \| forms \|` | 5 |
| sn-35/35-118.md:170 | `\| \| taṃ \| pron \| masc.acc.sg \| that (them) \|` | Same `taṃ` (in `tañce`) is nt.acc.sg at :117, :178, :233; a masc sg has no referent (`dhammā` is plural) | `\| \| taṃ \| pron \| nt.acc.sg \| that (them) \|` | 6 |
| sn-35/35-118.md:225 | `\| \| taṃ \| pron \| masc.acc.sg \| that (those mental objects) \|` | Same as :170 | `\| \| taṃ \| pron \| nt.acc.sg \| that (those mental objects) \|` | 6 |
| sn-35/35-118.md:240 | `\| \| \#taṃ \| pron \| masc.acc.sg \| that (those mental objects) \|` | First member of `tannissitaṃ` is nt.acc.sg at :131 and :184; masc here | `\| \| \#taṃ \| pron \| nt.acc.sg \| that (those mental objects) \|` | 6 |
| sn-35/35-232.md:410 | `āvuso \| ind \| masc.voc.sg` | Text line 378 reads `na mano dhammānaṃ` with no `āvuso` here; extra row (not the known `āvuso` grammar-tag item at line 97) | Delete the `āvuso` row at line 410 | 8 |
| sn-35/35-232.md:475 | `āvuso \| ind \| masc.voc.sg` | Text line 442 reads `na mano dhammānaṃ` with no `āvuso` here; extra row | Delete the `āvuso` row at line 475 | 8 |
| sn-35/35-232.md:638 | `āvuso \| ind \| masc.voc.sg` | Text line 605 reads `na mano dhammānaṃ` with no `āvuso` here; extra row | Delete the `āvuso` row at line 638 | 8 |
| sn-35/35-246.md:182 | `\| 36426 \| nāma \| ind \| \| \| \|` | Table row for `nāma`, but the passage it analyses (line 167: "ayaṃ kho sā, bhante, vīṇā yassā") has no `nāma`; the row also has empty Grammar and English cells | Delete the row | 8 |
| sn-35/35-246.md:326 | `\| 65197 \| \#sotāya \| noun\>adj \| fem.instr.sg \| with a current \| \|` | Compound-member row gives the inflected bahubbīhi ending of the whole word (line 324); the member is DPD sota 1.1 (masc) "current", which has no fem. form | `\| 65197 \| \#sota \| noun \| masc \| current \| \|` | 7 |
| sn-35/35-247.md:412 | `\| \| piyarūpe \| adj \| nt.loc.sg \|` | Stray copy of the `piyarūpe` row; the text (line 399) has `atha kho yo nesaṃ`, so the row for `yo` is missing (DPD ya 2.1 pron "whoever; whatever; whichever") | Replace the row with: `\| \| yo \| pron \| masc.nom.sg \| whichever; which \| \|` | 9 |
| sn-35/35-247.md:210 | `\#appiya \| noun \| nt.` | DPD has no neuter noun `appiya` (appiya 1, 3 adj; appiya 2 masc "enemy"); the parallel member `#piya` (line 205) is `adj` and the compound is adj | `\#appiya \| adj \| nt \| unpleasant; disagreeable` (DPD lookup: whether ID 7110 is appiya 3) — DPD 2026-11-26: ID 7110 = appiya 1 (adj, "not dear; unloved; disliked"); appiya 3 (adj, "unpleasant; disagreeable") is ID 7112 | 8 |
| sn-56/56-21.md:103 | `\| 32908 \| Dukkhanirodhagāminiyā \| adj \| fem.gen.sg \|` | The word occurs once in the Pāḷi (:89) but has two rows (:103 without construction, :104 with). | Delete the row at :103 (capitalise :104 if the capitals convention is kept) | 9 |
| sn-56/56-37.md:50 | `\| 17896 \| etaṃ \| pron \| nt.nom.sg \| this \| \|` | Passage at :37 has `etaṃ pubbaṅgamaṃ etaṃ pubbanimittaṃ`; the table has only one `etaṃ` and no `pubbaṅgamaṃ` (DPD `pubbaṅgama 2` nt "forerunner") | Insert after :50: `\| 71833 \| pubbaṅgamaṃ \| noun \| nt.nom.sg \| forerunner (of) [lit: going before] \| dutiyā tappurisa (or kammadhāraya) \|` and `\| 17896 \| etaṃ \| pron \| nt.nom.sg \| this \| \|` — DPD 2026-11-26: pubbaṅgama 2 is nt, alutta dutiyā tappurisa (pubbaṃ + gama) | 9 |
| sn-56/56-38.md:73, 98 | `N’eva andhakāratamaṃ tadā hoti` `\| 5906 \| Andhatamaṃ \| noun \|` | Passage has `andhakāratamaṃ`, its table row at :98 has `Andhatamaṃ` (DPD `andhatama` nt; no `andhakāratama` headword) | `N’eva andhatamaṃ tadā hoti` (after CST check) — CST 2026-11-26: s0305m.mul.txt:2644 reads `neva andhakāratamaṃ tadā hoti na andhakāratimisā` in this passage, so the text matches CST; only the table row `andhatamaṃ` differs | 7 |
| sn-56/56-42.md:80 | `\| 65088 \| \#sokāya (ca) \| noun \| masc.dat.sg \|` | the compound `soka-parideva-dukkha-domanass’upāyāsasaṃvattanikesu` has member rows only and no headword row, unlike `jātisaṃvattanikesu` (:65) and the `…papātaṃ` compound (:178); DPD has no headword for the compound | insert before this row: `\| \| soka-parideva-dukkha-domanass’upāyāsasaṃvattanikesu \| adj \| masc.loc.pl \| leading to grief, lamentation, suffering, dejection, [and] affliction \| catutthī tappurisa (with dvanda compounds internal) \|` | 7 |
| sn-56/56-42.md:106 | `\| 65088 \| \#sokāya (ca) \| noun \| masc.dat.sg \|` | same: no headword row for `soka-…-upāyāsasaṃvattanikesu` | insert the same headword row (masc.loc.pl) before this row | 7 |
| sn-56/56-42.md:126 | `\| 65088 \| \#sokāya (ca) \| noun \| masc.dat.sg \|` | same: no headword row for `soka-…-upāyāsasaṃvattanike` | insert `\| \| soka-parideva-dukkha-domanass’upāyāsasaṃvattanike \| adj \| masc.acc.pl \| leading to grief, lamentation, suffering, dejection, [and] affliction \| catutthī tappurisa (with dvanda compounds internal) \|` before this row | 7 |
| sn-56/56-42.md:155 | `\| 65088 \| \#sokāya (ca) \| noun \| masc.dat.sg \|` | same: no headword row for `soka-…-upāyāsasaṃvattanike` | insert the same masc.acc.pl headword row before this row | 7 |
| sn-56/56-47.md:101 | `\| 66551 \| vassasatassa \| noun \| nt.gen.sg \| of one hundred years \| \|` | three `vassasatassa` rows (:101–103) for two words in the text (:91) | delete this row | 9 |
| mn-107-ganakamoggallanasuttam.md:954 | `\| sampajāno \| adj \| masc.nom.sg \|` | The passage (:939) has `thinamiddhā cittaṃ parisodheti`; the table has no row for the ablative `thinamiddhā` (the parallel tables have `byāpādapadosā` :933, `uddhaccakukkuccā` :972) | Add after :954: `\| thinamiddhā \| noun \| nt.abl.sg \| from dullness and drowsiness \| \|` (spelling per the decision on known finding 230) | 8 |
| mn-107-ganakamoggallanasuttam.md:1160 | `\| sukhassa ca \| noun \| nt.gen.sg \| of happiness; comfort \|` | The passage (:1156) begins `puna caparaṃ, bhikkhave, bhikkhu`; the table starts at `sukhassa ca` and has none of these three rows (the tables at :1083–1088 and :1121–1123 have them) | Add before :1160 the rows of :1121–1123 (`puna caparaṃ,`, `bhikkhave`, `bhikkhu`); or, if known finding 239 is confirmed, delete the phrase from :1156 instead | 7 |
| mn-107-ganakamoggallanasuttam.md:928 | `\| \#\#\#pāṇa \| noun \| masc. \| \|` | English cell empty | `living being (lit: breathing)` | 6 |
| mn-107-ganakamoggallanasuttam.md:1242 | `\| \#\#saṃyojanā \| noun \| nt.nom.pl \| fetters; chains; bonds (lit: yoking together) \|` | Member row is nom.pl while its parent `\#bhavasaṃyojanaṃ` (:1240) is nt.acc.sg "the bond" | `\| \#\#saṃyojanaṃ \| noun \| nt.acc.sg \| fetter; chain; bond (lit: yoking together) \|` | 5 |
| mn-107-ganakamoggallanasuttam.md:1773 | `\#attha \| noun \| masc.abl.sg \| for the purpose (of); for the sake (of);` | The form `attha` is not an ablative singular. DPD `jīvikattha` is chaṭṭhī tappurisa > bahubbīhi (jīvikāya + attha), and the member is `attha 1.3` masc "purpose; goal"; the sibling bahubbīhi members in this file carry the plural of the whole (`\#vīriyā`, `\#cittā`). The gloss also ends in a stray `;`. | `\#atthā \| noun \| masc.nom.pl \| purpose; goal` | 7 |
| mn-107-ganakamoggallanasuttam.md:1818 | `\#vīriyā \| noun \| masc.nom.pl \| effort; energy; might` | DPD `vīriya` is nt; the same member at line 1892 is tagged `nt`. | `\#vīriyaṃ \| noun \| nt.nom.sg \| effort; energy; might` (or `\#vīriyāni \| noun \| nt.nom.pl` to keep the plural used by the sibling members) | 8 |
| mn-107-ganakamoggallanasuttam.md:1892 | `\#vīriya \| noun \| nt.nom.pl \| energy` | The cell shows the stem `vīriya`, which is not a neuter nominative plural. | `\#vīriyaṃ \| noun \| nt.nom.sg \| energy` (or `\#vīriyāni \| noun \| nt.nom.pl \| energy` to match `\#cittā` nt.nom.pl at line 1903) | 7 |
| mn-107-ganakamoggallanasuttam.md:1830 | `eḷamūgā \| adj \| masc.nom.pl \| stupid as sheep` | One word, two analyses: here `adj` "stupid as sheep", but `aneḷamūgā` (line 1905) is `noun` "not drivelling idiots". DPD agrees with line 1905: `eḷamūga` masc, kammadhāraya eḷā + mūga, "drooling fool; drivelling idiot"; `aneḷamūga` masc. The translation at line 1839 ("dumb as sheep") follows this row. | `eḷamūgā \| noun \| masc.nom.pl \| drooling fools; drivelling idiots`, and "drivelling idiots" for "dumb as sheep" at line 1839 | 7 |
| mn-107-ganakamoggallanasuttam.md:1954 | `paramajjadhammesu \| sandhi \| \| highest among` | A compound (`parama` + `ajja` + `dhamma`, members at lines 1955–1957) is labelled `sandhi`, with no grammar and no compound type. Other compounds in the file carry their own POS and case. DPD has no headword `paramajjadhamma`. | `paramajjadhammesu \| noun \| masc.loc.pl \| highest among` (compound type: DPD lookup `paramajjadhamma`) | 6 |
| mn-107-ganakamoggallanasuttam.md:1987 | `vā \| ind \| conj \| or` | Extra row: the passage (line 1972) has "mūḷhassa vā maggaṃ ācikkheyya", with one `vā` (row 1985). There is no `vā` between `maggaṃ` and `ācikkheyya`. | Delete the row at line 1987 | 9 |

### C. Translation and gloss problems

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| sn-22/22-58.md:206 | `pacchāsamannāgatā \| noun \| masc.nom.pl \| \|` | English cell is empty (DPD has no headword) | English `possessed [of it] afterwards` (as in the translation at :224) | 6 |
| sn-22/22-78.md:142 | `pāṇānaṃ \| noun \| masc.gen.pl \| living beings` | genitive plural glossed without "of" (cf. :141 "of the animals") | `of living beings` | 6 |
| sn-35/35-28.md:45 | `nt.instr.sg \| one thousand monks` | Gloss drops the instrumental sense of `bhikkhusahassena` (after `saddhiṃ`); English cell only, the known item on this line is the compound-type cell | `with one thousand monks` | 6 |
| sn-35/35-136.md:70 | `delight in mental objects; phenomena` | Second gloss is a bare noun, not a gloss of `dhammārāmā` | `delight in mental objects; delight in phenomena` | 6 |
| sn-35/35-228.md:48 | `The ocean, the ocean, monks, the unlearned worldling speaks.` | Reads as if the worldling speaks the ocean; `bhāsati` here means "says/speaks of" with the quoted word as object (DPD bhāsati 1.1: "speaks; talks (about); says") | `The unlearned worldling, monks, speaks of the ocean, the ocean.` | 6 |
| sn-35/35-232.md:251 | `But [rather] the harness by which they are yoked together` | Translation drops `ekena` and `yottena vā` (one harness or yoke-tie) | `But [rather] the one harness or yoke-tie by which they are yoked together` | 6 |
| sn-35/35-241.md:238 | `thus, indeed, monks, you will be slanting toward nibbāna` | "indeed" renders `hi`, which is in the log sentence (`evaṃ hi so`, line 107) but not here (`evaṃ tumhe, bhikkhave`, line 179) | `thus, monks, you will be slanting toward nibbāna` | 7 |
| sn-56/56-31.md:121 | `directly knowing; understanding experientially; has been directly known` | An absolutive is active; "has been directly known" is a passive gloss not in DPD (`abhiññāya` ger: "directly knowing; understanding experientially") | `directly knowing; understanding experientially` | 8 |
| sn-56/56-44.md:54 | `(lit: it is not possible [that] this exists)` | the "lit." repeats the free rendering; the table glosses `ṭhānaṃ` "reason; ground" (DPD ṭhāna 02 "reason; grounds") and `vijjati` "exists" | `(lit: this ground does not exist)` | 6 |
| mn-107-ganakamoggallanasuttam.md:958 | `he dwells with a mind free from dullness and drowsiness` | `vigatathinamiddho` describes the monk; "with a mind" is not in the Pāḷi (carried over from `vigatābhijjhena cetasā`, :911) | `he dwells free from dullness and drowsiness` | 6 |
| mn-107-ganakamoggallanasuttam.md:1261 | `\| satisampajaññāya \| noun \| nt.dat.sg \| mindful attentiveness \| dvanda \|` | The dative is not rendered ("for"); the gloss itself matches DPD `satisampajañña` ("mindful attentiveness") | `for mindful attentiveness` | 6 |
| mn-107-ganakamoggallanasuttam.md:1335 | `attain the unchanging [goal] — nibbāna` | `accantaṃ niṭṭhaṃ` is glossed "final; complete; ultimate; absolute" + "aim; goal" (:1328–1329) and translated "final goal" at :1311; "unchanging" is not among the glosses | `attain the final goal — nibbāna` | 5 |
| mn-107-ganakamoggallanasuttam.md:1390 | `attain the unchanging goal — nibbāna` | Same: "unchanging" against "final" at :1311 and the glosses at :1383 | `attain the final goal — nibbāna` | 5 |

### D. English typos and grammar

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| sn-35/35-60.md:71 | `fully understood by me....**` | Four full stops | `fully understood by me…**` | 6 |
| sn-35/35-232.md:113 | `How is it, friend Sāriputta [that]` | Missing comma after the vocative | `How is it, friend Sāriputta, [that]` | 6 |
| sn-56/56-13.md:98 | `It should be answered: ‘The five aggregates of clinging;` | Opening quote is never closed. | Close after the list: `…the aggregate of consciousness that is clung to.’ This is called…` | 7 |
| sn-56/56-33.md:90 | `suffering…the noble truth` | No spaces around the ellipsis | `suffering … the noble truth` | 7 |
| sn-56/56-47.md:3 | `Seyyathāpi, bhikkhave, puriso mahāsamudde` | the speech closes with `paveseyyā”ti?` but has no opening quote | `“Seyyathāpi, bhikkhave, puriso mahāsamudde` | 6 |
| sn-56/56-47.md:7 | `Yadi nūna, bhante, kadāci` | closes with `accayenā”ti.` but has no opening quote | `“Yadi nūna, bhante, kadāci` | 6 |
| sn-56/56-47.md:23 | `Seyyathāpi, bhikkhave, puriso mahāsamudde` | no opening quote for the speech closed by `paveseyyā”ti?` | `“Seyyathāpi, bhikkhave, puriso mahāsamudde` | 6 |
| sn-56/56-47.md:75 | `Yadi nūna, bhante, kadāci` | no opening quote for the speech closed by `accayenā”ti.` | `“Yadi nūna, bhante, kadāci` | 6 |
| sn-56/56-49.md:3 | `Seyyathāpi, bhikkhave, puriso sinerussa` | the speech closes with `sinerupabbatarājā”ti?` but has no opening quote | `“Seyyathāpi, bhikkhave, puriso sinerussa` | 6 |
| sn-56/56-49.md:5 | `Etadeva, bhante, bahutaraṃ` | the reply closes with `upanikkhittā”ti.` (line 9) but has no opening quote | `“Etadeva, bhante, bahutaraṃ` | 6 |
| sn-56/56-49.md:19 | `Seyyathāpi, bhikkhave, puriso sinerussa` | no opening quote for the speech closed by `sinerupabbatarājā”ti?` | `“Seyyathāpi, bhikkhave, puriso sinerussa` | 6 |
| sn-56/56-49.md:63 | `Etadeva, bhante, bahutaraṃ` | no opening quote for the reply closed by `upanikkhittā”ti.` (line 65) | `“Etadeva, bhante, bahutaraṃ` | 6 |
| mn-107-ganakamoggallanasuttam.md:888 | `front foremost` | Two glosses run together | `front; foremost` | 6 |
| mn-107-ganakamoggallanasuttam.md:1054 | `only, just even` | Glosses run together | `only; just; even` | 6 |
| mn-107-ganakamoggallanasuttam.md:928 | `(breath, blow)` | Root meaning needs the verb | `(breathe, blow)` | 6 |

### E. Markdown defects that affect rendering

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| mn-107-ganakamoggallanasuttam.md:446 | `So fare along controlling it, guard the organ of sight, achieve control over the organ of sight. (T)` | Second, unbolded translation line with no blank line before the next Pāli passage (line 447), so English and Pāli render as one paragraph; it also duplicates the bold translation at line 444 | Insert a blank line between lines 446 and 447 (owner to decide whether to keep the alternative translation and whether to bold it) — Done 2026-11-26 in mn107:446 (blank line inserted before the Pāḷi passage); left: owner decision whether to keep and bold the alternative (T) translation | 8 |

### F. Convention drift

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| sn-22/22-18.md:3, :59 | `saññā aniccā...` | Three dots, while the translation (line 76) and the other files use `…` | `saññā aniccā…` | 6 |
| sn-22/22-24.md:3, :24, :61 | `abhijānaṃ...` | `...` and `…` mixed in the same passage (line 3: `anabhijānaṃ …` beside `anabhijānaṃ...`) | `…` | 6 |
| sn-22/22-26.md:5, :126 | `... pe ...` | `...` beside `…` in the same passage | `… pe …` | 6 |
| sn-22/22-28.md:9, :96 | `... pe ...` | `...` beside `…` in the same passage | `… pe …` | 6 |
| sn-22/22-63.md:11, 115 | `vedanaṃ … saññaṃ... saṅkhāre ...` | `…` and `...` mixed in one sentence, with uneven spacing; :13 and :152 use `vedanaṃ... saññaṃ... saṅkhāre...` | `vedanaṃ... saññaṃ... saṅkhāre...` | 6 |
| sn-22/22-63.md:150 | `form, Bhante, is bound` | translation uses "Bhante" while the table (:121) and the other translations render `bhante` as "Venerable Sir" | `form, Venerable Sir, is bound` | 6 |
| sn-22/22-71.md:45, 46, 48, 49, 51, 52 | `\#` | sub-members of the members (`ahaṃ`, `kāra`, `mamaṃ`, `kāra`, `mānassa`, `anusayā`) carry the same single `\#` as the members themselves; elsewhere (e.g. 22-63 sub-sub rows, 22-78:28) the second level is `\#\#` | `\#\#` on lines 45, 46, 48, 49, 51, 52 | 6 |
| sn-22/22-71.md:29, 152 | `√ñā + nā + nta` | `jānato` construction stops at `nta` while its pair `passato` (:31, :154) adds `+ to` | `√ñā + nā + nta + to` | 6 |
| sn-22/22-78.md:11 | `santāsaṃ āpajjanti` | full-text line ends without punctuation before the devas' speech; the same sentence at :219 ends `āpajjanti:` | `santāsaṃ āpajjanti:` | 6 |
| sn-22/22-78.md:5 | `suṇanti; yebhuyyena` | the same sentence at :57 has `suṇanti, yebhuyyena`; the `ye … suṇanti` clause is relative, so the comma fits | `suṇanti, yebhuyyena` | 6 |
| sn-22/22-82.md:426 | `rūpakkhandho \| noun \| masc.nom.sg \| form aggregate \| kammadhāraya? \|` | Query mark left in the compound type; DPD gives the sibling saññā-/saṅkhāra-/viññāṇakkhandha as chaṭṭhī tappurisa, so plain `kammadhāraya` (as at :493, :537) may itself be wrong | DPD lookup: rūpakkhandha; drop the `?` and use DPD's compound type | 6 |
| sn-22/22-82.md:400 | `yā kāci vedanā... yā kāci saññā ... ye keci saṅkhārā...` | Three-dot ellipsis, inconsistently spaced; :349 and :523 in the same file use `…` | `yā kāci vedanā … yā kāci saññā … ye keci saṅkhārā …` | 6 |
| sn-22/22-94.md:131 | `[of] which I, too, say: it does not exist.` | Lower-case quoted clause; all other quotes start `It` | `[of] which I, too, say: It does not exist.` | 6 |
| sn-22/22-94.md:163 | `atthi \| verb \| pr.3rd.sg \| it exists` | Same word glossed `it is; it exists` on lines 63, 147, 179, 191 | `atthi \| verb \| pr.3rd.sg \| it is; it exists` | 6 |
| sn-35/35-93.md:67 | `vipariṇām**ino** \| adj \| nt.nom.pl?` | Bold inside the Pāḷi cell and a query mark left in the Grammar cell; the same form is tagged plainly at 189, 212, 239. Not the known `35-93:50` item, which is the untranslated clause in the translation | `vipariṇāmino \| adj \| nt.nom.pl` | 6 |
| sn-35/35-93.md:68 | `aññathābhāv**ino** \| adj \| nt.nom.pl?` | Bold inside the Pāḷi cell and a query mark left in the Grammar cell. Not the known `35-93:50` item, which is the untranslated clause in the translation | `aññathābhāvino \| adj \| nt.nom.pl` | 6 |
| sn-35/35-232.md:9 | `saṃyojanaṃ... . na mano` | Pe-ellipsis written `... .` (dots, space, full stop); line 35 writes the same gap as ` ... ` | `saṃyojanaṃ ... na mano` | 5 |
| sn-35/35-232.md:21 | `saṃyojanaṃ... . na mano` | Same `... .` ellipsis drift as line 9 | `saṃyojanaṃ ... na mano` | 5 |
| sn-35/35-232.md:29 | `dukkhakkhayāya... .` | Same `... .` ellipsis drift as line 9 | `dukkhakkhayāya ...` | 5 |
| sn-35/35-232.md:113 | `eye?...[Is]` | Three dots and no spaces; the other translations use `…` | `eye? … [Is]` | 6 |
| sn-35/35-232.md:116 | `saṃyojanaṃ... . na mano` | Same `... .` ellipsis drift as line 9 | `saṃyojanaṃ ... na mano` | 5 |
| sn-35/35-232.md:254 | `saṃyojanaṃ... . na mano` | Same `... .` ellipsis drift as line 9 | `saṃyojanaṃ ... na mano` | 5 |
| sn-35/35-232.md:338 | `paññāyati sammā dukkhakkhayāya` | Sentence has no closing punctuation; the same sentence at line 29 ends in `... .` | `paññāyati sammā dukkhakkhayāya.` | 6 |
| sn-35/35-247.md:21 | `nirujjhanti... .` | Ellipsis attached to the word plus a stray full stop; elsewhere ` ... ` (line 51) | `nirujjhanti ...` | 6 |
| sn-35/35-247.md:61 | `nirujjhanti... .` | Ellipsis attached to the word plus a stray full stop | `nirujjhanti ...` | 6 |
| sn-35/35-247.md:471 | `nirujjhanti... .` | Ellipsis attached to the word plus a stray full stop | `nirujjhanti ...` | 6 |
| sn-35/35-247.md:37 | `atha kho, te, bhikkhave` | Extra comma after `kho`; the repeat at line 71 has `atha kho te, bhikkhave` | `atha kho te, bhikkhave` | 7 |
| sn-35/35-247.md:346 | `atha kho, te, bhikkhave` | Extra comma after `kho`; line 564 has `atha kho te, bhikkhave` | `atha kho te, bhikkhave` | 7 |
| sn-56/56-25.md:25 | `√dis + a + nta + to` | `passato` rows add the case ending (`+ to`: :25, :35, :52, :59, :75, :84, :93) while `jānato`, `ajānato`, `apassato` rows (:22, :30, :31, :34 …) stop at `nta`. | `√dis + a + nta` on every `passato` row | 7 |
| sn-56/56-31.md:147 | `kammadhāraya+kā` | Construction cell carries a stray `+kā` suffix not used elsewhere in the file (the known item for :142–147 covers only the Grammar cells) | `kammadhāraya` | 6 |
| sn-56/56-38.md:91 | `\| \| \#pātur \| ind \| \| manifest; visible; open \|` | Same member of the same compound as :36 (`45441 \| \#pātu \| … in front; visible; open`): different spelling, gloss and no ID; DPD `pātu` ind "in front; visible; open" | `\| 45441 \| \#pātu \| ind \| \| in front; visible; open \|` | 8 |
| sn-56/56-38.md:133 | `\| 35347 \| na \| ind \| prefix \| does not \|` | Other `na` rows (e.g. :30) use ID 35345 with `neg`; here `na` is the negative particle of `n’uppajjati`, not a compound prefix (DPD `na 3` prefix is "in comps") | `\| 35345 \| na \| ind \| neg \| not \| \|` | 6 |
| sn-56/56-29.md:3 | `ariyasaccāni... . Imesaṃ` | Stray full stop after the ellipsis | `ariyasaccāni ... Imesaṃ` | 7 |
| sn-56/56-42.md:21, 210 | `saṅkhāresu nābhiramanti... . Te` | stray ` .` after the ellipsis (also after `nābhisaṅkharonti...` on the same lines) | `saṅkhāresu nābhiramanti... Te` (and `nābhisaṅkharonti... Te`) | 7 |
| sn-56/56-42.md:259 | `who clearly understand as it really is: ‘This is suffering’` | `yathābhūtaṃ` rendered "as it really is" here (twice) but "as it truly is" in the table and every other translation in the file | `who clearly understand as it truly is: ‘This is suffering’` (and `who understand as it truly is` later in the line) | 6 |
| sn-56/56-44.md:21, 146 | `yo evaṃ vadeyya: ‘Ahaṃ dukkhaṃ` | colon before the quotation here; a comma in all other instances of `vadeyya, ‘Ahaṃ` | `yo evaṃ vadeyya, ‘Ahaṃ dukkhaṃ` | 6 |
| mn-107-ganakamoggallanasuttam.md:216 | `satampi \| sandhi` | Sandhi row without the apostrophe the file uses in the same pattern (`imesam’pi` 113, `amhākam’pi` 149, `imasmim’pi` 234) | `satam’pi` | 6 |
| mn-107-ganakamoggallanasuttam.md:489 | `yatvādhikaraṇamenaṃ \| ind` | Same word is a `sandhi` row with three `\#` members at lines 414–417; here it is `ind` with the parts in the Construction column | `sandhi` plus the member rows of lines 415–417 | 7 |
| mn-107-ganakamoggallanasuttam.md:78 | `the brahman Ganaka-Moggallana` | Third spelling of the name (no diacritics at all); "brahman" lower case here, "Brahman" at lines 37, 44, 72 | `the Brahman Gaṇaka-Moggallāna` — Done 2026-11-26 in mn107:78 (name → Gaṇaka-Moggallāna); left: `brahman` → `Brahman` capitalisation (file uses both) | 7 |
| mn-107-ganakamoggallanasuttam.md:311, :378, :382, :528, :532, :616, :620 | `the Tathagata` | `Tathagata` without diacritics beside `the Tathāgata` at line 302 | `the Tathāgata` | 8 |
| mn-107-ganakamoggallanasuttam.md:725 | `the Tathagata instructs him further` | No diacritics; `Tathāgata` at :721 and :812 | `the Tathāgata instructs him further` | 8 |
| mn-107-ganakamoggallanasuttam.md:1364 | `nibbana exists, [and], the way leading to nibbana exists` | `nibbana` twice without the macron; `nibbāna` at :1311, :1335, :1390 | `nibbāna` in both places | 8 |
| mn-107-ganakamoggallanasuttam.md:766 | `\| sampajāna-kārī \|` | Hyphen inside the Pāḷi word; the passage (:758) and all other rows have `sampajānakārī` | `\| sampajānakārī \|` | 9 |
| mn-107-ganakamoggallanasuttam.md:766 | `\| sampajāna-kārī \| noun \| masc.nom.sg \|` | POS `noun`; DPD `sampajānakārī` is adj, and the same word is `adj` at :739 and :744 | `adj` | 8 |
| mn-107-ganakamoggallanasuttam.md:747 | `\| sampajānakārī \| noun \| masc.nom.sg \|` | POS `noun`; DPD `sampajānakārī` adj, and the same word in the same sentence is `adj` at :739 and :744 | `adj` | 8 |
| mn-107-ganakamoggallanasuttam.md:754 | `\| sampajānakārī \| noun \| masc.nom.sg \|` | POS `noun` against DPD adj and `adj` at :739, :744 | `adj` | 8 |
| mn-107-ganakamoggallanasuttam.md:777 | `\| sampajānakārī \| noun \| masc.nom.sg \|` | POS `noun` against DPD adj and `adj` at :739, :744 | `adj` | 8 |
| mn-107-ganakamoggallanasuttam.md:792 | `\| sampajānakārī \| noun \| masc.nom.sg \|` | POS `noun` against DPD adj and `adj` at :739, :744 | `adj` | 8 |
| mn-107-ganakamoggallanasuttam.md:738 | `pati√kam･1 a (go)+ta+e` | The assimilation `(m \> n)` given for the same verb at :737 and :879 is missing. (The prefix `pati` agrees with DPD `paṭikkanta` construction pati + √kam + ta; `paṭi` at :879 is the variant) | `pati√kam･1 a (go)(m \> n)+ta+e` | 6 |
| mn-107-ganakamoggallanasuttam.md:883 | `√uj×1 a (be straight)` | `×` instead of the `･` used in every other root reference | `√uj･1 a (be straight)` | 6 |
| mn-107-ganakamoggallanasuttam.md:1204 | `√khi×1 a (live, abide peacefully)` | `×` instead of `･` | `√khi･1 a (live, abide peacefully)` | 6 |
| mn-107-ganakamoggallanasuttam.md:1083 | `\| puna caparaṃ \| sandhi/ idiom \|` | The same phrase is `idiom` at :1121 (DPD `puna caparaṃ` idiom), with a trailing comma in the Pāḷi cell and no member rows | `idiom` (and one form of the row in both tables) | 5 |
| mn-107-ganakamoggallanasuttam.md:823 | `\| \#āsana (ca) \| noun \| nt.acc.sg \| seat \|` | Compound member written as a stem but tagged with a case; the stem beside it (:822) has gender only. Same at :919 `\#padosa (ca)` masc.acc.sg, :944 `\#thīna (ca)` nt.acc.sg, :1040 `\#sukha (ca)` nt.acc.sg, :1263 `\#sampajañña (ca)` nt.dat.sg | `nt.` (gender only for stem-form members; likewise on the four other lines) | 5 |
| mn-107-ganakamoggallanasuttam.md:1407 | `In that case, Brahman, I will ask` | "Brahman" has a capital here; the translations at lines 1467, 1665 and 1706 write "brahman". | `In that case, brahman, I will ask` | 6 |
| mn-107-ganakamoggallanasuttam.md:1970, 1977, 2001, 2010, 2018, 2041, 2055 | `Master` | "Master Gotama" has a capital from line 1970 to the end; lines 1675, 1685, 1768, 1835, 1839, 1907, 1911, 1918 and 1959 write "master Gotama". | One spelling throughout; `master` is the majority in this file | 7 |

### G. Links

None.

### H. Data to re-verify (forms, references, counts)

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| sn-22/22-18.md:3 | `vedanā kuto niccā bhavissati!` | The full text ends three of the four questions with `!`, but the breakdown (lines 78, 108) uses `?` for the same sentences | Check against CST and use the same mark in the full text and the breakdown | 5 |
| sn-22/22-58.md:36 | `liberated by knowledge; by understanding` | Gloss drift: member `#paññāya` is "by wisdom" (:37) and :105, :111 say "liberated by wisdom"; DPD `paññāvimutta` "liberated by understanding" does not settle knowledge vs wisdom | owner decision: one gloss for `paññāvimutta` in this file, `liberated by wisdom` (as :37, :105, :111, :224) or `liberated by knowledge` | 6 |
| sn-22/22-58.md:45 | `liberated by knowledge; by understanding` | Gloss drift with :105 "liberated by wisdom"; DPD ("liberated by understanding") does not settle it | owner decision, as at :36 | 6 |
| sn-22/22-58.md:73 | `liberated by knowledge; by understanding` | Gloss drift with :105 "liberated by wisdom"; DPD ("liberated by understanding") does not settle it | owner decision, as at :36 | 6 |
| sn-22/22-58.md:82 | `liberated by knowledge; by understanding` | Gloss drift with :105 "liberated by wisdom"; DPD ("liberated by understanding") does not settle it | owner decision, as at :36 | 6 |
| sn-22/22-58.md:49 | `A monk, monks, liberated by knowledge` | Same term translated "liberated by wisdom" at :111 and :224; DPD does not settle it | owner decision, as at :36; if "wisdom", also `is called liberated by wisdom` at the end of the line | 6 |
| sn-22/22-58.md:86 | `A monk, monks, liberated by knowledge` | Same term translated "liberated by wisdom" at :111 and :224; DPD does not settle it | owner decision, as at :36; if "wisdom", also `is called liberated by wisdom` at the end of the line | 6 |
| sn-22/22-63.md:52 | `yaṃ \| pron \| nt.acc.sg \| which; that` | in `yamahaṃ bhagavato dhammaṃ sutvā … vihareyyaṃ` the tag nt.acc.sg fits neither reading: DPD offers `yaṃ 2` (pron, masc fem & nt acc sg; would agree with masc `dhammaṃ`) and `yaṃ 3` (ind, adv "because; since; when"); the translation at :65 has "[so] that" | owner decision: either `pron \| masc.acc.sg \| which` (with `dhammaṃ`) or `ind \| adv \| so that` (DPD yaṃ 3) | 5 |
| sn-22/22-82.md:567 | `idha, bhikkhu, assutavā puthujjano` | The question `kathaṃ nu kho, bhante, sakkāyadiṭṭhi hotīti?` (full text :41) has no Pāli line, table or translation in the line-by-line part; the answer at :567 follows directly after the :523 block | Owner decision: add the question block (Pāli, table, translation) before :567, as for the other questions | 8 |
| sn-22/22-82.md:637 | `idha, bhikkhu, sutavā ariyasāvako` | The question `kathaṃ pana, bhante, sakkāyadiṭṭhi na hotīti?` (full text :45) has no Pāli line, table or translation in the line-by-line part | Owner decision: add the question block (Pāli, table, translation) before :637 | 8 |
| sn-22/22-94.md:48, 59, 78, 94, 111, 123, 142, 159, 175, 187 | `paṇḍitānaṃ \| noun \| masc.dat.pl \| (by) the wise` | Agent of the pp `sammata` is usually read as genitive; the row tags dative while glossing an agent. DPD (atthisammata, natthisammata, paṇḍita) gives no case | Owner decision: `masc.gen.pl` (and `(+gen)` on `natthisammataṃ`/`atthisammataṃ`) or keep `masc.dat.pl` | 5 |
| sn-35/35-70.md:158, 163 | `\| 34809 \| dhammarāgappaṭisaṃvedī \|` | ID 34809 is given both to `dhammappaṭisaṃvedī` (158) and to `dhammarāgappaṭisaṃvedī` (163); one of them is wrong. DPD has `dhammappaṭisaṃvedī 1` (mental phenomena, the sense here), `dhammappaṭisaṃvedī 2` and one `dhammarāgappaṭisaṃvedī`; the saved output gives no IDs | DPD lookup: ID of `dhammappaṭisaṃvedī 1` and of `dhammarāgappaṭisaṃvedī` | 8 |
| sn-35/35-70.md:188, 191 | `\| 34809 \| dhammarāgappaṭisaṃvedī \|` | Same shared ID 34809 for two different compounds | DPD lookup: ID of `dhammappaṭisaṃvedī 1` and of `dhammarāgappaṭisaṃvedī` | 8 |
| sn-35/35-70.md:310, 317 | `\| 34809 \| dhammarāgappaṭisaṃvedī \|` | Same shared ID 34809 for two different compounds | DPD lookup: ID of `dhammappaṭisaṃvedī 1` and of `dhammarāgappaṭisaṃvedī` | 8 |
| sn-35/35-70.md:341, 346 | `\| 34809 \| dhammarāgappaṭisaṃvedī \|` | Same shared ID 34809 for two different compounds | DPD lookup: ID of `dhammappaṭisaṃvedī 1` and of `dhammarāgappaṭisaṃvedī` | 8 |
| sn-35/35-70.md:245, 322 | `\| 9432 \| asantaṃ \| … \| 9428 \| asantaṃ \|` | The same word `asantaṃ` (same tag and gloss) carries two different IDs, 9432 and 9428; DPD has a single headword `asantaṃ` (prp), but the saved output gives no ID | DPD lookup: ID of headword `asantaṃ`, used on both lines | 8 |
| sn-35/35-232.md:335 | `living this holy life would not be discerned` | Translation style: "this holy life" reads `idaṃ` as qualifying masc `brahmacariyavāso`; DPD idaṃ 3 is ind, adv "here; in this case" | owner decision: keep, or `here the living of the holy life would not be discerned` | 5 |
| sn-35/35-232.md:439 | `living this holy life would not be discerned` | Translation style: "this holy life" reads `idaṃ` as qualifying masc `brahmacariyavāso`; DPD idaṃ 3 is ind, adv "here; in this case" | owner decision: keep, or `here the living of the holy life would not be discerned` | 5 |
| sn-35/35-241.md:179 | `na thale ussīdissatha, na manussaggāho gahessati` | In the 2nd-person application the translation (line 238) adds "[you]" as object; Nanda's version has `na maṃ manussaggāho` (line 477), and some editions may read `na vo manussaggāho gahessati` here (unverified, from memory). The same text is at line 9 | verify against CST SN 35.241; if `vo` is present, add it here, at line 9 and as a `vo \| pron \| 2nd.acc.pl` row in the table at line 204 | 4 |
| sn-35/35-246.md:97 | `\| 18142 \| evaṃrajanīyo \|` | Same ID 18142 as `evaṃkamanīyo` (lines 100, 138, 189); one of the two IDs is wrong (saved DPD output gives no IDs) | DPD lookup: IDs of evaṃrajanīya and evaṃkamanīya | 6 |
| sn-35/35-246.md:27, 285 | `yathevayaṃ kiñci vīṇā nāma` | Reading doubtful: editions may have `yathevaṃ yaṃkiñci` (or similar); DPD has no headword `yathevayaṃ` | Verify against CST SN 35.246 | 4 |
| sn-35/35-247.md:493 | `4652 \| upaṭṭhitakāyassati` | Same ID 4652 as `anupaṭṭhitakāyassati` (line 214); one of the two is wrong. Saved DPD output gives no IDs | DPD lookup: ID of `upaṭṭhitakāyassati` — DPD 2026-11-26: upaṭṭhitakāyassati = ID 15575; 4652 = anupaṭṭhitakāyassati | 8 |
| sn-35/35-247.md:494 | `4650 \| \#upaṭṭhita` | Same ID 4650 as `#anupaṭṭhita` (line 215); one of the two is wrong. Saved DPD output gives no IDs | DPD lookup: ID of `upaṭṭhita` — DPD 2026-11-26: 4650 = anupaṭṭhita; upaṭṭhita has IDs 15571–15573, 90213 (sense not settled) | 8 |
| sn-35/35-247.md:540 | `4652 \| upaṭṭhitakāyassati` | Same ID 4652 as `anupaṭṭhitakāyassati` (line 262) | DPD lookup: ID of `upaṭṭhitakāyassati` — DPD 2026-11-26: upaṭṭhitakāyassati = ID 15575; 4652 = anupaṭṭhitakāyassati | 8 |
| sn-35/35-247.md:216 | `\#kāyasati \| sandhi` | `kāyasati` is a compound with member sub-rows, not a sandhi; saved DPD has no `kāyasati` headword | DPD lookup: POS `noun`, `fem`, and its compound type | 6 |
| sn-35/35-247.md:495 | `\#kāyasati \| sandhi` | `kāyasati` is a compound with member sub-rows, not a sandhi; saved DPD has no `kāyasati` headword | DPD lookup: POS `noun`, `fem`, and its compound type | 6 |
| sn-56/56-1.md:5 | `karaṇīyo”ti` | Closing `”` has no opening `“` anywhere in the passage (Pāḷi quote balance is edition-dependent) | Owner decision: drop the `”` (`karaṇīyoti`) or restore the opening `“` per the edition | 6 |
| sn-56/56-1.md:94 | `karaṇīyo”ti` | Closing `”` has no opening `“` (Pāḷi quote balance is edition-dependent) | Owner decision: drop the `”` (`karaṇīyoti`) or restore the opening `“` per the edition | 6 |
| sn-56/56-1.md:3 | `‘idaṃ dukkhanti` | Opening `‘` never closed (the `’` is lost in `dukkhanti`); same for each quoted truth on the line | Owner decision: restore `‘idaṃ dukkhan’ti` style or drop the `‘` | 6 |
| sn-56/56-1.md:5 | `‘idaṃ dukkhanti yogo` | Opening `‘` never closed | Owner decision: restore `‘idaṃ dukkhan’ti` style or drop the `‘` | 6 |
| sn-56/56-1.md:31 | `‘idaṃ dukkhanti` | Opening `‘` never closed | Owner decision: restore `‘idaṃ dukkhan’ti` style or drop the `‘` | 6 |
| sn-56/56-1.md:94 | `‘idaṃ dukkhanti yogo` | Opening `‘` never closed | Owner decision: restore `‘idaṃ dukkhan’ti` style or drop the `‘` | 6 |
| sn-56/56-7.md:7, 81 | `‘idaṃ dukkhanti vitakkeyyātha` | Opening ‘ never closed: the closing ’ before `ti` was dropped (SuttaCentral style `‘idaṃ dukkhan’ti`). | `‘idaṃ dukkhan’ti vitakkeyyātha` (check source edition; or drop the ‘ throughout) | 6 |
| sn-56/56-7.md:9, 82 | `dukkhasamudayoti vitakkeyyātha … dukkhanirodhoti vitakkeyyātha … paṭipadāti vitakkeyyātha` | Same unclosed ‘ before each quoted statement (`‘ayaṃ dukkhasamudayoti`, `‘ayaṃ dukkhanirodhoti`, `‘ayaṃ dukkhanirodhagāminī paṭipadāti`). | Close each as `…’ti` (e.g. `‘ayaṃ dukkhanirodho’ti`) per the source edition | 6 |
| sn-56/56-13.md:7, 56 | `‘Pañcupādānakkhandhātissa vacanīyaṃ` | Opening ‘ never closed; the closing ’ before `tissa` was dropped. | `‘Pañcupādānakkhandhā’tissa vacanīyaṃ` (check source edition) | 6 |
| sn-56/56-13.md:7, 11, 13, 17, 56, 101, 148, 181 | `vuccati, bhikkhave, ‘` | `Idaṃ vuccati, bhikkhave, ‘… ariyasaccaṃ.` opens a quote that is never closed. | Close as `‘… ariyasaccan’ti` per the source edition, or drop the ‘ | 6 |
| sn-56/56-25.md:7, 42 | `dukkhanti, bhikkhave, jānato` | `‘Idaṃ dukkhanti` (opened at :5 and :42) lost the closing ’ before `ti`. | `‘Idaṃ dukkhan’ti` (check source edition) | 6 |
| sn-56/56-25.md:9, 43 | `dukkhasamudayoti jānato passato` | `‘Ayaṃ dukkhasamudayoti` (opened at :7 and :42) lost the closing ’ before `ti`. | `‘Ayaṃ dukkhasamudayo’ti` per the source edition | 6 |
| sn-56/56-25.md:11, 66 | `dukkhanirodhoti jānato passato` | `‘Ayaṃ dukkhanirodhoti` lost the closing ’ before `ti`. | `‘Ayaṃ dukkhanirodho’ti` per the source edition | 6 |
| sn-56/56-25.md:13, 67 | `paṭipadāti jānato passato` | `‘Ayaṃ dukkhanirodhagāminī paṭipadāti` (opened at :11 and :66) lost the closing ’ before `ti`. | `‘Ayaṃ dukkhanirodhagāminī paṭipadā’ti` per the source edition | 6 |
| sn-56/56-7.md:46 | `\| 21931 \| kissa \| pron \| masc.dat.sg \|` | The same word in the same phrase `Taṃ kissa hetu?` has ID 21931 here and 21930 at :124, both tagged dat.sg. DPD `kissa 1` is dat ("for what reason?; why?"), `kissa 2` gen; the saved DPD output has no IDs, so which ID is `kissa 1` is not known. | DPD lookup `kissa 1` ID; use it on both rows, keeping `masc.dat.sg` | 6 |
| sn-56/56-27.md:3 | `tasmā ‘ariyasaccānīti vuccanti` | Opening quote with no closing quote before `ti`; quote placement is edition-dependent | Check the source edition; if it closes the quote: `tasmā ‘ariyasaccānī’ti vuccanti` | 6 |
| sn-56/56-27.md:36 | `tasmā ‘ariyasaccānīti vuccanti` | Same unclosed quote; edition-dependent | Check the source edition; if it closes the quote: `tasmā ‘ariyasaccānī’ti vuccanti` | 6 |
| sn-56/56-28.md:3 | `tasmā ‘ariyasaccānīti vuccanti` | Same unclosed quote; edition-dependent | Check the source edition; if it closes the quote: `tasmā ‘ariyasaccānī’ti vuccanti` | 6 |
| sn-56/56-31.md:15 | `‘Idaṃ dukkhanti` | Unclosed quote; edition-dependent | Check the source edition; if it closes the quote: `‘Idaṃ dukkhan’ti` | 6 |
| sn-56/56-31.md:165 | `‘Idaṃ dukkhanti` | Unclosed quote; edition-dependent | Check the source edition; if it closes the quote: `‘Idaṃ dukkhan’ti` | 6 |
| sn-56/56-31.md:17, 166 | `‘ayaṃ dukkhasamudayoti mayā akkhātaṃ` | Same unclosed quotes (three per line: `dukkhasamudayoti`, `dukkhanirodhoti`, `paṭipadāti`); edition-dependent | Check the source edition; if it closes the quotes: `‘ayaṃ dukkhasamudayo’ti`, `‘ayaṃ dukkhanirodho’ti`, `‘ayaṃ dukkhanirodhagāminī paṭipadā’ti` | 6 |
| sn-56/56-31.md:5 | `Appamattakāni, bhante, bhagavatā` | Closing `”ti` with no opening quote (the translation at :102 has one); edition-dependent | Check the source edition; if it opens the quote: `“Appamattakāni, bhante, bhagavatā` | 6 |
| sn-56/56-31.md:80 | `Appamattakāni, bhante, bhagavatā` | Closing `”ti` with no opening quote; edition-dependent | Check the source edition; if it opens the quote: `“Appamattakāni, bhante, bhagavatā` | 6 |
| sn-56/56-34.md:3 | `Āditte, bhikkhave, cele vā sīse vā` | Closing `”ti` with no opening quote (translation :37 has one); edition-dependent | Check the source edition; if it opens the quote: `“Āditte, bhikkhave, cele vā sīse vā` | 6 |
| sn-56/56-34.md:5 | `Āditte, bhante, cele vā sīse vā` | Closing `”ti` (:9) with no opening quote; edition-dependent | Check the source edition; if it opens the quote: `“Āditte, bhante, cele vā sīse vā` | 6 |
| sn-56/56-34.md:21 | `Āditte, bhikkhave, cele vā sīse vā` | Closing `”ti` with no opening quote; edition-dependent | Check the source edition; if it opens the quote: `“Āditte, bhikkhave, cele vā sīse vā` | 6 |
| sn-56/56-34.md:39 | `Āditte, bhante, cele vā sīse vā` | Closing `”ti` (:41) with no opening quote; edition-dependent | Check the source edition; if it opens the quote: `“Āditte, bhante, cele vā sīse vā` | 6 |
| sn-56/56-42.md:34 | `\| \| Ye hi keci \| pron (gen.) \| \| whatever \| \|` | POS `gen. pron` (now `pron (gen.)`, 2026-11-25) is not a label used anywhere else; the row duplicates the three member rows that follow, which carry no `#` | owner decision: drop the row or relabel it (e.g. POS `idiom`) and mark the member rows with `#` | 5 |
| mn-107-ganakamoggallanasuttam.md:103 | `pacchimasopānakaḷevarā: imesampi` | Colon after `kaḷevarā` and after `ajjhene` in the Pāli passage; the source edition may have `;` in both places, and the parallel sentences end `issatthe.` / `saṅkhāne.` | Check against the source edition; if confirmed, `pacchimasopānakaḷevarā; imesampi … ajjhene;` | 5 |
| mn-107-ganakamoggallanasuttam.md:428 | `tassa \| pron \| masc.dat.sg \| for that` | `tassa saṃvarāya` can be read as genitive "for the restraint of that [faculty]"; the row reads it as dative and the translation at line 432 as "for that [reason]". Line 500 glosses the same word "to that" | Owner to decide dat or gen; if gen: `gen.sg \| of that [faculty]` here and at line 500, translation "practise for its restraint" | 5 |
| mn-107-ganakamoggallanasuttam.md:470 | `manasā \| noun \| masc.instr.sg` | `mano` tagged masc; saved DPD has only `mana` adj (in comps) and `manindriya` = `mano + indriya` (man**aso**), so the noun's gender is not in the saved output | DPD lookup `mano` (manas group); if nt, `nt.instr.sg` | 5 |
| mn-107-ganakamoggallanasuttam.md:685 | `\#manasi \| noun \| masc.loc.sg` | `mano` tagged masc; saved DPD has only `mana` adj (in comps), so the noun's gender is not in the saved output | DPD lookup `mano` (manas group); if nt, `nt.loc.sg` | 5 |
| mn-107-ganakamoggallanasuttam.md:1926 | `\#kāla \| noun \| masc. \| necklace plant` | The member glosses ("necklace plant" + "fragrant", line 1927) do not add up to the compound gloss at line 1925. DPD has the word as `kāḷānusārī` (no headword `kālānusārī`): masc, dutiyā tappurisa kāḷaṃ + anusārī, "fragrant powder from black sandalwood", so the compound type at line 1925 agrees; the member meanings are not in the saved DPD files. | DPD lookup `kāḷa` and `anusārī` for the member glosses of lines 1926–1927 | 5 |
| mn-107-ganakamoggallanasuttam.md:1945 | `vassikaṃ \| noun \| fem.acc.sg \| jasmine` | Subject of the passive `aggamakkhāyati`, so nominative is expected (cf. `lohitacandanaṃ` nt.nom.sg, line 1936). But DPD has "jasmine" only as fem `vassikā` (nom `vassikā`); `vassika` nt is not in DPD, so changing to `nt.nom.sg` has no support. | DPD lookup: inflections of `vassikā` (is `vassikaṃ` listed as a nominative?), then decide between `fem.acc.sg` and a nominative tag | 5 |

### I. Further details on the material under review

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| mn-107-ganakamoggallanasuttam.md:489 | `yato + adhikaraṇa + enaṃ` | From line 489 to line 538 the Construction column switches to the short SN-style notation (`na + saṃ + √var + ta`, `vi + √nī + a + ti`, `√i + a + hi`), then returns to the full style at line 543. The same words have full-style constructions at lines 419–442, so this block looks pasted from another hand | Rewrite lines 489–538 in the full style, copying from the parallel rows at lines 419–442 and 309 | 7 |
| mn-107-ganakamoggallanasuttam.md:776 | `√kar (r \> m) + ma + e` | Short SN-style construction without root class or meaning (refines the global finding "Two derivation notations": MN 107 mixes both notations) | `√kar･7 o (do, make)(r \> m)+ma+e` | 6 |
| mn-107-ganakamoggallanasuttam.md:704 | `pari + √sudh + \*e + ti` | Short SN-style construction (refines the global finding "Two derivation notations"; the `+ ti` ending on an imperative is covered by the known global finding) | `pari√sudh･3 \*e (be pure)+ \*e \> sodhe (caus)+hi` | 6 |
| mn-107-ganakamoggallanasuttam.md:1333 | `\| nārādhentī”ti. \| verb+ind \| pr.3rd.pl \|` | SN-style `verb+ind` row inside MN 107 (refines the convention finding "Sandhi": MN 107 also mixes sandhi conventions); the same word at :1307–1309 is a `sandhi` row with `\#nārādhenti` (pr.caus.3rd.pl) and `\#iti` member rows | `\| nārādhentī”ti. \| sandhi \| \| “...do not obtain/accomplish…” \| \|` plus the member rows of :1308–1309 | 6 |
| mn-107-ganakamoggallanasuttam.md:1388 | `\| nārādhentī”ti? \| verb+ind \| pr.3rd.pl \|` | Same: `verb+ind` and `pr.3rd.pl` against `sandhi` and `pr.caus.3rd.pl` at :1307–1308 | `\| nārādhentī”ti? \| sandhi \| \| “...do not obtain/accomplish…” \| \|` plus the member rows of :1308–1309 | 6 |
