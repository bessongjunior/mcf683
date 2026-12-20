"""Builds data/comments.csv: 500 public Camfranglais comments, identifiers masked."""
import re
import pandas as pd
from datasets import load_dataset

text = load_dataset("Cmr237/camfranglais-corpus-cpt", split="train").to_pandas().text
text = text.str.replace(r"\s+", " ", regex=True).str.strip().drop_duplicates()
text = text[text.str.split().str.len().between(4, 40)]
sample = text.sample(500, random_state=42).reset_index(drop=True)
for pattern, tag in [(r"https?://\S+|www\.\S+", "<url>"), (r"@\w+", "<user>"), (r"(?:\+?237)?[ .-]?\b6(?:[ .-]?\d){8}\b", "<phone>")]:
    sample = sample.str.replace(pattern, tag, regex=True)
pd.DataFrame({"id": range(1, 501), "text": sample, "bucket_checked": ""}).to_csv("data/comments.csv", index=False)
