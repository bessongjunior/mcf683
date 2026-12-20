"""Builds data/segments.csv: 600 short segments from MasakhaNEWS (English and French), six topics."""
import pandas as pd
from huggingface_hub import hf_hub_download

parts = []
for lang in ["eng", "fra"]:
    for split in ["train", "dev", "test"]:
        path = hf_hub_download("masakhane/masakhanews", f"data/{lang}/{split}.tsv", repo_type="dataset")
        parts.append(pd.read_csv(path, sep="\t").assign(language=lang))
df = pd.concat(parts).dropna(subset=["headline", "text"]).drop_duplicates(subset="headline")
df["text"] = (df.headline + ". " + df.text).str.split().str[:60].str.join(" ")    # a segment, not a whole article
TOPICS = ["business", "entertainment", "health", "politics", "sports", "technology"]
out = pd.concat(df[df.category == t].sample(min(100, (df.category == t).sum()), random_state=42) for t in TOPICS)
out.sample(frac=1, random_state=42)[["text", "category", "language"]].to_csv("data/segments.csv", index=False)
