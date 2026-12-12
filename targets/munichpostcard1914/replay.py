"""Compare each group with the corresponding word or gap, including the edge."""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"transcription": "transcription.txt", "key": "key.json", "reading": "reading.md"}
DIVIDED = True


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


key = json.loads(read(SOURCES["key"]))
POLYPHONY = key["alternatives"]
values = key["literal"]
punct = ".,!'="


def groups():
    # Keep each word on the line where it begins. The compound across 15/16
    # has no visible hyphen. An equals sign within one group also joins it.
    out = {}
    join = False
    for line in read(SOURCES["transcription"]).splitlines():
        if "{" not in line:
            continue
        label = line.split()[0]
        words = out[label] = []
        for i, run in enumerate(re.search(r"\{([^}]+)\}", line)[1].split()):
            if not join:
                current = []
                words.append(current)
            current.extend((c, values[c]) for c in run if c not in punct)
            join = run.endswith("=") or (label == "15" and i == 6)
    assert not join and len(out) == 19
    return out


def mechanical():
    return [(f"{n}.{i}", [word]) for n, words in groups().items()
            for i, word in enumerate(words, 1)]


def reading():
    result = {}
    for n, span in re.findall(r"^> (\d\d|Margin) ⟦(.+?)⟧", read("reading.md"), re.M):
        span = re.sub(r"\[… (\d+)\]", lambda m: " ".join(["[…]"] * int(m[1])), span)
        for i, word in enumerate(span.split(), 1):
            result[f"{n}.{i}"] = word
    # The shared aligner compares letters. A whole unread word hides all
    # its signs, even when one of those signs has no value of its own.
    lengths = {label: len(word) for label, (word,) in mechanical()}
    assert result.keys() == lengths.keys()
    return {n: " ".join(["[…]"] * lengths[n]) if word == "[…]" else word
            for n, word in result.items()}


def literal(match):
    return "{" + "".join(c if c in punct + " " else values[c] or "?"
                         for c in match[1]) + "}"


if __name__ == "__main__":
    assert re.sub(r"\{([^}]+)\}", literal, read("transcription.txt")) == read("decryption.txt")
    assert [line for line in read("validation.tsv").splitlines() if not line.startswith("#")] == [
        f"{c}\t{v or '?'}" for _, (word,) in mechanical() for c, v in word]
    words = reading()
    holes = sum("[" in word for word in words.values())
    print(f"{len(words) - holes} of {len(words)} groups unmarked, {holes} holes")
    print("Symbols:", sum(len(w) for _, (w,) in mechanical()))
