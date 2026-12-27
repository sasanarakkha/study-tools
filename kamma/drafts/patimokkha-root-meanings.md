# Root meanings that differ from DPD (findings for a later thread)

Measured 2026-12-24 with `verify_roots.py` in thread #27. Reports only; nothing was corrected.

- This waits for #31, which edits the same TSV (`data/patimokkha_word_by_word.tsv`).
- The rule is in `kamma/edits/common.md` → Root meanings.
- `r > m` (under `√kar`) and `aya` (under `√dis`) are not root meanings but false alarms.
- Run it again before editing: `uv run python kamma/edits/scripts/verify_roots.py --folder docs/6-pali-class/<name> --report temp/<name>_roots.tsv`

## Pātimokkha: 649 findings

### A2-wording (616 findings, 76 distinct)

| root | current | DPD | status | count |
| --- | --- | --- | --- | --- |
| √sikkh | train | learn, train | DIFF | 84 |
| √dhar | hold | hold, carry, endure | DIFF | 77 |
| √vac | speak | say, speak | DIFF | 43 |
| √vad | speak | say, speak | DIFF | 38 |
| √bhuj | eat, enjoy | use, eat, enjoy | DIFF | 37 |
| √pucch | ask | ask, question | DIFF | 32 |
| √gilā | be sick, tired | be sick, be tired | DIFF | 29 |
| √ādā | take, steal | take, seize | DIFF | 19 |
| √bhaj | divide | divide, distribute | DIFF | 17 |
| √bhū | be | be, become | DIFF | 12 |
| √nī | lead | lead, carry | DIFF | 12 |
| √rūp | produce | form, produce | DIFF | 12 |
| √bhās | shine, speak | speak | DIFF | 11 |
| √chid | cut, steal | cut, divide | DIFF | 9 |
| √cit | think | think, intend | DIFF | 9 |
| √car | walk, behave | move, walk | DIFF | 8 |
| √dhar | hold, carry | hold, carry, endure | DIFF | 7 |
| √bhid | break | break, split | DIFF | 6 |
| √dus | be angry, corrupt | be angry, be corrupt | DIFF | 6 |
| √rāj | rule | rule, shine | DIFF | 6 |
| √sis | remain | remain, distinguish | DIFF | 6 |
| √yam | control | control, strive, end | DIFF | 6 |
| √bhar | carry | carry, support | DIFF | 5 |
| √muh | be deluded, confused | be deluded, be confused | DIFF | 5 |
| √rah | leave | leave, desert | DIFF | 5 |
| √ric | be empty | empty | DIFF | 5 |
| √ruc | shine, approve | shine, like | DIFF | 5 |
| √an | breathe | breathe, blow | DIFF | 4 |
| √car | walk, behave | act, behave | DIFF | 4 |
| √chand | desire | desire, please | DIFF | 4 |
| √dhar | hold | wear, hold, carry | DIFF | 4 |
| √pūr | fill | fill, fulfil | DIFF | 4 |
| √thūl | be fat, coarse | be fat, be coarse | DIFF | 4 |
| √bandh | tie | bind, tie | DIFF | 3 |
| √dhov | wash, rinse | wash, sharpen | DIFF | 3 |
| √kath | speak | speak, narrate | DIFF | 3 |
| √mud | be soft, happy | be soft, be happy | DIFF | 3 |
| √ram | delight | delight, please | DIFF | 3 |
| √sam | be calm, tired | be calm, be tired | DIFF | 3 |
| √saṅk | doubt | doubt, suspect | DIFF | 3 |
| √su | go, flow | flow | DIFF | 3 |
| √var | cover | cover, dress, restrain | DIFF | 3 |
| √vas | wear | wear, dress | DIFF | 3 |
| √vid | know, sense | know, sense, feel | DIFF | 3 |
| √as | throw | throw, hurl | DIFF | 2 |
| √bal | be strong | be strong, live | DIFF | 2 |
| √dā | be pure, clean | be pure, be clean | DIFF | 2 |
| √dā | tie | tie, bind | DIFF | 2 |
| √gaṇ | calculate | calculate, group | DIFF | 2 |
| √han | beat, kill | strike, kill | DIFF | 2 |
| √his | hurt | hurt, harm | DIFF | 2 |
| √jhā | think | think, meditate | DIFF | 2 |
| √kaḍḍh | drag | drag, plough | DIFF | 2 |
| √kham | endure | tolerate, endure | DIFF | 2 |
| √khī | destroy, exhaust | exhaust, destroy | DIFF | 2 |
| √kuṭ | be crooked, bent | be crooked, be bent | DIFF | 2 |
| √lap | chat | speak, chat | DIFF | 2 |
| √likh | scratch | scratch, write | DIFF | 2 |
| √mokkh | be free | be freed | DIFF | 2 |
| √rabh | be violent | be aroused, be violent | DIFF | 2 |
| √arah | be worthy | deserve, be worthy | DIFF | 1 |
| √budh | wake up | know, wake up | DIFF | 1 |
| √bādh | press | press, oppress | DIFF | 1 |
| √dvar | obstruct | obstruct, prohibit | DIFF | 1 |
| √dā | to cut | cut, break apart | DIFF | 1 |
| √manth | shake, crush | churn, crush | DIFF | 1 |
| √muc | free | release, free | DIFF | 1 |
| √mun | think | think, know | DIFF | 1 |
| √nadh | wrap, twist around, envelop | wrap, twist | DIFF | 1 |
| √pac | mature | cook, mature, ripen | DIFF | 1 |
| √sak | be able, powerful | be able, be powerful | DIFF | 1 |
| √suc | be pure | be pure, be bright | DIFF | 1 |
| √sur | shine | shine, be supreme | DIFF | 1 |
| √tan | stretch | stretch, extend | DIFF | 1 |
| √vā | blow | blow, emit odour | DIFF | 1 |
| √yam | control, strive | control, strive, end | DIFF | 1 |

### B-other-sense (15 findings, 6 distinct)

| root | current | DPD | status | count |
| --- | --- | --- | --- | --- |
| √vaj | proceed | go on | DIFF | 5 |
| √kuṭ | bend | be crooked, be bent | DIFF | 3 |
| √cil | cloth | clothe | DIFF | 2 |
| √phaṇ | extract | skim | DIFF | 2 |
| √sās | teach | order, instruct | DIFF | 2 |
| √añc | distinguish | bend | DIFF | 1 |

### C-picked-by-gloss-or-group (8 findings, 5 distinct)

| root | current | DPD | status | count |
| --- | --- | --- | --- | --- |
| √dus | be angry, corrupt | be angry, be corrupt | DIFF | 2 |
| √pat | command | command, control | DIFF | 2 |
| √rabh | be violent | be aroused, be violent | DIFF | 2 |
| √bhuj | eat, enjoy | use, eat, enjoy | DIFF | 1 |
| √dā | tie | tie, bind | DIFF | 1 |

### E-ambiguous (10 findings, 3 distinct)

| root | current | DPD | status | count |
| --- | --- | --- | --- | --- |
| √car | walk, behave |  | AMBIGUOUS | 6 |
| √bhās | shine, speak |  | AMBIGUOUS | 3 |
| √dhar | hold, carry |  | AMBIGUOUS | 1 |

## Suttas: 13 findings

### A2-wording (10 findings, 7 distinct)

| root | current | DPD | status | count |
| --- | --- | --- | --- | --- |
| √jāgar | be awake, watchful | be awake, be watchful | DIFF | 3 |
| √sam | be calm, tired | be calm, be tired | DIFF | 2 |
| √an | breath, blow | breathe, blow | DIFF | 1 |
| √mad | be mad, intoxicated | be mad, be intoxicated | DIFF | 1 |
| √mud | be soft, happy | be soft, be happy | DIFF | 1 |
| √raj | desire, attach | desire | DIFF | 1 |
| √thī | be dense, compact | stiffen, be compact | DIFF | 1 |

### B-other-sense (1 findings, 1 distinct)

| root | current | DPD | status | count |
| --- | --- | --- | --- | --- |
| √kar | r > m | do, make | DIFF | 1 |

### F-no-root (2 findings, 2 distinct)

| root | current | DPD | status | count |
| --- | --- | --- | --- | --- |
| √khi×1 | live, abide peacefully |  | NO-ROOT | 1 |
| √uj×1 | be straight |  | NO-ROOT | 1 |

## SBS per analysis: 2 findings

### B-other-sense (2 findings, 1 distinct)

| root | current | DPD | status | count |
| --- | --- | --- | --- | --- |
| √dis | aya | point out, explain | DIFF | 2 |
