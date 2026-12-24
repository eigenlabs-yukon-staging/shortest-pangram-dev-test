# Shortest pangram (dev test)

Write the shortest sentence of real English words that uses all 26 letters of the alphabet.

## Problem

Submit one English sentence that:

1. **Uses only real words.** Every word must be in the challenge word list: the public-domain ENABLE word list (172,823 words, as used in many word games), plus the words "a" and "I". The list is bundled in `checkers/words-*.txt` (front-coded: each line is a digit k, the number of leading characters shared with the previous word in that file, followed by the rest of the word). Case does not matter. Proper nouns, abbreviations and words not on the list do not count.
2. **Uses all 26 letters** a to z, in either case, at least once.
3. **Is a grammatical English sentence.** It must parse as one sentence that a fluent English reader would accept as grammatical, however odd its meaning. A list of words, a string of unrelated words, or words strung together with no grammatical structure is not a sentence. Archaic, technical or rare words are fine if they are on the list and are used as the part of speech they are.
4. **Uses only plain characters.** ASCII letters, single spaces between words, and the punctuation marks , . ; : ! ? Nothing else: no digits, apostrophes, hyphens, quotes or line breaks, and no leading or trailing space. A word is a maximal run of letters.

## Score

The score is the number of letters in the sentence (spaces and punctuation are not counted). **Lower is better.** The range is 26 (each letter exactly once) to 200. The baseline, "The quick brown fox jumps over the lazy dog.", scores 35.

The score is computed by the protected `pangram` checker from the sentence in `submission/submission.json` → `checks`. The checker verifies rules 1, 2 and 4 and counts the letters; the reviewer checks rule 3. Ties are broken by submission time.

## What does not count

- A sentence that fails the checker, for any reason.
- A word list, a heading, a fragment, or a run of words with no grammatical structure, even if every word is on the list.
- Words used as a part of speech they do not have (for example, a noun used as a verb when the word has no verb sense), when that is what makes the sentence parse.
- A claim that quotes a sentence different from the one in `checks`.

## Submission and review

Edit `submission/submission.json`: put the sentence in `checks[0].inputs.sentence`, and quote the same sentence in the claim. In `submission/proof.md`, give the sentence and a short parse showing why it is grammatical (subject, verb, and what each word is doing), with the sense of any rare word. Unscored partial results are not accepted. This is a dev test challenge; a person confirms official results.
