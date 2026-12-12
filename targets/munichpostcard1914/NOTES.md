# Postcard to Vera Dosch, Munich, 9 June 1914 (catalogue 5475)

Status: read in part

Two passages extend Tomáš Pavuk's partial decipherment. On Saturday the writer saw the arrival of the Brunswick family. A second sentence appears to say that the writer has suffered for years from what was then called *Herzneurose*. The rest of the cipher remains unread in this submission.

Tobias Schrödel collection, [HCPortal 1080](https://crypto.hcportal.eu/dashboard/cryptograms/1080). Turn the left block of the [address side](https://api.hcportal.eu/media/3301/cpc_1914-06-09_DE_Munchen_CH_Bern__adr.jpg) a quarter turn clockwise. The margin under the photographer's imprint runs in the original orientation. The date and address are clear writing. The [portrait side](https://api.hcportal.eu/media/3300/cpc_1914-06-09_DE_Munchen_CH_Bern__pic.jpg) has no parallel message in the earlier description. The scans are linked only. Republication terms have not been verified.

## What the earlier key gives

[Tomáš Pavuk (JOPPA5), hcp-1080](https://github.com/JOPPA5/hcsolve/blob/48e850e25723f701fed87fd7fec1f8c95861aee6/ciphers/hcp-1080/NOTES.md) supplied the partial table and fragments. His [account](https://github.com/JOPPA5/hcsolve/blob/48e850e25723f701fed87fd7fec1f8c95861aee6/ciphers/hcp-1080/SOLUTION.md) credits SAMSTAG to an OpenAI GPT run on 19 October 2026, followed by a Claude Opus 5.5 reading on 30 October. The present work used this table. Pavuk already had the following words, some tentative.

| Rows | Earlier proposals in the relevant lines |
|---|---|
| 11–12 | vornehm, Samstag sahen mir, den … der Braunschweig? er |
| 13–14 | ist goldig sie halt eine … beide aber sehr symbathisch |
| 15–18 | schon seit Jahren an einer … ich mieter? … viele Bussis |

The [literal decryption](decryption.txt) uses one comparison value per shape in the [key](key.json). The [German reading](reading.md) marks second values and changes. The [translation](translation.md) leaves the same gaps. Earlier proposals outside the two passages are listed for credit only.

## The two passages

**Rows 11–12.** *Samstag sahen mir den Einzug der Braunschweig's.* The translation takes mir as dialect for wir. The new word is EINZUG. The family name was already proposed. The date and the following comparisons support it.

- `1xn x:n0*9 1xh` gives DEN EINLUG DER. The oval in the fourth place of EINLUG has the Z value suggested by `0*` in row 5 (zu) and `1+0*` in row 7 (dazu). The same shape gives L in the earlier readings wohl and Stelle.
- `6h+*25l83x:9'5` gives BRAUVSTHMEIG'S. Reading 2 as n as in nicht and nur, the stroke l as c as in ich and mich, and 3 as w as in wohl gives BRAUNSCHWEIG'S. These comparisons are retrospective. No reliable visual distinction between the two oval values emerged.
- [Die Presse, Thorn, 9 June 1914, p. 1, “Deutsches Reich”](https://kpbc.umk.pl/Content/168681/KM_01427_1914_132.pdf#page=1) reports that the Duke and Duchess of Brunswick and the hereditary prince arrived “Sonnabend vormittags im Sonderzuge in München”. That Saturday was 6 June. The report supports the event and the date. It cannot establish the writer's presence.

**Rows 15–16.** *Lei[d]e schon seit Jahren an einer Herzneurose!* The literal opening `0x:lx` gives LEITE. The writer made a t stroke. Reading it as d is an editorial change, supported by the context and the earlier d/t uncertainty. The stroke in `5l8-n` has the c value of ich. The colon represents i or j. The last four signs of row 15, `8xh0`, give HERL. With the same oval as in zu, they give HERZ. Row 16 begins `nx*h-5x`, literally NEUROSE. No change of its first sign is needed. The sentence reports a period expression, without establishing a diagnosis.

## Whole-card count

The [transcription](transcription.txt) covers 18 rows and the visible marginal line. There are 113 groups under the divisions below. Fourteen fall within the two passages. The strict count is **8 of 113**, with 105 holes. Those include the 99 groups outside the passages, the ambiguous mir, four words needing alternate values and the corrected verb. Even groups that look plausible elsewhere in the mechanical output are excluded from the numerator. The unvalued W group and the clipped edge each count once. The true extent at the edge is unknown.

Run `python targets/munichpostcard1914/replay.py` for the count and a comparison of the literal text and validation file with all 527 sign positions. The shared `python docs/_replay.py munichpostcard1914 --check` lists the wholly unvalued group separately. It checks reproduction, so it accepts a bracketed word that matches its comparison value. The German statistical test uses the entire comparison key, with 23 unvalued positions kept as gaps. It tests the substitution, not the particular editorial choices.

## AI disclosure

OpenAI GPT-6.3 Astra knew of SAMSTAG when copying the Munich card and used JOPPA5's table and fragments before proposing EINZUG and HERZNEUROSE. Anthropic Claude Opus 5.5 copied a sample separately, checked the disputed passages on the scan and checked the newspaper. OpenAI Codex checked the scan, transcribed the surviving edge and prepared the files. No human collation or separate recovery of the original key is claimed.

## Transcription doubts

- Shape labels (throughout) - read: x for saltire, * for star, + for cross, - for horizontal, : for two dots, B U O for umlauted star, cross and horizontal. Checked: image, decode, transcription. The labels 1, l, n, 2, h denote the flagged stroke, upright, lambda, broad 2 and h-like form. The 0 is an oval, 8 a double loop, 9 a descending loop and 7 a long descending form.
- T, E, W, 4 and ? (rows 2–3, 7–8, 10, 13–14, 16–18 and edge) - read: unresolved. Checked: image, decode, transcription. T and E stand for tall or fused strokes. The apparent 20 W. could be ordinary writing. Both groups remain in the denominator. The 4 is open at the top. Each ? marks an indistinct sign or fused trace.
- Breaks (rows 4–10 and 13–18) - read: spaces for slashes or gaps and = for joins. Checked: image, decode, transcription. Compared with the [initial copy](initial.txt), rows 4, 5 and 8 lose apparent spaces inside runs without a slash. The comma before +n separates groups. Row 4 has a short apostrophe after 1Ul. Runs joined by = count once, as do the two parts of the compound across 15–16.
- Oval, 2 and 3 (rows 11–12 and 15) - read: l/z, v/n and m/w. Checked: image, decode, transcription. See the comparisons above. The tall n in EINZUG gives n under either identification. The apostrophe and the final 5 belong to the family name.
- Upright and lambda (rows 15–16) - read: t in LEITE and n in NEUROSE. Checked: image, decode, transcription. The upright has no d flag. The first sign of row 16 has a foot without the top loop of the broad 2 used in the initial copy. The oval at the preceding right edge is cramped but visible.
- Margin below the imprint - read: one fragment of unknown extent. Checked: image, decode, transcription. Pavuk proposed an opening 5*03:h||0:. The scan cuts the bases of several signs. The star, second upright and final marks stay uncertain here.

## Remaining gaps

- Rows 1–10 and the words around the arrival - blocker: no-key-material. JOPPA5's partial key gives fragments, but does not distinguish the recurring 3, 7, 9, stroke and oval forms consistently. No complete key or parallel text surfaced.
- Rows 13–14 and the end of 16 through 18 - blocker: illegible. Superposed postmark, printed rule, descenders and crowded ends leave several groups inseparable. The earlier fragments do not settle the intervening text.
- Alternate values and the d in Leide - blocker: no-key-material. The sign comparisons support the readings, but no separate table or parallel copy resolves these choices.
- Lower edge - blocker: needs-physical-access. The imprint and cropped edge remove parts of the line. Another image of the original could establish its extent.

## Escalation

- [x] siblings - Catalogue and public collection records gave no second letter in this hand or glossed copy for Vera Dosch.
- [x] clear-pages - Checked the heading and address and the prior account of the portrait. None supplies a decipherment.
- [x] known-keys - Applied JOPPA5's working table throughout. The HCPortal record links no further key. Live DECODE requires a login.
- [x] print - The [prior-art search](PRIOR_ART.md) found no edition of the message. The Thorn newspaper confirms the visit.
- [x] key-rebuild - Tried alternative values from recurring words in rows 1–10. Both mir and wir remain possible. There is no consistent visual split for all pairs.
- [x] retry - Rechecked the row junctions, the postmarked lines, the edge and the two passages against the full-size scan.
