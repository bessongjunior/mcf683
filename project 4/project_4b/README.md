# Project 4B: An archive nobody can search

## The problem
A community radio station has years of segments in folders and searches them by hand.

## What is asked
A topic classifier, a study of dropout, per-category scores and a verdict.

## Steps
1. Choose six topics.
2. Assemble 600 segments and label them.
3. Train the TF-IDF baseline.
4. Train a network and plot both losses.
5. Compare dropout 0.0, 0.3 and 0.6.
6. Report each category and give a verdict.

## Data
News articles from MasakhaNEWS stand in for transcripts. When a segment fits two topics, the source’s single label is kept. The labels come with the source.

## Files
| Path | Content |
|---|---|
| `4B_radio_archive_classifier.ipynb` | Code and results |
| `prepare_data.py` | Rebuilds the dataset |
| `data/` | Dataset |
| `results/` | Tables and figures |
| `report/` | Report with failure cases (Word and PDF) |

## How to run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
# the data is already in data/; run `python prepare_data.py` only if it is missing
jupyter lab 4B_radio_archive_classifier.ipynb
```

## Advantages
- Makes a large archive searchable quickly.

## Disadvantages
- Needs transcripts, and speech is messier than news.
- One label per segment hides mixed subjects.

## Demo (10 minutes)
The problem, the dropout figure, the per-category table, a typed segment, the verdict.
