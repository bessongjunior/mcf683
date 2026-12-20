# Project 4A: Routing a farmer’s question

## The problem
Farmers send SMS questions to an extension service. One coordinator forwards each one and falls days behind.

## What is asked
A router with five categories: a neural network compared with a simpler baseline.

## Steps
1. Define five categories.
2. Collect 500 short questions.
3. Record the TF-IDF and logistic regression score.
4. Train a network with 128 hidden units for 20 epochs.
5. Plot both losses and try four learning rates.
6. Test once and decide.

## Data
Real Kisan Call Centre queries (India), used because no local SMS set is available.

## Files
| Path | Content |
|---|---|
| `4A_farmer_question_routing.ipynb` | Code and results |
| `prepare_data.py` | Rebuilds the dataset |
| `data/` | Dataset |
| `results/` | Tables and figures |
| `report/` | Report with failure cases (Word and PDF) |

## How to run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
# the data is already in data/; run `python prepare_data.py` only if it is missing
jupyter lab 4A_farmer_question_routing.ipynb
```

## Advantages
- Instant routing in the busy season.
- The baseline is small and easy to retrain.

## Disadvantages
- Trained on foreign, mostly English questions.
- Unseen words and mixed topics confuse it.

## Demo (10 minutes)
Show the categories, the loss curves, the two-row table, then route a typed question.
