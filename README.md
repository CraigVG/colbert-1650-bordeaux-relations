# Colbert to Le Tellier: two relations from before Bordeaux, September 1650

**Read in part: 181 of 204 cipher words (88.7%).** Candidate partial readings of the two cipher-bearing dispatches. The key is Satoshi Tomokiyo's previously published **Le Tellier–Colbert Cipher 1**; the contribution here is these partial readings, not the discovery of that cipher.

| Relation | BnF Clairambault 460 | Strict count | Status |
|---|---|---:|---|
| 8/9 September 1650, camp in the faubourg Saint-Seurin | pp. 95–101 | 99/113 (87.6%) | read in part |
| 12 September 1650, Bourg | pp. 133–141 | 82/91 (90.1%) | read in part |

The relations describe the discord between Cardinal Mazarin and the Grand Master of Artillery, Marshal de La Meilleraye, during the siege of Bordeaux, including disputes over funding, command and supplies. The letters are attributed to Jean-Baptiste Colbert writing to Michel Le Tellier; attribution is not independently proven by the decipherment alone.

**Zenodo DOI:** [10.5281/zenodo.24999569](https://doi.org/10.5281/zenodo.24999569) (all versions; v1.0.0 is [10.5281/zenodo.24999570](https://doi.org/10.5281/zenodo.24999570)).

## Manuscripts and texts

Bibliothèque nationale de France, Clairambault 460, [Gallica facsimile](https://gallica.bnf.fr/ark:/12148/btv1b90007103); views f53–f56 and f72–f76. Cipher on pp. 95–98 and 100, and 136–140, respectively. All cipher passages are included with clear-text context; unrelated unciphered pages are not transcribed.

| Date | Transcription and decode | Reading and English translation | Review |
|---|---|---|---|
| 8/9 September | [transcription](0809sept/transcription.txt), [decryption](0809sept/decryption.txt) | [French](0809sept/reading_fr.md), [English](0809sept/translation_en.md) | [words](0809sept/words.tsv), [doubts](0809sept/TRANSCRIPTION_DOUBTS.md) |
| 12 September | [transcription](12sept/transcription.txt), [decryption](12sept/decryption.txt) | [French](12sept/reading_fr.md), [English](12sept/translation_en.md) | [words](12sept/words.tsv), [doubts](12sept/TRANSCRIPTION_DOUBTS.md) |

## Method and remaining gaps

Credit to Satoshi Tomokiyo's [published key](https://cryptiana.web.fc2.com/code/louisxiv_LeTellier1.png). The [machine-readable r3 table](key.json) records our sign labels, aligned evidence and uncertainties, with [comparison to Tomokiyo](tomokiyo_comparison.tsv), [supporting glosses](key_evidence.tsv) and [image review](key_review.csv). The original independent reconstruction and a second-model blind transcription were compared; 670 of 721 signs agreed. The November contemporary interlinear decipherment in BnF fr. 6885, ff. 6r–8v ([Gallica](https://gallica.bnf.fr/ark:/12148/btv1b9060481s)), supports S.E. (His Eminence), Roy, et, 97 = re, 98 = ri and other values. Six September-specific sign shapes are supported by repeated words in the September manuscripts, not by November glosses.

Four otherwise plausible words (*tiré*, *maistre*, *Belliere*, *l'arrester*) depend on 96 = re, whereas the November Amboise glosses have 96 = ra (*aura*, *estimera*). All four are disputed and excluded. Also excluded are 53 = fi in *deffioit* (a row prediction without independent gloss support), the whole-word repair *ce* to *se*, unhooked 11 in *l'artillerie*, and other doubtful/hidden signs. The conservative recount is 82/91 plus 99/113, not the permissive 187/204. The word ledger marks every excluded word; uncertain clear text is excluded from the cipher count. A clear contemporary copy or a September key sheet could resolve remaining questions.

## Prior work

We searched Cyphersolver entries and issues, Cryptiana, DECODE, and digitized print editions (including Clément, Chéruel, Cosnac and Boscheron des Portes). No prior reading of these exact passages was located. George Lasry's clair460alpha, clair460bar, clair460num and bouillon1650 are distinct documents or cipher systems. As-yet unexamined copy material in fr. 6884 may contain contemporary decipherments. Neither priority nor authorship is externally confirmed.

## Reproduce the edition

Python 3.10+ (standard library): run `python3 code/replay.py`. The script applies the key to preserved cipher-run transcriptions with one documented sign relabel (p. 139 l. 19, ?g to gs), checks complete group coverage against editorial word divisions and verifies literal output and conservative word count. It excludes the disputed values and predicted/repair words described above. No archive access is needed. This is not a new held-out test or independent verification of word divisions; no pre-result registry (#1023) timestamp is claimed.

See [sources and rights](SOURCES_AND_RIGHTS.md).

## AI disclosure

Anthropic Claude made the initial transcription, reading and key comparison and drafted translations. Google Gemini independently transcribed the passages and searched print editions. OpenAI Codex checked the key evidence against images, ruled on disputed values, recounted words and prepared the edition. No human specialist has verified each word. Craig Vander Galien directs the research and takes responsibility for the edition.
