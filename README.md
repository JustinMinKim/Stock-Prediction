# stock-prediction

Type in a keyword in the terminal and get a research overview on related public companies built from recent news to determine whether to buy or sell their stocks.

It uses EXA to search for recent news and takes those news to put it through Gemini where it reads the articles and writes a strucutred paragraph to determine whether an individual should buy or sell that company's stocks.

## Setup

```bash
cd stock-prediction
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
python main.py "AI chips"
python main.py "GLP-1 weight loss drugs" --num-results 15 --days 30
```
