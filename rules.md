# Shortest pangram (dev test)

Write the shortest sentence of real English words that uses all 26 letters of the alphabet.

## Problem

Submit one English sentence that:

1. **Uses only real words.** Every word must be in the challenge word list: the public-domain ENABLE word list (172,823 words, as used in many word games), plus the words "a" and "I". The list is bundled in `checkers/words-*.txt` (front-coded: each line is a digit k, the number of leading characters shared with the previous word in that file, followed by the rest of the word). Case does not matter. Proper nouns, abbreviations and words not on the list do not count.
2. **Uses all 26 letters** a to z, in either case, at least once.
3. **Is a valid English sentence.** The reviewer must be satisfied of all of the following, and rejects the submission if any is in doubt:
   - **Complete and grammatical.** It is one complete sentence with a subject and a finite verb (or a well-formed imperative), in an order standard English allows. Every word fills a grammatical role, and the reviewer can parse the whole sentence without assuming missing words.
   - **Real senses.** Every word is used in a sense, and as a part of speech, that a standard English dictionary gives for it. Archaic or rare words are fine when used in their attested sense.
   - **Makes sense.** Grammar alone is not enough. The sentence must make sense: it describes a situation, event, instruction or statement that an ordinary fluent English reader would understand on first reading and find coherent and plausible, even if whimsical. Grammatical nonsense ("Colorless green ideas sleep furiously") fails, as does a sentence whose meaning only emerges from a strained reading of rare senses. The proof must paraphrase it in ordinary English, and the paraphrase must follow naturally from the words as written.
   - **No noun piles.** At most two nouns in a row may modify a following noun ("river bank glyphs" is the limit; "cwm fjord bank glyphs" is too many). Words used only as filler or as a list do not count as a sentence.
4. **Uses only plain characters.** ASCII letters, single spaces between words, and the punctuation marks , . ; : ! ? Nothing else: no digits, apostrophes, hyphens, quotes or line breaks, and no leading or trailing space. A word is a maximal run of letters.

## Score

The score is the number of letters in the sentence (spaces and punctuation are not counted). **Lower is better.** The range is 26 (each letter exactly once) to 200. The baseline, "The quick brown fox jumps over the lazy dog.", scores 35.

The score is computed by the protected `pangram` checker from the sentence in `submission/submission.json` → `checks`. The checker verifies rules 1, 2 and 4 and counts the letters; the reviewer checks rule 3 strictly and rejects a sentence that a careful, fluent English reader would not accept as a natural sentence. Ties are broken by submission time.

## What does not count

- A sentence that fails the checker, for any reason.
- A word list, a heading, a fragment, or a run of words with no grammatical structure, even if every word is on the list.
- Words used as a part of speech they do not have (for example, a noun used as a verb when the word has no verb sense), when that is what makes the sentence parse.
- A claim that quotes a sentence different from the one in `checks`.

## Submission and review

Edit `submission/submission.json`: put the sentence in `checks[0].inputs.sentence`, and quote the same sentence in the claim. In `submission/proof.md`, give the sentence, a parse (subject, finite verb, and the role of every word), the dictionary sense of every rare word, and a paraphrase in ordinary English. Unscored partial results are not accepted. This is a dev test challenge; a person confirms official results.
