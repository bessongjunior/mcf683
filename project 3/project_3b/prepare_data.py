"""Builds data/adverts.csv from the public EMSCAD job advert set (17,880 adverts, 866 fraudulent)."""
import pandas as pd
from datasets import load_dataset

df = load_dataset("victor/real-or-fake-fake-jobposting-prediction", split="train").to_pandas().fillna("")
parts = ["title", "company_profile", "description", "requirements", "benefits"]
out = df[parts].copy()
out["scam"] = df.fraudulent.astype(int)
out["country"] = df.location.str[:2].where(df.location.str[:2].isin(["US", "GB"]), "other")
out = out.drop_duplicates(subset=["title", "description"])
for c in parts:
    out[c] = out[c].str.replace(r"#(URL|EMAIL|PHONE)_\w+#", r"<\1>", regex=True).str.replace(r"\s+", " ", regex=True)
out.to_csv("data/adverts.csv.gz", index=False)
