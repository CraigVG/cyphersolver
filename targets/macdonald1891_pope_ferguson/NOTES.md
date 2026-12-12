# Joseph Pope to Donald Ferguson, 6 February 1891

**Read in part under a proposed key.** With Slater offset −970, Pope appears to relay Howlan’s preference for Jenkins over the Speaker. Seven of nine cipher words are unbracketed (0.778). The two doubtful words count as holes. The offset itself has no second witness, so the short-text floor is not used.

## Document

Library and Archives Canada, Sir John A. Macdonald fonds (MG 26 A), letterbook press copy, [e008466361](https://central.bac-lac.gc.ca/.item/?app=fonandcol&op=img&id=e008466361).

The [Dictionary of Canadian Biography](https://www.biographi.ca/en/bio/6566) identifies Patrick Blake as the Speaker and says he ran with Ferguson in Queens in 1891. The telegram gives Jenkins’s surname alone.

## Method

Matthew Brown identified Slater’s codebook in this correspondence. His April 1891 Pope–Ferguson entries give +880 and +875. Neither supplies a rule for 6 February. The election context identifies a possible Speaker but gives no evidence of Howlan’s preference. The two phrases “Jenkins much more strong candidate than Speaker Assembly” and “Fearing weather” remain conjectural.

The proposed offset −970 ranks first among 25,000 offsets under the frequency score for seven legible groups. In 24 of 499 random samples at least one offset scored as well. The ranking depends on the scoring rule. It cannot establish the key.

Run `python3 sweep.py` here with NumPy and compare the output with [sweep_out.txt](sweep_out.txt). The folder supplies the two columns used from the [1888 Slater OCR](https://archive.org/details/telegraphiccodet00slatuoft) in `slater_index.tsv` and the first 20,000 rows of [Peter Norvig’s word counts](https://norvig.com/ngrams/count_1w.txt) in `count_1w_top20000.tsv`. Later ranks have zero weight. The script lists the corrections from the printed pages.

## Transcription doubts

- bigness and sensuality - read: Candidate and Speaker; checked: image, decode, transcription; Both readers preferred these spellings over the earlier highness and season[?]ity.
- madder - read: madder? → [?more]; checked: image, decode, transcription; Both readers favour madder. The crowded letters at the right edge are faint.
- Encamp - read: Encamp? → [?Fearing]; checked: image, decode, transcription; Both readers favour Encamp but the joined strokes are uncertain. The next word Weather is provisionally clear text. Running Weather through the key instead would give Belfast.

## Remaining gaps

- [?more] and [?Fearing] - blocker: illegible; The ink of the code words madder and Encamp cannot be settled from the press copy.
- The offset −970 - blocker: no-key-material; No other February 1891 Pope–Ferguson telegram at this offset or contemporary key slip was located.

## Escalation

- [x] siblings: Compared Brown’s Ferguson offsets, Pope’s published correspondence and the biography of Patrick Blake. The clear phrase ‘I agree with him’ lies between the eighth and ninth code words.
- [x] clear-pages: compared the clear and cipher lines on the press copy. No gloss or received form was available.
- [x] known-keys: checked the published correspondence offsets against the Slater rows.
- [x] print: searched the published materials listed in PRIOR_ART.md.
- [x] key-rebuild: compared the numbered words with the printed 1888 page images.
- [x] retry: compared full-page and enlarged readings of the uncertain groups.

## Credit and AI disclosure

Robert Slater supplied the printed vocabulary. Brown established the use of Slater’s book in this correspondence. His sheet lists other Ferguson offsets. The manuscript reading and the proposed −970 for this telegram are the contribution. Prabal Gupta’s Undeciphered.ca documents Brown’s work and related telegrams. OpenAI GPT-6.3 Astra made the initial transcriptions, offset searches and readings. Claude Opus 5.5 collated the press copies and printed codebook rows and tested the offsets. OpenAI GPT-6.2 Sol re-read the disputed Tupper and Van Horne groups and all nine Pope groups, then checked sources and packaged the readings. The second reader had six proposed spellings in view. Craig Vander Galien directed the work. The image checks were performed by the named models.
