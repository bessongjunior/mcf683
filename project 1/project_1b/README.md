# Project 1B: The pipeline nobody has built yet

## The problem
A faculty admissions office receives several thousand emails and WhatsApp messages each season, in French and English.
Three staff read them one by one, although most repeat a few questions. The Dean asks whether this can be automated.

## What is asked
A design and a feasibility judgement, with no model: interview one person who does the work, study 30 messages, map the
four pipeline stages, name the hardest stage and give a verdict.

## Steps
1. Choose the service and interview one person who handles the messages (about 20 minutes).
2. Collect or reconstruct 30 messages.
3. Map the stages: collect, clean and split, represent, model and act.
4. Choose the hardest stage and explain why.
5. Decide: build, do not build, or build a narrower version.

No interview was carried out for this class work. These are the questions it would use.

## Interview questions
- What arrives, by which channel and in which languages?
- How many messages arrive in a season, and when is the peak?
- What do you do with each one, and how long does it take?
- Which questions come back most often?
- Which answers change from year to year?
- What happens if a wrong answer is given?

## Data
**Data source:** written for this coursework, modelled on social media messages.

## Files
| Path | Content |
|---|---|
| `1B_pipeline_design.ipynb` | Message counts, routing and pipeline diagram |
| `data/messages.csv` | 30 messages |
| `results/` | Routing table and figures |
| `report/` | One-page design with failure cases (Word and PDF) |

## How to run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
jupyter lab 1B_pipeline_design.ipynb
```

## Advantages of the narrower system
- Quick answers to the most repeated questions, at any hour.
- Staff keep the cases that need judgement.
- Cheap to build and easy to check.

## Disadvantages
- The answer sheet must be updated every season.
- Mixed-language and multi-question messages are easy to misread.
- Personal questions still need a person.

## Demo (10 minutes)
The Dean's question, the message examples, the pipeline diagram, the three difficult messages, the verdict.
