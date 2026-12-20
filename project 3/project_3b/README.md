# Project 3B: Spotting a scam job advert

## The problem
Fake job adverts in WhatsApp and Facebook groups take registration fees from young graduates. An NGO in Bamenda wants them flagged before sharing.

## What is asked
A scam / genuine classifier, a precision and recall table, a chosen threshold and advice on its use.

## Steps
1. Collect adverts and write the labelling rule.
2. Build TF-IDF with logistic regression.
3. Tune for precision on the scam class.
4. Choose a threshold and count genuine adverts flagged.
5. Check the top features for bias.
6. Write the recommendation.

## Data
Public EMSCAD set, used in place of local adverts. It is not Cameroonian.

## Files
| Path | Content |
|---|---|
| `3B_scam_job_adverts.ipynb` | Code and results |
| `prepare_data.py` | Rebuilds the dataset |
| `data/` | Dataset |
| `results/` | Tables and figures |
| `report/` | Report with failure cases (Word and PDF) |

## How to run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python prepare_data.py
jupyter lab 3B_scam_job_adverts.ipynb
```

## Advantages
- Fast screening of many adverts.
- Flags can be explained by the words that caused them.

## Disadvantages
- Trained on foreign adverts.
- Misses carefully written scams.
- A wrong flag can harm an honest employer.

## Demo (10 minutes)
The problem, the threshold table, one advert scored live, the three failures, the advice.
