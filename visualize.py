# Real-Time Sentiment Analysis Engine

An NLP pipeline that classifies text (product reviews, customer feedback, social media posts) as **Positive**, **Negative**, or **Neutral** — with automated CSV ingestion, real-time monitoring, and visual reporting.

## Features
- **Custom lexicon-based NLP engine** with negation handling (`"not good"` → Negative) and intensifier weighting (`"very amazing"` > `"amazing"`)
- **Automated CSV pipeline** — ingest, process, and enrich review data with zero manual steps
- **Real-time watch mode** — continuously monitors input data and re-processes on every cycle
- **4-panel visual report** — distribution donut, category breakdown, score KDE, avg score per category
- **Zero external NLP dependencies** — runs on pure Python + Pandas

## Project Structure
```
sentiment-analysis-engine/
├── data/                       # Input/output CSV files (auto-created)
├── outputs/                    # Report PNG (auto-created)
├── sentiment_analyzer.py       # Core NLP engine
├── pipeline.py                 # CSV ingestion + real-time processing
├── visualize.py                # 4-panel analytics chart
├── requirements.txt
└── README.md
```

## Quick Start
```bash
pip install -r requirements.txt

# Single run
python pipeline.py

# Generate visual report
python visualize.py

# Real-time watch mode (processes every 5s for 3 cycles)
python pipeline.py --watch --interval 5 --cycles 3
```

## How It Works
1. `sentiment_analyzer.py` — Preprocesses text (lowercase, strip URLs/punctuation), tokenizes, then scores using a weighted lexicon with negation and intensifier context windows
2. `pipeline.py` — Reads `data/reviews_input.csv`, enriches each row with label/score/confidence/timestamp, writes to `data/reviews_output.csv` and `data/sentiment_report.csv`
3. `visualize.py` — Reads the output CSV and generates a professional 4-panel analytics chart

## Tech Stack
Python · Pandas · Matplotlib · Seaborn
