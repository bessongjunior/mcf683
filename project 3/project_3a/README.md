# Project 3A: Triage for a mobile money support desk

## The problem
An agent network in Douala and Yaoundé gets hundreds of complaints a day in French, English and Pidgin. Six people read and forward them.

## What is asked
A classifier that routes a message to one of six categories, with a baseline score kept for later weeks.

## Steps
1. Write a rule for each of the six categories.
2. Collect or write 600 complaints and remove names and numbers.
3. Split 70 / 15 / 15 with seed 42.
4. Train bag-of-words and TF-IDF with Naive Bayes and logistic regression.
5. Pick on validation and test once.
6. Read the confusion matrix and the top features.

## Data
**Data source:** written for this coursework, modelled on social media messages. 600 messages in `data/complaints.csv`.

| category | rule |
|---|---|
| failed_transfer | money did not arrive or was debited twice |
| wrong_number | sent to the wrong number |
| agent_misconduct | agent behaviour or overcharging |
| pin_access | PIN, locked account, SIM change |
| network_outage | service or network not working |
| general_enquiry | a question with no problem to fix |

## Files
| Path | Content |
|---|---|
| `3A_complaint_triage.ipynb` | Code and results |
| `data/complaints.csv` | Dataset |
| `results/` | Tables and figures |
| `report/` | Report with failure cases (Word and PDF) |

## How to run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
jupyter lab 3A_complaint_triage.ipynb
```

## Advantages
- A simple baseline that runs in seconds.
- Its features can be read and checked.

## Disadvantages
- Written data carries the writer’s habits.
- Word counts miss word order and new spellings.

## Demo (10 minutes)
The categories, the four scores, the confusion matrix, a typed complaint, the three failures.
