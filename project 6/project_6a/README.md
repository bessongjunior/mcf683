# Project 6A: A keyboard that knows your language

## The problem
Typing a Cameroonian language on a phone is slow because predictive text does not know it.

## What is asked
A character language model with a working completion demonstration.

## Steps
1. Build a corpus of at least 100,000 characters.
2. Decide how special characters are handled.
3. Train a two-layer LSTM.
4. Sample after 1, 5 and 20 epochs and report perplexity.
5. Show the top three completions for 20 words.
6. Judge each list as useful, plausible but wrong, or nonsense.
7. Compare with English.

## Data
The Pidgin and English sentences of 2B (CC BY 4.0). Record the judgement in `results/completions_to_judge.csv`.

## Files
| Path | Content |
|---|---|
| `6A_pidgin_keyboard.ipynb` | Code and results |
| `prepare_data.py` | Rebuilds the dataset |
| `data/` | Dataset |
| `results/` | Tables and figures |
| `report/` | Report with failure cases (Word and PDF) |

## How to run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python prepare_data.py
jupyter lab 6A_pidgin_keyboard.ipynb
```
Training takes a few minutes on a laptop CPU.

## Advantages
- Small enough for a phone.
- Handles parts of words, not only whole words.

## Disadvantages
- Can suggest words that do not exist.
- Learns religious writing, not everyday messages.

## Demo (10 minutes)
The three samples, the perplexity table, then type a few letters and show the suggestions.
