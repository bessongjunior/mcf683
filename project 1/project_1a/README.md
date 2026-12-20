# Project 1A: Does this model work here?

## The problem
A small shop in Douala sells phones online. Reviews arrive in French, English, Pidgin, or a mixture. A consultant
suggests a free sentiment model to sort them. The founder wants to know if it will work before paying.

## What is asked
No model is built. The task is to test a ready-made model on 120 local reviews, give a separate score for French,
English and Pidgin/mixed text, study the errors, and answer the founder in one page.

## Steps
1. Collect 120 reviews, 40 per language group, and remove personal details.
2. Label each review as positive, neutral or negative.
3. Run the ready-made model on all reviews.
4. Report accuracy and macro F1 for each language group.
5. Group the errors into categories.
6. Write the recommendation and three failure cases.

## Files
| Path | Content |
|---|---|
| `1A_model_audit.ipynb` | Code and results |
| `data/reviews.csv` | The 120 labelled reviews |
| `results/` | Scores, errors and chart |
| `report/` | One-page report with failure cases (Word and PDF) |

## How to run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
jupyter lab 1A_model_audit.ipynb
```
The first run downloads the two models (about 1.4 GB).

## Advantages of using a ready-made model
- No training data or GPU needed, and it runs in minutes.
- Easy to test before any money is spent.

## Disadvantages
- It only knows the kind of language it was trained on.
- The default model has no neutral class.
- It can be very confident and wrong.

## Demo (10 minutes)
1. The founder's question (1 min).
2. The dataset and how it was labelled (2 min).
3. Run the notebook's scores and chart (3 min).
4. The three failure cases, typed live into the model (3 min).
5. The recommendation (1 min).
