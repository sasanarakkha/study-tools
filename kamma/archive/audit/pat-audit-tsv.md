# Pātimokkha word-by-word: audit of the TSV

Closed on 2026-12-30: 660 rows were taken over in `kamma/audit/units/patimokkha.md`, 5 were dropped. The rows stay here because `(old: A-005)` there means category A, fifth row of this file.

Audit of `data/patimokkha_word_by_word.tsv`, reworked on 2026-12-25. Every open row of the earlier list (written 2026-11-10, last changed 2026-11-27) was checked again against the current TSV and DPD, and the whole TSV was compared with DPD for new findings. **Nothing in this list has been applied.**

## How to read

- `Location` is the physical line in the TSV on 2026-12-25 (cells in quotes can span lines, so it is not the record number). Lines move when rows are added or deleted. Then find the row by the rule code and the word at the start of `Problem`, and by the text in `Current`. Apply rows that insert or delete lines last, from the bottom up.
- `Current` is the text of the first listed line, sometimes shortened. In rows with several lines the other cells have the same problem, not always the same text.
- `Problem` starts with the rule code (column `abbrev`) and the word; long lists name the first four and the total.
- `Suggested` can name several cells of one row (pos, grammar, construction …). No cell is edited by two rows.
- `Conf.` runs from 1 to 10. Below 8, check before changing. Rows marked "owner decision" need an answer first.
- Rules behind the list: DPD for grammar, roots and compounds; root meanings exactly as DPD `root_meaning`; `bhagavā` = "the Blessed One"; supplied words in square brackets; UK spelling (`kamma/edits/common.md`).
- No edition was opened for this audit. Rows about the Pāḷi reading say "check the edition".
- `Cells` in the summary counts the listed lines times the columns named, so it is an upper estimate of the edits.

## Summary

| Category | Rows | Cells | Conf. ≥ 8 |
| --- | --- | --- | --- |
| A. Pāli and grammar content errors | 56 | 294 | 35 |
| B. Rows that disagree with DPD or with each other | 418 | 1941 | 257 |
| C. Translation and gloss problems | 78 | 307 | 13 |
| D. English typos and grammar | 27 | 77 | 15 |
| E. Markdown defects that affect rendering | 7 | 265 | 4 |
| F. Convention drift | 61 | 1356 | 13 |
| G. Links | 0 | 0 | 0 |
| H. Data to re-verify and owner decisions | 18 | 146 | 0 |
| I. Further details on the material under review | 0 | 0 | 0 |
| **Total** | **665** | **4386** | **337** |

## A. Pāli and grammar content errors

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| patimokkha_word_by_word.tsv:15, 453, 2241, 2287, 2342, 2898, 3962, 3981, 4552, 4655, 4677, 4710, 4787, 4928, 5478, 5556, 5601, 5650 | `masc voc sg or pl of āyasmant` | NI `āvuso`, PA 4 `āvuso`, NP 10 `āvuso`, NP 27 `āvuso` … (18 rows): DPD āvuso is an indeclinable vocative, not an inflected form of āyasmant | pos `ind`, grammar `voc sg & pl`, construction `āyasmanto > āyas(mant)o > āvuso` | 8 |
| patimokkha_word_by_word.tsv:36 | `masc acc sg of kalla` | NI `kallaṃ`: member of a compound tagged `nt nom sg` (32); DPD pattakalla `patta + kall<b>aṃ</b>` | `nt acc sg of kalla` | 5 |
| patimokkha_word_by_word.tsv:454 | `imperf, 1st sg of avaca, from vacati` | PA 4 `avacaṃ`: lemma and label are out of pattern: 1426 has `imperf 3rd sg of vacati`; DPD avacaṃ `a + vaca + aṃ` | grammar `imperf 1st sg of vacati`, base `√vac + a > vaca`, construction `a + vaca + aṃ` | 7 |
| patimokkha_word_by_word.tsv:591 | `√añc (distinguish)` | SA 2 `aṅgassa`: DPD aṅga is from `√añj 1`; `√añc` has another meaning | root `√añj (distinguish)`, construction `√añj > aṅg + a` | 8 |
| patimokkha_word_by_word.tsv:687 | `sandhi, pron + fem + ind` | SA 5 `taṃkhaṇikāyapi`: `taṅkhaṇikā` is one adjective (DPD taṅkhaṇika, `adj, comp`), not `taṃ` + `khaṇikāya`; row 688 tags `taṃ` as `masc acc sg`; the literal "in related to that moment" is not English | grammar `sandhi, adj + ind`, construction `taṃkhaṇikāya + api`, literal `even (one) of that moment`; member rows `- taṃkhaṇikāya` (`adj`, `fem loc sg of taṅkhaṇika, comp`), `- - taṃ`, `- - khaṇikāya` | 7 |
| patimokkha_word_by_word.tsv:705 | `masc acc sg of uddesa` | SA 6 `uddesaṃ`: member of `attuddesaṃ`, tagged `fem acc sg` (703, with `kuṭiṃ`) | `fem acc sg of uddesa, from uddisati` | 8 |
| patimokkha_word_by_word.tsv:996, 1003, 1146, 1151, 1282, 1287, 1494, 1499, 4585, 4592 | `of paṭinissajjati` | SA 10 `paṭinissajeyya`, SA 11 `paṭinissajeyyuṃ`, SA 12 `paṭinissajeyya`, SA 13 `paṭinissajeyya` … (10 rows): the form has single `j`: DPD paṭinissajati, `√saj 2 a`; the `jj` spelling is only the variant | grammar `… of paṭinissajati`, root `√saj (relinquish, let loose)`, base `√saj + a > saja`, construction `pati + nī + saja + ti` | 8 |
| patimokkha_word_by_word.tsv:1195, 1239 | `of vakkhati, fut of vacati` | SA 12 `vakkhāmi`, SA 12 `vakkhanti`: other futures name the present (57 `fut 1st sg of uddisati`) | `fut 1st sg of vacati` (1195), `fut 3rd pl of vacati` (1239) | 5 |
| patimokkha_word_by_word.tsv:1244 | `of saṃvaḍḍha` | SA 12 `saṃvaddhā`: the word has `ddh`: DPD saṃvaddha, `√vaddh (grow, increase)`; `ḍḍh` is the variant | grammar `fem nom sg of saṃvaddha, pp of saṃvaddhati`, root `√vaddh (grow, increase)`, construction `saṃ + √vaddh + ta` | 8 |
| patimokkha_word_by_word.tsv:1529, 3076, 3349, 3457, 3640, 3833, 4404, 4415, 4434, 4445, 4469, 4600, 5110 | `from jānanta` | SA `jānaṃ`, NP 30 `jānaṃ`, PC 16 `jānaṃ`, PC 20 `jānaṃ` … (13 rows): adverb "knowingly" is DPD jānaṃ 2, not the participle; 4750 already has the right form | grammar `adv, acc sg of jāna`, construction `jānā + a + aṃ` | 9 |
| patimokkha_word_by_word.tsv:1545 | `chārattaṃ` (compound_type cell empty) | SA `chārattaṃ`: adverb from the digu chāratta (DPD `digu cha + ratt<b>āni</b>`) | grammar `adv, acc sg of chāratta, comp`, type `digu`, compound construction `cha + ratt<b>āni</b>` | 7 |
| patimokkha_word_by_word.tsv:1556 | `masc nom sg of mānatta` | SA `mānatto`: DPD mānatta is nt, as the file has at 1550 | `nt, from māna` | 8 |
| patimokkha_word_by_word.tsv:1704 | `na + [h] + eva` | AN 2 `naheva`: `na h'eva` is analysed twice: 1700 `na` + 1701 `heva` (`hi + eva`, as DPD) already cover it | delete row 1704 | 7 |
| patimokkha_word_by_word.tsv:1821, 1845, 1869, 1923, 1942, 1957, 1978, 2032, 2101, 2173, 2393, 2463, 2479, 2514, 2546, 2579, 2616, 2633, 2653, 2668, 2681, 2699, 2716, 2791, 2830, 2851, 2867, 2958, 2999, 3068, 3082, 3096, 3119, 6711 | `ni + √sajj > sagg + iya` | NP `nissaggiyā`, NP 1 `nissaggiyaṃ`, NP 2 `nissaggiyaṃ`, NP 3 `nissaggiyaṃ` … (34 rows): DPD nissaggiya has the long prefix, and the file itself writes `nī` in nissajjitabba (2727) | `nī + √sajj > sagg + iya` | 8 |
| patimokkha_word_by_word.tsv:1880 | `<b>akāla + cīvara</b>` | NP 3 `akālacīvaraṃ`: whole cell in bold; no `, comp`, no type (DPD akālacīvara kammadhāraya) | construction `akāla + cīvara`, grammar `nt nom sg of akālacīvara, comp`, type `kammadhāraya`, compound construction `akāla + cīvara` | 8 |
| patimokkha_word_by_word.tsv:2263 | `pr 3rd sg of √as` | NP 10 `atthi`: a root where a lemma belongs | `pr 3rd sg of atthi` | 8 |
| patimokkha_word_by_word.tsv:2361, 2373 | `abyayībhāva` | NP 10 `catukkhattuṃ`: numeral + `kkhattuṃ` is a derivative (file: suffix, 2337), not a compound; DPD has no `comp` | empty compound_type and compound_construction, grammar `adv` | 7 |
| patimokkha_word_by_word.tsv:2400 | `sandhi, adv + pron (or) opt` | NP 10 `yatassa`: DPD yatassa is `sandhi, adv + pron` "from where for him", with this passage as its example | grammar `sandhi, adv + pron`, meaning `from where for him; from where his`; delete the optative row 2403; 2413 "may have been brought" → "was brought" | 8 |
| patimokkha_word_by_word.tsv:2727 | `of nissajjitabba` | NP 22 `nissajitabbo`: heading 2719 and the word have single `j` = DPD headword nissajitabba (`√saj 2`); so the heading is right and the analysis follows the variant | grammar `masc nom sg of nissajitabba, ptp of nissajjati`, root `√saj (relinquish, let loose)`, construction `nī + √saj + itabba` | 8 |
| patimokkha_word_by_word.tsv:2822 | `pari + esa + ti` | NP 24 `pariyeseyya`: glide shown in the ptp of the same verb (2806 `pari + [y] + √es + itabba`) | `pari + [y] + esa + ti` | 5 |
| patimokkha_word_by_word.tsv:2823 | `masc nom sg of orenaḍḍhamāsa` | NP 24 `orenaḍḍhamāso`: a compound (DPD orenaḍḍhamāsa `masc, comp`), not a sandhi, but the row has no type | grammar `masc nom sg of orenaḍḍhamāsa, comp`, type `kammadhāraya`, compound construction `orena + aḍḍhamāsa` | 8 |
| patimokkha_word_by_word.tsv:2902 | `pass of vāyati` | NP 27 `viyyati`: DPD viyyati is the passive of vināti, `√vi 5 nā` "weave" (sign `ya`) | grammar `pr 3rd sg, pass of vināti`, root `√vi (weave)`, group `5`, base `√vi + ya > viyya (pass)` | 8 |
| patimokkha_word_by_word.tsv:3004 | `abs, from upavasati` | NP 29 `upavassaṃ`: absolutive; the other absolutives have `abs of …` | pos `verb`, grammar `abs of upavasati` | 7 |
| patimokkha_word_by_word.tsv:3016 | `√sī > say + *ana` | NP 29 `sena`: construction stops at `sayana`; DPD sena 1.1 adds the contraction | `√sī > say + *ana / sayana > sena` | 7 |
| patimokkha_word_by_word.tsv:3053 | `- chāratta` … grammar `nt` | NP 29 `chāratta`: DPD chāratta `nt, comp`, digu; the sisters `- diratta`, `- tirattaṃ` have all four cells | grammar `nt, comp`, construction `chaḷ > chā + ratta`, type `digu`, compound construction `cha + ratt<b>āni</b>` | 8 |
| patimokkha_word_by_word.tsv:3214 | `+abl` | PC 07 `aññatra`: in PC 7 `aññatra` governs the instrumental (`viññunā purisaviggahena`, both tagged `instr`); DPD aññatra 2 takes `+instr or +abl` | `+instr` | 8 |
| patimokkha_word_by_word.tsv:3278 | `vi + √his + *aka` | PC 12 `vihesake`: DPD vihesaka is from viheseti: sign `*e`, base `√his + *e > hese (caus)` | root_sign `*e`, base `√his + *e > hese (caus)`, construction `vi + hese + aka` | 8 |
| patimokkha_word_by_word.tsv:3304, 3329 | `saṃ + tharāpe + itvā` | PC 14 `santharāpetvā`, PC 15 `santharāpetvā`: an `-e` base takes `tvā` (2128 `cetāpe + tvā`) | `saṃ + tharāpe + tvā` | 8 |
| patimokkha_word_by_word.tsv:3314, 3337 | `masc nom sg of na + āpucchati` | PC 14 `anāpucchaṃ`, PC 15 `anāpucchaṃ`: same word, two labels, neither with the participle stem | `masc nom sg of anāpucchanta, prp of na āpucchati` | 7 |
| patimokkha_word_by_word.tsv:3365 | `nt nom sg of eta` | PC 16 `etad`: `etadeva paccayaṃ karitvā`: object of `karitvā`, like `paccayaṃ` (3367 `masc acc sg`) | `nt acc sg of eta` | 8 |
| patimokkha_word_by_word.tsv:3396 | `- upari` (construction cell empty) | PC 18 `upari`: the structure is (`upari` + `vehāsa`) + `kuṭi`, but the members are listed flat; DPD uparivehāsa: `adj, comp`, chaṭṭhī tappurisa | insert before 3396 the row `- uparivehāsa`, `adj`, `comp`, meaning `upper, upstairs`, construction `upari + vehāsa`, type `genitive tappurisa`, compound construction `upari + vehās<b>assa</b>`; then `- - upari` (3396) and `- - vehāsa` (3397) | 8 |
| patimokkha_word_by_word.tsv:3648 | `gih<b>inā</b>` | PC 29 `gihīsamārambhā`: instrumental ending under the type `genitive tappurisa`; DPD `gih<b>īno</b> + samārambha` | `gih<b>īno</b> + samārambha` | 8 |
| patimokkha_word_by_word.tsv:3738 | `nt, comp` | PC 33 `parampara`: DPD parampara: `adj, comp`, `para + [m] + para`, dvanda | grammar `adj, comp`, construction `para + [m] + para`, type `dvanda`, compound construction `paraṃ ca para ca` | 8 |
| patimokkha_word_by_word.tsv:3862 | `acc sg of sannidhikāraka` | PC 38 `sannidhikārakaṃ`: gender missing; DPD types the adjective `catutthī tappurisa > bahubbīhi`. Row 3861 (adverb) agrees with DPD and stays | grammar `nt acc sg of sannidhikāraka, comp`, type `dative tappurisa > bahubbīhi`, compound construction `sannidh<b>ino</b> + kāraka` | 8 |
| patimokkha_word_by_word.tsv:4161 | `nt acc sg of agga` | PC 50 `aggaṃ`: in balagga ("review, roll-call") the member is DPD agga 2.1 nt "hall; place", not agga "top" (host type: see the compound list) | pos `noun`, meaning `place; hall`, literal cell empty | 8 |
| patimokkha_word_by_word.tsv:4416 | `adj` | PC 63 `yathādhammaṃ`: `yathādhammaṃ kāretabbo` "according to the rule" is adverbial | pos `ind`, grammar `adv, acc sg of yathādhamma, comp` | 7 |
| patimokkha_word_by_word.tsv:4538 | `aor 2nd sg of abbhācikkhati` | PC 68 `abbhācikkhi`: `avaca` (4535), addressed to the same person in the same sentence, is `3rd sg` | `aor 3rd sg of abbhācikkhati` | 5 |
| patimokkha_word_by_word.tsv:4566, 4692 | `pana` | PC 68 `pana`, PC 70 `pana`: the heading (4564, 4690) and the sentence cell read `evañca so …`, without `pana` | delete both rows; if the edition has `evañca pana so`, add it to the headings instead | 6 |
| patimokkha_word_by_word.tsv:4769 | `nt acc sg of sappāṇaka` | PC 70 `sappāṇaka`: stem member of `sappāṇakavaggo`; other stem members carry no case | empty the cell | 7 |
| patimokkha_word_by_word.tsv:4853, 4873, 6748 | `anvaḍḍhamāsaṃ` (compound_construction cell empty) | PC 73 `anvaḍḍhamāsaṃ`, AS `anvaḍḍhamāsaṃ`: type given (`abyayībhāva`), compound construction empty; DPD construction `anu + aḍḍhamāsa + aṃ` | `anu + aḍḍhamāsa` | 6 |
| patimokkha_word_by_word.tsv:4885 | `nt nom sg of nisinnapubba` | PC 73 `nisinnapubbaṃ`: agrees with `bhikkhuṃ`; DPD nisinnapubba is an adjective | pos `adj`, grammar `masc acc sg of nisinnapubba, comp`, meaning `who has sat before` | 8 |
| patimokkha_word_by_word.tsv:4887 | `nt acc sg of pubba` | PC 73 `pubbaṃ`: as 4885 | `masc acc sg of pubba` | 8 |
| patimokkha_word_by_word.tsv:4933 | `masc acc sg of ya` | PC 73 `yaṃ`: `yaṃ tvaṃ … na … manasikarosi`: conjunction, DPD yaṃ 3 `ind, adv, acc sg of ya`; translation 4951 has "that you" | pos `ind`, grammar `adv, acc sg of ya`, meaning `because; since; that` | 7 |
| patimokkha_word_by_word.tsv:5040 | `sossa + āmi` | PC 78 `sossāmi`: the other futures end in `ti` (4792 `sikkha + issa + ti`) | construction `sossa + ti`, base `√su > so + ssa > sossa` | 6 |
| patimokkha_word_by_word.tsv:5183 | `ud + gaṇhe + tvā` | PC 84 `uggahetvā`: does not give `uggahetvā`; compare paṭiggahetvā (5467) `… gahe + tvā` | construction `ud + gahe + tvā` | 8 |
| patimokkha_word_by_word.tsv:5190 | `masc dat sg of ya` | PC 84 `yassa`: `yassa bhavissati` is possession ("whose it is"); 5199 "To whom it will be, he will take it" is broken English | grammar `masc gen sg of ya`, meaning `whose; of whom`; in 5199 `Whoever it belongs to will take it` | 5 |
| patimokkha_word_by_word.tsv:5232 | `adv, acc sg of bhedanaka` | PC 86 `bhedanakaṃ`: agrees with `pācittiyaṃ` (nt nom sg); DPD bhedanaka is nt, from `√bhid *e` | pos `noun`, grammar `nt nom sg of bhedanaka`, base `√bhid + *e > bhede (caus)`, construction `bhede + ana + ka` | 8 |
| patimokkha_word_by_word.tsv:5258, 5303, 5331, 5360, 5377 | `adv, acc sg of chedanaka` | PC 87 `chedanakaṃ`, PC 89 `chedanakaṃ`, PC 90 `chedanakaṃ`, PC 91 `chedanakaṃ` … (5 rows): agrees with `pācittiyaṃ`; DPD chedanaka is an adjective, `√chid ṃa` | pos `adj`, grammar `nt nom sg of chedanaka`, root_sign `ṃa`, base empty, construction `√chid > ched + *ana + ka` | 8 |
| patimokkha_word_by_word.tsv:5274 | `adv, acc sg of uddālanaka` | PC 88 `uddālanakaṃ`: agrees with `pācittiyaṃ`; DPD uddālanaka is an adjective | pos `adj`, grammar `nt nom sg of uddālanaka` | 8 |
| patimokkha_word_by_word.tsv:5764 | `masc nom sg` | SE 7 `cakkhu`: the member is the noun cakkhu "eye"; "with eyes" belongs to the host 5762 | pos `noun`, grammar `nt`, meaning `eye`, literal `seer` | 8 |
| patimokkha_word_by_word.tsv:5962, 6008 | `adv, nt acc sg of sakkacca` | SE 27 `sakkaccaṃ`, SE 31 `sakkaccaṃ`: DPD sakkaccaṃ is `adv, ger of sakkaroti`, as the member row 6117 has it | `adv, ger of sakkaroti` | 8 |
| patimokkha_word_by_word.tsv:6182 | `yuva > ava + gaṇḍa` | SE 46 `avagaṇḍa`: DPD avagaṇḍa has the prefix `ava`, nothing to do with `yuva` | `ava + gaṇḍa` | 8 |
| patimokkha_word_by_word.tsv:6454 | `ni + tya` | SE 69 `nīce`: `ni + tya` gives `nicca`, not `nīca`; DPD gives no construction | empty the cell | 5 |
| patimokkha_word_by_word.tsv:6457 | `ud + tya` | SE 69 `ucce`: DPD ucca `ud + ya` | `ud + ya` | 8 |
| patimokkha_word_by_word.tsv:6628 | `paṭiññāya` (root cell empty) | AS `paṭiññāya`: the construction has a root, but root, group and sign are empty (DPD paṭiññā 2 `√ñā nā`); the instrumental is not in the gloss | root `√ñā (know)`, group `5`, sign `nā`; meaning `by acknowledging; by admitting` | 8 |
| patimokkha_word_by_word.tsv:6637 | `pāpa + iya + [s] + ikā` | AS `pāpiyyasikā`: host 6635 (= DPD tassapāpiyyasikā) has `pāpiya > pāpiyya + [s] + ikā` | `pāpiya > pāpiyya + [s] + ikā` | 7 |

## B. Rows that disagree with DPD or with each other

### Judged one by one

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| patimokkha_word_by_word.tsv:5, 150, 1247, 6741 | `√bhaj + a + vant` | NI `bhagavato`, NI `bhagavatā`, SA 12 `bhagavato`, AS `bhagavato`: the other `bhagavant` rows have the DPD form | `√bhaj > bhag + a + vant` | 8 |
| patimokkha_word_by_word.tsv:5, 150, 1247, 4505, 4516, 4537, 4542, 4548, 4557, 4633, 4642, 4662, 4667, 4671, 4683, 4715, 6741 | `Fortunate One` | NI `bhagavato`, NI `bhagavatā`, SA 12 `bhagavato`, PC 68 `bhagavatā` … (17 rows): owner rule: `bhagavā` is always "the Blessed One" | drop `, Fortunate One` (`to / by / of the Blessed One`); one literal in all rows, DPD `having good fortune quality` | 9 |
| patimokkha_word_by_word.tsv:888 | `and if belonging to another class` | SA 9 `aññabhāgiyañceva`: 834 has the same `ce + eva` as "if just groundless" (DPD ceva "only if; if just") | `if just belonging to another class` | 7 |
| patimokkha_word_by_word.tsv:1233 | `of vadati` | SA 12 `vadetu`: `vadetu` is built on `vade`; DPD vadeti `√vad + a > vada > vade (irreg)`; `vadatu` is the variant | grammar `imp 3rd sg of vadeti`, base `√vad + a > vada > vade (irreg)` | 6 |
| patimokkha_word_by_word.tsv:1932, 1951, 2625, 3482, 3497, 3507, 3510, 3521, 3537, 3549, 3562, 3575, 3615, 3642, 3658, 4333, 5458, 5497, 5518, 5540 | `√bhikkh + u + [n] + ī` | NP 4 `bhikkhuniyā`, NP 5 `bhikkhuniyā`, NP 17 `bhikkhuniyā`, PC 21 `bhikkhuniyo` … (20 rows): two spellings of one construction; DPD has neither | `√bhikkh + u + inī`; literal `female beggar(s)` where the cell is empty | 8 |
| patimokkha_word_by_word.tsv:2333, 2348, 4890 | `dve + ti + kkhattuṃ` | NP 10 `dvattikkhattuṃ`, PC 73 `dvattikkhattuṃ`: DPD dvatti is built on the stem `dvi`; 3431 and 3768 already have it | `dvi + ti + kkhattuṃ` | 8 |
| patimokkha_word_by_word.tsv:2334, 3432, 3769 | `dve + ti` | NP 10 `dvatti`, PC 19 `dvatti`, PC 34 `dvatti`: `dve` in one cell, `dva` in the next; DPD dvatti: card, `dvi + ti`, `dvi <b>vā</b> ti <b>vā</b>` | pos `card`, construction `dvi + ti`, compound construction `dvi <b>vā</b> ti <b>vā</b>` | 8 |
| patimokkha_word_by_word.tsv:2762 | `√gilā + na` | NP 23 `gilānānaṃ`: DPD gilāna `√gilā + ana` | `√gilā + ana` | 8 |
| patimokkha_word_by_word.tsv:2990 | `cīvara + kāla` | NP 28 `cīvarakāla`: "robe-season" is a dependent compound; no DPD headword | type `genitive tappurisa`, compound construction `cīvar<b>assa</b> + kāla` | 4 |
| patimokkha_word_by_word.tsv:3177, 4137, 4152, 4730 | `dirattatirattaṃ` (compound_type cell empty) | PC 05 `dirattatirattaṃ`, PC 49 `dirattatirattaṃ`, PC 50 `dirattatirattaṃ`, PC 70 `dirattatirattaṃ`: DPD dvanda; `chappañca` and `dvatti` are typed in the file, these rows are not | grammar `adv, acc sg of dirattatiratta, comp`, type `dvanda`, compound construction `diratta <b>vā</b> tiratta <b>vā</b>` | 8 |
| patimokkha_word_by_word.tsv:3901, 6075, 6507, 6520, 6534 | `√gilā + na` | PC 39 `agilāno`, SE 37 `agilāno`, SE 73 `agilāno`, SE 74 `agilāno` … (5 rows): the other rows and DPD have `na + √gilā + ana`; meaning "is not ill" / literal "not sick" repeat each other | construction `na + √gilā + ana`, meaning `not ill`, literal cell empty | 8 |
| patimokkha_word_by_word.tsv:4086 | `cātumāsapaccaya<b>ssa</b>` | PC 47 `cātumāsapaccayapavāraṇā`: the member rows split the word as `cātumāsa` + `paccayapavāraṇā`; DPD gives no type | compound construction `cātumāsa + paccayapavāraṇā`, type `kammadhāraya` (owner to confirm) | 4 |
| patimokkha_word_by_word.tsv:4376 | `looking for` | PC 60 `apekkho`: the same member at 4225: "seeking, wanting", literal "looking out", `+loc` | meaning `seeking, wanting`, literal `looking out`, case `+loc` | 7 |
| patimokkha_word_by_word.tsv:4837 | `to fidgeting` | PC 72 `kukkuccāya`: same construction as 4996 with literal "badly done" | `to (what is) badly done` | 4 |
| patimokkha_word_by_word.tsv:4844 | `training path` | PC 72 `sikkhāpada`: "training step(s)" at 4789 and 4832 | `training step` | 6 |
| patimokkha_word_by_word.tsv:5115 | `he would appropriate, transfer` | PC 82 `pariṇāmeyya`: same verb as 5101 "they divert, allocate", literal "bend around"; translation 5117 "divert" | meaning `he would divert, allocate`, literal `he would bend around` | 6 |
| patimokkha_word_by_word.tsv:5133 | `head sprinkled down` | PC 83 `muddhābhisittassa`: the literal follows the variant (`ava`); the member 5135 has "sprinkled on top" | `sprinkled on the head` | 6 |
| patimokkha_word_by_word.tsv:5166, 5168 | `he should take, accept` | PC 84 `uggaṇheyya`, PC 84 `uggaṇhāpeyya`: the absolutives (5183, 5185) and both translations have "pick up" (DPD uggaṇhāti 1) | 5166 `he should pick up`; 5168 `he should make (somebody) pick up` | 6 |
| patimokkha_word_by_word.tsv:5314, 5342 | `pa + √mā + aṇa + ikā` | PC 90 `pamāṇikā`, PC 91 `pamāṇikā`: feminine ending in the construction; 5283 and DPD have `+ ika` | `pa + √mā + aṇa + ika`; one meaning in 5283, 5314, 5342 | 7 |
| patimokkha_word_by_word.tsv:5482, 5560, 5605, 5654 | `pati + dese + anīya` | PD 1 `pāṭidesanīyaṃ`, PD 2 `pāṭidesanīyaṃ`, PD 3 `pāṭidesanīyaṃ`, PD 4 `pāṭidesanīyaṃ`: DPD and 5447 have `*anīya`; the meaning cell also has another order | construction `pati + dese + *anīya`, meaning `should be acknowledged; to be admitted` | 8 |
| patimokkha_word_by_word.tsv:5572 | `considered as trainee` | PD 3 `sekhasammatāni`: plural form (nt nom pl); 5580 glosses the same word "agreed to be on the path to stream entry" | 5572 `considered as trainees; agreed to be in training` | 7 |
| patimokkha_word_by_word.tsv:5579, 5626 | `in such kind` | PD 3 `tathārūpesu`, PD 4 `tathārūpesu`: broken English; 5212 has the same word with `comp`, type and construction (DPD tathārūpa 1) | grammar `nt loc pl of tathārūpa, comp`, type `kammadhāraya > bahubbīhi`, compound construction `tathā + rūpa`, meaning `in (those) of such a kind` | 7 |
| patimokkha_word_by_word.tsv:5580 | `agreed to be on the path to stream entry` | PD 3 `sekhasammatesu`: as 5572 | `in (families) considered as trainees; agreed to be in training` | 5 |
| patimokkha_word_by_word.tsv:6306, 6320 | `teaching, doctrine` | SE 57 `dhammaṃ`, SE 58 `dhammaṃ`: 6332, 6344 and the four translations have "Dhamma" | `teaching, Dhamma` | 7 |
| patimokkha_word_by_word.tsv:6331-6335, 6339, 6342-6347, 6351-6353, 6357, 6361-6365, 6369, 6372-6377, 6381, 6385-6389, 6393, 6396-6401, 6405, 6406, 6408-6412, 6416, 6420-6424, 6428, 6431-6436, 6440, 6443-6449, 6453, 6455, 6456, 6458-6464, 6468-6475, 6479, 6484-6488, 6492, 6494, 6496-6501, 6505-6507, 6509, 6511-6514, 6518, 6520-6524, 6526-6529, 6532-6543, 6547-6549, 6552-6556, 6559-6562, 6565-6568, 6571-6574, 6577-6581, 6584-6586, 6589-6591, 6596-6598, 6618, 6619, 6624, 6625, 6629, 6636, 6646-6651, 6654-6657, 6660-6663, 6666-6669, 6672-6676, 6679-6682, 6685-6688, 6691-6694, 6697-6700, 6703-6706, 6709-6713, 6716-6719, 6722-6725, 6728-6730, 6733-6736, 6740, 6741, 6743, 6746, 6748, 6749, 6753, 6756, 6767, 6775 | `masc dat sg of agilāna` | SE 59 `agilānassa`, SE 59 `dhammaṃ`, SE 59 `desessāmīti`, SE 59 `sikkhā` … (244 rows): the normally empty `native` column holds a copy of the grammar cell from 6331 on; in the `karaṇīyā` rows the copy even contradicts it (`nt abl sg` against `fem nom sg`) | empty the column in all listed rows | 7 |

### Root glosses against DPD `root_meaning` (owner rule: copy it exactly)

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| patimokkha_word_by_word.tsv:5, 150, 1247, 4505, 4516, 4537, 4542, 4548, 4557, 4633, 4642, 4662, 4667, 4671, 4683, 4715, 6741 | `√bhaj (divide)` | NI `bhagavato`, NI `bhagavatā`, SA 12 `bhagavato`, PC 68 `bhagavatā` … (17 rows): DPD `root_meaning` | `√bhaj (divide, distribute)` | 9 |
| patimokkha_word_by_word.tsv:6 | `√arah (be worthy)` | NI `arahato`: DPD `root_meaning` | `√arah (deserve, be worthy)` | 9 |
| patimokkha_word_by_word.tsv:9 | `√budh (wake up)` | NI `sambuddhassa`: DPD `root_meaning` | `√budh (know, wake up)` | 9 |
| patimokkha_word_by_word.tsv:14, 81, 86, 2218, 2309, 2368, 2429, 3229, 3268, 3359, 5006, 5191 | `√bhū (be)` | NI `bhante`, NI `bhavitabbaṃ`, NI `bhāvena`, NP 10 `bhante` … (12 rows): DPD `root_meaning` | `√bhū (be, become)` | 9 |
| patimokkha_word_by_word.tsv:53, 1060, 1108, 3228, 3241 | `√ruc (shine, approve)` | NI `ārocetha`, SA 11 `ruciṃ`, SA 11 `ruccittha`, PC 08 `āroceyya` … (5 rows): DPD `root_meaning` | `√ruc (shine, like)` | 9 |
| patimokkha_word_by_word.tsv:94, 5143, 5629 | `√vid (know, sense)` | NI `vedissāmi`, PC 83 `appaṭisaṃvidito`, PD 4 `appaṭisaṃviditaṃ`: DPD `root_meaning` | `√vid (know, sense, feel)` | 9 |
| patimokkha_word_by_word.tsv:102, 186, 197, 205, 505, 511, 517, 1596, 1600, 1604, 1792, 1796, 1800, 3100, 3104, 3108, 3314, 3337, 4802, 4810, 5413, 5419, 5425, 5668, 5674, 5680, 6560, 6566, 6572, 6655, 6661, 6667 | `√pucch (ask)` | NI `puṭṭhassa`, NI `pucchāmi`, PA `pucchāmi`, SA `pucchāmi` … (32 rows): DPD `root_meaning` | `√pucch (ask, question)` | 9 |
| patimokkha_word_by_word.tsv:110, 288, 321, 1730, 2086, 2644, 2665, 3026, 3899, 4121, 5214, 5500 | `√rūp (produce)` | NI `rūpāya`, PA 2 `rūpe`, PA 2 `rūpaṃ`, AN 2 `rūpe` … (12 rows): DPD `root_meaning` | `√rūp (form, produce)` | 9 |
| patimokkha_word_by_word.tsv:135, 446, 959, 1019, 1030, 1041, 1048, 1119, 1233, 1380, 1660, 1689, 1748, 1773, 2213, 2262, 2304, 2947, 3142, 3149, 3277, 3483, 3498, 3511, 3532, 3539, 3959, 4501, 4550, 4603, 4631, 4673, 4782, 4824, 4857, 4895, 5029, 6759 | `√vad (speak)` | NI `vāda`, PA 4 `vadeyya`, SA 10 `avivadamāno`, SA 11 `vādakā` … (38 rows): DPD `root_meaning` | `√vad (say, speak)` | 9 |
| patimokkha_word_by_word.tsv:148, 231, 256, 414, 478, 531, 545, 651, 656, 809, 869, 1040, 1173, 1508, 1626, 1658, 1673, 1695, 1746, 1759, 1779, 1788, 1823, 3098, 3121, 3132, 3166, 3212, 4418, 4506, 4514, 4554, 4634, 4640, 4680, 4866, 5060, 5122, 5409, 5439, 5448, 5479, 5557, 5602, 5651, 5664, 5694, 5702, 6306, 6320, 6332, 6344, 6362, 6374, 6386, 6398, 6409, 6421, 6433, 6446, 6461, 6472, 6485, 6498, 6556, 6585, 6596, 6651, 6681, 6694, 6700, 6706, 6713, 6719, 6725, 6730, 6736 | `√dhar (hold)` | NI `dhammo`, PA `dhammā`, PA 1 `dhammaṃ`, PA 4 `dhammaṃ` … (77 rows): DPD `root_meaning`; homonym chosen by the sense of the row | `√dhar (hold, carry, endure)` | 9 |
| patimokkha_word_by_word.tsv:149, 454, 605, 934, 975, 1036, 1086, 1090, 1131, 1161, 1174, 1176, 1184, 1195, 1207, 1215, 1219, 1222, 1239, 1256, 1267, 1333, 1376, 1420, 1426, 1479, 1654, 1721, 2235, 3167, 3211, 4515, 4531, 4535, 4556, 4570, 4641, 4653, 4658, 4682, 4696, 4705, 4780 | `√vac (speak)` | NI `vutto`, PA 4 `avacaṃ`, SA 3 `vācāhi`, SA 10 `vacanīyo` … (43 rows): DPD `root_meaning` | `√vac (say, speak)` | 9 |
| patimokkha_word_by_word.tsv:159, 444, 3836, 4225, 4376 | `√ikkh (see)` | NI `apekkhena`, PA 4 `apekkho`, PC 36 `apekkho`, PC 56 `apekkho` … (5 rows): DPD `root_meaning` | `√ikkh (see, mark)` | 9 |
| patimokkha_word_by_word.tsv:180, 222, 6688 | `√dā (tie)` | NI `nidānaṃ`, NI `nidānaṃ`, AS `nidānaṃ`: DPD `root_meaning` | `√dā (tie, bind)` | 9 |
| patimokkha_word_by_word.tsv:243, 1168, 4335, 4790, 4792, 4806, 5573, 5712, 5721, 5731, 5741, 5749, 5757, 5767, 5775, 5784, 5793, 5808, 5817, 5827, 5835, 5846, 5855, 5866, 5875, 5886, 5895, 5912, 5921, 5930, 5939, 5948, 5957, 5967, 5977, 5987, 5997, 6013, 6021, 6029, 6037, 6047, 6065, 6080, 6094, 6104, 6112, 6130, 6144, 6155, 6165, 6175, 6185, 6194, 6204, 6214, 6224, 6240, 6250, 6260, 6270, 6282, 6296, 6310, 6322, 6334, 6346, 6364, 6376, 6388, 6400, 6411, 6423, 6435, 6448, 6463, 6474, 6487, 6500, 6513, 6528, 6542, 6761 | `√sikkh (train)` | PA 1 `sikkhā`, SA 12 `sikkhā`, PC 59 `sikkhamānāya`, PC 71 `sikkhā` … (83 rows): DPD `root_meaning` | `√sikkh (learn, train)` | 9 |
| patimokkha_word_by_word.tsv:248, 4160 | `√bal (be strong)` | PA 1 `dubbalyaṃ`, PC 50 `bala`: DPD `root_meaning` | `√bal (be strong, live)` | 9 |
| patimokkha_word_by_word.tsv:282, 291, 324, 359, 394, 867, 902, 923, 946, 1062, 2100, 2172, 2493, 2500, 2564, 2570, 4303, 4314, 6063 | `√ādā (take, steal)` | PA 2 `ādiyeyya`, PA 2 `ādāne`, PA 2 `ādiyamāno`, PA 3 `samādapeyya` … (19 rows): DPD `root_meaning` | `√ādā (take, seize)` | 9 |
| patimokkha_word_by_word.tsv:292, 2181, 2184, 5131, 5138, 5399 | `√rāj (rule)` | PA 2 `rājāno`, NP 10 `rājā`, NP 10 `rāja`, PC 83 `rañño` … (6 rows): DPD `root_meaning` | `√rāj (rule, shine)` | 9 |
| patimokkha_word_by_word.tsv:296, 4420 | `√han (beat, kill)` | PA 2 `haneyyuṃ`, PC 63 `nihata`: DPD `root_meaning` | `√han (strike, kill)` | 9 |
| patimokkha_word_by_word.tsv:298, 2710, 4366 | `√bandh (tie)` | PA 2 `bandheyyuṃ`, NP 22 `bandhanena`, PC 60 `bandhanaṃ`: DPD `root_meaning` | `√bandh (bind, tie)` | 9 |
| patimokkha_word_by_word.tsv:300, 1408, 1412, 3940, 3942 | `√vaj (proceed)` | PA 2 `pabbājeyyuṃ`, SA 13 `pabbājenti`, PC 41 `paribbājakassa`, PC 41 `paribbājikāya` … (5 rows): DPD `root_meaning` | `√vaj (go on)` | 9 |
| patimokkha_word_by_word.tsv:311, 1394, 4922, 4949, 6623 | `√muh (be deluded, confused)` | PA 2 `mūḷho`, SA 13 `moha`, PC 73 `moho`, PC 73 `mohanake` … (5 rows): DPD `root_meaning` | `√muh (be deluded, be confused)` | 9 |
| patimokkha_word_by_word.tsv:337, 381, 384, 551, 568, 602, 625, 4393, 4995 | `√cit (think)` | PA 3 `sañcicca`, PA 3 `citta`, SA 1 `sañcetanikā`, SA 2 `cittena` … (9 rows): DPD `root_meaning` | `√cit (think, intend)` | 9 |
| patimokkha_word_by_word.tsv:417, 729, 753, 770, 794, 1047, 2773, 3880, 4799, 6612, 6618, 6624 | `√nī (lead)` | PA 4 `upanāyikaṃ`, SA 6 `abhinetabbā`, SA 6 `anabhineyya`, SA 7 `abhinetabbā` … (12 rows): DPD `root_meaning` | `√nī (lead, carry)` | 9 |
| patimokkha_word_by_word.tsv:425, 654, 821, 1306, 1312, 1343, 1452, 1555 | `√car (walk, behave)` | PA 4 `samudācareyya`, SA 4 `cāriṃ`, SA 8 `cariyā`, SA 13 `samācāro` … (8 rows): DPD `root_meaning`; homonym chosen by the sense of the row | `√car (act, behave)` | 9 |
| patimokkha_word_by_word.tsv:461, 4755 | `√lap (chat)` | PA 4 `vilapiṃ`, PC 70 `upalāpeyya`: DPD `root_meaning` | `√lap (speak, chat)` | 9 |
| patimokkha_word_by_word.tsv:544, 2797, 2810, 2819, 2826, 4257 | `√sis (remain)` | SA `sesa`, NP 24 `seso`, PC 57 `seso` … (6 rows): DPD `root_meaning` | `√sis (remain, distinguish)` | 9 |
| patimokkha_word_by_word.tsv:553 | `√suc (be pure)` | SA 1 `sukka`: DPD `root_meaning` | `√suc (be pure, be bright)` | 9 |
| patimokkha_word_by_word.tsv:604, 1720, 3238, 4435 | `√thūl (be fat, coarse)` | SA 3 `duṭṭhullāhi`, AN 2 `duṭṭhullāhi`, PC 09 `duṭṭhullaṃ`, PC 64 `duṭṭhullaṃ`: DPD `root_meaning` | `√thūl (be fat, be coarse)` | 9 |
| patimokkha_word_by_word.tsv:606, 634, 986, 994, 1068, 1138, 1144, 1274, 1280, 1486, 1492, 1722, 4577, 4583 | `√bhās (shine, speak)` | SA 3 `obhāseyya`, SA 4 `bhāseyya`, SA 10 `samanubhāsitabbo`, SA 10 `samanubhāsiyamāno` … (14 rows): DPD `root_meaning` | `√bhās (speak)` | 9 |
| patimokkha_word_by_word.tsv:632, 641, 658, 668, 4067, 6212, 6508, 6521, 6535 | `√car (walk, behave)` | SA 4 `pāricariyāya`, SA 4 `pāricariyānaṃ`, SA 4 `paricareyya`, SA 5 `sañcarittaṃ` … (9 rows): DPD `root_meaning`; homonym chosen by the sense of the row | `√car (move, walk)` | 9 |
| patimokkha_word_by_word.tsv:700, 747, 3398 | `√kuṭ (bend)` | SA 6 `kuṭiṃ`, PC 18 `kuṭiyā`: DPD `root_meaning` | `√kuṭ (be crooked, be bent)` | 9 |
| patimokkha_word_by_word.tsv:741, 784 | `√rabh (be violent)` | SA 6 `sārambhe`, SA 7 `sārambhe`: DPD `root_meaning` | `√rabh (be aroused, be violent)` | 9 |
| patimokkha_word_by_word.tsv:804, 845, 855, 905, 1303, 1322, 1352, 1459 | `√dus (be angry, corrupt)` | SA 8 `duṭṭho`, SA 8 `dosaṃ`, SA 9 `duṭṭho`, SA 9 `dosaṃ` … (8 rows): DPD `root_meaning` | `√dus (be angry, be corrupt)` | 9 |
| patimokkha_word_by_word.tsv:805, 856 | `√dus (hate, dislike)` | SA 8 `doso`, SA 9 `doso`: DPD `root_meaning` | `√dus (be angry, be corrupt)` | 9 |
| patimokkha_word_by_word.tsv:916, 919, 941, 1107, 2746, 5232 | `√bhid (break)` | SA 10 `bhedāya`, SA 10 `bhedana`, SA 11 `bhedo`, NP 22 `bhedanāya` … (6 rows): DPD `root_meaning` | `√bhid (break, split)` | 9 |
| patimokkha_word_by_word.tsv:958, 1118, 6758 | `√mud (be soft, happy)` | SA 10 `sammodamāno`, SA 11 `sammodamāno`, AS `sammodamānehi`: DPD `root_meaning` | `√mud (be soft, be happy)` | 9 |
| patimokkha_word_by_word.tsv:1057, 1384, 5055, 5074 | `√chand (desire)` | SA 11 `chandaṃ`, SA 13 `chanda`, PC 79 `chandaṃ`, PC 80 `chandaṃ`: DPD `root_meaning` | `√chand (desire, please)` | 9 |
| patimokkha_word_by_word.tsv:1074, 6441 | `√kham (endure)` | SA 11 `khamati`, SE 68 `chamāyaṃ`: DPD `root_meaning` | `√kham (tolerate, endure)` | 9 |
| patimokkha_word_by_word.tsv:1562, 3691 | `√gaṇ (calculate)` | SA `gaṇo`, PC 32 `gaṇa`: DPD `root_meaning` | `√gaṇ (calculate, group)` | 9 |
| patimokkha_word_by_word.tsv:1625, 1696, 1780, 1787, 1813, 6705 | `√yam (control)` | AN `aniyatā`, AN 1 `aniyato`, AN 2 `aniyato`, AS `aniyatā` … (6 rows): DPD `root_meaning` | `√yam (control, strive, end)` | 9 |
| patimokkha_word_by_word.tsv:1639, 1736, 3662, 4030, 4046 | `√rah (leave)` | AN 1 `raho`, AN 2 `raho`, PC 30 `raho`, PC 44 `raho` … (5 rows): DPD `root_meaning` | `√rah (leave, desert)` | 9 |
| patimokkha_word_by_word.tsv:1833, 1852, 1876, 2222, 2405 | `√bhar (carry)` | NP 1 `ubbhatasmiṃ`, NP 2 `ubbhatasmiṃ`, NP 3 `ubbhatasmiṃ`, NP 10 `ābhataṃ` … (5 rows): DPD `root_meaning` | `√bhar (carry, support)` | 9 |
| patimokkha_word_by_word.tsv:1840, 2694, 3799, 3818, 5375 | `√ric (be empty)` | NP 1 `atireka`, NP 21 `atireka`, PC 35 `anatirittaṃ`, PC 36 `anatirittena` … (5 rows): DPD `root_meaning` | `√ric (empty)` | 9 |
| patimokkha_word_by_word.tsv:1842, 2527, 2696, 2748 | `√dhar (hold)` | NP 1 `dhāretabbaṃ`, NP 14 `dhāretabbaṃ`, NP 21 `dhāretabbo`, NP 22 `dhāretabbo`: DPD `root_meaning`; homonym chosen by the sense of the row | `√dhar (wear, hold, carry)` | 9 |
| patimokkha_word_by_word.tsv:1868 | `√mun (think)` | NP 2 `sammutiyā`: DPD `root_meaning` | `√mun (think, know)` | 9 |
| patimokkha_word_by_word.tsv:1900, 2973, 3772 | `√pūr (fill)` | NP 3 `pāripūri`, NP 28 `puṇṇa`, PC 34 `pūrā`: DPD `root_meaning` | `√pūr (fill, fulfil)` | 9 |
| patimokkha_word_by_word.tsv:1936, 2627, 6291 | `√dhov (wash, rinse)` | NP 4 `dhovāpeyya`, NP 17 `dhovāpeyya`, SE 56 `dhovanaṃ`: DPD `root_meaning` | `√dhov (wash, sharpen)` | 9 |
| patimokkha_word_by_word.tsv:1968, 1972 | `√pat (command)` | NP 6 `patiṃ`, NP 6 `patāniṃ`: DPD `root_meaning` | `√pat (command, control)` | 9 |
| patimokkha_word_by_word.tsv:1987, 2847, 2849, 5258, 5303, 5331, 5360, 5377, 6173 | `√chid (cut, steal)` | NP 6 `acchinna`, NP 25 `acchindeyya`, NP 25 `acchindāpeyya`, PC 87 `chedanakaṃ` … (9 rows): DPD `root_meaning` | `√chid (cut, divide)` | 9 |
| patimokkha_word_by_word.tsv:2185, 2788, 3645, 3681, 3685, 3692, 3739, 3797, 3802, 3806, 3816, 3821, 3831, 3837, 3848, 3852, 3865, 3869, 3881, 3905, 3929, 3947, 4015, 4323, 4345, 4407, 4612, 4759, 5464, 5470, 5493, 5528, 5587, 5593, 5632, 5642, 6011, 6136 | `√bhuj (eat, enjoy)` | NP 10 `bhoggo`, NP 23 `paribhuñjitabbāni`, PC 29 `bhuñjeyya`, PC 31 `bhuñjitabbo` … (38 rows): DPD `root_meaning` | `√bhuj (use, eat, enjoy)` | 9 |
| patimokkha_word_by_word.tsv:2389 | `√yam (control, strive)` | NP 10 `vāyamamāno`: DPD `root_meaning` | `√yam (control, strive, end)` | 9 |
| patimokkha_word_by_word.tsv:2495, 2508 | `√dā (be pure, clean)` | NP 13 `odātānaṃ`: DPD `root_meaning` | `√dā (be pure, be clean)` | 9 |
| patimokkha_word_by_word.tsv:2566, 4299, 5719 | `√var (cover)` | NP 15 `dubbaṇṇa`, PC 58 `dubbaṇṇa`, SE 2 `pārupissāmi`: DPD `root_meaning` | `√var (cover, dress, restrain)` | 9 |
| patimokkha_word_by_word.tsv:2762, 3519, 3675, 3701, 3901, 4084, 4222, 5584, 5639, 6075, 6305, 6319, 6331, 6343, 6361, 6373, 6385, 6397, 6408, 6420, 6432, 6445, 6460, 6471, 6484, 6497, 6507, 6520, 6534 | `√gilā (be sick, tired)` | NP 23 `gilānānaṃ`, PC 23 `gilānā`, PC 31 `agilānena`, PC 32 `gilāna` … (29 rows): DPD `root_meaning` | `√gilā (be sick, be tired)` | 9 |
| patimokkha_word_by_word.tsv:2776, 3887 | `√phaṇ (extract)` | NP 23 `phāṇitaṃ`, PC 39 `phāṇitaṃ`: DPD `root_meaning` | `√phaṇ (skim)` | 9 |
| patimokkha_word_by_word.tsv:2813, 2829, 5710 | `√vas (wear)` | NP 24 `nivāsetabbaṃ`, NP 24 `nivāseyya`, SE 1 `nivāsessāmi`: DPD `root_meaning` | `√vas (wear, dress)` | 9 |
| patimokkha_word_by_word.tsv:2863 | `√tan (stretch)` | NP 26 `tanta`: DPD `root_meaning` | `√tan (stretch, extend)` | 9 |
| patimokkha_word_by_word.tsv:2922, 4839 | `√likh (scratch)` | NP 27 `suvilekhitaṃ`, PC 72 `vilekhāya`: DPD `root_meaning` | `√likh (scratch, write)` | 9 |
| patimokkha_word_by_word.tsv:3019, 3603, 5618 | `√saṅk (doubt)` | NP 29 `sāsaṅka`, PC 27 `sāsaṅka`, PD 4 `sāsaṅka`: DPD `root_meaning` | `√saṅk (doubt, suspect)` | 9 |
| patimokkha_word_by_word.tsv:3278, 4838 | `√his (hurt)` | PC 12 `vihesake`, PC 72 `vihesāya`: DPD `root_meaning` | `√his (hurt, harm)` | 9 |
| patimokkha_word_by_word.tsv:3283, 6087 | `√jhā (think)` | PC 13 `ujjhāpanake`, SE 38 `ujjhāna`: DPD `root_meaning` | `√jhā (think, meditate)` | 9 |
| patimokkha_word_by_word.tsv:3284, 5059 | `√khī (destroy, exhaust)` | PC 13 `khiyyanake`, PC 79 `khiyyana`: DPD `root_meaning` | `√khī (exhaust, destroy)` | 9 |
| patimokkha_word_by_word.tsv:3311, 3313, 3334, 3336, 4200, 4800, 5053 | `√dhar (hold, carry)` | PC 14 `uddhareyya`, PC 14 `uddharāpeyya`, PC 15 `uddhareyya`, PC 15 `uddharāpeyya` … (7 rows): DPD `root_meaning` | `√dhar (hold, carry, endure)` | 9 |
| patimokkha_word_by_word.tsv:3358 | `√bādh (press)` | PC 16 `sambādho`: DPD `root_meaning` | `√bādh (press, oppress)` | 9 |
| patimokkha_word_by_word.tsv:3382, 3384 | `√kaḍḍh (drag)` | PC 17 `nikkaḍḍheyya`, PC 17 `nikkaḍḍhāpeyya`: DPD `root_meaning` | `√kaḍḍh (drag, plough)` | 9 |
| patimokkha_word_by_word.tsv:3458, 4394, 4405, 4769 | `√an (breathe)` | PC 20 `sappāṇakaṃ`, PC 61 `pāṇaṃ`, PC 62 `sappāṇakaṃ`, PC 70 `sappāṇaka`: DPD `root_meaning` | `√an (breathe, blow)` | 9 |
| patimokkha_word_by_word.tsv:3496 | `√sur (shine)` | PC 22 `suriye`: DPD `root_meaning` | `√sur (shine, be supreme)` | 9 |
| patimokkha_word_by_word.tsv:3643 | `√pac (mature)` | PC 29 `paripācitaṃ`: DPD `root_meaning` | `√pac (cook, mature, ripen)` | 9 |
| patimokkha_word_by_word.tsv:3762 | `√manth (shake, crush)` | PC 34 `manthehi`: DPD `root_meaning` | `√manth (churn, crush)` | 9 |
| patimokkha_word_by_word.tsv:3916 | `√dvar (obstruct)` | PC 40 `dvāraṃ`: DPD `root_meaning` | `√dvar (obstruct, prohibit)` | 9 |
| patimokkha_word_by_word.tsv:3938, 4176 | `√cil (cloth)` | PC 41 `acelakassa`, PC 50 `acelaka`: DPD `root_meaning` | `√cil (clothe)` | 9 |
| patimokkha_word_by_word.tsv:3986, 3994, 5072 | `√kath (speak)` | PC 42 `kathā`, PC 80 `kathāya`: DPD `root_meaning` | `√kath (speak, narrate)` | 9 |
| patimokkha_word_by_word.tsv:4282 | `√vā (blow)` | PC 57 `vāta`: DPD `root_meaning` | `√vā (blow, emit odour)` | 9 |
| patimokkha_word_by_word.tsv:4425, 5945 | `√kuṭ (be crooked, bent)` | PC 63 `ukkoṭeyya`, SE 25 `ukkuṭikāya`: DPD `root_meaning` | `√kuṭ (be crooked, be bent)` | 9 |
| patimokkha_word_by_word.tsv:4716, 5499 | `√sās (teach)` | PC 70 `satthā`, PD 2 `vosāsamāna`: DPD `root_meaning` | `√sās (order, instruct)` | 9 |
| patimokkha_word_by_word.tsv:4906 | `√muc (free)` | PC 73 `mutti`: DPD `root_meaning` | `√muc (release, free)` | 9 |
| patimokkha_word_by_word.tsv:5162, 5179, 5634 | `√ram (delight)` | PC 84 `ajjhārāmā`, PC 84 `ajjhārāme`, PD 4 `ajjhārāme`: DPD `root_meaning` | `√ram (delight, please)` | 9 |
| patimokkha_word_by_word.tsv:5272 | `√nadh (wrap, twist around, envelop)` | PC 88 `onaddhaṃ`: DPD `root_meaning` | `√nadh (wrap, twist)` | 9 |
| patimokkha_word_by_word.tsv:5954, 6406 | `√as (throw)` | SE 26 `pallatthikāya`, SE 65 `pallatthikāya`: DPD `root_meaning` | `√as (throw, hurl)` | 9 |
| patimokkha_word_by_word.tsv:6026 | `√dā (to cut)` | SE 33 `sapadānaṃ`: DPD `root_meaning` | `√dā (cut, break apart)` | 9 |
| patimokkha_word_by_word.tsv:6510, 6523, 6537 | `√su (go, flow)` | SE 73 `passāvaṃ`, SE 74 `passāvaṃ`, SE 75 `passāvaṃ`: DPD `root_meaning` | `√su (flow)` | 9 |
| patimokkha_word_by_word.tsv:6595, 6605, 6606 | `√sam (be calm, tired)` | AS `samathā`, AS `samathāya`, AS `vūpasamāya`: DPD `root_meaning` | `√sam (be calm, be tired)` | 9 |

### Root group and sign against DPD

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| patimokkha_word_by_word.tsv:34 | `uṇā, ṇo` | NI `patta`: sign of DPD pāpuṇāti | `uṇā` | 8 |
| patimokkha_word_by_word.tsv:919 | `- bhedana` … root_sign `ṃa` | SA 10 `bhedana`: sign of DPD bhedana | `*e` | 8 |
| patimokkha_word_by_word.tsv:958, 1118 | `sammodamāno` … root_sign `a` | SA 10 `sammodamāno`, SA 11 `sammodamāno`: sign of DPD sammodamāna | `*a` | 8 |
| patimokkha_word_by_word.tsv:1060 | `- ruciṃ` … root_sign `a` | SA 11 `ruciṃ`: sign of DPD ruci | `*a` | 8 |
| patimokkha_word_by_word.tsv:1886, 2592, 3766 | `ākaṅkhamānena` … root_gp `2` | NP 3 `ākaṅkhamānena`, NP 16 `ākaṅkhamānena`, PC 34 `ākaṅkhamānena`: group of √kaṅkh in DPD | `1` | 8 |
| patimokkha_word_by_word.tsv:1886, 2592, 3766 | `ākaṅkhamānena` … root_sign `ṃa` | NP 3 `ākaṅkhamānena`, NP 16 `ākaṅkhamānena`, PC 34 `ākaṅkhamānena`: sign of DPD ākaṅkhamāna | `a` | 8 |
| patimokkha_word_by_word.tsv:1900 | `pāripūri` … root_sign `*e` | NP 3 `pāripūri`: sign of DPD pāripūri | `a` | 8 |
| patimokkha_word_by_word.tsv:2459 | `- kosiya` … root_sign `a` | NP 11 `kosiya`: sign of DPD kosiya | `*a` | 8 |
| patimokkha_word_by_word.tsv:2588 | `- magga` … root_gp `8` | NP 16 `magga`: group of √magg in DPD | `1` | 8 |
| patimokkha_word_by_word.tsv:2588 | `- magga` … root_sign `*e` | NP 16 `magga`: sign of DPD magga | `a` | 8 |
| patimokkha_word_by_word.tsv:2648, 5168 | `*āpe` | NP 18 `uggaṇhāpeyya`, PC 84 `uggaṇhāpeyya`: sign of DPD uggaṇhāpeti | `ṇhā *āpe` | 8 |
| patimokkha_word_by_word.tsv:2715 | `cetāpeyya` … root_gp `2` | NP 22 `cetāpeyya`: group of √cit in DPD | `1` | 8 |
| patimokkha_word_by_word.tsv:2746 | `bhedanāya` … root_sign `ṃa` | NP 22 `bhedanāya`: sign of DPD bhedana | `*e` | 8 |
| patimokkha_word_by_word.tsv:2776, 3887 | `phāṇitaṃ` … root_sign `a` | NP 23 `phāṇitaṃ`, PC 39 `phāṇitaṃ`: sign of DPD phāṇita | `*e` | 8 |
| patimokkha_word_by_word.tsv:2849 | `ṃa + *āpe` | NP 25 `acchindāpeyya`: sign of DPD acchindāpeti | `ṃa *āpe` | 8 |
| patimokkha_word_by_word.tsv:3030 | `ākaṅkhamāno` … root_gp `2` | NP 29 `ākaṅkhamāno`: group of √kaṅkh in DPD | `1` | 8 |
| patimokkha_word_by_word.tsv:3030 | `ākaṅkhamāno` … root_sign `ṃa` | NP 29 `ākaṅkhamāno`: sign of DPD ākaṅkhamāna | `a` | 8 |
| patimokkha_word_by_word.tsv:3313, 3336 | `āpe` | PC 14 `uddharāpeyya`, PC 15 `uddharāpeyya`: sign of DPD uddharāpeti | `*āpe` | 8 |
| patimokkha_word_by_word.tsv:3384 | `āpe` | PC 17 `nikkaḍḍhāpeyya`: sign of DPD nikkaḍḍhāpeti | `*āpe` | 8 |
| patimokkha_word_by_word.tsv:3422 | `- kosā` … root_sign `a` | PC 19 `kosā`: sign of DPD kosa | `*a` | 8 |
| patimokkha_word_by_word.tsv:3425 | `āpe` | PC 19 `ṭhapanāya`: sign of DPD ṭhapana | `*āpe` | 8 |
| patimokkha_word_by_word.tsv:3582 | `- - maggaṃ` … root_gp `8` | PC 27 `maggaṃ`: group of √magg in DPD | `1` | 8 |
| patimokkha_word_by_word.tsv:3582 | `- - maggaṃ` … root_sign `*e` | PC 27 `maggaṃ`: sign of DPD magga | `a` | 8 |
| patimokkha_word_by_word.tsv:3601 | `maggo` … root_gp `8` | PC 27 `maggo`: group of √magg in DPD | `1` | 8 |
| patimokkha_word_by_word.tsv:3601 | `maggo` … root_sign `*e` | PC 27 `maggo`: sign of DPD magga | `a` | 8 |
| patimokkha_word_by_word.tsv:3772 | `- - pūrā` … root_gp `8` | PC 34 `pūrā`: group of √pūr in DPD | `1` | 8 |
| patimokkha_word_by_word.tsv:3772 | `- - pūrā` … root_sign `*e` | PC 34 `pūrā`: sign of DPD pūra | `a` | 8 |
| patimokkha_word_by_word.tsv:4226 | `jotiṃ` … root_sign `a` | PC 56 `jotiṃ`: sign of DPD joti | `*a` | 8 |
| patimokkha_word_by_word.tsv:4274 | `- pariḷāha` … root_sign `a` | PC 57 `pariḷāha`: sign of DPD pariḷāha | `ya` | 8 |
| patimokkha_word_by_word.tsv:4922 | `moho` … root_sign `*e` | PC 73 `moho`: sign of DPD moha | `ya` | 8 |
| patimokkha_word_by_word.tsv:5185 | `*āpe` | PC 84 `uggahāpetvā`: sign of DPD uggaṇhāpeti | `ṇhā *āpe` | 8 |
| patimokkha_word_by_word.tsv:5492 | `nimantitā` … root_gp `1` | PD 2 `nimantitā`: group of √mant in DPD | `8` | 8 |
| patimokkha_word_by_word.tsv:5492 | `nimantitā` … root_sign `a` | PD 2 `nimantitā`: sign of DPD nimantita | `*e` | 8 |
| patimokkha_word_by_word.tsv:5583 | `animantito` … root_gp `1` | PD 3 `animantito`: group of √mant in DPD | `8` | 8 |
| patimokkha_word_by_word.tsv:5629 | `appaṭisaṃviditaṃ` … root_gp `1` | PD 4 `appaṭisaṃviditaṃ`: group of √vid in DPD | `8` | 8 |
| patimokkha_word_by_word.tsv:5629 | `appaṭisaṃviditaṃ` … root_sign `a` | PD 4 `appaṭisaṃviditaṃ`: sign of DPD appaṭisaṃvidita | `*e` | 8 |
| patimokkha_word_by_word.tsv:5843, 5863, 5883 | `- pacālakaṃ` … root_sign `*e` | SE 15 `pacālakaṃ`, SE 17 `pacālakaṃ`, SE 19 `pacālakaṃ`: sign of DPD pacālaka | `a` | 8 |
| patimokkha_word_by_word.tsv:6055 | `*aya` | SE 36 `byañjanaṃ`: sign of DPD byañjana | `*e` | 8 |
| patimokkha_word_by_word.tsv:6173 | `- avacchedakaṃ` … root_sign `*e` | SE 45 `avacchedakaṃ`: sign of DPD avacchedaka | `ṃa` | 8 |
| patimokkha_word_by_word.tsv:6248, 6258, 6268 | `- nillehakaṃ` … root_sign `a` | SE 52 `nillehakaṃ`, SE 53 `nillehakaṃ`, SE 54 `nillehakaṃ`: sign of DPD nillehaka | `*a` | 8 |
| patimokkha_word_by_word.tsv:6758 | `sammodamānehi` … root_sign `a` | AS `sammodamānehi`: sign of DPD sammodamāna | `*a` | 8 |

### Bases: notation only (`(caus)`, `(pass)`, `(irreg)`, middle step, asterisk)

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| patimokkha_word_by_word.tsv:53, 3228, 3241 | `√ruc + *e > roce` | NI `ārocetha`, PC 08 `āroceyya`, PC 09 `āroceyya`: DPD marks it, or shows the middle step | `√ruc + *e > roce (caus)` | 6 |
| patimokkha_word_by_word.tsv:78, 125, 160, 2604, 2613, 4058, 4059, 5205 | `√as + a > sa` | NI `asantiyā`, NI `santiṃ`, NI `santī`, NP 16 `asante` … (8 rows): DPD marks it, or shows the middle step | `√as + a > asa > sa (irreg)` | 6 |
| patimokkha_word_by_word.tsv:115 | `√su + *e > sāve` | NI `anussāvitaṃ`: DPD marks it, or shows the middle step | `√su + *e > sāve (caus)` | 6 |
| patimokkha_word_by_word.tsv:132, 141, 407, 427, 450, 455, 1066, 1529, 1671, 1757, 3076, 3139, 3349, 3457, 3640, 3833, 4404, 4415, 4434, 4445, 4469, 4508, 4600, 4636, 4750, 4863, 4884, 5110 | `√ñā + nā > jānā` | NI `sampajāna`, PA 4 `anabhijānaṃ`, PA 4 `jānāmi`, PA 4 `ajānaṃ` … (28 rows): DPD marks it, or shows the middle step | `√ñā + nā > ñānā > jānā (irreg)` | 6 |
| patimokkha_word_by_word.tsv:233, 547, 1628, 1825, 3134, 3316, 3339, 3980, 4116, 4171, 4876, 5450, 5704, 6481, 6483, 6494, 6496, 6598, 6750 | `√gam + a > gaccha (irreg)` | PA `āgacchanti`, SA `āgacchanti`, AN `āgacchanti`, NP `āgacchanti` … (19 rows): DPD marks it, or shows the middle step | `√gam + a > gama > gaccha (irreg)` | 6 |
| patimokkha_word_by_word.tsv:282, 324 | `√ādā + ya > ādāya > ādiya` | PA 2 `ādiyeyya`, PA 2 `ādiyamāno`: DPD marks it, or shows the middle step | `√ādā + ya > ādāya > ādiya (irreg)` | 6 |
| patimokkha_word_by_word.tsv:295 | `√gah + ṇhā > gahe (irreg)` | PA 2 `gahetvā`: DPD marks it, or shows the middle step | `√gah + ṇhā > gaṇhā > gahe (irreg)` | 6 |
| patimokkha_word_by_word.tsv:342, 4396, 4923 | `√ruh + *e > rohe > rope (caus)` | PA 3 `voropeyya`, PC 61 `voropeyya`, PC 73 `āropetabbo`: DPD marks it, or shows the middle step | `√ruh + *e > rohe > rope (caus, irreg)` | 6 |
| patimokkha_word_by_word.tsv:356, 391 | `√vaṇṇ + *e > vaṇṇe` | PA 3 `saṃvaṇṇeyya`: DPD marks it, or shows the middle step | `√vaṇṇ + e > vaṇṇe` | 6 |
| patimokkha_word_by_word.tsv:359, 394 | `√ādā + āpe > ādape (irreg)` | PA 3 `samādapeyya`: DPD marks it, or shows the middle step | `√ādā + āpe > ādāpe > ādape (caus, irreg)` | 6 |
| patimokkha_word_by_word.tsv:424, 4115 | `√dis + a > dassa` | PA 4 `dassanaṃ`, PC 48 `dassanāya`: DPD marks it, or shows the middle step | `√dis + a > disa > dassa (irreg)` | 6 |
| patimokkha_word_by_word.tsv:430, 456, 457 | `√dis + a > passa` | PA 4 `passāmi`, PA 4 `apassaṃ`: DPD marks it, or shows the middle step | `√dis + a > disa > passa (irreg)` | 6 |
| patimokkha_word_by_word.tsv:575 | `√saj + ya > sajja` | SA 2 `saṃsaggaṃ`: DPD marks it, or shows the middle step | `√saj + ya > sajja (pass)` | 6 |
| patimokkha_word_by_word.tsv:732, 736, 773, 779 | `√dis + *e > dese` | SA 6 `desanāya`, SA 6 `desetabbaṃ`, SA 7 `desanāya`, SA 7 `desetabbaṃ`: DPD marks it, or shows the middle step | `√dis + *e > dese (caus)` | 6 |
| patimokkha_word_by_word.tsv:757 | `√kam + *e > kāme` | SA 6 `atikkāmeyya`: DPD marks it, or shows the middle step | `√kam + *e > kāme (caus)` | 6 |
| patimokkha_word_by_word.tsv:810, 870, 4986 | `√dhaṃs + *e > dhaṃse (caus)` | SA 8 `anuddhaṃseyya`, SA 9 `anuddhaṃseyya`, PC 76 `anuddhaṃseyya`: DPD marks it, or shows the middle step | `√dhaṃs + e > dhaṃse (caus)` | 6 |
| patimokkha_word_by_word.tsv:1108 | `√ruc + ya > rucca` | SA 11 `ruccittha`: DPD marks it, or shows the middle step | `√ruc + ya > rucca (pass)` | 6 |
| patimokkha_word_by_word.tsv:1259, 4757 | `√ṭhā + āpe > ṭhāpe` | SA 12 `vuṭṭhāpanena`, PC 70 `upaṭṭhāpeyya`: DPD marks it, or shows the middle step | `√ṭhā + āpe > ṭhāpe (caus)` | 6 |
| patimokkha_word_by_word.tsv:1317, 1325, 1346, 1355, 1455, 1462 | `√su + ya > suyya (pass)` | SA 13 `suyyanti` … (6 rows): DPD marks it, or shows the middle step | `√su + ya > suya > sūya > suyya (pass, irreg)` | 6 |
| patimokkha_word_by_word.tsv:1646, 1738, 3187, 3197, 3356, 3664, 4020, 4034, 4048, 4343, 4619, 4764 | `√kapp + *e > kappe (caus)` | AN 1 `kappeyya`, AN 2 `kappeyya`, PC 05 `kappeyya`, PC 06 `kappeyya` … (12 rows): DPD marks it, or shows the middle step | `√kapp + e > kappe (caus)` | 6 |
| patimokkha_word_by_word.tsv:1888, 1889, 2594, 2595, 2780, 2984, 2987, 3782, 5467, 5590, 5636, 5965 | `√gah + ṇhā > gahe` | NP 3 `paṭiggahetabbaṃ`, NP 3 `paṭiggahetvā`, NP 16 `paṭiggahetabbāni`, NP 16 `paṭiggahetvā` … (12 rows): DPD marks it, or shows the middle step | `√gah + ṇhā > gaṇhā > gahe (irreg)` | 6 |
| patimokkha_word_by_word.tsv:1936, 2627 | `√dhov + āpe > dhovāpe` | NP 4 `dhovāpeyya`, NP 17 `dhovāpeyya`: DPD marks it, or shows the middle step | `√dhov + āpe > dhovāpe (caus)` | 6 |
| patimokkha_word_by_word.tsv:1938, 2629 | `√raj + āpe > rajāpe` | NP 4 `rajāpeyya`, NP 17 `rajāpeyya`: DPD marks it, or shows the middle step | `√raj + āpe > rajāpe (caus)` | 6 |
| patimokkha_word_by_word.tsv:1940 | `√kuṭ + *āpe > koṭāpe` | NP 4 `ākoṭāpeyya`: DPD marks it, or shows the middle step | `√kuṭ + *āpe > koṭāpe (caus)` | 6 |
| patimokkha_word_by_word.tsv:1975, 2299, 2313, 2861, 3904, 6078 | `√ñā + āpe > ñāpe` | NP 6 `viññāpeyya`, NP 10 `saññāpetvā`, NP 10 `saññatto`, NP 26 `viññāpetvā` … (6 rows): DPD marks it, or shows the middle step | `√ñā + āpe > ñāpe (caus)` | 6 |
| patimokkha_word_by_word.tsv:2339 | `√sar + *e > sāre` | NP 10 `sāretabbo`: DPD marks it, or shows the middle step | `√sar + *e > sāre (caus)` | 6 |
| patimokkha_word_by_word.tsv:2353, 2360, 2381, 2392, 2399 | `√pad + *e > phāde` | NP 10 `abhinipphādeyya` … (5 rows): DPD marks it, or shows the middle step | `√pad + *e > pāde > phāde (caus, irreg)` | 6 |
| patimokkha_word_by_word.tsv:2412 | `√hi + *e > he` | NP 10 `pāhetabbo`: DPD marks it, or shows the middle step | `√hi + e > he (caus)` | 6 |
| patimokkha_word_by_word.tsv:2462, 2478, 2513, 2523, 2543, 2578, 5231, 5273, 5374 | `√kar + *āpe > kārāpe` | NP 11 `kārāpeyya`, NP 12 `kārāpeyya`, NP 13 `kārāpeyya`, NP 14 `kārāpetvā` … (9 rows): DPD marks it, or shows the middle step | `√kar + *āpe > kārāpe (caus)` | 6 |
| patimokkha_word_by_word.tsv:2536, 2538 | `√sajj + *e > sajje` | NP 14 `visajjetvā`, NP 14 `avisajjetvā`: DPD marks it, or shows the middle step | `√sajj + e > sajje (caus)` | 6 |
| patimokkha_word_by_word.tsv:2552, 3406, 4358, 4886, 5279, 5739, 6407, 6442, 6444, 6456, 6459, 6470 | `√sad + a > sīda` | NP 15 `nisīdana`, PC 18 `abhinisīdeyya`, PC 60 `nisīdanaṃ`, PC 73 `nisinna` … (12 rows): DPD marks it, or shows the middle step | `√sad + a > sada > sīda (irreg)` | 6 |
| patimokkha_word_by_word.tsv:2598, 3978 | `√yuj + *e > yoje` | NP 16 `yojana`, PC 42 `uyyojeyya`: DPD marks it, or shows the middle step | `√yuj + *e > yoje (caus)` | 6 |
| patimokkha_word_by_word.tsv:2631 | `√jaṭ + āpe > jaṭāpe` | NP 17 `vijaṭāpeyya`: DPD marks it, or shows the middle step | `√jaṭ + āpe > jaṭāpe (caus)` | 6 |
| patimokkha_word_by_word.tsv:2648, 5168, 5185 | `√gah + ṇhā + āpe > gaṇhāpe` | NP 18 `uggaṇhāpeyya`, PC 84 `uggaṇhāpeyya`, PC 84 `uggahāpetvā`: DPD marks it, or shows the middle step | `√gah + ṇhā + āpe > gaṇhāpe (caus)` | 6 |
| patimokkha_word_by_word.tsv:2849 | `√chid + ṃa + āpe > chindāpe` | NP 25 `acchindāpeyya`: DPD marks it, or shows the middle step | `√chid + ṃa + āpe > chindāpe (caus)` | 6 |
| patimokkha_word_by_word.tsv:2866, 2882 | `√ve + *āpe > vāyāpe` | NP 26 `vāyāpeyya`, NP 27 `vāyāpeyya`: DPD marks it, or shows the middle step | `√ve + *āpe > vāyāpe (caus)` | 6 |
| patimokkha_word_by_word.tsv:2913 | `√ar + āpe > appe` | NP 27 `appitaṃ`: DPD marks it, or shows the middle step | `√ar + āpe > arāpe > appe (caus, irreg)` | 6 |
| patimokkha_word_by_word.tsv:2922 | `√likh + *e > lekhe` | NP 27 `suvilekhitaṃ`: DPD marks it, or shows the middle step | `√likh + *e > lekhe (caus)` | 6 |
| patimokkha_word_by_word.tsv:2955, 3270 | `√pat + *e > pāte` | NP 27 `pāta`, PC 11 `pātabyatāya`: DPD marks it, or shows the middle step | `√pat + *e > pāte (caus)` | 6 |
| patimokkha_word_by_word.tsv:3081, 5101, 5115 | `√nam + *e > ṇāme` | NP 30 `pariṇāmeyya`, PC 81 `pariṇāmenti`, PC 82 `pariṇāmeyya`: DPD marks it, or shows the middle step | `√nam + *e > nāme > ṇāme (caus, irreg)` | 6 |
| patimokkha_word_by_word.tsv:3167 | `√vac + *e > vāce` | PC 04 `vāceyya`: DPD marks it, or shows the middle step | `√vac + *e > vāce (caus)` | 6 |
| patimokkha_word_by_word.tsv:3254 | `√khaṇ + *āpe > khaṇāpe` | PC 10 `khaṇāpeyya`: DPD marks it, or shows the middle step | `√khaṇ + āpe > khaṇāpe (caus)` | 6 |
| patimokkha_word_by_word.tsv:3283 | `√jhā + āpe > jhāpe` | PC 13 `ujjhāpanake`: DPD marks it, or shows the middle step | `√jhā + āpe > jhāpe (caus)` | 6 |
| patimokkha_word_by_word.tsv:3284 | `√khī + a > khiyya (irreg)` | PC 13 `khiyyanake`: DPD marks it, or shows the middle step | `√khī + a > khīya > khiyya (irreg)` | 6 |
| patimokkha_word_by_word.tsv:3304, 3329 | `√thar + āpe > tharāpe` | PC 14 `santharāpetvā`, PC 15 `santharāpetvā`: DPD marks it, or shows the middle step | `√thar + āpe > tharāpe (caus)` | 6 |
| patimokkha_word_by_word.tsv:3313, 3336 | `√dhar + āpe > dharāpe` | PC 14 `uddharāpeyya`, PC 15 `uddharāpeyya`: DPD marks it, or shows the middle step | `√dhar + āpe > dharāpe (caus)` | 6 |
| patimokkha_word_by_word.tsv:3384 | `√kaḍḍh + āpe > kaḍḍhāpe` | PC 17 `nikkaḍḍhāpeyya`: DPD marks it, or shows the middle step | `√kaḍḍh + āpe > kaḍḍhāpe (caus)` | 6 |
| patimokkha_word_by_word.tsv:3425 | `√ṭhā + āpe > ṭhāpe > ṭhape` | PC 19 `ṭhapanāya`: DPD marks it, or shows the middle step | `√ṭhā + āpe > ṭhāpe > ṭhape (caus, irreg)` | 6 |
| patimokkha_word_by_word.tsv:3466 | `√sic + ṃa + āpe > siñcāpe` | PC 20 `siñcāpeyya`: DPD marks it, or shows the middle step | `√sic + ṃa + āpe > siñcāpe (caus)` | 6 |
| patimokkha_word_by_word.tsv:3564 | `√siv + ya > sibba` | PC 26 `sibbeyya`: DPD marks it, or shows the middle step | `√siv + ya > sivva > sibba (irreg)` | 6 |
| patimokkha_word_by_word.tsv:3643 | `√pac + *e > pāce` | PC 29 `paripācitaṃ`: DPD marks it, or shows the middle step | `√pac + *e > pāce (caus)` | 6 |
| patimokkha_word_by_word.tsv:3650 | `√rabh + a > rambha` | PC 29 `samārambhā`: DPD marks it, or shows the middle step | `√rabh + a > rabha > rambha (irreg)` | 6 |
| patimokkha_word_by_word.tsv:3835, 5519, 5541 | `√sad + *e > sāde` | PC 36 `āsādana`, PD 2 `apasādetabbā`, PD 2 `apasādetuṃ`: DPD marks it, or shows the middle step | `√sad + *e > sāde (caus)` | 6 |
| patimokkha_word_by_word.tsv:4169 | `√dis + a > disa > dassa` | PC 50 `dassanaṃ`: DPD marks it, or shows the middle step | `√dis + a > disa > dassa (irreg)` | 6 |
| patimokkha_word_by_word.tsv:4214 | `√bhis + ṃa + āpe > bhiṃsāpe` | PC 55 `bhiṃsāpeyya`: DPD marks it, or shows the middle step | `√bhis + ṃa + āpe > bhiṃsāpe (caus)` | 6 |
| patimokkha_word_by_word.tsv:4227, 4997 | `√dhā + a > daha` | PC 56 `samādaheyya`, PC 77 `upadaheyya`: DPD marks it, or shows the middle step | `√dhā + a > dhā > daha (irreg)` | 6 |
| patimokkha_word_by_word.tsv:4229 | `√dhā + āpe > dahāpe` | PC 56 `samādahāpeyya`: DPD marks it, or shows the middle step | `√dhā + āpe > dhāpe > dahāpe (caus, irreg)` | 6 |
| patimokkha_word_by_word.tsv:4370 | `√dhā + āpe > dhāpe` | PC 60 `apanidhāpeyya`: DPD marks it, or shows the middle step | `√dhā + āpe > dhāpe (caus)` | 6 |
| patimokkha_word_by_word.tsv:4425 | `√kuṭ + *e > koṭe` | PC 63 `ukkoṭeyya`: DPD marks it, or shows the middle step | `√kuṭ + *e > koṭe (caus)` | 6 |
| patimokkha_word_by_word.tsv:4451 | `√pad + *e > pāde` | PC 65 `upasampādeyya`: DPD marks it, or shows the middle step | `√pad + *e > pāde (caus)` | 6 |
| patimokkha_word_by_word.tsv:4753 | `√nas + *e > nāse` | PC 70 `nāsitaṃ`: DPD marks it, or shows the middle step | `√nas + *e > nāse (caus)` | 6 |
| patimokkha_word_by_word.tsv:4755 | `√lap + *e > lāpe` | PC 70 `upalāpeyya`: DPD marks it, or shows the middle step | `√lap + *e > lāpe (caus)` | 6 |
| patimokkha_word_by_word.tsv:5507, 5511 | `√dā + a > de` | PD 2 `detha`: DPD marks it, or shows the middle step | `√dā + a > dāya > de (irreg)` | 6 |
| patimokkha_word_by_word.tsv:6092 | `√lok + *e > loke` | SE 38 `olokessāmi`: DPD marks it, or shows the middle step | `√lok + e > loke` | 6 |
| patimokkha_word_by_word.tsv:6212 | `√car + *e > chāre` | SE 49 `nicchārakaṃ`: DPD marks it, or shows the middle step | `√car + *e > cāre > chāre (caus, irreg)` | 6 |

### Bases that differ from DPD in the result or a step

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| patimokkha_word_by_word.tsv:62, 1911, 1920, 2165 | `√as > sa` | NI `santā`, NP 3 `satiyā`, NP 9 `santā`: result, root or step differs from DPD | `√as + a > asa > sa (irreg)` | 8 |
| patimokkha_word_by_word.tsv:257, 4518, 4561, 4644, 4687 | `√sev + a` | PA 1 `paṭiseveyya`, PC 68 `paṭisevato`, PC 70 `paṭisevato` … (5 rows): result, root or step differs from DPD | `√sev + a > seva` | 8 |
| patimokkha_word_by_word.tsv:300, 1408, 1412 | `√vaj + *e > vāje > bāje` | PA 2 `pabbājeyyuṃ`, SA 13 `pabbājenti`: result, root or step differs from DPD | `√vaj + *e > vāje (caus)` | 8 |
| patimokkha_word_by_word.tsv:437, 439, 830, 832, 884, 886 | `√gāh + īya > gāhiya (pass)` | PA 4 `samanuggāhiyamāno`, PA 4 `asamanuggāhiyamāno`, SA 8 `samanuggāhiyamāno`, SA 8 `asamanuggāhiyamāno` … (6 rows): result, root or step differs from DPD | `√gāh + iya > gāhiya (pass)` | 8 |
| patimokkha_word_by_word.tsv:919, 2746 | `- bhedana` (base cell empty) | SA 10 `bhedana`, NP 22 `bhedanāya`: the word is built on the causative base, the cell is empty | `√bhid + *e > bhede (caus)`; construction as DPD (`bhede + ana`) | 8 |
| patimokkha_word_by_word.tsv:925, 2378, 5032 | `√ṭhā + ṭhā > tiṭṭha` | SA 10 `tiṭṭheyya`, NP 10 `tiṭṭhamāno`, PC 78 `tiṭṭheyya`: result, root or step differs from DPD | `√ṭhā + ṭhā + a > tiṭṭha` | 8 |
| patimokkha_word_by_word.tsv:975, 1131, 1174, 1267, 1376, 1479, 4570, 4696, 4780 | `√vac + ya > vucca (pass)` | SA 10 `vuccamāno`, SA 11 `vuccamānā`, SA 12 `vuccamāno`, SA 13 `vuccamāno` … (9 rows): result, root or step differs from DPD | `√vac > vuc + ya > vucca (pass, irreg)` | 8 |
| patimokkha_word_by_word.tsv:1195, 1239 | `√vac + ssa > vakkha` | SA 12 `vakkhāmi`, SA 12 `vakkhanti`: result, root or step differs from DPD | `√vac + a + ssa > vakkha (fut, irreg)` | 8 |
| patimokkha_word_by_word.tsv:1581 | `√vhe > bhe` | SA `abbheyya`: result, root or step differs from DPD | `√vhe + a > vhe` | 8 |
| patimokkha_word_by_word.tsv:1864, 3065 | `√vas + a` | NP 2 `vippavaseyya`, NP 29 `vippavaseyya`: result, root or step differs from DPD | `√vas + a > vasa` | 8 |
| patimokkha_word_by_word.tsv:1886, 2592, 3030, 3766 | `√kaṅkh + ṃa > kaṅkha` | NP 3 `ākaṅkhamānena`, NP 16 `ākaṅkhamānena`, NP 29 `ākaṅkhamāno`, PC 34 `ākaṅkhamānena`: result, root or step differs from DPD | `√kaṅkh + a > kaṅkha` | 8 |
| patimokkha_word_by_word.tsv:2776, 3887 | `phāṇitaṃ` (base cell empty) | NP 23 `phāṇitaṃ`, PC 39 `phāṇitaṃ`: the word is built on the causative base, the cell is empty | `√phaṇ + *e > phāṇe (caus)`; construction as DPD (`phāṇe + ita`) | 8 |
| patimokkha_word_by_word.tsv:3311, 3334 | `√dhar + a` | PC 14 `uddhareyya`, PC 15 `uddhareyya`: result, root or step differs from DPD | `√dhar + a > dhara` | 8 |
| patimokkha_word_by_word.tsv:3449 | `√ṭhā + ṭhā > ṭhaha` | PC 19 `adhiṭṭhaheyya`: result, root or step differs from DPD | `√ṭhā + a > ṭhaha` | 8 |
| patimokkha_word_by_word.tsv:3566 | `√siv + ya + āpe > sibbāpe` | PC 26 `sibbāpeyya`: result, root or step differs from DPD | `√siv + *āpe > sīvāpe > sivvāpe > sibbāpe (caus, irreg)` | 8 |
| patimokkha_word_by_word.tsv:3773 | `gah + ṇhā > gahe (irreg)` | PC 34 `paṭiggahetabbā`: result, root or step differs from DPD | `√gah + ṇhā > gaṇhā > gahe (irreg)` | 8 |
| patimokkha_word_by_word.tsv:4056, 5492, 5583 | `nimantito` (base cell empty) | PC 46 `nimantito`, PD 2 `nimantitā`, PD 3 `animantito`: the word is built on the causative base, the cell is empty | `√mant + e > mante`; construction as DPD (`ni + mante + ita`) | 8 |
| patimokkha_word_by_word.tsv:4224 | `siv + *e > sīve > sivve > sibbe` | PC 56 `visibbana`: result, root or step differs from DPD | `√siv + *e > sīve > sivve > sibbe (caus, irreg)` | 8 |
| patimokkha_word_by_word.tsv:4368 | `√dhā + a > dhe (irreg)` | PC 60 `apanidheyya`: result, root or step differs from DPD | `√dhā + *e > dhe (caus)` | 8 |
| patimokkha_word_by_word.tsv:5183 | `√gah + ṇhā > gaṇhe` | PC 84 `uggahetvā`: result, root or step differs from DPD | `√gah + ṇhā > gaṇhā > gahe (irreg)` | 8 |

### Compound types that differ from DPD

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| patimokkha_word_by_word.tsv:100 | `abyayībhāva > bahubbīhi` | NI `paccekapuṭṭhassa`: DPD paccekapuṭṭha | type `kammadhāraya`, compound construction `pacceka + puṭṭha` | 8 |
| patimokkha_word_by_word.tsv:278 | `instrumental tappurisa` | PA 2 `theyyasaṅkhātaṃ`: DPD theyyasaṅkhāta | type `kammadhāraya`, compound construction `theyya + saṅkhāta` | 8 |
| patimokkha_word_by_word.tsv:286 | `kammadhāraya` | PA 2 `yathārūpe`: DPD yathārūpa | type `kammadhāraya > bahubbīhi`, compound construction `yathā + rūpa` | 8 |
| patimokkha_word_by_word.tsv:412 | `kammadhāraya` | PA 4 `manussadhammaṃ`: DPD manussadhamma | type `genitive tappurisa`, compound construction `manuss<b>assa</b> + dhamma` | 8 |
| patimokkha_word_by_word.tsv:419 | `kammadhāraya` | PA 4 `alamariya`: DPD alamariya | type `dative tappurisa > bahubbīhi`, compound construction `alaṃ + ariy<b>assa</b>` | 8 |
| patimokkha_word_by_word.tsv:556 | `kammadhāraya` | SA 1 `supinantā`: DPD supinanta | type `genitive tappurisa`, compound construction `supin<b>assa</b> + anta` | 8 |
| patimokkha_word_by_word.tsv:858 | `kammadhāraya` | SA 9 `aññabhāgiyassa`: DPD aññabhāgiya | type `genitive tappurisa > bahubbīhi`, compound construction `aññ<b>assa</b> + bhāgiya` | 8 |
| patimokkha_word_by_word.tsv:889 | `kammadhāraya` | SA 9 `aññabhāgiyaṃ`: DPD aññabhāgiya | type `genitive tappurisa > bahubbīhi`, compound construction `aññ<b>assa</b> + bhāgiya` | 8 |
| patimokkha_word_by_word.tsv:1160 | `kammadhāraya` | SA 12 `dubbacajātiko`: DPD dubbacajātika | type `kammadhāraya > bahubbīhi`, compound construction `dubbaca + jātika` | 8 |
| patimokkha_word_by_word.tsv:2016 | `abyayībhāva` | NP 7 `santaruttaraparamaṃ`: DPD santaruttaraparama | type `kammadhāraya`, compound construction `santaruttara + parama` | 8 |
| patimokkha_word_by_word.tsv:2664 | `genitive tappurisa` | NP 19 `rūpiyasaṃvohāraṃ`: DPD rūpiyasaṃvohāra | type `instrumental tappurisa`, compound construction `rūpiy<b>ena</b> + saṃvohāra` | 8 |
| patimokkha_word_by_word.tsv:2807, 2825 | `kammadhāraya` | NP 24 `aḍḍhamāso`: DPD aḍḍhamāsa | type `genitive tappurisa`, compound construction `aḍḍha + mās<b>assa</b>` | 8 |
| patimokkha_word_by_word.tsv:2952 | `genitive tappurisa` | NP 27 `piṇḍapātamattaṃ`: DPD piṇḍapātamatta | type `kammadhāraya`, compound construction `piṇḍapāta + matta` | 8 |
| patimokkha_word_by_word.tsv:2967 | `kammadhāraya` | NP 28 `kattikatemāsikapuṇṇamaṃ`: DPD kattikatemāsikapuṇṇamā | type `genitive tappurisa`, compound construction `kattik<b>āya</b> + temāsikapuṇṇamā` | 8 |
| patimokkha_word_by_word.tsv:3216 | `accusative tappurisa` | PC 07 `purisaviggahena`: DPD purisaviggaha | type `kammadhāraya`, compound construction `purisa + viggaha` | 8 |
| patimokkha_word_by_word.tsv:3266 | `accusative tappurisa` | PC 11 `bhūtagāmapātabyatāya`: DPD bhūtagāmapātabyatā | type `genitive tappurisa`, compound construction `bhūtagām<b>assa</b> + pātabyatā` | 8 |
| patimokkha_word_by_word.tsv:3275 | `accusative tappurisa` | PC 12 `aññavādake`: DPD aññavādaka | type `kammadhāraya`, compound construction `añña + vādaka` | 8 |
| patimokkha_word_by_word.tsv:3435, 3446 | `kammadhāraya` | PC 19 `appaharite`: DPD appaharita | type `kammadhāraya > bahubbīhi`, compound construction `appa + harita` | 8 |
| patimokkha_word_by_word.tsv:3506 | `genitive tappurisa` | PC 23 `bhikkhunūpassayaṃ`: DPD bhikkhunūpassaya | type `kammadhāraya`, compound construction `bhikkhunī + upassaya` | 8 |
| patimokkha_word_by_word.tsv:3621 | `kammadhāraya` | PC 28 `uddhaṃgāminiṃ`: DPD uddhaṃgāmī | type `unelided accusative tappurisa`, compound construction `uddh<b>aṃ</b> + gāmī` | 8 |
| patimokkha_word_by_word.tsv:3630 | `kammadhāraya` | PC 28 `tiriyaṃtaraṇāya`: DPD tiriyaṃtaraṇa | type `unelided accusative tappurisa`, compound construction `tiriy<b>aṃ</b> + taraṇa` | 8 |
| patimokkha_word_by_word.tsv:3690 | `locative tappurisa` | PC 32 `gaṇabhojane`: DPD gaṇabhojana | type `dative tappurisa`, compound construction `gaṇ<b>assa</b> + bhojana` | 8 |
| patimokkha_word_by_word.tsv:3704 | `accusative tappurisa` | PC 32 `cīvaradāna`: DPD cīvaradāna | type `genitive tappurisa`, compound construction `cīvar<b>ānaṃ</b> + dāna` | 8 |
| patimokkha_word_by_word.tsv:3914 | `genitive tappurisa` | PC 40 `mukhadvāraṃ`: DPD mukhadvāra | type `kammadhāraya`, compound construction `mukha + dvāra` | 8 |
| patimokkha_word_by_word.tsv:4016 | `kammadhāraya` | PC 43 `sabhojane`: DPD sabhojana | type `instrumental tappurisa > bahubbīhi`, compound construction `sa + ubhojan<b>ehi</b>` | 8 |
| patimokkha_word_by_word.tsv:4090 | `dative tappurisa` | PC 47 `paccayapavāraṇā`: DPD paccayapavāraṇā | type `instrumental tappurisa`, compound construction `paccay<b>ehi</b> + pavāraṇā` | 8 |
| patimokkha_word_by_word.tsv:4159 | `kammadhāraya` | PC 50 `balaggaṃ`: DPD balagga | type `genitive tappurisa`, compound construction `bal<b>assa</b> + agga` | 8 |
| patimokkha_word_by_word.tsv:4167 | `accusative tappurisa` | PC 50 `anīkadassanaṃ`: DPD anīkadassana | type `genitive tappurisa`, compound construction `anīk<b>ānaṃ</b> + dassana` | 8 |
| patimokkha_word_by_word.tsv:4198 | `kammadhāraya` | PC 53 `hassadhamme`: DPD hassadhamma | type `genitive tappurisa`, compound construction `hass<b>assa</b> + dhamma` | 8 |
| patimokkha_word_by_word.tsv:4223 | `locative tappurisa` | PC 56 `visibbanāpekkho`: DPD visibbanāpekkha | type `accusative tappurisa`, compound construction `visibban<b>aṃ</b> + apekkha` | 8 |
| patimokkha_word_by_word.tsv:4240 | `abyayībhāva` | PC 57 `orenaḍḍhamāsaṃ`: DPD orenaḍḍhamāsa | type `kammadhāraya`, compound construction `orena + aḍḍhamāsa` | 8 |
| patimokkha_word_by_word.tsv:4242 | `digu` | PC 57 `aḍḍhamāsaṃ`: DPD aḍḍhamāsa | type `genitive tappurisa`, compound construction `aḍḍha + mās<b>assa</b>` | 8 |
| patimokkha_word_by_word.tsv:4270 | `genitive tappurisa` | PC 57 `uṇhasamayo`: DPD uṇhasamaya | type `kammadhāraya`, compound construction `uṇha + samaya` | 8 |
| patimokkha_word_by_word.tsv:4294 | `accusative tappurisa` | PC 58 `cīvaralābhena`: DPD cīvaralābha | type `genitive tappurisa`, compound construction `cīvar<b>assa</b> + lābha` | 8 |
| patimokkha_word_by_word.tsv:4360, 5230 | `genitive tappurisa` | PC 60 `sūcigharaṃ`, PC 86 `sūcigharaṃ`: DPD sūcighara | type `dative tappurisa`, compound construction `sūc<b>iyā</b> + ghara` | 8 |
| patimokkha_word_by_word.tsv:4374 | `locative tappurisa` | PC 60 `hassāpekkho`: DPD hassāpekkha | type `accusative tappurisa`, compound construction `hass<b>aṃ</b> + apekkha` | 8 |
| patimokkha_word_by_word.tsv:4416 | `kammadhāraya` | PC 63 `yathādhammaṃ`: DPD yathādhammaṃ (ind) | type `abyayībhāva`, compound construction `yathā + dhammaṃ` | 8 |
| patimokkha_word_by_word.tsv:4789 | `genitive tappurisa` | PC 71 `sikkhāpade`: DPD sikkhāpada | type `kammadhāraya`, compound construction `sikkhā + pada` | 8 |
| patimokkha_word_by_word.tsv:4798 | `accusative tappurisa` | PC 71 `vinayadharaṃ`: DPD vinayadhara | type `genitive tappurisa`, compound construction `vinay<b>assa</b> + dhara` | 8 |
| patimokkha_word_by_word.tsv:4832 | `genitive tappurisa` | PC 72 `sikkhāpadehi`: DPD sikkhāpada | type `kammadhāraya`, compound construction `sikkhā + pada` | 8 |
| patimokkha_word_by_word.tsv:4844 | `genitive tappurisa` | PC 72 `sikkhāpada`: DPD sikkhāpada | type `kammadhāraya`, compound construction `sikkhā + pada` | 8 |
| patimokkha_word_by_word.tsv:4917 | `kammadhāraya` | PC 73 `yathādhammo`: DPD yathādhamma | type `kammadhāraya > bahubbīhi`, compound construction `yathā + dhamma` | 8 |
| patimokkha_word_by_word.tsv:5022 | `kammadhāraya > bahubbīhi` | PC 78 `bhaṇḍanajātānaṃ`: DPD bhaṇḍanajāta | type `accusative tappurisa > bahubbīhi`, compound construction `bhaṇḍan<b>aṃ</b> + jāta` | 8 |
| patimokkha_word_by_word.tsv:5025 | `kammadhāraya > bahubbīhi` | PC 78 `kalahajātānaṃ`: DPD kalahajāta | type `accusative tappurisa > bahubbīhi`, compound construction `kalah<b>aṃ</b> + jāta` | 8 |
| patimokkha_word_by_word.tsv:5058, 5092 | `kammadhāraya` | PC 79 `khiyyanadhammaṃ`, PC 81 `khiyyanadhammaṃ`: DPD khiyyanadhamma | type `genitive tappurisa`, compound construction `khiyyan<b>assa</b> + dhamma` | 8 |
| patimokkha_word_by_word.tsv:5139 | `kammadhāraya > bahubbīhi` | PC 83 `aniggataratanake`: DPD aniggataratanaka | type `kammadhāraya`, compound construction `aniggata + ratanaka` | 8 |
| patimokkha_word_by_word.tsv:5762, 5772 | `kammadhāraya` | SE 7 `okkhittacakkhu`, SE 8 `okkhittacakkhu`: DPD okkhittacakkhu | type `kammadhāraya > bahubbīhi`, compound construction `okkhitta + cakkhu` | 8 |
| patimokkha_word_by_word.tsv:5822, 5832 | `kammadhāraya` | SE 13 `appasaddo`, SE 14 `appasaddo`: DPD appasadda | type `kammadhāraya > bahubbīhi`, compound construction `appa + sadda` | 8 |
| patimokkha_word_by_word.tsv:5972, 6018 | `accusative tappurisa` | SE 28 `pattasaññī`, SE 32 `pattasaññī`: DPD pattasaññī | type `genitive tappurisa > bahubbīhi`, compound construction `patt<b>assa</b> + saññī` | 8 |
| patimokkha_word_by_word.tsv:6126 | `genitive tappurisa` | SE 41 `mukhadvāraṃ`: DPD mukhadvāra | type `kammadhāraya`, compound construction `mukha + dvāra` | 8 |
| patimokkha_word_by_word.tsv:6289 | `dative tappurisa` | SE 56 `pattadhovanaṃ`: DPD pattadhovana | type `genitive tappurisa`, compound construction `patt<b>assa</b> + dhovana` | 8 |
| patimokkha_word_by_word.tsv:6302 | `kammadhāraya > bahubbīhi` | SE 57 `chattapāṇissa`: DPD chattapāṇī; the adjective reading ("with … in hand") speaks for the current cell | type `kammadhāraya`, compound construction `chatta + pāṇī` | 5 |
| patimokkha_word_by_word.tsv:6316 | `kammadhāraya > bahubbīhi` | SE 58 `daṇḍapāṇissa`: DPD daṇḍapāṇī; the adjective reading ("with … in hand") speaks for the current cell | type `kammadhāraya`, compound construction `daṇḍa + pāṇī` | 5 |
| patimokkha_word_by_word.tsv:6328 | `kammadhāraya > bahubbīhi` | SE 59 `satthapāṇissa`: DPD satthapāṇī; the adjective reading ("with … in hand") speaks for the current cell | type `kammadhāraya`, compound construction `sattha + pāṇī` | 5 |
| patimokkha_word_by_word.tsv:6340 | `kammadhāraya > bahubbīhi` | SE 60 `āvudhapāṇissa`: DPD āvudhapāṇī; the adjective reading ("with … in hand") speaks for the current cell | type `kammadhāraya`, compound construction `āvudha + pāṇī` | 5 |
| patimokkha_word_by_word.tsv:6358 | `locative tappurisa` | SE 61 `pādukārūḷhassa`: DPD pādukārūḷha | type `accusative tappurisa`, compound construction `pāduk<b>aṃ</b> + ārūḷha` | 8 |
| patimokkha_word_by_word.tsv:6370 | `locative tappurisa` | SE 62 `upāhanārūḷhassa`: DPD upāhanārūḷha | type `accusative tappurisa`, compound construction `upāhan<b>e</b> + ārūḷha` | 8 |
| patimokkha_word_by_word.tsv:6610 | `kammadhāraya` | AS `sammukhāvinayo`: DPD sammukhāvinaya | type `instrumental tappurisa`, compound construction `sammukh<b>ā</b> + vinaya` | 8 |

### Compound construction against DPD

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| patimokkha_word_by_word.tsv:389 | `maraṇassa + vaṇṇa` | PA 3 `maraṇavaṇṇaṃ`: ending not in bold; 123 other rows mark it | `maraṇ<b>assa</b> + vaṇṇa` | 7 |
| patimokkha_word_by_word.tsv:418 | `alamariya + ñāṇadassanaṃ` | PA 4 `alamariyañāṇadassanaṃ`: DPD alamariyañāṇadassana | `alamariya + ñāṇadassana` | 8 |
| patimokkha_word_by_word.tsv:569 | `māt<b>ūnaṃ</b> + gāma` | SA 2 `mātugāmena`: DPD mātugāma | `mātar<b>ānaṃ</b> + gāma` | 8 |
| patimokkha_word_by_word.tsv:593, 616, 661, 691, 758, 796, 847, 907, 1004, 1152, 1288, 1500 | `saṅgha + ādisese` | SA 2 `saṅghādiseso`, SA 3 `saṅghādiseso`, SA 4 `saṅghādiseso`, SA 5 `saṅghādiseso` … (12 rows): ending not in bold; 123 other rows mark it | `saṅgha + ādises<b>e</b>` | 7 |
| patimokkha_word_by_word.tsv:603 | `māt<b>ūnaṃ</b> + gāma` | SA 3 `mātugāmaṃ`: DPD mātugāma | `mātar<b>ānaṃ</b> + gāma` | 8 |
| patimokkha_word_by_word.tsv:626 | `māt<b>ūnaṃ</b> + gāma` | SA 4 `mātugāmassa`: DPD mātugāma | `mātar<b>ānaṃ</b> + gāma` | 8 |
| patimokkha_word_by_word.tsv:703 | `atta<b>no</b> + uddesa` | SA 6 `attuddesaṃ`: ending not in bold; 123 other rows mark it | `att<b>ano</b> + uddesa` | 7 |
| patimokkha_word_by_word.tsv:768 | `attano + uddesa` | SA 7 `attuddesaṃ`: ending not in bold; 123 other rows mark it | `att<b>ano</b> + uddesa` | 7 |
| patimokkha_word_by_word.tsv:943 | `bhedanāya + saṃvattanika` | SA 10 `bhedanasaṃvattanikaṃ`: ending not in bold; 123 other rows mark it | `bhedan<b>āya</b> + saṃvattanika` | 7 |
| patimokkha_word_by_word.tsv:960, 1120 | `eko + uddeso` | SA 10 `ekuddeso`, SA 11 `ekuddeso`: DPD ekuddesa | `eka + uddesa` | 8 |
| patimokkha_word_by_word.tsv:1096 | `dhammaṃ + vādī` | SA 11 `dhammavādī`: ending not in bold; 123 other rows mark it | `dhamm<b>aṃ</b> + vādī` | 7 |
| patimokkha_word_by_word.tsv:1100 | `vinayaṃ + vādī` | SA 11 `vinayavādī`: ending not in bold; 123 other rows mark it | `vinay<b>aṃ</b> + vādī` | 7 |
| patimokkha_word_by_word.tsv:1258 | `aññaṃ + añña` | SA 12 `aññamañña`: ending not in bold; 123 other rows mark it | `aññ<b>aṃ</b> + añña` | 7 |
| patimokkha_word_by_word.tsv:1338, 1447 | `kulāni + dūsaka` | SA 13 `kuladūsako`: ending not in bold; 123 other rows mark it | `kul<b>āni</b> + dūsaka` | 7 |
| patimokkha_word_by_word.tsv:1398 | `bhay<b>ena</b> + gāmino` | SA 13 `bhayagāmino`: DPD bhayagāmī | `bhay<b>ena</b> + gāmī` | 8 |
| patimokkha_word_by_word.tsv:1430 | `chandena + gāmī` | SA 13 `chandagāmino`: ending not in bold; 123 other rows mark it | `chand<b>ena</b> + gāmī` | 7 |
| patimokkha_word_by_word.tsv:1434 | `dosena + gāmī` | SA 13 `dosagāmino`: ending not in bold; 123 other rows mark it | `dos<b>ena</b> + gāmī` | 7 |
| patimokkha_word_by_word.tsv:1438 | `mohena + gāmī` | SA 13 `mohagāmino`: ending not in bold; 123 other rows mark it | `moh<b>ena</b> + gāmī` | 7 |
| patimokkha_word_by_word.tsv:1442 | `bhayena + gāmino` | SA 13 `bhayagāmino`: DPD bhayagāmī | `bhay<b>ena</b> + gāmī` | 8 |
| patimokkha_word_by_word.tsv:1507, 6699 | `saṅgha + ādisese` | SA `saṅghādisesā`, AS `saṅghādisesā`: ending not in bold; 123 other rows mark it | `saṅgha + ādises<b>e</b>` | 7 |
| patimokkha_word_by_word.tsv:1578 | `bhikkhūnaṃ + saṅgha` | SA `bhikkhusaṅgho`: ending not in bold; 123 other rows mark it | `bhikkh<b>ūnaṃ</b> + saṅgha` | 7 |
| patimokkha_word_by_word.tsv:1635, 1732, 3195, 4028, 4042, 4486 | `mātūnaṃ + gāma` | AN 1 `mātugāmena`, AN 2 `mātugāmena`, PC 06 `mātugāmena`, PC 44 `mātugāmena` … (6 rows): DPD mātugāma | `mātar<b>ānaṃ</b> + gāma` | 8 |
| patimokkha_word_by_word.tsv:1678, 1749, 1762, 4985 | `saṅgha + ādisese` | AN 1 `saṅghādisesena`, AN 2 `saṅghādisesena`, PC 76 `saṅghādisesena`: ending not in bold; 123 other rows mark it | `saṅgha + ādises<b>e</b>` | 7 |
| patimokkha_word_by_word.tsv:1719 | `mātūnaṃ + gāma` | AN 2 `mātugāmaṃ`: DPD mātugāma | `mātar<b>ānaṃ</b> + gāma` | 8 |
| patimokkha_word_by_word.tsv:1855 | `ekaṃ + rattaṃ` | NP 2 `ekarattaṃ`: ending not in bold; 123 other rows mark it | `ek<b>aṃ</b> + ratt<b>aṃ</b>` | 7 |
| patimokkha_word_by_word.tsv:2045, 2192, 2221, 2226, 2242, 2404, 2421 | `cīvarassa + cetāpana` | NP 8 `cīvaracetāpanaṃ`, NP 10 `cīvaracetāpanaṃ` … (7 rows): DPD cīvaracetāpana | `cīvar<b>āya</b> + cetāpana` | 8 |
| patimokkha_word_by_word.tsv:2053, 2083, 2197 | `cīvarassa + cetāpana` | NP 8 `cīvaracetāpanena`, NP 10 `cīvaracetāpanena`: DPD cīvaracetāpana | `cīvar<b>āya</b> + cetāpana` | 8 |
| patimokkha_word_by_word.tsv:2097, 2171 | `kalyāṇassa + kamyatā` | NP 8 `kalyāṇakamyataṃ`, NP 9 `kalyāṇakamyataṃ`: ending not in bold; 123 other rows mark it | `kalyāṇ<b>assa</b> + kamyatā` | 7 |
| patimokkha_word_by_word.tsv:2117 | `cīvarassa + cetāpana` | NP 9 `cīvaracetāpanā`: DPD cīvaracetāpana | `cīvar<b>āya</b> + cetāpana` | 8 |
| patimokkha_word_by_word.tsv:2183 | `rañño + bhogga` | NP 10 `rājabhoggo`: ending not in bold; 123 other rows mark it | `ra<b>ñño</b> + bhogga` | 7 |
| patimokkha_word_by_word.tsv:2279, 2331 | `veyyāvaccaṃ + kara` | NP 10 `veyyāvaccakaro`: ending not in bold; 123 other rows mark it | `veyyāvacc<b>aṃ</b> + kara` | 7 |
| patimokkha_word_by_word.tsv:2311 | `veyyāvaccaṃ + kara` | NP 10 `veyyāvaccakaraṃ`: ending not in bold; 123 other rows mark it | `veyyāvacc<b>aṃ</b> + kara` | 7 |
| patimokkha_word_by_word.tsv:2524 | `cha + vassāni` | NP 14 `chabbassāni`: ending not in bold; 123 other rows mark it | `cha + vass<b>āni</b>` | 7 |
| patimokkha_word_by_word.tsv:2545, 3067, 3243 | `bhikkhūnaṃ + sammuti` | NP 14 `bhikkhusammutiyā`, NP 29 `bhikkhusammutiyā`, PC 09 `bhikkhusammutiyā`: ending not in bold; 123 other rows mark it | `bhikkh<b>ūnaṃ</b> + sammuti` | 7 |
| patimokkha_word_by_word.tsv:2577 | `nisīdanassa + santhata` | NP 15 `nisīdanasanthataṃ`: ending not in bold; 123 other rows mark it | `nisīdan<b>assa</b> + santhata` | 7 |
| patimokkha_word_by_word.tsv:2586 | `addhānamaggaṃ + paṭipanna` | NP 16 `addhānamaggappaṭipannassa`: ending not in bold; 123 other rows mark it | `addhānamagg<b>aṃ</b> + paṭipanna` | 7 |
| patimokkha_word_by_word.tsv:2590, 2626 | `eḷakassa + loma` | NP 16 `eḷakalomāni`, NP 17 `eḷakalomāni`: DPD eḷakaloma | `eḷak<b>ānaṃ</b> + loma` | 8 |
| patimokkha_word_by_word.tsv:2641 | `jātarūpa ca rajata ca` | NP 18 `jātarūparajataṃ`: DPD jātarūparajata | `jātarūpa ca rajataṃ ca` | 8 |
| patimokkha_word_by_word.tsv:2686 | `eḷaka + loma` | NP 20 `eḷakaloma`: DPD eḷakaloma | `eḷak<b>ānaṃ</b> + loma` | 8 |
| patimokkha_word_by_word.tsv:2802, 2821 | `vassikasāṭikāya + cīvara` | NP 24 `vassikasāṭikacīvaraṃ`: ending not in bold; 123 other rows mark it | `vassikasāṭik<b>āya</b> + cīvara` | 7 |
| patimokkha_word_by_word.tsv:2862 | `tant<b>aṃ</b> + vāya` | NP 26 `tantavāyehi`: DPD tantavāya | `tant<b>āni</b> + vāya` | 8 |
| patimokkha_word_by_word.tsv:2876 | `gahassa + pati` | NP 27 `gahapati`: ending not in bold; 123 other rows mark it | `gah<b>assa</b> + pati` | 7 |
| patimokkha_word_by_word.tsv:2878 | `gahassa + patānī` | NP 27 `gahapatānī`: ending not in bold; 123 other rows mark it | `gah<b>assa</b> + patānī` | 7 |
| patimokkha_word_by_word.tsv:2880 | `tantaṃ + vāya` | NP 27 `tantavāyehi`: DPD tantavāya | `tant<b>āni</b> + vāya` | 8 |
| patimokkha_word_by_word.tsv:2891 | `tantaṃ + vāya` | NP 27 `tantavāye`: DPD tantavāya | `tant<b>āni</b> + vāya` | 8 |
| patimokkha_word_by_word.tsv:2953 | `piṇḍaṃ + pāta` | NP 27 `piṇḍapāta`: ending not in bold; 123 other rows mark it | `piṇḍ<b>aṃ</b> + pāta` | 7 |
| patimokkha_word_by_word.tsv:3178 | `dvi + rattāni` | PC 05 `diratta`: DPD diratta | `dv<b>e</b> + ratt<b>āni</b>` | 8 |
| patimokkha_word_by_word.tsv:3205 | `mātūnaṃ + gāma` | PC 07 `mātugāmassa`: DPD mātugāma | `mātar<b>ānaṃ</b> + gāma` | 8 |
| patimokkha_word_by_word.tsv:3208 | `cha + pañca` | PC 07 `chappañca`: DPD chappañca | `cha <b>vā</b> pañca <b>vā</b>` | 8 |
| patimokkha_word_by_word.tsv:3267, 3472 | `bhūtānaṃ + gāma` | PC 11 `bhūtagāma`, PC 20 `bhūtagāma`: ending not in bold; 123 other rows mark it | `bhūt<b>ānaṃ</b> + gāma` | 7 |
| patimokkha_word_by_word.tsv:3420 | `dvārassa + kosa` | PC 19 `dvārakosā`: ending not in bold; 123 other rows mark it | `dvār<b>assa</b> + kosa` | 7 |
| patimokkha_word_by_word.tsv:3423 | `aggaḷassa + ṭhapana` | PC 19 `aggaḷaṭṭhapanāya`: ending not in bold; 123 other rows mark it | `aggaḷ<b>assa</b> + ṭhapana` | 7 |
| patimokkha_word_by_word.tsv:3426 | `ālokasandhino + parikamma` | PC 19 `ālokasandhiparikammāya`: ending not in bold; 123 other rows mark it | `ālokasandh<b>ino</b> + parikamma` | 7 |
| patimokkha_word_by_word.tsv:3427 | `ālokāya + sandhi` | PC 19 `ālokasandhi`: DPD ālokasandhi | `ālok<b>assa</b> + sandhi` | 8 |
| patimokkha_word_by_word.tsv:3493 | `atthaṃ + gata` | PC 22 `atthaṅgate`: case ending not in bold | `atth<b>aṃ</b> + gata` | 7 |
| patimokkha_word_by_word.tsv:3578, 4475, 4489 | `eko + addhānamaggo` | PC 27 `ekaddhānamaggaṃ`, PC 66 `ekaddhānamaggaṃ`, PC 67 `ekaddhānamaggaṃ`: ending not in bold; 123 other rows mark it | `ek<b>o</b> + addhānamagg<b>o</b>` | 7 |
| patimokkha_word_by_word.tsv:3586 | `gāmassa + antara` | PC 27 `gāmantaraṃ`: DPD gāmantara | `gām<b>ānaṃ</b> + antara` | 8 |
| patimokkha_word_by_word.tsv:3597 | `satthena + gamanīya` | PC 27 `satthagamanīyo`: ending not in bold; 123 other rows mark it | `satth<b>ena</b> + gamanīya` | 7 |
| patimokkha_word_by_word.tsv:3644, 5963, 5975, 5985, 5995, 6009, 6019, 6027, 6035, 6045 | `piṇḍaṃ + pāta` | PC 29 `piṇḍapātaṃ`, SE 27 `piṇḍapātaṃ`, SE 28 `piṇḍapātaṃ`, SE 29 `piṇḍapātaṃ` … (10 rows): ending not in bold; 123 other rows mark it | `piṇḍ<b>aṃ</b> + pāta` | 7 |
| patimokkha_word_by_word.tsv:3709 | `cīvar<b>āni</b> + kāra` | PC 32 `cīvarakāra`: DPD cīvarakāra | `cīvar<b>e</b> + kāra` | 8 |
| patimokkha_word_by_word.tsv:3719 | `nāvaṃ + abhirūhana` | PC 32 `nāvābhirūhana`: ending not in bold; 123 other rows mark it | `nāv<b>aṃ</b> + abhirūhana` | 7 |
| patimokkha_word_by_word.tsv:3747, 4276 | `gilānassa + samaya` | PC 33 `gilānasamayo`, PC 57 `gilānasamayo`: ending not in bold; 123 other rows mark it | `gilān<b>assa</b> + samaya` | 7 |
| patimokkha_word_by_word.tsv:3748, 4076 | `cīvaradānassa + samaya` | PC 33 `cīvaradānasamayo`, PC 46 `cīvaradānasamayo`: ending not in bold; 123 other rows mark it | `cīvaradān<b>assa</b> + samaya` | 7 |
| patimokkha_word_by_word.tsv:3749, 4077 | `cīvarakārassa + samaya` | PC 33 `cīvarakārasamayo`, PC 46 `cīvarakārasamayo`: ending not in bold; 123 other rows mark it | `cīvarakār<b>assa</b> + samaya` | 7 |
| patimokkha_word_by_word.tsv:3768 | `dviti + pattapūra` | PC 34 `dvattipattapūrā`: DPD dvattipattapūra | `dvatti + pattapūra` | 8 |
| patimokkha_word_by_word.tsv:3922 | `dant<b>āya</b> + poṇa` | PC 40 `dantapoṇā`: DPD dantapoṇa | `dant<b>ānaṃ</b> + poṇa` | 8 |
| patimokkha_word_by_word.tsv:4182 | `surāmerayaṃ + pāna` | PC 51 `surāmerayapāne`: ending not in bold; 123 other rows mark it | `surāmeray<b>aṃ</b> + pāna` | 7 |
| patimokkha_word_by_word.tsv:4280 | `addhānagamanassa + samaya` | PC 57 `addhānagamanasamayo`: ending not in bold; 123 other rows mark it | `addhānagaman<b>assa</b> + samaya` | 7 |
| patimokkha_word_by_word.tsv:4318 | `dubbaṇṇaṃ + karaṇa` | PC 58 `dubbaṇṇakaraṇānaṃ`: ending not in bold; 123 other rows mark it | `dubbaṇṇ<b>aṃ</b> + karaṇa` | 7 |
| patimokkha_word_by_word.tsv:4320 | `dubbaṇṇaṃ + karaṇa` | PC 58 `dubbaṇṇakaraṇaṃ`: ending not in bold; 123 other rows mark it | `dubbaṇṇ<b>aṃ</b> + karaṇa` | 7 |
| patimokkha_word_by_word.tsv:4364 | `kāyassa + bandhana` | PC 60 `kāyabandhanaṃ`: ending not in bold; 123 other rows mark it | `kāy<b>assa</b> + bandhana` | 7 |
| patimokkha_word_by_word.tsv:4382 | `suraṃ + pāna` | PC 60 `surāpāna`: ending not in bold; 123 other rows mark it | `sur<b>aṃ</b> + pāna` | 7 |
| patimokkha_word_by_word.tsv:4446 | `ūnavīsati + vassa` | PC 65 `ūnavīsativassaṃ`: DPD ūnavīsativassa | `ūna + vīsativassa` | 8 |
| patimokkha_word_by_word.tsv:4470 | `theyyānaṃ + sattha` | PC 66 `theyyasatthena`: ending not in bold; 123 other rows mark it | `theyy<b>ānaṃ</b> + sattha` | 7 |
| patimokkha_word_by_word.tsv:4843 | `sikkhāpadānaṃ + vivaṇṇaka` | PC 72 `sikkhāpadavivaṇṇake`: ending not in bold; 123 other rows mark it | `sikkhāpad<b>ānaṃ</b> + vivaṇṇaka` | 7 |
| patimokkha_word_by_word.tsv:5028 | `vivādaṃ + āpanna` | PC 78 `vivādāpannānaṃ`: ending not in bold; 123 other rows mark it | `vivād<b>aṃ</b> + āpanna` | 7 |
| patimokkha_word_by_word.tsv:5133 | `muddhani + abhisitta` | PC 83 `muddhābhisittassa`: ending not in bold; 123 other rows mark it | `muddh<b>ani</b> + abhisitta` | 7 |
| patimokkha_word_by_word.tsv:5144 | `indassa + khīla` | PC 83 `indakhīlaṃ`: ending not in bold; 123 other rows mark it | `ind<b>assa</b> + khīla` | 7 |
| patimokkha_word_by_word.tsv:5270 | `tūlena + onaddha` | PC 88 `tūlonaddhaṃ`: ending not in bold; 123 other rows mark it | `tūl<b>ena</b> + onaddha` | 7 |
| patimokkha_word_by_word.tsv:5907, 5918 | `khambhaṃ + kata` | SE 21 `khambhakato`, SE 22 `khambhakato`: ending not in bold; 123 other rows mark it | `khambh<b>aṃ</b> + kata` | 7 |
| patimokkha_word_by_word.tsv:6002 | `khambhaṃ + kata` | SE 30 `khambhakata`: ending not in bold; 123 other rows mark it | `khambh<b>aṃ</b> + kata` | 7 |
| patimokkha_word_by_word.tsv:6593, 6650, 6680, 6735 | `adhikaraṇassa + samatha` | AS `adhikaraṇasamathā`: ending not in bold; 123 other rows mark it | `adhikaraṇ<b>assa</b> + samatha` | 7 |
| patimokkha_word_by_word.tsv:6640 | `tiṇena + avatthāraka` | AS `tiṇavatthārako`: ending not in bold; 123 other rows mark it | `tiṇ<b>ena</b> + avatthāraka` | 7 |

### Compounds without a compound type

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| patimokkha_word_by_word.tsv:244, 248, 266, 277, 323, 330, 387, 400, 450, 470, 501, 604, 702, 720, 745, 788, 807, 835, 959, 1119, 1161, 1234, 1240, 1536, 1625, 1696, 1720, 1780, 1787, 1813, 1881, 1931, 1950, 1965, 2005, 2040, 2071, 2110, 2142, 2562, 2566, 2600, 2604, 2613, 2624, 2875, 2890, 2916, 2919, 2922, 2925, 2966, 3019, 3164, 3175, 3226, 3238, 3240, 3369, 3481, 3548, 3561, 3603, 3675, 3799, 3818, 3901, 3938, 3944, 4007, 4084, 4176, 4205, 4222, 4299, 4435, 4455, 4610, 4731, 4905, 4932, 4984, 5004, 5013, 5045, 5143, 5251, 5370, 5382, 5394, 5457, 5466, 5481, 5559, 5583, 5584, 5589, 5604, 5618, 5629, 5635, 5639, 5653, 5726, 5736, 5746, 5754, 6075, 6124, 6276, 6305, 6319, 6331, 6343, 6361, 6373, 6385, 6397, 6408, 6420, 6432, 6445, 6460, 6471, 6484, 6497, 6507, 6520, 6534, 6705, 6759 | `- - sājīva` (compound_type cell empty) | PA 1 `sājīva`, PA 1 `dubbalyaṃ`, PA 1 `asaṃvāso`, PA 2 `adinnaṃ` … (131 rows): negated and prefixed words (`na`, `su`, `du`, `sa`, `saha`): DPD types them as compounds, the file mostly leaves them empty | type as DPD, or leave all of them empty (owner decision) | 5 |
| patimokkha_word_by_word.tsv:1728 | `tathārūpe` (compound_type cell empty) | AN 2 `tathārūpe`: DPD tathārūpa is a compound | `, comp` in the grammar, type `kammadhāraya > bahubbīhi`, compound construction `tathā + rūpa` | 8 |
| patimokkha_word_by_word.tsv:2084, 2088, 2155, 2157 | `evarūpaṃ` (compound_type cell empty) | NP 8 `evarūpaṃ`, NP 9 `evarūpaṃ`: DPD evarūpa is a compound | `, comp` in the grammar, type `kammadhāraya`, compound construction `evaṃ + rūpa` | 8 |
| patimokkha_word_by_word.tsv:2661, 2676 | `nānappakārakaṃ` (compound_type cell empty) | NP 19 `nānappakārakaṃ`, NP 20 `nānappakārakaṃ`: DPD nānappakāraka is a compound | `, comp` in the grammar, type `kammadhāraya`, compound construction `nānā + pakāraka` | 8 |
| patimokkha_word_by_word.tsv:2969 | `- temāsika` (compound_type cell empty) | NP 28 `temāsika`: DPD temāsika is a compound | `, comp` in the grammar, type `digu > bahubbīhi`, compound construction `te + māsika` | 8 |
| patimokkha_word_by_word.tsv:3024 | `tathārūpesu` (compound_type cell empty) | NP 29 `tathārūpesu`: DPD tathārūpa is a compound | `, comp` in the grammar, type `kammadhāraya > bahubbīhi`, compound construction `tathā + rūpa` | 8 |
| patimokkha_word_by_word.tsv:4062 | `purebhattaṃ` (compound_type cell empty) | PC 46 `purebhattaṃ`: DPD purebhatta is a compound | `, comp` in the grammar, type `kammadhāraya`, compound construction `pure + bhatta` | 8 |
| patimokkha_word_by_word.tsv:4523 | `- antarāyāya` (compound_type cell empty) | PC 68 `antarāyāya`: DPD antarāya is a compound | `, comp` in the grammar, type `kammadhāraya`, compound construction `antara + aya` | 8 |
| patimokkha_word_by_word.tsv:4625, 4650, 4694, 4702 | `- samaṇuddeso` (compound_type cell empty) | PC 70 `samaṇuddeso`: DPD samaṇuddesa is a compound | `, comp` in the grammar, type `accusative tappurisa`, compound construction `samaṇ<b>aṃ</b> + uddesa` | 8 |
| patimokkha_word_by_word.tsv:4656, 4678, 4711 | `samaṇuddesa` (compound_type cell empty) | PC 70 `samaṇuddesa`: DPD samaṇuddesa is a compound | `, comp` in the grammar, type `accusative tappurisa`, compound construction `samaṇ<b>aṃ</b> + uddesa` | 8 |
| patimokkha_word_by_word.tsv:4726 | `samaṇuddesā` (compound_type cell empty) | PC 70 `samaṇuddesā`: DPD samaṇuddesa is a compound | `, comp` in the grammar, type `accusative tappurisa`, compound construction `samaṇ<b>aṃ</b> + uddesa` | 8 |
| patimokkha_word_by_word.tsv:4754 | `samaṇuddesaṃ` (compound_type cell empty) | PC 70 `samaṇuddesaṃ`: DPD samaṇuddesa is a compound | `, comp` in the grammar, type `accusative tappurisa`, compound construction `samaṇ<b>aṃ</b> + uddesa` | 8 |
| patimokkha_word_by_word.tsv:4837 | `kukkuccāya` (compound_type cell empty) | PC 72 `kukkuccāya`: DPD kukkucca is a compound | `, comp` in the grammar, type `kammadhāraya`, compound construction `ku + kicca` | 8 |
| patimokkha_word_by_word.tsv:4996 | `kukkuccaṃ` (compound_type cell empty) | PC 77 `kukkuccaṃ`: DPD kukkucca is a compound | `, comp` in the grammar, type `kammadhāraya`, compound construction `ku + kicca` | 8 |
| patimokkha_word_by_word.tsv:6059 | `bhiyyokamyataṃ` (compound_type cell empty) | SE 36 `bhiyyokamyataṃ`: DPD bhiyyokamyatā is a compound | `, comp` in the grammar, type `dative tappurisa`, compound construction `bhiyyo + kamyatā` | 8 |
| patimokkha_word_by_word.tsv:6086 | `ujjhānasaññī` (compound_type cell empty) | SE 38 `ujjhānasaññī`: DPD ujjhānasaññī is a compound | `, comp` in the grammar, type `genitive tappurisa > bahubbīhi`, compound construction `ujjhān<b>assa</b> + saññī` | 8 |
| patimokkha_word_by_word.tsv:6137 | `sabbahatthaṃ` (compound_type cell empty) | SE 42 `sabbahatthaṃ`: DPD sabbahattha is a compound | `, comp` in the grammar, type `kammadhāraya`, compound construction `sabba + hattha` | 8 |
| patimokkha_word_by_word.tsv:6601 | `uppannuppannānaṃ` (compound_type cell empty) | AS `uppannuppannānaṃ`: DPD uppannuppanna is a compound | `, comp` in the grammar, type `dvanda`, compound construction `uppanna ca uppanna ca` | 8 |
| patimokkha_word_by_word.tsv:6635 | `tassapāpiyyasikā` (compound_type cell empty) | AS `tassapāpiyyasikā`: DPD tassapāpiyyasikā is a compound | `, comp` in the grammar, type `unelided genitive tappurisa`, compound construction `t<b>assa</b> + pāpiyyasikā` | 8 |

### Pos against DPD

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| patimokkha_word_by_word.tsv:100, 1039, 1046, 1096, 1100 | `noun` | NI `paccekapuṭṭhassa`, SA 11 `dhammavādī`, SA 11 `vinayavādī` … (5 rows): DPD adjective | `adj` | 8 |
| patimokkha_word_by_word.tsv:115 | `noun` | NI `anussāvitaṃ`: DPD past participle; the grammar already has `pp of` | `pp` | 8 |
| patimokkha_word_by_word.tsv:483, 485, 587, 589, 1294, 1521, 1523, 3033, 4301, 4319 | `adj` | PA `aññataraṃ`, SA 2 `aññatarassa`, SA 13 `aññataraṃ`, SA `aññataraṃ` … (10 rows): DPD pronoun | `pron` | 8 |
| patimokkha_word_by_word.tsv:804, 855, 1166, 1322, 1352, 1459, 1625, 1696, 1780, 1787, 1813, 2366, 2376, 2472, 2495, 2508, 2906, 2910, 2913, 2966, 2973, 3079, 3493, 4455, 5113, 5574, 5619, 6705 | `adj` | SA 8 `duṭṭho`, SA 9 `duṭṭho`, SA 12 `pariyāpannesu`, SA 13 `duṭṭhāni` … (28 rows): DPD past participle; add `, pp of <verb>` to the grammar | `pp` | 7 |
| patimokkha_word_by_word.tsv:1108 | `aor 3rd sg of ruccati` | SA 11 `ruccittha`: the ending `-ittha` is reflexive; DPD `reflx aor 3rd sg` | `aor reflx 3rd sg of ruccati` | 7 |
| patimokkha_word_by_word.tsv:3284 | `adj` | PC 13 `khiyyanake`: DPD khiyyanaka is nt; also grammar `nt loc sg` | `noun` | 8 |
| patimokkha_word_by_word.tsv:4296 | `adj` | PC 58 `lābhena`: DPD lābha is masc | `noun` | 8 |
| patimokkha_word_by_word.tsv:6278 | `nt acc sg of pānīyathālaka` | SE 55 `pānīyathālakaṃ`: DPD pānīyathālaka is masc | `masc acc sg of pānīyathālaka, comp` | 8 |

### Constructions that differ from DPD

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| patimokkha_word_by_word.tsv:184 | `ta + tha` | NI `tattha`: DPD | `ta + ttha` | 7 |
| patimokkha_word_by_word.tsv:189, 212 | `eta + tha` | NI `ettha`: DPD | `ima + ttha` | 7 |
| patimokkha_word_by_word.tsv:230, 264, 328, 398, 468, 477, 499, 808, 868, 1661, 1676, 6693 | `√ji + *ika` | PA `pārājikā`, PA 1 `pārājiko`, PA 2 `pārājiko`, PA 3 `pārājiko` … (12 rows): DPD | `parā > pārā + √ji + *aka` | 7 |
| patimokkha_word_by_word.tsv:866, 2938, 2956 | `√mā + tta` | SA 9 `mattaṃ`, NP 27 `mattaṃ`: DPD | `√mā + ta` | 7 |
| patimokkha_word_by_word.tsv:1299 | `upa + ni + √si + *ya` | SA 13 `upanissāya`: DPD builds the absolutive on the base `saya` | `upa + ni + saya + ya` | 6 |
| patimokkha_word_by_word.tsv:2184 | `√rāj + ā` | NP 10 `rāja`: DPD | `√rāj + a` | 7 |
| patimokkha_word_by_word.tsv:2978, 2981 | `ati + ā + √i + ka` | NP 28 `acceka`, NP 28 `accekaṃ`: DPD | `accaya + *ika > accāyika > acceka` | 7 |
| patimokkha_word_by_word.tsv:3581, 3715 | `addhā + ana` | PC 27 `addhāna`, PC 32 `addhāna`: DPD | `addha + āna` | 7 |
| patimokkha_word_by_word.tsv:3622 | `ud + tha + aṃ` | PC 28 `uddhaṃ`: DPD | `ud + dha + aṃ` | 7 |
| patimokkha_word_by_word.tsv:4274 | `pari + √ḍah > ḷah + a` | PC 57 `pariḷāha`: strengthening of the vowel not shown; DPD | `pari + √ḍah > ḷah > ḷāh + *a` | 6 |
| patimokkha_word_by_word.tsv:4922 | `mohe + a` | PC 73 `moho`: strengthening of the vowel not shown; DPD | `√muh > moh + *a` | 6 |
| patimokkha_word_by_word.tsv:5247 | `√añc > aṅg + a + ula` | PC 87 `aṅgula`: DPD | `aṅguli + a` | 7 |
| patimokkha_word_by_word.tsv:6303 | `√chad + ra` | SE 57 `chatta`: DPD | `√chad + ta` | 7 |
| patimokkha_word_by_word.tsv:6371 | `upa + ā + √nah + a` | SE 62 `upāhana`: DPD | `upa + √nah > nāh > āhan + *a` | 7 |

### Pronouns with an open gender

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| patimokkha_word_by_word.tsv:58, 1843, 2351, 2379, 2390, 2534, 2697, 2789, 5038, 5256, 5301, 5329, 5358 | `masc/fem/nt acc sg of ta` | NI `taṃ`, NP 1 `taṃ`, NP 10 `taṃ`, NP 14 `taṃ` … (13 rows): gender left open, but the noun it refers to in the sentence decides it; most `ta` / `ima` rows give one gender | `nt` alone | 6 |
| patimokkha_word_by_word.tsv:1694, 1996, 2209, 2259, 2297, 2300, 2741, 3522, 3606, 3731, 3750, 4078, 4285, 5483, 5561, 5606, 5655 | `masc/fem nom sg of ima` | AN 1 `ayaṃ`, NP 6 `ayaṃ`, NP 10 `taṃ`, NP 22 `ayaṃ` … (17 rows): gender left open, but the noun it refers to in the sentence decides it; most `ta` / `ima` rows give one gender | `masc` alone | 6 |
| patimokkha_word_by_word.tsv:2443, 2752, 3331, 3788, 4608, 4812, 5196, 5539 | `masc/fem nom sg of ima` | NP 10 `ayaṃ`, NP 22 `ayaṃ`, PC 15 `taṃ`, PC 34 `ayaṃ` … (8 rows): gender left open, but the noun it refers to in the sentence decides it; most `ta` / `ima` rows give one gender | `fem` alone | 6 |

## C. Translation and gloss problems

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| patimokkha_word_by_word.tsv:91, 374, 429, 460, 657, 822, 878, 964, 1073, 1122, 1206, 1367, 1411, 1472, 2061, 2092, 2132, 2166, 2203, 2225, 2251, 2289, 2323, 2343, 2439, 2747, 2798, 2811, 2820, 2827, 2905, 2909, 2912, 2915, 2918, 2921, 2924, 2939, 2951, 3361, 3538, 3968, 3999, 4258, 4373, 4522, 4562, 4646, 4688, 4742, 4801, 4840, 4875, 4896, 4942, 5005, 5039, 5100, 5193, 5484, 5510, 5527, 5549, 5562, 5607, 5656, 5709, 5718, 5728, 5738, 5748, 5756, 5766, 5774, 5783, 5792, 5807, 5816, 5826, 5834, 5845, 5854, 5865, 5874, 5885, 5894, 5911, 5920, 5929, 5938, 5947, 5956, 5964, 5976, 5986, 5996, 6010, 6020, 6028, 6036, 6046, 6062, 6079, 6091, 6101, 6111, 6127, 6141, 6152, 6164, 6174, 6184, 6193, 6203, 6213, 6223, 6239, 6249, 6259, 6269, 6281, 6293, 6307, 6321, 6333, 6345, 6363, 6375, 6387, 6399, 6410, 6422, 6434, 6447, 6462, 6473, 6486, 6499, 6512, 6527, 6541, 6760 | `parisuddhāti` (meaning cell empty) | NI `parisuddhāti`, PA 3 `seyyoti`, PA 4 `passāmīti`, PA 4 `vilapinti` … (142 rows): meaning cell empty; other sandhi rows have one (313, 1257, 2107, 2162, 2432) | `(saying) …` + the gloss of the member row, e.g. 91 `(saying) they are pure`, 2061 `(saying) I will clothe`, 3361 `(thinking) he will leave`, 4646 `(saying) for obstruction`, `gamissāmīti` `(saying) I will go`; `… ca` rows (2905 to 2924) `and long`, `and wide` … | 6 |
| patimokkha_word_by_word.tsv:156, 660, 1886, 2589, 3324 | `by who has` | NI `āpannena`, SA 4 `methunūpasaṃhitena`, NP 3 `ākaṅkhamānena`, NP 16 `paṭipannassa` … (5 rows): preposition + adjective or participle without a noun: not English; other rows supply "(one)" | 156 `by (one) who has committed, who has fallen into (an offence)`; 660 `with (what is) related to sexual intercourse, concerned with sexual activity`; 1886 `by (one) desiring, who wants`; 2589 `for (a monk) who has undertaken, engaged`; 3324 `in (one) belonging to the community` | 6 |
| patimokkha_word_by_word.tsv:216, 525, 1612, 1808, 3114, 5433, 5688, 6580, 6675 | `therefore this` | NI `evametaṃ`, PA `evametaṃ`, SA `evametaṃ`, AN `evametaṃ` … (9 rows): `evaṃ` is "thus"; "therefore" is `tasmā`, glossed in its own row; translation "so I keep this" | `thus this; so this` | 8 |
| patimokkha_word_by_word.tsv:265 | `there is` | PA 1 `hoti`: copula with a personal subject ("he is defeated") | `he is` | 6 |
| patimokkha_word_by_word.tsv:401, 479, 533 | `disqualif` | PA 3, PA: `pārājika` is "defeated / defeat" in 234, 267, 331, 471, 502, 1667, 1682 and "disqualified" here and in 811, 871, 6695 | `defeated`, `defeat` in all rows (owner decision which word); also end with a full stop (479) | 6 |
| patimokkha_word_by_word.tsv:594 | `any of the limb` | SA 2: not English; `aññatarassa … aṅgassa` | `any limb`; also end with a full stop; also square brackets for supplied words | 8 |
| patimokkha_word_by_word.tsv:610 | `that` | SA 3 `taṃ`: `yathā taṃ yuvā yuvatiṃ`: particle of the idiom `yathā taṃ`, not an object | pos `ind`, grammar `emph`, meaning `(yathā taṃ) just as, like` | 5 |
| patimokkha_word_by_word.tsv:652 | `divine walk` | SA 4 `brahmacāriṃ`: literal of `brahmacariya`; here the person is meant | `one living the holy (life)` | 6 |
| patimokkha_word_by_word.tsv:658 | `serve, attend on` | SA 4 `paricareyya`: optative 3rd sg glossed as imperative | `(she) would serve, attend on` | 7 |
| patimokkha_word_by_word.tsv:811, 871 | `corrupted, angry (and) upset` | SA 8, SA 9: the glosses are `duṭṭho` "angry, upset", `doso` "with ill-will", `appatīto` "displeased" | `angry, with ill-will (and) displeased`; and see the row on "disqualified" | 5 |
| patimokkha_word_by_word.tsv:942, 948, 1036, 1090, 1184, 1220, 1426 | `strived, tried` | SA 10 `parakkami`, SA 10 `aṭṭhāsi`, SA 11 `avacuttha`, SA 12 `avacuttha` … (7 rows): `mā` + aorist / imperfect is a prohibition; 4535 and 4658 already have "(with mā) do not say!" | 942 `(with mā) do not strive, try, make an effort (to)!`; 948 `(with mā) do not remain, persist, continue!`; 1036 1090, 1184 `(with mā) do not say, you all!`; 1220 `(with mā) do not make!`; 1426 `(with mā) do not say!` | 7 |
| patimokkha_word_by_word.tsv:1617 | `offences requiring the involvement of the community in the beginning and the rest` | SA `saṅghādisesā`: the 13 `saṅghādiseso` rows have another gloss | `offences requiring communal rehabilitation; offences entailing demotion` | 7 |
| patimokkha_word_by_word.tsv:1883 | `becomes available` | NP 3 `uppajjeyya`: optative | `(robe) could appear, could become available` | 7 |
| patimokkha_word_by_word.tsv:1888, 1889, 1954, 2594, 2595, 2780, 2984, 2987, 3779, 3782, 5467, 5590, 5636 | `personally gra` | NP 3 `paṭiggahetabbaṃ`, NP 3 `paṭiggahetvā`, NP 5 `paṭiggaṇheyya`, NP 16 `paṭiggahetabbāni` … (13 rows): one verb, three literals ("personally grasped", "personally grabbed", "grasp back") | `to be grasped back` / `having grasped back` / `he would grasp back` | 5 |
| patimokkha_word_by_word.tsv:1936, 1938, 1940, 2631, 2866, 2882 | `make` | NP 4 `dhovāpeyya`, NP 4 `rajāpeyya`, NP 4 `ākoṭāpeyya`, NP 17 `vijaṭāpeyya` … (6 rows): causative without the person: "he should make wash" | `he should make (her) wash` / `dye` / `beat, pound` / `card, comb out`; 2866, 2882 `he would make (them) weave` | 6 |
| patimokkha_word_by_word.tsv:1999 | `robbed` | NP 6: the glosses (1986 "stolen", 1992 "destroyed") and DPD say otherwise | `a monk is one whose robe has been stolen or whose robe has been destroyed` | 6 |
| patimokkha_word_by_word.tsv:2064, 2204 | `Having bought` | NP 8, NP 10: NP 9 and the row glosses render `cetāpetvā` "exchanged"; DPD allows both | `Having exchanged this robe-fund for a robe, …` | 5 |
| patimokkha_word_by_word.tsv:2119 | `fund for robe` | NP 9 `cetāpanā`: "robe" is not in the bare member; the form is nom pl | `funds` | 8 |
| patimokkha_word_by_word.tsv:2292, 2346, 2371, 2793 | `can be` | NP 10, NP 23: the row glosses of these future passive participles have "should be" | `should be appointed`; 2346 `should be prompted (and) reminded`; 2371 `should be stood`; 2793 `they should be used`; also square brackets for supplied words (2292, 2346, 2371) | 6 |
| patimokkha_word_by_word.tsv:2432, 2433 | `may the good sir` | NP 10 `yuñjantāyasmanto`, NP 10 `yuñjantu`: plural verb (`yuñjantu`); translation 2446 "get back what is his" | 2432 `may the venerables get back`; 2433 `may (the venerables) get back; regain` | 6 |
| patimokkha_word_by_word.tsv:2493 | `can be added, may be included` | NP 13 `ādātabbā`: translation 2498 "are to be taken" | `should be taken, should be included` | 6 |
| patimokkha_word_by_word.tsv:2498 | `muddy brown` | NP 13: 2516 has "ruddy brown" and "sheep's hair" for the same words; DPD gocariya "muddy brown; tawny brown" | 2498 `sheep-wool` → `sheep's wool`; 2516 `ruddy brown` → `muddy brown`, `sheep's hair` → `sheep's wool`; also square brackets for supplied words | 7 |
| patimokkha_word_by_word.tsv:2500, 2570, 4314 | `not adding, not having included` | NP 13 `anādā`, NP 15 `anādā`, PC 58 `anādā`: DPD anādā "not taking; not including; not applying"; literal "not taking" | `not taking, not including` | 7 |
| patimokkha_word_by_word.tsv:2548 | `having given up or not having given up` | NP 14: glosses 2536, 2538: "relinquished" | `having relinquished or not having relinquished` | 5 |
| patimokkha_word_by_word.tsv:2568, 2581 | `sugata-span` | NP 15: the glosses 2561, 2575 have "standard span" | `standard span`, or `sugata-span` in the glosses (owner decision); also square brackets for supplied words (2568) | 5 |
| patimokkha_word_by_word.tsv:2696 | `can be kept` | NP 21 `dhāretabbo`: 2748 glosses the same form "should be kept, stored", literal "to be held" | meaning `should be kept, stored`, literal `to be held` | 5 |
| patimokkha_word_by_word.tsv:2701, 4847, 4951, 5117 | `there is an offence requiring relinquishment` | NP 21, PC 72, PC 73, PC 82: `nissaggiyaṃ` "this is an offence" in the other NP rules, `pācittiyaṃ` "there is an offence" in the other PC rules | 2701 `this is an offence requiring relinquishment and confession`; 4847, 4951, 5117 `there is an offence requiring confession`; also straight quotation marks (4847, 4951); also square brackets for supplied words (4951) | 5 |
| patimokkha_word_by_word.tsv:2746 | `breaking` | NP 22 `bhedanāya`: dative sense is only in the literal cell | meaning `for breaking; until (it) breaks`, literal `for breaking` | 6 |
| patimokkha_word_by_word.tsv:2763 | `masc gen or dat pl of bhikkhu` | NP 23 `bhikkhūnaṃ`: `gilānānaṃ` in the same phrase is decided (dat pl); translation "for sick monks" | grammar `masc dat pl of bhikkhu` | 6 |
| patimokkha_word_by_word.tsv:2765 | `medicine` | NP 23 `bhesajjāni`: nom pl | `medicines` | 6 |
| patimokkha_word_by_word.tsv:2777, 3892 | `jaggery` | NP 23, PC 39: `navanīta` "fresh butter" / "butter" and `phāṇita` "jaggery" / "molasses" in two parallel lists | one word each: `fresh butter`, `molasses` | 5 |
| patimokkha_word_by_word.tsv:2802, 2821 | `rain's cloth` | NP 24 `vassikasāṭikacīvaraṃ`: broken genitive | `robe-cloth for a rains cloth, cloth for a rainsuit` | 6 |
| patimokkha_word_by_word.tsv:3026 | `of type; of kind` | NP 29 `rūpesu`: loc pl of the noun `rūpa` (noun at 2644) | pos `noun`, meaning `in types; in kinds` | 8 |
| patimokkha_word_by_word.tsv:3272 | `destruction of vegetation` | PC 11: `bhūtagāma`: "plants" in the chapter title (3475) | one word in both (owner decision) | 4 |
| patimokkha_word_by_word.tsv:3318, 3341 | `should he not remove` | PC 14, PC 15: broken sentence; `n'eva … na` is "neither … nor" (3308) | `should neither remove (it) nor cause (it) to be removed, or should go without taking leave`; in 3341 also "a bedding" → `bedding`; `pīṭha` one rendering, see 5260; also square brackets for supplied words | 7 |
| patimokkha_word_by_word.tsv:3354, 4018 | `encroaching, invading` | PC 16 `anupakhajja`, PC 43 `anupakhajja`: absolutive; translation 4022 "having intruded" | `having encroached, having intruded` | 6 |
| patimokkha_word_by_word.tsv:3380, 3920, 4118, 5216, 5255 | `belonging to the community` | PC 17 `saṅghikā`, PC 40 `udakadantapoṇā`, PC 48 `tathārūpapaccayā`, PC 85 `karaṇīyā` … (5 rows): ablative not in the gloss, against the rows beside them | 3380 `from (one) belonging to the community; communal`; 3920 `(apart) from water and tooth stick`; 4118 `(apart) from a suitable reason, appropriate cause`; 5216 `(apart) from a duty; obligation; business; something to be done`; 5255 `from the frame of a bed; frame of a chair` | 6 |
| patimokkha_word_by_word.tsv:3411 | `on the upper-floor of a hut` | PC 18: merges two locatives, `saṅghike vihāre` and `uparivehāsakuṭiyā` (3395 "in a loft room") | `in a loft room in a dwelling belonging to the community` | 6 |
| patimokkha_word_by_word.tsv:3420 | `as the door frame` | PC 19 `dvārakosā`: with `yāva` | `as far as the door frame` | 8 |
| patimokkha_word_by_word.tsv:3542 | `elder monks` | PC 24: `bhikkhū` only; no word for "elder" | `monks` | 8 |
| patimokkha_word_by_word.tsv:3577, 3617, 4474, 4488 | `arranging, having organized` | PC 27 `saṃvidhāya`, PC 28 `saṃvidhāya`, PC 66 `saṃvidhāya`, PC 67 `saṃvidhāya`: mixes present and absolutive; translation "having arranged"; UK spelling | `having arranged, having organised` | 8 |
| patimokkha_word_by_word.tsv:3609 | `gone with a company` | PC 27: `satthagamanīyo` is predicated of `maggo`; the relative clause hangs loose | `the road has to be travelled with a company, is considered risky [and] dangerous; this is the right occasion in that case` | 7 |
| patimokkha_word_by_word.tsv:3727 | `by an ascetic` | PC 32 `samaṇabhatta`: the meal is for ascetics, not by one | meaning `food for ascetics; meal for ascetics`, compound construction `samaṇ<b>ānaṃ</b> + bhatta` | 6 |
| patimokkha_word_by_word.tsv:3737, 4031, 6124, 6125 | `meals in succession` | PC 33 `paramparabhojane`, PC 44 `paṭicchanne`, SE 41 `anāhaṭe`, SE 41 `kabaḷe`: locative (6124, 6125: locative absolute) not in the gloss | 3737 `in meals in succession; in eating one meal before the other`; 4031 `on a covered, concealed`; 6124 `when not brought`; 6125 `when the lump of food` | 6 |
| patimokkha_word_by_word.tsv:3784 | `carried away` | PC 34 `nīharitvā`: absolutive; the others have "having …" | `having carried away` | 7 |
| patimokkha_word_by_word.tsv:3846, 3863, 3945 | `not staple food` | PC 37 `khādanīyaṃ`, PC 38 `khādanīyaṃ`, PC 41 `khādanīyaṃ`: "non-staple food" at 3819 and in DPD | `edible food; non-staple food` | 8 |
| patimokkha_word_by_word.tsv:3960 | `come bro` | PC 42 `ehāvuso`: slang; 3971 "Come friend!" | `come, friend` | 6 |
| patimokkha_word_by_word.tsv:3969 | `let's go into` | PC 42 `pavisissāma`: future 1st pl | `we will go in` | 7 |
| patimokkha_word_by_word.tsv:4121 | `matter, material, form` | PC 48 `rūpa`: member of `tathārūpa`: DPD rūpa 4 "of type; of kind", as 3899 has | `type, kind`, literal `form` | 7 |
| patimokkha_word_by_word.tsv:4124 | `in action; apart` | PC 48: semicolon cuts the exception off from its clause | `in action, apart from …` | 6 |
| patimokkha_word_by_word.tsv:4294, 4603, 5954 | `getting a robe` | PC 58 `cīvaralābhena`, PC 69 `vādinā`, SE 26 `pallatthikāya`: instrumental not in the gloss; 4296 "by", 4601 "with" | 4294 `by getting a robe`; 4603 `with (one) who asserts`; 5954 `in a sitting posture with something clasped around the knees` | 6 |
| patimokkha_word_by_word.tsv:4538 | `misrepresent, slander` | PC 68 `abbhācikkhi`: as the row above | `(with mā) do not misrepresent, slander!` | 7 |
| patimokkha_word_by_word.tsv:4627 | `on the way to be a` | PC 70 `uddeso`: phrase cut off | `destined for; on the way to being a (monk)` | 6 |
| patimokkha_word_by_word.tsv:4768 | `chapter about containing living beings` | PC 70 `sappāṇakavaggo`: `sappāṇaka` is said of the water | `chapter about (water) containing living beings`; the same in translation 4772 | 6 |
| patimokkha_word_by_word.tsv:4784 | `until` | PC 71 `tāvāhaṃ`: `tāva` is the correlative "for so long" (member 4785); "until" is `yāva` (4793) | `for so long I; for that long I` | 6 |
| patimokkha_word_by_word.tsv:4826 | `but with this` | PC 72 `panimehi`: `imehi` is plural | `then with these; but with these` | 8 |
| patimokkha_word_by_word.tsv:4943 | `pay attention` | PC 73 `manasikarosi`: present 2nd sg glossed as imperative | `you pay attention; you bring to mind` | 7 |
| patimokkha_word_by_word.tsv:4975 | `brandish; raise` | PC 75 `uggireyya`: optative 3rd sg glossed as imperative | `he would brandish; raise` | 8 |
| patimokkha_word_by_word.tsv:4985 | `offence requiring suspension` | PC 76 `saṅghādisesena`: instrumental not in the gloss; 4984 has "with" | `with an offence requiring suspension` | 8 |
| patimokkha_word_by_word.tsv:4999 | `(end of the quotation)` | PC 77 `iti`: the first `iti` opens the thought (`iti'ssa …`); the closing one is 5007 | `thus` | 7 |
| patimokkha_word_by_word.tsv:5028 | `engaged in arguing` | PC 78 `vivādāpannānaṃ`: dative plural; 5022 and 5025 have "to (monks) who" | `to (monks) who are engaged in arguing` | 7 |
| patimokkha_word_by_word.tsv:5053, 5054 | `for a legal, legitimate` | PC 79 `dhammikānaṃ`, PC 79 `kammānaṃ`: dative plural glossed as singular; 5063 "legal actions" | 5053 `for legal, legitimate`; 5054 `for legal actions, procedures` | 8 |
| patimokkha_word_by_word.tsv:5063, 5104 | `criticism` | PC 79, PC 81: glosses 5058, 5059, 5092: "complaining" | `the act of complaining` | 6 |
| patimokkha_word_by_word.tsv:5119, 5797, 6116 | `chapter about rightful` | PC 82 `sahadhammikavaggo`, SE 10 `parimaṇḍalavaggo`, SE 40 `sakkaccavaggo`: chapter names cut short | `chapter about what is rightful`; `chapter about (wearing) all around`; `chapter beginning with “respectfully”` | 5 |
| patimokkha_word_by_word.tsv:5260 | `chair` | PC 87: `pīṭha` is "bench" in its gloss (5242) and in 5276, "chair" here, "seat" in 3318 and 3411 | `bench` (or one word in all four, owner decision); also square brackets for supplied words | 5 |
| patimokkha_word_by_word.tsv:5368, 5383 | `Well Gone One robe` | PC 92 `sugatacīvarappamāṇaṃ`: possessive missing | `the Well Gone One's robe` | 7 |
| patimokkha_word_by_word.tsv:5441, 5696, 6587, 6683 | `The recitation of the` | PC, PD, SE, AS: "The recitation of" has no word in `… dhammā niṭṭhitā`; the verb is singular for a plural subject; 6587, 6683 have a double space, 6683 leaves out `satta` | `The ninety-two cases requiring confession are finished.`; `The four cases which should be acknowledged are finished.`; `The cases related to training are finished.`; `The seven cases related to settling legal issues are finished.`; also end with a full stop | 7 |
| patimokkha_word_by_word.tsv:5503 | `commanding nature` | PD 2: `vosāsamānarūpā ṭhitā`: DPD "as if giving orders", as the gloss 5498 | `if a nun is standing there as if giving orders,` | 7 |
| patimokkha_word_by_word.tsv:5523, 5545 | `as long as, while` | PD 2 `tāva`: `tāva` … `yāva`: "as long as" is `yāva` (5525); DPD tāva 1 "until then; that long" | `until then; that long` | 7 |
| patimokkha_word_by_word.tsv:5591, 5640 | `he would eat` | PD 3 `khādeyya`, PD 4 `khādeyya`: the same gloss for `khādeyya` and `bhuñjeyya` (5593); translations "chew or eat" | `he would chew` | 7 |
| patimokkha_word_by_word.tsv:6005 | `arms akimbo` | SE 30: the rules (5914) have "having made [the arms] a support" for `khambhakata` | one wording in both (owner decision) | 5 |
| patimokkha_word_by_word.tsv:6055 | `curry` | SE 36 `byañjanaṃ`: 6067 has "curry" for `sūpaṃ` and "sauce" for `byañjanaṃ` | `sauce; curry` | 5 |
| patimokkha_word_by_word.tsv:6096 | `another's bowl` | SE 38: `paresaṃ` is plural | `the bowl of others` | 5 |
| patimokkha_word_by_word.tsv:6607 | `For the calming, for the stilling` | AS: uses the literals; the meanings (6605, 6606) are "settling", "resolving" | `For the settling, for the resolving of whatever legal issues have arisen.` | 6 |
| patimokkha_word_by_word.tsv:6614, 6620, 6626 | `removal` | AS: `vinaya` rendered by its literal; glosses 6610, 6616, 6622 have "verdict", as DPD | `the verdict in the presence [of the monk] …`; `the verdict of mindfulness …`; `the verdict of past insanity …`; also end with a full stop | 7 |
| patimokkha_word_by_word.tsv:6701, 6707, 6714, 6720 | `the rest` | AS: the closing summary uses other terms than the body: "saṅghādisesa", "uncertain" (1629), "relinquishment and confession", "requiring confession" | the terms of the body | 6 |
| patimokkha_word_by_word.tsv:6758 | `by being friendly` | AS `sammodamānehi`: as 6759, no noun | `by (monks) being friendly, being on good terms` | 6 |
| patimokkha_word_by_word.tsv:6759 | `by not arguing (monks), quarrelling` | AS `avivadamānehi`: the second gloss lost its negation | `by (monks) not arguing, not quarrelling` | 8 |

## D. English typos and grammar

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| patimokkha_word_by_word.tsv:257, 576, 669, 2667, 2680 | `practice` | PA 1 `paṭiseveyya`, SA 2 `samāpajjeyya`, SA 5 `samāpajjeyya`, NP 19 `samāpajjeyya` … (5 rows): the verb is `practise` in UK spelling | `practise` | 8 |
| patimokkha_word_by_word.tsv:302 | `in (that) the kind of taking` | PA 2: word order | `in that kind of taking what is not given`; also square brackets for supplied words | 8 |
| patimokkha_word_by_word.tsv:408 | `superior than` | PA 4 `uttarimanussadhammaṃ`: idiom | `superior to the human state` | 8 |
| patimokkha_word_by_word.tsv:424, 3481, 3488, 3489, 6606 | `realization` | PA 4 `dassanaṃ`, PC 21 `asammato`, PC 22 `sammatopi`, PC 22 `sammato` … (5 rows): UK spelling (owner rule); the file has `authorised`, `organised` | `realisation`, `authorised`, `finalising` | 8 |
| patimokkha_word_by_word.tsv:432, 825, 879 | `If any monk, not directly knowing, should claim a superhuman` … pali `!,` | PA 4, SA 8, SA 9: comma after an exclamation mark | drop the comma; also straight quotation marks; also square brackets for supplied words (432) | 7 |
| patimokkha_word_by_word.tsv:1037 | `they would say so: “Venerables, don’t say anything to this m` … pali `“` | SA 11: opens with a curly mark, but the quotation closes in 1076 with a straight one | the same mark in both cells (see the policy row); also straight quotation marks | 7 |
| patimokkha_word_by_word.tsv:1340, 2266, 2426, 5460 | `of venerable` | SA 13 `āyasmato`, NP 10 `āyasmato`, NP 10 `bhikkhuno`, PD 1 `paviṭṭhāya`: article missing | `of the venerable`; `for the venerable`; `of a monastic`; `of (a nun)` | 7 |
| patimokkha_word_by_word.tsv:1803, 3116, 6563, 6569, 6575, 6658, 6664, 6670 | `In that case I ask the Venerables: I hope in this (you all a` … pali `?` | AN, NP, SE, AS … (8 rows): space before the question mark (several times in some cells) | `pure?`; also square brackets for supplied words; also `the venerables` (1803, 3116, 6563, 6658) | 9 |
| patimokkha_word_by_word.tsv:1847 | `at the most extra robe` | NP 1: article missing | `at the most an extra robe` | 8 |
| patimokkha_word_by_word.tsv:1861 | `three cloth` | NP 2 `ticīvarena`: plural | `three cloths` | 8 |
| patimokkha_word_by_word.tsv:1900 | `fulfillment` | NP 3 `pāripūri`: UK spelling; 1910 has `fulfilment` | `fulfilment` | 9 |
| patimokkha_word_by_word.tsv:2095 | `a such-and-such robe` | NP 8: article misplaced | `such-and-such a robe`; also straight quotation marks | 7 |
| patimokkha_word_by_word.tsv:2661 | `various way of` | NP 19 `nānappakārakaṃ`: plural | `various ways of` | 9 |
| patimokkha_word_by_word.tsv:3022 | `Kattika-full-moon` | NP 29: 2985 and the glosses have `Kattikā`; DPD lemma `kattika` | one spelling in 2985 and 3022 | 5 |
| patimokkha_word_by_word.tsv:3035, 5727, 5737, 5747, 5755, 5765, 5773, 5782, 5791, 5806, 5815, 5825, 5833, 5844, 5853, 5864, 5873, 5884, 5893, 5910, 5919, 5928, 5937, 5946, 5955, 6292 | `in inhabited area` | NP 29 `antaraghare`, SE 3 `antaraghare`, SE 4 `antaraghare`, SE 5 `antaraghare` … (26 rows): article missing; translations "inside an inhabited area" | `in an inhabited area` | 8 |
| patimokkha_word_by_word.tsv:3371 | `leave,''` | PC 16: the closing mark is two apostrophes | a closing quotation mark | 9 |
| patimokkha_word_by_word.tsv:3435 | `where few crops` | PC 19 `appaharite`: verb missing | `where (there are) few crops` | 7 |
| patimokkha_word_by_word.tsv:3634 | `up-stream` | PC 28: the glosses have `upstream`, `downstream` | `going upstream or going downstream` | 7 |
| patimokkha_word_by_word.tsv:3819, 3821 | `with to be` | PC 36 `khādanīyena`, PC 36 `bhojanīyena`: not English | `with (what is) to be chewed`; `with (what is) to be enjoyed` | 5 |
| patimokkha_word_by_word.tsv:4265, 4266 | `two and half` | PC 57 `aḍḍhateyyamāsā`, PC 57 `aḍḍhateyya`: article missing | `two and a half` | 9 |
| patimokkha_word_by_word.tsv:5486, 5565, 5608, 5657 | `; That` | PD 1, PD 2, PD 3, PD 4: capital after a semicolon | `; that` | 8 |
| patimokkha_word_by_word.tsv:5945 | `tip toes` | SE 25 `ukkuṭikāya`: one word | `tiptoes` | 8 |
| patimokkha_word_by_word.tsv:6067 | `out of wish for more` | SE 36: article missing | `out of a wish for more` | 7 |
| patimokkha_word_by_word.tsv:6082 | `for sake of oneself` | SE 37: article missing; the speaker is in the first person | `for my own sake` | 7 |
| patimokkha_word_by_word.tsv:6450 | `Dhamma, to one` | SE 68: stray comma; 6465 has none | `Dhamma to one` | 8 |
| patimokkha_word_by_word.tsv:6763 | `Herein is to be trained` | AS: subject missing | `Herein it is to be trained` | 7 |
| patimokkha_word_by_word.tsv:6773 | `of the Bhikkhu has been finished` | AS: the code of the monks (gloss 6771) | `The Disciplinary Code of the Bhikkhus is finished.` | 6 |

## E. Markdown defects that affect rendering

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| patimokkha_word_by_word.tsv:1315, 1316, 1350, 1369, 1390, 1395, 1400, 1413, 1533, 1564, 1574, 1650, 1702, 1703, 1711, 1712, 1715, 1716, 1729, 1730, 1836, 1858, 1867, 1882, 1892, 1898, 1899, 1903, 1921, 1935, 1983, 1984, 1994, 2003, 2004, 2063, 2085, 2086, 2094, 2134, 2164, 2167, 2168, 2227, 2245, 2246, 2253, 2265, 2271, 2275, 2291, 2344, 2345, 2365, 2402, 2403, 2434, 2442, 2449, 2558, 2597, 2599, 2614, 2687, 2725, 2749, 2768, 2769, 2800, 2805, 2844-2846, 2907, 2911, 2914, 2917, 2920, 2923, 2926, 2934, 2938, 2941, 2957, 2991, 3008, 3009, 3025, 3047, 3087, 3088, 3139, 3155, 3260, 3261, 3276, 3309, 3310, 3351, 3363, 3365, 3366, 3447, 3473, 3490, 3540, 3579, 3587, 3589, 3598, 3603, 3604, 3642, 3670, 3705, 3707, 3710, 3712, 3715, 3717, 3722, 3725, 3730, 3739, 3769, 3836, 3898, 3930, 3981, 4001, 4121, 4132, 4133, 4225, 4241, 4272, 4275, 4279, 4284, 4295, 4299, 4365, 4377, 4385, 4417, 4447, 4448, 4503, 4504, 4512, 4520, 4521, 4524, 4602, 4628, 4722, 4724, 4734, 4743, 4744, 4752, 4770, 4786, 4790, 4799, 4835, 4836, 4842, 4860, 4871, 4877, 4898, 4946, 4999, 5000, 5003, 5007, 5027, 5041, 5095, 5102, 5123, 5195, 5213, 5248, 5251, 5295, 5337, 5371, 5400, 5500, 5512, 5529, 5534, 5564, 5574, 5618, 5619, 5711, 5720, 5730, 5740, 5799, 5823, 5842, 5863, 5883, 5901, 5966, 5973, 5993, 6003, 6012, 6061, 6064, 6088, 6093, 6103, 6118, 6129, 6143, 6154, 6183, 6191, 6222, 6229, 6230, 6238, 6247, 6257, 6258, 6268, 6290, 6295, 6309, 6318, 6329, 6330, 6342, 6351, 6352, 6372, 6396, 6431, 6548, 6618, 6624, 6636, 6643, 6743, 6746, 6756, 6762 | `tassa kho pāpakā samācārā dissanti c'eva suyyanti ca, kulāni ca tena duṭṭhāni dissanti c'eva suyyanti ca` | SA 13 `ca`, SA 13 `eva`, SA 13 `iti`, SA 13 `gāmino` … (253 rows): member rows without bold in the sentence cell; the other member rows bold their part | bold the row's part, e.g. 3139 `<b>sampajāna</b>musāvāde`, 5574 `sekha<b>sammatāni</b>` | 5 |
| patimokkha_word_by_word.tsv:1826, 3825 | `here ()` | NP, PC 36: leftover placeholder | empty the cell | 9 |
| patimokkha_word_by_word.tsv:2526 | `chab<b>bassāni</b>` | NP 14 `vassāni`: the bold cuts the double `bb` | `cha<b>bbassāni</b>` | 6 |
| patimokkha_word_by_word.tsv:2848 | `<b>acchindāpeyya</b>` | NP 25 `vā`: the row for `vā` bolds the next word | bold `vā`, or nothing | 8 |
| patimokkha_word_by_word.tsv:4262 | `thus these` | PC 57 `iccete`: the cell ends in a bare quotation mark used as a gloss | delete the quotation mark at the end; only `thus these` stays | 8 |
| patimokkha_word_by_word.tsv:4263 | `thus` | PC 57 `icc`: as 4262 | `thus; (end of the quotation)` | 7 |
| patimokkha_word_by_word.tsv:5088-5093 | `<b>samaggena</b>` | PC 81 `saṅghena`, PC 81 `cīvaraṃ`, PC 81 `datvā`, PC 81 `pacchā` … (6 rows): copied from 5087: `samaggena` is bold in the rows of other words | bold each row's own word | 8 |

## F. Convention drift

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| patimokkha_word_by_word.tsv:10, 17, 27, 61, 106, 107, 109, 180, 192, 200, 208, 217, 222, 229, 230, 451, 476, 477, 508, 514, 520, 529, 530, 532, 717, 735, 778, 815, 837, 893, 932, 970, 978, 1010, 1084, 1159, 1223, 1316, 1513, 1607, 1618, 1703, 1803, 1811, 1814, 1815, 1836, 1892, 1954, 2085, 2164, 2964, 3047, 3122, 3310, 3366, 3728, 3779, 3898, 3972, 4003, 4133, 4626, 4700, 4836, 4860, 4897, 5009, 5016, 5034, 5305, 5333, 5362, 5411, 5416, 5417, 5422, 5423, 5428, 5440, 5446, 5473, 5662, 5666, 5671, 5672, 5677, 5678, 5683, 5692, 5695, 6060, 6558, 6563, 6564, 6569, 6570, 6575, 6586, 6653, 6658, 6659, 6664, 6665, 6670, 6682, 6688, 6692, 6693, 6723, 6756 | `Homage to the Blessed One, the Worthy One, Perfectly Fully A` … x `` | NI, NI `dasa`, NI `eva`, NI `evaṃ` … (111 rows): column `x` counts how often the same `pali` text occurs (true for 98% of the rows); here the number is empty or out of date | recount with a script after all other edits | 7 |
| patimokkha_word_by_word.tsv:10, 560, 617, 662, 692, 1629, 2452, 3090, 3263, 3475, 3672, 3932, 4387, 4580, 5218, 6630, 6633, 6638 | `tly Fully Awakened One` | NI, SA 1, SA 3, SA 4 … (18 rows): the Pāḷi heading ends in a full stop, the translation does not (chapter lines also vary: "is third", "is second", "is the first") | add `.`; chapter lines `… is the <ordinal>.`; also straight quotation marks (662); also square brackets for supplied words (560, 617, 662, 692, 4580) | 7 |
| patimokkha_word_by_word.tsv:42, 54, 82, 95, 175, 192, 200, 208, 220, 253, 395, 447, 502, 508, 514, 520, 527, 708, 726, 759, 797, 848, 908, 989, 1005, 1026, 1141, 1153, 1277, 1289, 1381, 1489, 1501, 1538, 1570, 1593, 1607, 1614, 1723, 1810, 1815, 1894, 2254, 2356, 2384, 2413, 2516, 2606, 2655, 2814, 2832, 2853, 2928, 2985, 3001, 3280, 3872, 4072, 4463, 4525, 4563, 4588, 4594, 4647, 4689, 4718, 4815, 4924, 5299, 5327, 5356, 5391, 5416, 5422, 5428, 5435, 5472, 5644, 5671, 5677, 5683, 5690, 6114, 6120, 6582, 6677 | `If it is suitable to the Community, (then) the Community sho` … pali `(` | NI, PA 1, PA 3, PA 4 … (86 rows): supplied words in round brackets; the owner rule is square brackets, and 94 translations have them (this reverses the old audit rows) | `[…]` for words not in the Pāḷi; `(…)` only for notes and alternatives; also `the venerables` (192, 508, 1607, 5416, 5671) | 7 |
| patimokkha_word_by_word.tsv:69, 96, 139, 152, 221, 268, 480, 693, 709, 760, 775, 1038, 1065, 1092, 1210, 1228, 1278, 1290, 1308, 1335, 1382, 1422, 1444, 1539, 1698, 1885, 2306, 2414, 2517, 2961, 3002, 3023, 3412, 4660, 5082, 5172, 5334, 5345, 5380, 5397, 5609, 5760, 5858, 6588, 6684, 6690, 6696, 6702, 6708, 6715, 6721, 6727, 6732, 6738 | `yassa siyā āpatti, so āvikareyya, asantiyā āpattiyā tuṇhī bhavitabbaṃ` | NI, PA 2, PA, SA 6 … (54 rows): heading without a final full stop although its translation ends in one | add `.`, also in the sentence cells of its rows; check the edition first | 5 |
| patimokkha_word_by_word.tsv:72, 157, 161, 173, 241, 246, 363, 442, 452, 538, 552, 554, 633, 649, 695, 697, 706, 718, 719, 730, 735, 737, 738, 746, 754, 771, 778, 780, 781, 795, 817, 875, 1022, 1039, 1041, 1046, 1048, 1096, 1100, 1105, 1190, 1248, 1252, 1506, 1509, 1592, 1616, 1624, 1655, 1688, 1743, 1772, 1786, 1812, 1900, 1910, 2445, 2489, 2503, 2563, 2575, 3129, 3990, 3998, 4504, 5004, 6698, 6704, 6717 | `fem nom sg, from āpajjati` | NI `āpatti`, NI `visuddhāpekkhena`, NI `phāsu`, PA 1 `sikkhāsājīvasamāpanno` … (69 rows): lemma missing; 1,443 noun rows have it | add `of <lemma>` after the number, e.g. 161 `fem nom sg of āpatti, from āpajjati`, 452 `1st nom sg of ahaṃ`, 4709 `2nd instr sg of tvaṃ` | 7 |
| patimokkha_word_by_word.tsv:77, 446, 1380, 1660, 1689, 1748, 1773, 2213, 2262, 2304, 2940, 2949, 3532, 3959, 3980, 4501, 4550, 4631, 4673, 4738, 4782, 4824, 4857 | `+ eyya` | NI `kareyya`, PA 4 `vadeyya`, SA 13 `vadeyya`, AN 1 `vadeyya` … (23 rows): optative / imperative ending in the construction; the other rows give the present (`kappe + ti` 1646, `gaccha + ti` 4116) | `vada + ti`; 2940, 2949 `anu + pa + dajja + ti`; 3980 `gaccha + ti`; 4738 `cara + ti` | 6 |
| patimokkha_word_by_word.tsv:100, 241, 278, 386, 418 | `pacceka + puṭṭhassa` | NI `paccekapuṭṭhassa`, PA 1 `sikkhāsājīvasamāpanno`, PA 2 `theyyasaṅkhātaṃ`, PA 3 `anekapariyāyena` … (5 rows): inflected last member; the compound construction and the other rows have the stem | the stem form, as in the compound_construction cell (100 `pacceka + puṭṭha`) | 7 |
| patimokkha_word_by_word.tsv:104, 116, 137, 174, 265, 329, 399, 469, 489, 500, 840, 846, 896, 906, 965, 1063, 1066, 1068, 1074, 1123, 1163, 1177, 1300, 1530, 1709, 1718, 1990, 2049, 2429, 2441, 4743 | `pr 3rd sg` | NI `hoti`, PA 1 `hoti`, PA 2 `hoti`, PA 3 `hoti` … (31 rows): verb row without its lemma | 4736 `pr 3rd sg of na atthi`, 4743 `imp 2nd sg of vinassati`; the others likewise | 7 |
| patimokkha_word_by_word.tsv:121, 239, 272, 322, 336, 406, 482, 565, 599, 622, 667, 728, 743, 751, 769, 786, 792, 802, 803, 843, 853, 854, 903, 913, 929, 973, 983, 1014, 1034, 1045, 1050, 1055, 1081, 1095, 1099, 1129, 1135, 1156, 1212, 1232, 1236, 1265, 1271, 1292, 1330, 1374, 1378, 1387, 1392, 1397, 1402, 1417, 1429, 1433, 1437, 1441, 1477, 1483, 1520, 1557, 1568, 1580, 1584, 1588, 1634, 1670, 1692, 1727, 1756, 1776, 1860, 1930, 1949, 1964, 1991, 2037, 2059, 2069, 2106, 2130, 2140, 2178, 2201, 2210, 2260, 2301, 2419, 2457, 2470, 2502, 2572, 2623, 2640, 2660, 2675, 2706, 2743, 2837, 2858, 2872, 2888, 2946, 3027, 3075, 3163, 3174, 3194, 3204, 3225, 3236, 3250, 3291, 3323, 3346, 3353, 3376, 3377, 3392, 3456, 3480, 3492, 3505, 3530, 3536, 3547, 3560, 3574, 3614, 3639, 3657, 3756, 3796, 3814, 3815, 3828, 3844, 3860, 3896, 3912, 3937, 3956, 3957, 4014, 4027, 4041, 4055, 4060, 4112, 4154, 4212, 4213, 4221, 4239, 4316, 4330, 4352, 4392, 4403, 4414, 4432, 4444, 4458, 4468, 4485, 4499, 4528, 4568, 4574, 4599, 4749, 4777, 4796, 4820, 4852, 4881, 4883, 4956, 4968, 4982, 4983, 4993, 5020, 5052, 5068, 5086, 5097, 5109, 5130, 5154, 5204, 5206, 5223, 5265, 5367, 5456, 5489, 5526, 5548, 5578, 5625 | `, from bhikkhati` | NI `bhikkhu`, PA 1 `bhikkhu`, PA 2 `bhikkhu`, PA 3 `bhikkhu` … (200 rows): `of bhikkhu` missing; every other noun row names its lemma | `masc <case> <number> of bhikkhu, from bhikkhati` | 6 |
| patimokkha_word_by_word.tsv:138, 165, 280 | `But whatever monk, when up to the third time the (announceme` … pali `` | NI, PA 2 `theyya`: double space | one space; also square brackets for supplied words (138, 165) | 8 |
| patimokkha_word_by_word.tsv:198, 206, 397, 467, 504, 506, 510, 512, 516, 518, 522, 525, 537, 873, 878, 1049, 1094, 1098, 1127, 1132, 1143, 1147, 1214, 1263, 1268, 1279, 1283, 1293, 1324, 1332, 1345, 1354, 1372, 1419, 1454, 1458, 1461, 1466, 1472, 1475, 1480, 1491, 1495, 1595, 1597, 1599, 1601, 1603, 1605, 1609, 1612, 1623, 1704, 1741, 1778, 1791, 1793, 1795, 1797, 1799, 1801, 1805, 1808, 1819, 1879, 2038, 2107, 2179, 2203, 2234, 2354, 2382, 2585, 2811, 2820, 2827, 2873, 2930, 2944, 2976, 3099, 3101, 3103, 3105, 3107, 3109, 3111, 3114, 3127, 3333, 3517, 3595, 3698, 3745, 3757, 3832, 3882, 4004, 4074, 4251, 4258, 4478, 4492, 4530, 4558, 4562, 4565, 4571, 4582, 4586, 4632, 4638, 4645, 4646, 4652, 4684, 4688, 4691, 4697, 4704, 4713, 4864, 4880, 4921, 5010, 5042, 5287, 5318, 5346, 5381, 5412, 5414, 5418, 5420, 5424, 5426, 5430, 5433, 5445, 5490, 5549, 5607, 5656, 5667, 5669, 5673, 5675, 5679, 5681, 5685, 5688, 5700, 5748, 5756, 5766, 5774, 5783, 5792, 5807, 5816, 5826, 5834, 5845, 5854, 5865, 5874, 5885, 5894, 5911, 5920, 5929, 5938, 5947, 5956, 5976, 5986, 5996, 6020, 6028, 6036, 6046, 6079, 6111, 6164, 6174, 6184, 6193, 6203, 6213, 6223, 6239, 6249, 6259, 6269, 6281, 6321, 6333, 6345, 6363, 6375, 6387, 6399, 6410, 6422, 6434, 6447, 6462, 6473, 6486, 6499, 6512, 6527, 6541, 6559, 6561, 6565, 6567, 6571, 6573, 6577, 6580, 6591, 6654, 6656, 6660, 6662, 6666, 6668, 6672, 6675 | `sandhi` | NI `kaccittha`, PA 3 `ayampi`, PA 4 `ayampi`, PA `tatthāyasmante` … (230 rows): no member rows follow; other sandhi rows are split | add the member rows, or state that a repeated sandhi is not split again (owner decision) | 4 |
| patimokkha_word_by_word.tsv:223 | `niṭṭhito;  paṭhamo` | NI `niṭṭhitaṃ`: double space | one space | 8 |
| patimokkha_word_by_word.tsv:262 | `fem instr sg of gatā, pp of gacchati` | PA 1 `gatāya`: leading or trailing space in the grammar cell | strip it | 8 |
| patimokkha_word_by_word.tsv:278, 1253, 1258, 1901, 2056, 2116, 2129, 2200, 2733, 2781, 4119, 4266 | `adv, acc sg of theyyasaṅkhāta` | PA 2 `theyyasaṅkhātaṃ`, SA 12 `aññamañña`, NP 3 `māsaparamaṃ`, NP 8 `itthannāmaṃ` … (12 rows): compound type given, but no `, comp` in the grammar | add `, comp` | 7 |
| patimokkha_word_by_word.tsv:283, 642, 1647, 5015, 5150, 5306, 5363, 5672, 6645 | `If any monk from a village or wilderness area, should take what has not been given, in a way that is reckoned as theft. … If any monk from a village or wilderness area, should take what has not been given (and) what is reckoned as theft.` | PA 2, SA 4, AN 1, PC 77 … (9 rows): leading or trailing space in the translation or heading cell | strip it; also end the heading with a full stop (5363); also straight quotation marks (642); also square brackets for supplied words (1647) | 8 |
| patimokkha_word_by_word.tsv:317, 377, 463, 949, 967, 1091, 1125, 1200, 1209, 1227, 1261, 1357, 1370, 1403, 1414, 1443, 1473, 2135, 2169, 4804, 4878, 4899, 5008, 5047 | `“You are a robber! You are immature! You are deluded! You ar` … pali `“` | PA 2, PA 3, PA 4, SA 10 … (24 rows): curly quotation marks; 116 translations have straight ones | straight marks (fewer edits), or curly in all (owner decision); also square brackets for supplied words (377, 463, 1414) | 5 |
| patimokkha_word_by_word.tsv:380, 383 | `locative tappurisa > bahubbīhi` | PA 3 `cittamano`, PA 3 `cittasaṅkappo`: leading or trailing space in the compound type cell | strip it | 8 |
| patimokkha_word_by_word.tsv:411, 420, 445, 465, 555, 1029, 1089, 1243, 1379, 1425, 1865, 1955, 1976, 2212, 2261, 2303, 2544, 3052, 3066, 3214, 3242, 3512, 3531, 3535, 3552, 3590, 3629, 3646, 3693, 3740, 3919, 3958, 4069, 4094, 4098, 4117, 4231, 4246, 4500, 4534, 4549, 4630, 4657, 4672, 4781, 4823, 4856, 4897, 4920, 5161, 5211, 5253, 6060 | `ind, adv` | PA 4 `uttari`, PA 4 `alaṃ`, PA 4 `evaṃ`, PA 4 `aññatra` … (53 rows): pos is already `ind`; the majority has `adv` alone (106, 107, 217 …) | drop `ind, ` | 6 |
| patimokkha_word_by_word.tsv:437, 439, 450, 456, 701, 766, 830, 832, 884, 886, 1671, 1757, 1844, 1886, 1911, 1920, 2488, 2556, 2592, 2604, 2613, 2698, 2790, 2982, 3029, 3030, 3307, 3332, 3418, 3766, 4058, 4059, 4156, 4518, 4561, 4644, 4687, 4806, 4822, 4855, 4892, 4936, 5073, 5205, 5244, 5257, 5282, 5302, 5313, 5330, 5341, 5359, 6136, 6481, 6483, 6494, 6496, 6758, 6759 | `masc nom sg of samanuggāhiyamāna, from samanuggāhīyati` | PA 4 `samanuggāhiyamāno`, PA 4 `asamanuggāhiyamāno`, PA 4 `ajānaṃ`, PA 4 `apassaṃ` … (59 rows): `prp of …` missing; the other rows of this pos have it | add `, prp of <verb>` (verb from DPD) — samanuggāhiyamāna: `prp of pass of saṃ anu √gāh`; ajānanta: `prp of na jānāti`; kārayamāna: `prp of kārayati`; paṭijānamāna: `prp of paṭijānāti`; atikkāmayanta: `prp of atikkāmayati`; ākaṅkhamāna: `prp of ākaṅkhati`; santa: `prp of atthi`; asanta: `prp of na atthi`; maññamāna: `prp of maññati`; viharanta: `prp of viharati`; pakkamanta: `prp of pakkamati`; samāna: `prp of atthi`; vasamāna: `prp of vasati`; paṭisevanta: `prp of paṭisevati`; sikkhamāna: `prp of sikkhati`; uddissamāna: `prp of uddissati`; vattamāna: `prp of vattati`; bhuñjamāna: `prp of bhuñjati`; gacchanta: `prp of gacchati`; sammodamāna: `prp of sammodati`; avivadamāna: `prp of na vivadati`. Not in DPD: passati | 6 |
| patimokkha_word_by_word.tsv:456, 1176, 1219 | `a + passa + nta` | PA 4 `apassaṃ`, SA 12 `avacanīyaṃ`: negative written `a`; elsewhere `na` (450 `na + jānā + nta`) | `na + passa + nta` (456 grammar `masc nom sg, prp of na + passati`); `na + √vac + anīya` | 6 |
| patimokkha_word_by_word.tsv:566, 600, 623, 4771, 4788 | `afflicted, infatuated, beset` | SA 2 `otiṇṇo`, SA 3 `otiṇṇo`, SA 4 `otiṇṇo`, PC 70 `sattamo` … (5 rows): leading or trailing space in the meaning cell | strip it | 8 |
| patimokkha_word_by_word.tsv:629, 672, 677, 695, 696, 746, 3678 | `- attakāma` … meaning `’` | SA 4 `attakāma`, SA 5 `purisamatiṃ`, SA 5 `itthimatiṃ`, SA 6 `saññācikāya` … (7 rows): curly apostrophe; the other glosses have `'` | straight apostrophe | 7 |
| patimokkha_word_by_word.tsv:914, 939, 1722 | `together (in one) place` | SA 10 `samaggassa`, AN 2 `obhāsituṃ`: leading or trailing space in the literal cell | strip it | 8 |
| patimokkha_word_by_word.tsv:956, 1116, 1245, 4540, 4547, 4665, 4670 | `excl` | SA 10 `hi`, SA 11 `hi`, SA 12 `hi`, PC 68 `hi` … (7 rows): `hi` is `emph` at 171 and 1702, as DPD hi 1 | `emph` | 7 |
| patimokkha_word_by_word.tsv:1221 | `vacanīyameva āyasmā` | SA 12 `vacanīyamevāyasmā`: leading or trailing space in the variant cell | strip it | 8 |
| patimokkha_word_by_word.tsv:1530, 1551, 1640, 1671, 1707, 1757, 1888, 1889, 1954, 2223, 2243, 2249, 2594, 2595, 2780, 2984, 2987, 3782, 4031, 5467, 5590, 5636 | `paṭi +` | SA `paṭicchādeti`, SA `paṭipajjitabbaṃ`, AN 1 `paṭicchanne`, AN 1 `paṭijānamāno` … (22 rows): 74 rows and DPD have `pati` | `pati +` | 7 |
| patimokkha_word_by_word.tsv:1640, 1707, 1833, 1852, 1876, 2048, 2071, 2120, 2142, 2222, 2313, 2405, 2650, 2890, 3229, 3352, 3438, 3448, 3481, 3489, 3495, 3604, 3643, 3759, 3798, 3799, 3817, 3818, 3837, 4031, 4056, 4113, 4507, 4515, 4556, 4610, 4635, 4641, 4682, 4753, 4833, 4869, 4872, 4913, 5024, 5027, 5030, 5135, 5159, 5272, 5460, 5492, 5501, 5583, 5629, 5909, 5927, 5936, 6124, 6360, 6372, 6384, 6396, 6407, 6444, 6459, 6469, 6470, 6506, 6603, 6744, 6747 | `nt loc sg of paṭicchanna` | AN 1 `paṭicchanne`, AN 2 `paṭicchannaṃ`, NP 1 `ubbhatasmiṃ`, NP 2 `ubbhatasmiṃ` … (72 rows): `pp of …` missing; the other rows of this pos have it | add `, pp of <verb>` (verb from DPD) — paṭicchanna: `pp of paṭicchādeti`; ubbhata: `pp of ud √bhar`; upakkhaṭa: `pp of upakaroti`; appavārita: `pp of na pavāreti`; ābhata: `pp of ābharati`; saññatta: `pp of saññāpeti`; upanikkhitta: `pp of upanikkhipati`; bhūta: `pp of bhavati`; upagata: `pp of upagacchati`; ṭhita: `pp of tiṭṭhati`; asammata: `pp of na sammannati`; sammata: `pp of sammannati`; gata: `pp of gacchati`; paripācita: `pp of paripāceti`; pavārita: `pp of pavāreti`; anatiritta: `pp of na atiriccati`; bhutta: `pp of bhuñjati`; nimantita: `pp of nimanteti`; uyyutta: `pp of uyyuñjati`; desita: `pp of deseti`; vutta: `pp of vapati`; appaṭinissaṭṭha: `pp of na paṭinissajjati`; nāsita: `pp of nāseti`; uddiṭṭha: `pp of uddisati`; āgata: `pp of āgacchati`; pariyāpanna: `pp of pariyāpajjati`; āpanna: `pp of āpajjati`; jāta: `pp of jāyati`; abhisitta: `pp of abhisiñcati`; onaddha: `pp of onandhati`; paviṭṭha: `pp of pavisati`; animantita: `pp of na nimanteti`; appaṭisaṃvidita: `pp of na paṭisaṃvedeti`; kata: `pp of karoti`; oguṇṭhita: `pp of ava √guṇṭh`; anāhaṭa: `pp of na āharati`; ārūḷha: `pp of āruhati`; nisinna: `pp of nisīdati`; uppanna: `pp of uppajjati` | 6 |
| patimokkha_word_by_word.tsv:1722, 5541 | `verb` | AN 2 `obhāsituṃ`, PD 2 `apasādetuṃ`: infinitive; `inf` at 2012, 3764, 3823 and in DPD | `inf` | 7 |
| patimokkha_word_by_word.tsv:1835, 2016, 2363, 2375, 2596, 2692 | `adv, acc sg of dasāhaparama, comp` | NP 1 `dasāhaparamaṃ`, NP 7 `santaruttaraparamaṃ`, NP 10 `chakkhattuparamaṃ`, NP 16 `tiyojanaparamaṃ` … (6 rows): the `-paramaṃ` adverbs have four grammar patterns | `adv, acc sg of <stem>parama, comp`; construction `<stem> + paramaṃ`; one compound type (see the DPD type list) | 6 |
| patimokkha_word_by_word.tsv:2020 | `acc sg of santaruttaraparama` | NP 7 `santaruttaraparamaṃ`: gender missing; second analysis of 2016 with other words ("underrobe" / "inner robe") | `nt acc sg of santaruttaraparama`; the gloss words of 2016 | 5 |
| patimokkha_word_by_word.tsv:2097 | `kalyānakamyatā` | NP 8 `kalyāṇakamyataṃ`: variant in the nominative, headword accusative | `kalyānakamyataṃ` | 5 |
| patimokkha_word_by_word.tsv:2600, 3944, 5466, 5589, 5635 | `adv, instr sg of sahattha` | NP 16 `sahatthā`, PC 41 `sahatthā`, PD 1 `sahatthā`, PD 3 `sahatthā` … (5 rows): DPD `ind, adv, comp, instr sg of sahattha`; it has member rows | `adv, comp, instr sg of sahattha` | 7 |
| patimokkha_word_by_word.tsv:2960, 3652, 3687, 3926, 4173, 4312, 4379, 5234, 5285, 5751, 5759, 5969, 5979, 5989, 5999, 6015, 6023, 6031, 6039, 6049 | `alms-food` | NP 27, PC 29, PC 31, PC 40 … (20 rows): compound words hyphenated in the translation, open in the glosses (3926: also `food; except` → `food, except`) | `alms food`, `rest house`, `dark brown`, `sitting cloth`, `needle case`, `well restrained`, `battlefield`, `tooth stick`; also square brackets for supplied words (5285) | 6 |
| patimokkha_word_by_word.tsv:3101, 3105, 3109 | `kaccittha` … construction `or` | NP `kaccittha`: the grammar and meaning cells of the same rows have `(or)` | `(or)` | 5 |
| patimokkha_word_by_word.tsv:3125-3135 | `ime` … abbrev `PC` | PC `ime`, PC `kho`, PC `panāyasmanto`, PC `dvenavuti` … (11 rows): trailing space in the rule code | `PC` | 9 |
| patimokkha_word_by_word.tsv:3128, 6717 | `ninety two` | PC `dvenavuti`, AS `dvenavuti`: hyphen | `ninety-two` | 7 |
| patimokkha_word_by_word.tsv:3260 | `comp` | PC 10 `musāvāda`: the parallel members have `masc, comp` | `masc, comp` | 7 |
| patimokkha_word_by_word.tsv:3445, 3585, 4478, 4492, 4942 | `+ api` | PC 19 `appaharitepi`, PC 27 `gāmantarampi`, PC 66 `gāmantarampi`, PC 67 `gāmantarampi` … (5 rows): a sandhi row splits into its two words (3361, 3308); here the compound is split too | `appaharite + api`; `gāmantaraṃ + api`; `manasikarosi + iti` | 6 |
| patimokkha_word_by_word.tsv:3507, 3642 | `of bhikkhunī` | PC 23 `bhikkhunī`, PC 29 `bhikkhunī`: stem member; other stem members have the gender only | `fem` | 6 |
| patimokkha_word_by_word.tsv:3618 | `adj` | PC 28 `ekaṃ`: `eka` is `card` in 3579, 3660, 3661, 3677 | `card` | 6 |
| patimokkha_word_by_word.tsv:3632 | `√tar + aṇa` | PC 28 `taraṇāya`: the other action nouns have `ana` | `√tar + ana` | 5 |
| patimokkha_word_by_word.tsv:3910-3926, 3928-3932 | `dantaponasikkhāpadaṃ` | PC 40 `yo`, PC 40 `pana`, PC 40 `bhikkhu`, PC 40 `adinnaṃ` … (22 rows): text and headwords have `dantapoṇa` (DPD); dental `n` is the variant | `dantapoṇasikkhāpadaṃ`, or keep the title of the edition (owner decision) | 4 |
| patimokkha_word_by_word.tsv:4073, 4481, 4564, 4581, 4675, 4690, 5411, 5417, 5423, 5429, 5666, 5678, 5684, 5752, 5770, 5787, 5811, 5830, 5849, 5869, 5889, 6558, 6564, 6570, 6576, 6653, 6659, 6665, 6671 | `tatthāyaṃ` | PC 46, PC 67, PC 68, PC 70 … (29 rows): sandhi apostrophes missing; the same sentences elsewhere have them (182, 193, 201, 209, 968, 990, 3516, 4464) | `tatth'āyasmante`, `kacci'ttha`, `dutiyam'pi`, `tatiyam'pi`, `parisuddh'etth'āyasmanto`, `evam'etaṃ`, `evañ'ca`, `tath'eva`, `yāvatatiyañ'ce`, `icc'etaṃ`, `alañ'ca`, `tatth'āyaṃ`, `ek'addhānamaggaṃ`, `gāmantaram'pi`, `samaṇ'uddeso`, `nisīdissāmī'ti`; also in the sentence cells of their rows | 7 |
| patimokkha_word_by_word.tsv:4607 | `adj` | PC 69 `anudhammena`: `anudhamma` is a noun | `noun` | 5 |
| patimokkha_word_by_word.tsv:4740 | `api > pi` | PC 70 `pi`: the same member elsewhere is `- api`, `conj`, `(a)pi` (4722, 4734) | pali `- api`, grammar `conj`, construction `(a)pi` | 6 |
| patimokkha_word_by_word.tsv:4802, 5485 | `paripucchāmi` | PC 71 `paripucchāmi`, PD 1 `paṭidesemi`: member rows of a sandhi with `iti`, but no `- iti` row follows (compare 4841, 4842) | insert `- iti` after each | 8 |
| patimokkha_word_by_word.tsv:5094 | `yathā + santhutaṃ` | PC 81 `yathāsanthutaṃ`: inflected form in the compound construction | `yathā + santhuta` | 6 |
| patimokkha_word_by_word.tsv:5138, 5141 | `, in comp` | PC 83 `rāja`, PC 83 `ratana`: other members have the gender alone | `masc`; `nt` | 7 |
| patimokkha_word_by_word.tsv:5152-5171, 5308-5316, 5365-5370, 5372-5379, 5673-5677, 6571-6575, 6646-6652, 6660-6664, 6666-6670 | `yo pana bhikkhu ratanaṃ vā ratanasammataṃ vā aññatra ajjhārāmā vā ajjhāvasathā vā uggaṇheyya vā uggaṇhāpeyya vā, pācittiyaṃ.` | PC 84 `yo`, PC 84 `pana`, PC 84 `bhikkhu`, PC 84 `ratanaṃ` … (70 rows): leading or trailing space in the sentence cell | strip it | 8 |
| patimokkha_word_by_word.tsv:5256 | `taṃ` | PC 87 `taṃ`: the second sentence of PC 87 has no heading or translation of its own; PC 89 to 91 have both (5300, 5328, 5357) | insert the heading `taṃ atikkāmayato chedanakaṃ pācittiyaṃ.` before this row and split the translation 5260 | 6 |
| patimokkha_word_by_word.tsv:5506, 5982, 5984, 6034, 6053, 6071 | `dahl` | PD 2 `sūpaṃ`, SE 29 `samasūpakaṃ`, SE 29 `sūpakaṃ`, SE 34 `samasūpakaṃ` … (6 rows): one dish, two spellings (DPD "dhal"); 5982, 6034 also lack an article | `with the right amount of dhal`; `dhal; lentil curry` | 7 |
| patimokkha_word_by_word.tsv:5534 | `conj, comp` | PD 2 `api`: 4722, 4734 `conj` | `conj` | 7 |
| patimokkha_word_by_word.tsv:5861, 5872, 5881, 5892, 6171 | `bāhu + pacālaka` | SE 17 `bāhuppacālakaṃ`, SE 18 `bāhuppacālakaṃ`, SE 19 `sīsappacālakaṃ`, SE 20 `sīsappacālakaṃ` … (5 rows): the other adverbial accusatives end the construction with `+ aṃ` (5841, 5852, 6161) | add `+ aṃ` | 6 |
| patimokkha_word_by_word.tsv:6188 | `SE 47` | SE 47: the heading row with the sentence is missing before the rule number; every other rule has it | insert `na hatthaniddhunakaṃ bhuñjissāmī'ti sikkhā karaṇīyā.` before this row | 8 |
| patimokkha_word_by_word.tsv:6228, 6229 | `kabaḷavaggo` (variant cell empty) | SE 50 `kabaḷavaggo`, SE 50 `kabaḷa`: the variant `kavaḷa` is given for every other form of `kabaḷa` | `kavaḷavaggo`; `kavaḷa`, after checking the edition | 4 |
| patimokkha_word_by_word.tsv:6372 | `- ārūḷhassa` (variant cell empty) | SE 62 `ārūḷhassa`: 6358, 6360 and 6370 give the variant with short `u` | `āruḷhassa` | 4 |
| patimokkha_word_by_word.tsv:6531 | `SE 75` | SE 75: as SE 47 | insert `na udake agilāno uccāraṃ vā passāvaṃ vā kheḷaṃ vā karissāmī'ti sikkhā karaṇīyā.` before this row | 8 |
| patimokkha_word_by_word.tsv:6592, 6649, 6679, 6734 | `x pl` | AS `satta`: case missing; `x nom pl` at 6704, 6698 | `x nom pl of satta` | 6 |
| patimokkha_word_by_word.tsv:6610-6614, 6616-6620, 6622-6626, 6628-6630, 6632, 6633, 6635-6638, 6640-6644 | `sammukhāvinayo` … abbrev `AS` | AS `sammukhāvinayo`, AS `sammukhā`, AS `vinayo`, AS `dātabbo` … (29 rows): the seven rules are numbered in their own rows (6609 `AS 1` … 6639 `AS 7`), as SE rows are, but the analysis rows have bare `AS` | `AS 1` … `AS 7` | 5 |
| patimokkha_word_by_word.tsv:6623 | `pp of muyhati` | AS `amūḷha`: the member is negated; stem members have `of <verb>` (6418, 6430, 6602) | `pp of na muyhati` | 5 |
| patimokkha_word_by_word.tsv:6774 | `sādhu` | AS: the only sentence without a translation row | add `Good, good, good!` | 5 |

## G. Links

No open items.

## H. Data to re-verify and owner decisions

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| patimokkha_word_by_word.tsv:34-36, 213, 279, 372, 373, 751, 792, 809, 814, 844, 869, 904, 933, 987, 999, 1067, 1070, 1072, 1112, 1139, 1232, 1246, 1247, 1275, 1294, 1309, 1365, 1377, 1378, 1470, 1487, 1528, 1533, 1617, 1695, 1779, 1899, 1915, 2020, 2028, 2322, 2386, 2403, 2434, 2608, 2735, 2742, 2743, 2995, 3062, 3087, 3442, 3682, 3776, 3783, 3828, 3862, 4015, 4016, 4102, 4144, 4301, 4319, 4418, 4542, 4578, 4627, 4667, 4709, 4735, 4866, 4926, 4927, 4930, 4931, 5060, 5141, 5537, 5538, 5973, 6109, 6257, 6290, 6740, 6741 | `- patta 1` | NI `patta`, NI `kallaṃ`, NI `āyasmanto`, PA 2 `theyyasaṅkhātaṃ` … (87 rows): homonym number in the Pāḷi column of some rows only; same with `of karaṇīya 2` in the grammar cell | owner decision: drop the numbers, or number every homonym | 3 |
| patimokkha_word_by_word.tsv:40 | `paatimokkhaṃ` | NI `pātimokkhaṃ`: looks like a lost break in `pa-atimokkhaṃ` | check the Kaṅkhāvitaraṇī | 6 |
| patimokkha_word_by_word.tsv:219 | `dhārayāmi` | NI `dhārayāmi`: the variant repeats the headword; 526 and 1613 have none | check the reading (`dhāremi`?) or empty the cell | 6 |
| patimokkha_word_by_word.tsv:558 | `prep, nt abl sg of anta` | SA 1 `antā`: pos `adj`, `prep` and the gloss "inside, within" do not fit; DPD supinanta is `supin<b>assa</b> + anta`, so the member is the noun anta | pos `noun`, grammar `nt abl sg of anta` | 6 |
| patimokkha_word_by_word.tsv:1988, 1994, 2058 | `masc nom sg of cīvara` | NP 6 `cīvaro`, NP 8 `nāmaṃ`: last member of a bahubbīhi takes the gender of the host here; at 2710 and 4449 it keeps its own | one rule for all such members (owner decision) | 4 |
| patimokkha_word_by_word.tsv:2109, 2163, 2335, 2336, 2525, 2532, 2597, 2709, 2782, 2964, 2970, 3179, 3182, 3209, 3210, 4088, 4254, 5246, 5295, 5355 | `ubhinnaṃ` … grammar `x` | NP 9 `ubhinnaṃ`, NP 9 `ubho`, NP 10 `dva`, NP 10 `ti` … (20 rows): numerals as members have many labels: `x`, `x pl`, `masc fem nt pl`, `masc`, `adj`, `in comp from ti`, or nothing | one label for all numeral members (owner decision) | 4 |
| patimokkha_word_by_word.tsv:2116 | `kammadhāraya` | NP 9 `pacceka`: `pati + eka` is not a compound of two nominals, and the grammar has no `comp` | type of DPD pacceka, or empty the cell | 4 |
| patimokkha_word_by_word.tsv:2167 | `masc instr sg of eka` | NP 9 `ekena`: `ubho'va santā ekena`: "with one (robe)" would be neuter | check the commentary | 4 |
| patimokkha_word_by_word.tsv:2440 | `imp 2nd sg` | NP 10 `vinassa`: subject `sakaṃ` is 3rd person; DPD vinassa is `imp 2nd sg of vinassatu`; 2441 `aor reflex 3rd sg` with `vi + nassa + i` does not give `vinassā` | DPD / commentary: which form of vinassati with `mā` is `vinassā` | 4 |
| patimokkha_word_by_word.tsv:3515 | `bhikkhun'upassayaṃ` | PC 23: short `u` here, long `ū` in heading 3501 and the other rows; CST vin02m1 has short `u` (the variant in 3506) | decide on the edition form, then make all rows agree | 5 |
| patimokkha_word_by_word.tsv:3629 | `aññatra` (case cell empty) | PC 28 `aññatra`: `aññatra` with `tiriyaṃtaraṇāya` (tagged dat); DPD aññatra takes `+instr or +abl` | `+abl` with an irregular dative form, or `+dat` | 5 |
| patimokkha_word_by_word.tsv:4140, 4155 | `fem instr sg of senā` | PC 49 `senāya`, PC 50 `senāya`: with `vasati` the locative fits ("in the army"); there is no `saddhiṃ` | `fem loc sg of senā`, meaning `in the army`, if a commentary or DPD example agrees | 4 |
| patimokkha_word_by_word.tsv:4863 | `ājānāmi` | PC 73 `ājānāmi`: the heading has `jānāmi` | check the edition of PC 73, then align the heading or the row | 5 |
| patimokkha_word_by_word.tsv:4875, 4896, 5005, 5039, 5100, 5147, 5510, 5718, 6062, 6091, 6127, 6760 | `yo pana bhikkhu anvaḍḍhamāsaṃ pātimokkhe uddissamāne evaṃ vadeyya, idān'eva kho ahaṃ jānāmi, ayam'pi kira dhammo sutt'āgato suttapariyāpanno anvaḍḍhamāsaṃ uddesaṃ āgacchatī'ti.` | PC 73 `āgacchatīti`, PC 73 `bhiyyoti`, PC 77 `bhavissatīti`, PC 78 `sossāmīti` … (12 rows): 2367 of the top-level rows have no bold in the sentence cell. They are repeated words (column `x` above 1), but many other repeated words are bold; the rows listed here are the ones that occur once | owner decision: bold the word in every row, or document that repeated words are not bolded; bold the listed rows in any case | 5 |
| patimokkha_word_by_word.tsv:5473, 5596 | `bhikkhunā, gārayhaṃ` | PD 1, PD 3: comma after `bhikkhunā`; 5645 has none in the same sentence | check the edition | 4 |
| patimokkha_word_by_word.tsv:5982, 5992, 6034 | `kammadhāraya` | SE 29 `samasūpakaṃ`, SE 30 `samatitthikaṃ`, SE 34 `samasūpakaṃ`: DPD builds `samasūpaka` and `samatitthika` as derivatives and gives no type | owner decision: keep, or treat as derivatives | 3 |
| patimokkha_word_by_word.tsv:5983, 5993, 6138 | `- sama` (grammar cell empty) | SE 29 `sama`, SE 30 `sama`, SE 42 `sabba`: stem member without any label; others carry the gender | owner decision: label for adjective and pronoun stems | 5 |
| patimokkha_word_by_word.tsv:6546-6550 | `udakeuccārasikkhāpadaṃ` | SE 75 `pādukavaggo`, SE 75 `pādukā`, SE 75 `vaggo`, SE 75 `sattamo` … (5 rows): chapter-end rows and the closing section (6684 to 6775, source `AS`) carry the name of the last rule | owner decision: source and name for section endings | 5 |

## I. Further details on the material under review

No open items; the old rows on bold in the sentence column are now one row in H.
