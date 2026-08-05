import re
import unicodedata
import tiktoken
from transformers import AutoTokenizer

# -----------------------
# Tokenizers
# -----------------------

gpt2 = tiktoken.get_encoding("gpt2")
xlmr = AutoTokenizer.from_pretrained("xlm-roberta-base")

# -----------------------
# Word counters
# -----------------------

regex = re.compile(r"\w+", flags=re.UNICODE)

def whitespace_words(text):
    return len(text.split())

def unicode_words(text):
    return len(re.findall(r"\w+", text, flags=re.UNICODE))

# -----------------------
# Fertility
# -----------------------

def fertility(path, tokenizer, word_fn):
    total_tokens = 0
    total_words = 0

    with open(path, encoding="utf-8") as f:
        for line in f:
            line = unicodedata.normalize("NFC", line.strip())
            if not line:
                continue

            if tokenizer == "gpt2":
                tokens = len(gpt2.encode(line))
            else:
                tokens = len(xlmr.encode(line, add_special_tokens=False))

            words = word_fn(line)

            total_tokens += tokens
            total_words += words

    return total_tokens / total_words


languages = {
    "English": "working/datasets/flores/eng.txt",
    "Hindi": "working/datasets/flores/hin.txt",
    "Kannada": "working/datasets/flores/kan.txt",
    "Tamil": "working/datasets/flores/tam.txt",
}

print()
print("=" * 82)
print(f"{'Language':<10} {'GPT2 WS':>10} {'GPT2 UNI':>10} {'XLMR WS':>10} {'XLMR UNI':>10}")
print("=" * 82)

for lang, path in languages.items():
    g_ws = fertility(path, "gpt2", whitespace_words)
    g_uni = fertility(path, "gpt2", unicode_words)

    x_ws = fertility(path, "xlmr", whitespace_words)
    x_uni = fertility(path, "xlmr", unicode_words)

    print(f"{lang:<10} {g_ws:10.2f} {g_uni:10.2f} {x_ws:10.2f} {x_uni:10.2f}")

    sample = open(
    "working/datasets/flores/hin.txt",
    encoding="utf-8"
).read().splitlines()[0]

print("\nSample:")
print(sample)

print("Whitespace:", whitespace_words(sample))
print("Unicode:", unicode_words(sample))
print("GPT2:", len(gpt2.encode(sample)))
print("XLM-R:", len(xlmr.encode(sample, add_special_tokens=False)))