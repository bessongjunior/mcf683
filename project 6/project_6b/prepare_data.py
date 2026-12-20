"""Builds data/tweets.csv from AfriSenti (Nigerian Pidgin, positive and negative only), original splits."""
import pandas as pd

URL = "https://raw.githubusercontent.com/afrisenti-semeval/afrisent-semeval-2023/main/SubtaskA/{0}/pcm_{0}.tsv"
parts = [pd.read_csv(URL.format(s), sep="\t").assign(split=s) for s in ["train", "dev", "test"]]
df = pd.concat(parts)
df = df[df.label.isin(["positive", "negative"])]
df[["tweet", "label", "split"]].to_csv("data/tweets.csv", index=False)

# Pidgin sentences for the word vectors (same source as Projects 2B and 5A)
import re
from datasets import load_dataset

def tidy(s):
    s = re.sub(r"\s+([.,;:!?])", r"\1", s.replace(" - ", "-"))   # "join - am ." -> "join-am."
    return " ".join(s.replace("“", '"').replace("”", '"').replace("’", "'").split())

pairs, seen = [], set()
for row in load_dataset("michsethowusu/english-cameroon-pidgin_sentence-pairs_mt560", split="train"):
    wes = tidy(row["wes"])
    if len(wes.split()) >= 3 and wes not in seen:
        seen.add(wes)
        pairs.append((wes, tidy(row["eng"])))
open("data/pidgin_sentences.txt", "w").write("\n".join(w for w, _ in pairs))
