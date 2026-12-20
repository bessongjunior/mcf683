# Project 6B: The word that flips the meaning

## The problem
A word-counting classifier marks satisfied customers as angry when they use negation.

## What is asked
An LSTM that reads word order, and a hard test set that shows whether it helps.

## Steps
1. Reuse the earlier dataset and splits.
2. Write 60 sentences that need word order, half positive.
3. Train a bidirectional LSTM with the Week 5 vectors.
4. Check padding and masking.
5. Compare both models on the test set and on the hard set.

## Data
AfriSenti Nigerian Pidgin (`afrisenti-semeval/afrisent-semeval-2023`, check its terms before sharing). It replaces the Project 3A data, which has no sentiment labels.

## Files
| Path | Content |
|---|---|
| `6B_negation_aware_sentiment.ipynb` | Code and results |
| `prepare_data.py` | Rebuilds the dataset |
| `data/` | Dataset |
| `results/` | Tables and figures |
| `report/` | Report with failure cases (Word and PDF) |

## How to run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python prepare_data.py
jupyter lab 6B_negation_aware_sentiment.ipynb
```

## Advantages
- Sees the order of words.
- The hard set shows weaknesses that the normal test hides.

## Disadvantages
- Needs many examples of each pattern.
- Scored lower than the simple baseline here.

## Demo (10 minutes)
The problem, both scores, two hard sentences typed live, the next step.
