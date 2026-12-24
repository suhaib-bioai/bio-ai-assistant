# Bio-AI Assistant (v1.0)

My personal Voice + CLI AI & Bio-AI Assistant built in Python (Year 1, Month 1).

## Features
- Dual Mode: Voice mode (python main.py) and silent keyboard mode (python main.py --text)
- Daily Commands: Live time/date, Namaz schedule, study plan, YouTube/Google
- **Study Scorecard (skills/scorecard.py):** Log study hours, 7-day rolling total, and study streak saved to study_log.json
- **NSEB Bio Quiz (skills/bio_quiz.py):** Adaptive flashcards (DeckManager) that prioritize weak topics + CSV export (bio_scores.csv)
- **DNA Toolkit (skills/dna_tools.py):** GC%, reverse complement, and 64-codon translation (gc, complement, translate)

## Run & Test
`powershell
python main.py --text
python -m pytest tests