# Project 5B: What the newspapers taught the model

## The problem
A media monitoring organisation wants search built on embeddings of the national press and needs to know their biases.

## What is asked
Embeddings from at least 10,000 Cameroonian sentences, three measured axes, a GloVe comparison and a two-page finding.

## Steps
1. Assemble and document the corpus.
2. Train Word2Vec.
3. Choose three association axes and word lists.
4. Measure cosine similarity for every word.
5. Run analogies in both directions.
6. Compare with GloVe.
7. Write the finding.

## Data
Leipzig Corpora Collection `fra-cm_web_2015_100K` (CC BY). The site list is in `data/sources.txt`.

## Files
| Path | Content |
|---|---|
| `5B_news_embedding_bias_audit.ipynb` | Code and results |
| `prepare_data.py` | Rebuilds the dataset |
| `data/` | Dataset |
| `results/` | Tables and figures |
| `report/` | Report with failure cases (Word and PDF) |

## How to run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python prepare_data.py
jupyter lab 5B_news_embedding_bias_audit.ipynb
```

## Advantages
- Numbers can be checked and repeated.
- Shows risks before the tool is built.

## Disadvantages
- Small word lists.
- Cannot tell prejudice from reporting without a person reading the sentences.

## Demo (10 minutes)
The question, the three tables, one sentence example each, the recommendation.
