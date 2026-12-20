# Project 2A: Cleaning code-switched text

## The problem
A Yaoundé agency follows comments that mix French, English and Pidgin in one sentence. Keyword tools miss them.

## What is asked
A cleaning function, three tokenisers, and unknown-word rates broken down by language mix.

## Steps
1. Collect about 500 comments and mask identifiers.
2. Tag each comment by language mix.
3. Write clean() rule by rule.
4. Tokenise with whitespace, a French and a multilingual tokeniser.
5. Measure vocabulary and OOV on 100 held-out comments.
6. Explain the words that break worst.

## Data
Public comments from the Hugging Face dataset `Cmr237/camfranglais-corpus-cpt`. It states no licence, so use it for coursework only and do not republish it. The handbook asks for hand tags: check `bucket` and write corrections in `bucket_checked`.

## Files
| Path | Content |
|---|---|
| `2A_cleaning_code_switched_text.ipynb` | Code and results |
| `prepare_data.py` | Rebuilds the dataset |
| `data/` | Dataset |
| `results/` | Tables and figures |
| `report/` | Report with failure cases (Word and PDF) |

## How to run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
# the data is already in data/; run `python prepare_data.py` only if it is missing
jupyter lab 2A_cleaning_code_switched_text.ipynb
```

## Advantages
- Cleaning is transparent and easy to adjust.
- Subword tokenisers never meet an unknown word.

## Disadvantages
- Word lists cannot tag every comment correctly.
- Local slang is still split into meaningless pieces.

## Demo (10 minutes)
Show the language counts, clean a comment live, the OOV table, then the three failure cases.
