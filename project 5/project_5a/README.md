# Project 5A: Word vectors for Cameroonian Pidgin

## The problem
Pidgin is spoken by millions but has no ready word vectors, which any search tool or classifier needs.

## What is asked
Word2Vec and FastText vectors with an honest test of what they learned.

## Steps
1. Assemble at least 5,000 sentences.
2. Normalise spelling with a mapping table.
3. Train Word2Vec and FastText.
4. Test 30 similar and 30 unrelated pairs.
5. Judge the neighbour lists of 15 words.
6. Plot 300 words with t-SNE.
7. Compare with English GloVe.

## Data
The Pidgin sentences of 2B (CC BY 4.0). Record the judgement in `results/neighbours_to_judge.csv`.

## Files
| Path | Content |
|---|---|
| `5A_pidgin_word_vectors.ipynb` | Code and results |
| `prepare_data.py` | Rebuilds the dataset |
| `data/` | Dataset |
| `results/` | Tables and figures |
| `report/` | Report with failure cases (Word and PDF) |

## How to run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python prepare_data.py
jupyter lab 5A_pidgin_word_vectors.ipynb
```

## Advantages
- First usable vectors for local tools.
- FastText covers new spellings.

## Disadvantages
- Learns only the style of its source.
- One vector per word, whatever the context.

## Demo (10 minutes)
Spelling table, pair scores, neighbours typed live, the map, the GloVe comparison.
