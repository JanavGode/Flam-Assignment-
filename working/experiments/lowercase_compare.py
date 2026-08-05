import tiktoken
import unicodedata

enc = tiktoken.get_encoding("gpt2")

def read(path):
    with open(path, encoding="utf-8") as f:
        return [
            unicodedata.normalize("NFC", line.strip())
            for line in f
            if line.strip()
        ]

def fertility(lines, lower):
    total_tokens = 0
    total_words = 0

    for line in lines:
        if lower:
            line = line.lower()

        total_tokens += len(enc.encode(line))
        total_words += len(line.split())

    return total_tokens / total_words

for lang, path in [
    ("English", "starter_kit/corpus_sample/eng_sample.txt"),
    ("Hindi", "starter_kit/corpus_sample/hin_sample.txt"),
]:
    lines = read(path)

    print(f"\n{lang}")
    print("Original :", fertility(lines, False))
    print("Lowercase:", fertility(lines, True))