# Project 2A: Cleaning code-switched text

## The problem
A Yaoundé agency follows comments that mix French, English and Pidgin in one sentence. Keyword tools miss them.

## What is asked
A cleaning function, three tokenisers, and unknown-word rates broken down by language mix.

## Steps
1. Collect or write about 500 comments, with no names or numbers.
2. Tag each comment by language mix.
3. Write `clean()` rule by rule.
4. Tokenise with whitespace, a French and a multilingual tokeniser.
5. Measure vocabulary size and OOV on 100 held-out comments, for each group.
6. Try rules for mixing and Pidgin, and explain the words that break worst.

## Data
`data/comments.csv` holds 500 comments written for this coursework, modelled on social media comments, 125 in each of
four groups. `language_mix` is the mix each comment was written in.

## Files
| Path | Content |
|---|---|
| `2A_cleaning_code_switched_text.ipynb` | Code and results |
| `data/comments.csv` | Dataset |
| `results/` | Tables |
| `report/` | Report with failure cases (Word and PDF) |

## How to run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
jupyter lab 2A_cleaning_code_switched_text.ipynb
```
The first run downloads the two tokenisers.

## Advantages
- Cleaning is transparent and each rule can be checked.
- Three tokenisers are compared in the same way.

## Disadvantages
- Written comments vary less than real ones.
- Each held-out group is small.

## Demo (10 minutes)
The four groups, cleaning a typed comment, the unknown-word table, the extra rules, the three failure cases.
