"""Organizer-owned pangram checker: word list membership, all 26 letters, letter count."""
import json
import re
import sys
from pathlib import Path

ROOT = Path("/snapshot/files/checkers")
ALLOWED = re.compile(r"[A-Za-z ,.;:!?]+")


def load_words():
    # Each file is front-coded: a line is one digit k (shared prefix with the
    # previous word in the same file) followed by the rest of the word.
    words = set()
    for i in range(1, 5):
        prev = ""
        for line in (ROOT / f"words-{i}.txt").read_text(encoding="utf-8").splitlines():
            word = prev[: int(line[0])] + line[1:]
            words.add(word)
            prev = word
    return words


def main():
    sentence = json.load(sys.stdin)["sentence"]
    words = re.findall(r"[A-Za-z]+", sentence)
    letters = sum(c.isascii() and c.isalpha() for c in sentence)
    present = {c.lower() for c in sentence if c.isascii() and c.isalpha()}
    missing = "".join(c for c in "abcdefghijklmnopqrstuvwxyz" if c not in present)
    problems = []
    if not ALLOWED.fullmatch(sentence) or "  " in sentence or sentence != sentence.strip():
        problems.append("only ASCII letters, single spaces and , . ; : ! ? are allowed, with no leading or trailing space")
    known = load_words()
    unknown = sorted({w for w in words if w.lower() not in known})
    if unknown:
        problems.append("not in the word list: " + ", ".join(unknown)[:400])
    if missing:
        problems.append("missing letters: " + missing)
    if letters > 200:
        problems.append("more than 200 letters")
    print(json.dumps({
        "passed": not problems,
        "letters": min(max(letters, 26), 200) if not problems else 200,
        "word_count": min(len(words), 400),
        "missing_letters": missing,
        "problems": "; ".join(problems)[:1000],
    }))


main()
