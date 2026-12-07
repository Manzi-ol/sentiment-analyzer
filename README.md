# Sentiment Analyzer

> Project #43 - [Manzi's 100 GitHub Projects Roadmap](https://github.com/Manzi-ol)

A dependency-free sentiment analyzer for short text. It uses a small weighted
lexicon, flips polarity after negators ("not good"), and scales scores after
intensifiers ("very good"). It reports a numeric score, a label and the words
that drove the result.

## How it works

- Each lexicon word has a weight from -3 (awful) to +3 (amazing).
- A negator within three tokens before a word flips its sign.
- An intensifier immediately before a word scales it (very = 1.5x).
- The final score is the sum of weighted hits.
- Label: `positive` when score >= 1, `negative` when score <= -1, else `neutral`.

## Use it

```bash
python sentiment_analyzer.py "I love this product"
python sentiment_analyzer.py "This is not good at all"
python sentiment_analyzer.py review.txt --json
cat review.txt | python sentiment_analyzer.py --json
```

| Flag | Meaning |
|------|---------|
| `text` | Text to analyze, or `-` for stdin |
| `-f, --file` | Read text from a file |
| `--json` | Machine-readable output |
| `--min-score` | Exit with code 1 when the score is below this value |

Example:

```json
{
  "label": "negative",
  "score": -2.0,
  "keywords": ["good"],
  "tokens": 5
}
```

## Test

```bash
python -m unittest -v
```

## Layout

| File | Purpose |
|------|---------|
| `sentiment_analyzer.py` | Lexicon, scoring and CLI |
| `test_sentiment_analyzer.py` | Unit tests |

---

Built by [Manzi](https://github.com/Manzi-ol) - Phase 3: AI-Powered.

## Install

```bash
pip install manzi-sentiment-analyzer
sentiment-analyzer --help
```

Prebuilt wheels and sdists are attached to every GitHub Release. `publish.yml` ships the package to PyPI via Trusted Publishing (no API token).
