"""Builds data/questions.csv: 500 real farmer queries from India's Kisan Call Centre, used in place of local SMS."""
import pandas as pd
from datasets import load_dataset

df = load_dataset("Omegaindebt/Kisan_Call_Centre_Transcripts", split="train",
                  columns=["QueryType", "QueryText", "Crop"]).to_pandas()
df = df[df.Crop.str.contains("Maize|Cocoa|Cassava|Banana|Tapioca", case=False, na=False)]
ROUTE = {"Plant Protection": "pest_disease", "Weed Management": "pest_disease",
         "Varieties": "planting_seed", "Seeds": "planting_seed", "Seeds and Planting Material": "planting_seed",
         "Sowing Time and Weather": "planting_seed", "Cultural Practices": "planting_seed",
         "Nutrient Management": "soil_fertiliser", "Fertilizer Use and Availability": "soil_fertiliser",
         "Market Information": "market_price", "Weather": "other", "Government Schemes": "other"}
df["category"] = df.QueryType.map(ROUTE)
df["text"] = df.QueryText.str.replace(r"\b\d{7,}\b", "<number>", regex=True).str.split().str.join(" ")
df = df.dropna(subset=["category"])
df = df[~df.text.str.lower().duplicated() & df.text.str.split().str.len().between(2, 25)]
SIZE = {"pest_disease": 130, "planting_seed": 90, "soil_fertiliser": 90, "market_price": 60, "other": 130}
out = pd.concat(df[df.category == c].sample(n, random_state=42) for c, n in SIZE.items())
out.sample(frac=1, random_state=42).assign(crop=lambda d: d.Crop.str.extract(r"(?i)(maize|banana|cassava|tapioca|cocoa)")[0].str.lower().replace("tapioca", "cassava"))[["text", "category", "crop"]].to_csv("data/questions.csv", index=False)
