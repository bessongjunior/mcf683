"""Builds data/pidgin_sentences.txt from the English / Cameroon Pidgin parallel set (CC BY 4.0).
The English side is kept line-aligned in data/english_sentences.txt for later comparison."""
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
open("data/english_sentences.txt", "w").write("\n".join(e for _, e in pairs))
