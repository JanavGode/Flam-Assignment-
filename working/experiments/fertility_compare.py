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

def compare(lines):
    per_line = []

    total_tokens = 0
    total_words = 0

    for line in lines:
        l = line.lower()

        tokens = enc.encode(l)
        words = l.split()

        per_line.append(len(tokens) / len(words))

        total_tokens += len(tokens)
        total_words += len(words)

    print("Mean of ratios :", sum(per_line) / len(per_line))
    print("Ratio of totals:", total_tokens / total_words)

for lang, path in [
    ("English", "starter_kit/corpus_sample/eng_sample.txt"),
    ("Hindi", "starter_kit/corpus_sample/hin_sample.txt"),
]:
    print(f"\n{lang}")
    compare(read(path))