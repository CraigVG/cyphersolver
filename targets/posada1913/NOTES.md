# José Posada on retaking Torreón, Mexico [1913]

**Read in part.** Nine of fourteen surviving cipher words are firm. Posada urges an advance to retake Torreón at all costs. He doubts one man’s ability to lead troops to victory and wants whoever takes command to have freedom of action. He closes by promising to send an easier cipher by mail. The names remain uncertain.

## Document

The [Centro de Estudios de Historia de México, Fundación Carlos Slim](https://www.cehm.org.mx/Buscador/FichaBasica/137847?Tipo=A) holds DLXXIII.1.30.5-49 in *Manuscritos del General Guillermo Rubio Navarrete*. Two handwritten telegram forms survive, [sheet (2)](http://visor.cehm.org.mx/assets/docx/fondos/jzd/DLXXIII/1/30/5-49/DLXXIII.1.30.5-49.0001.jpg) and [sheet (3)](http://visor.cehm.org.mx/assets/docx/fondos/jzd/DLXXIII/1/30/5-49/DLXXIII.1.30.5-49.0002.jpg). They bear José Posada’s signature at the end but no date, place or addressee. CEHM supplies [1913] and describes the telegram as incomplete. The public viewer carries no apparent reuse licence. CEHM reserves all rights. Only links are provided.

The [Mexico survey](../../research/latam_mexico/README.md) put this correspondence in catalogue 1468. Brice Dudout’s [rubio1913](../rubio1913/NOTES.md) distinguishes this unread item from the three messages he read with Clave 109. It has its own key, as does the separate [División del Bravo correspondence](../tellez1913/NOTES.md) studied by Andrew Beling.

The [transcription](transcription.txt) follows the handwritten lines, omitting the printed form. Hyphen spacing is normalized. A question mark follows a doubtful pair. The [decryption](decryption.tsv) gives the literal output for each line fragment, with sheet and line numbers. In the [Spanish reading](reading.txt) and [English translation](translation.txt), ⟦ ⟧ encloses cipher passages. Word breaks, punctuation, capitalization and accents in them are editorial. Braces mark a probable word. Square brackets mark a fragment, uncertainty, a supply or a deletion.

## Key and evidence

**Key recovered from ciphertext-only.** A search by simulated annealing on all nine runs suggested a homophonic substitution with four shifted alphabets. For each pair, take 00 as 100, subtract one and divide by 26. The quotient selects a shift from (15, 11, 3, 21). Subtract it from the remainder modulo 26, starting with 0 = a. The bands start with 01 = l, 27 = p, 53 = x and 79 = f. The last ends at 00 = a. The [key](key.tsv) marks every value I for inferred. Only 44 signs occur, and the remaining rows are predictions.

[Recovery](recover.py) scores all 456,976 settings under Cyphersolver’s *es-modern* four-gram model. It scores within runs only. The same setting wins uniquely on all 90 groups, on runs 2, 3, 5 and 6 alone (34 groups, no personal names), and on the 34 groups of sheet (3) alone. It still wins with the place name omitted from the opening or the blot masked on sheet (3). The word *confidencial* straddles the sheets, with *con* at the foot of (2). These are retrospective checks on a single telegram. No second message on this setting or prospectively frozen test is known.

The general [validation](validation.tsv) scores all 90 primary readings in sequence, omitting the intervening clear words. It returns **underdetermined**. An unrestricted reassignment of the 44 signs can score better, even on shuffled data. [Keeping the eight breaks](validation-runs.tsv) leaves only 63 four-letter windows, below the test minimum. A separate check refits all four shifts to each of 199 permutations of the groups, keeping the nine run lengths and preserving sign frequencies. None reaches the observed maximum (seed 20261213). This comparison is conditional on the four-band model. It cannot resolve a disputed digit or supply a name.

## Transcription doubts

- 31? (sheet 2, line 5, R4.1) - read: 31, possibly 21. Checked against image, decode and repeat transcriptions. An ink loop meets the margin. The waist suggests 3, giving t instead of f.
- 40 (sheet 2, line 9, R7.1) - read: 40. Checked against image, decode and repeat transcriptions. A raised ó follows an inked-out deletion. It stands above and to the left of the 4. The pair agrees with the start of *confidencial*.
- 30? (sheet 2, line 9, R7.3) - read: 30, possibly 20. Checked against image, decode and repeat transcriptions. The lower curl makes the 3 uncertain. The alternative gives e instead of s.
- 41 (sheet 2, line 10, R7.6) - read: 41. Checked against image, decode and repeat transcriptions. The upright matches 41 on sheet 3, line 3. Compare the looped 49 at the end of the following line. A provisional transcription changed 41 to 49. The original solver input and both later transcriptions agree on 41. The key gives *Casso Dópez*. Only the reading proposes *Casso [L]ópez*.
- 25? (sheet 3, line 4, R9.3) - read: 25, possibly 45. Checked against image, decode and repeat transcriptions. The first figure is blotted. The alternatives give j and h. The syntax favors j.

## Remaining gaps

- R1, *…llez* - blocker: too-short. Sheet (1) is missing. Its extent is unknown. The visible ending counts as one hole and no name is supplied.
- R4, *[T?]rucy* - blocker: illegible. The first digit remains doubtful.
- R7, *{Casso}* - blocker: illegible. The third pair is uncertain.
- R7, *Dópez* - blocker: no-key-material. The editorial *[L]ópez* has no parallel copy or contemporary table to establish the intended initial.
- R9, *de[j?]ársele* - blocker: illegible. The blot leaves the first digit unresolved.

## Escalation

- [x] siblings: The descriptions of the other items in DLXXIII.1.30 include Casso López in [1.30.10-49](https://www.cehm.org.mx/Buscador/FichaBasica/137853?Tipo=A) and [1.30.29-49](https://www.cehm.org.mx/Buscador/FichaBasica/137872?Tipo=A). Neither repeats this text. The same shifts did not yield Spanish on the other two-figure item, 1.30.27-49.
- [x] clear-pages: Neither surviving sheet carries a gloss. The adjacent files surveyed in DLXXIII.1 and DLXXIII.2 yielded no clear duplicate or missing opening. The pencil gloss on 1.30.17-49 belongs to a different syllabary. See [Beling’s table](../tellez1913/candidate15.tsv), where 38 gives t.
- [x] known-keys: The [grid in 1.28.8-23](https://www.cehm.org.mx/Buscador/FichaBasica/137798?Tipo=A) lacks the zero coordinate needed by 00. The [Zacatecas table](https://www.cehm.org.mx/Buscador/FichaBasica/137828?Tipo=A) gives 38 = z and 41 = ar. [Dudout’s Clave 109](../rubio1913/key.tsv) gives 40 = bu and 41 = ca. None explains the two sheets.
- [x] print: The [search log](PRIOR_ART.md) records the searches and inaccessible volumes. Prior solution remains unknown.
- [x] key-rebuild: Exhaustive rotation searches reproduce the same table without any guessed names.
- [x] retry: Two internal retranscriptions agree on all 90 primary pairs. The marked readings remain uncertain after review at full resolution.

## Reproduction and credit

Run from the repository root with the Spanish four-gram model available.

```sh
python targets/posada1913/recover.py
python targets/posada1913/replay.py
python docs/_replay.py posada1913 --check
python docs/_validate.py posada1913
python docs/_validate.py posada1913 --pairs targets/posada1913/validation-runs.tsv
```

The replay compares letters. It finds one marked change and no silent changes. The word count excludes clear prose and gives no credit to any of the five entries under Remaining gaps. The firm words are *recuperar Torreón*, *costa*, *capaz*, *victoria*, *confidencial* and *libertad de acción*.

**AI disclosure.** Craig Vander Galien directed the work. Google Gemini found the reading and reconstructed the key. OpenAI Codex reviewed the images, key and reading and prepared the edition. Gemini also repeated the transcription and search. All model reviews were internal. The Spanish model uses Cyphersolver’s Project Gutenberg corpus.
