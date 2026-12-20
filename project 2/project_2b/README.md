# Project 2B: A tokeniser for Cameroonian Pidgin

## The problem
A spell-checker team needs to know how to cut Cameroonian Pidgin into units. Multilingual tokenisers never saw it.

## What is asked
Train a BPE tokeniser at three vocabulary sizes and compare fertility with one multilingual tokeniser.

## Steps
1. Choose a language.
2. Assemble at least 2,000 sentences and state the spelling convention.
3. Train BPE at 1,000, 4,000 and 8,000.
4. Measure fertility on held-out text.
5. Compare with XLM-RoBERTa.
6. Explain the gap using the grammar.

## Data
`michsethowusu/english-cameroon-pidgin_sentence-pairs_mt560`, CC BY 4.0. The sentences are also used in 5A and 6A.

## Files
| Path | Content |
|---|---|
| `2B_pidgin_tokeniser.ipynb` | Code and results |
| `prepare_data.py` | Rebuilds the dataset |
| `data/` | Dataset |
| `results/` | Tables and figures |
| `report/` | Report with failure cases (Word and PDF) |

## How to run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
# the data is already in data/; run `python prepare_data.py` only if it is missing
jupyter lab 2B_pidgin_tokeniser.ipynb
```

## Advantages
- Small, fast and fitted to the language.
- Keeps almost every word whole.

## Disadvantages
- Depends on the style of the training text.
- Spelling variants are still treated as different words.

## Demo (10 minutes)
Show the corpus and convention, the fertility table, then cut a typed sentence with both tokenisers.
