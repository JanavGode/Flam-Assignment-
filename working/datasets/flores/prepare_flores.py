import os
import unicodedata

RAW = "working/datasets/flores/raw"
OUT = "working/datasets/flores"

FILES = {
    "eng_Latn.dev": "eng.txt",
    "hin_Deva.dev": "hin.txt",
    "kan_Knda.dev": "kan.txt",
    "tam_Taml.dev": "tam.txt",
}

NUM_SENTENCES = 500

os.makedirs(OUT, exist_ok=True)

for src, dst in FILES.items():
    src_path = os.path.join(RAW, src)
    dst_path = os.path.join(OUT, dst)

    with open(src_path, encoding="utf-8") as f:
        lines = [
            unicodedata.normalize("NFC", line.strip())
            for line in f
            if line.strip()
        ]

    lines = lines[:NUM_SENTENCES]

    with open(dst_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"{dst}: {len(lines)} sentences")

print("\nDone.")