import re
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

def whitespace_words(text):
    return text.split()

def regex_words(text):
    # Unicode-aware word matching
    return re.findall(r"\w+", text, flags=re.UNICODE)

def compare(lines):
    total_tokens = 0
    whitespace_count = 0
    regex_count = 0

    for line in lines:
        tokens = enc.encode(line)

        total_tokens += len(tokens)
        whitespace_count += len(whitespace_words(line))
        regex_count += len(regex_words(line))

    print(f"Whitespace fertility : {total_tokens / whitespace_count:.6f}")
    print(f"Regex fertility      : {total_tokens / regex_count:.6f}")
    print(f"Whitespace words     : {whitespace_count}")
    print(f"Regex words          : {regex_count}")

for lang, path in [
    ("English", "starter_kit/corpus_sample/eng_sample.txt"),
    ("Hindi", "starter_kit/corpus_sample/hin_sample.txt"),
]:
    print(f"\n===== {lang} =====")
    compare(read(path))