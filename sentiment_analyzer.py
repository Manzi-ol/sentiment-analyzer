#!/usr/bin/env python3
"""Lexicon-based sentiment analysis with negation handling.

Project #43 - Manzi's 100 GitHub Projects Roadmap
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

LEXICON = {
    "amazing": 3.0, "awesome": 3.0, "excellent": 3.0, "fantastic": 3.0,
    "love": 3.0, "perfect": 3.0, "brilliant": 3.0, "outstanding": 3.0,
    "great": 2.5, "wonderful": 2.5, "delightful": 2.5, "superb": 2.5,
    "good": 2.0, "happy": 2.0, "nice": 2.0, "enjoy": 2.0, "helpful": 2.0,
    "recommend": 2.0, "beautiful": 2.0, "friendly": 2.0, "smooth": 1.5,
    "fine": 1.0, "okay": 1.0, "ok": 1.0, "decent": 1.0, "useful": 1.5,
    "interesting": 1.5, "clear": 1.0, "fast": 1.0, "works": 1.0,
    "bad": -2.0, "terrible": -3.0, "awful": -3.0, "horrible": -3.0,
    "hate": -3.0, "worst": -3.0, "disgusting": -3.0, "useless": -2.5,
    "poor": -2.0, "boring": -2.0, "slow": -1.5, "broken": -2.5,
    "annoying": -2.0, "confusing": -1.5, "disappointing": -2.5,
    "disappointed": -2.5, "angry": -2.0, "sad": -2.0, "ugly": -2.0,
    "expensive": -1.0, "cheap": -1.0, "difficult": -1.0, "hard": -1.0,
    "problem": -1.5, "bug": -1.5, "bugs": -1.5, "crash": -2.5,
    "crashes": -2.5, "fail": -2.0, "failed": -2.0, "waste": -2.0,
    "mediocre": -1.0, "weak": -1.0, "wrong": -1.5, "messy": -1.5,
    "clean": 1.0, "polite": 1.5, "kind": 2.0, "generous": 2.0,
    "fun": 2.0, "exciting": 2.0, "impressive": 2.5, "solid": 1.5,
    "reliable": 2.0, "responsive": 1.5, "intuitive": 2.0,
}

NEGATORS = {
    "not", "no", "never", "none", "nobody", "nothing", "neither", "nor",
    "cannot", "can't", "don't", "doesn't", "didn't", "isn't", "wasn't",
    "aren't", "weren't", "won't", "wouldn't", "shouldn't", "couldn't",
    "hardly", "barely", "without",
}

INTENSIFIERS = {
    "very": 1.5, "really": 1.5, "extremely": 2.0, "incredibly": 2.0,
    "so": 1.3, "quite": 1.2, "totally": 1.5, "absolutely": 1.8,
    "slightly": 0.5, "somewhat": 0.6, "kind": 0.8, "fairly": 0.8,
}

TOKEN_RE = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")


def tokenize(text: str) -> list[str]:
    return [match.group(0).lower() for match in TOKEN_RE.finditer(text)]


def analyze(text: str) -> dict:
    """Score text and explain which words contributed."""
    tokens = tokenize(text)
    score = 0.0
    keywords: list[str] = []

    for index, token in enumerate(tokens):
        weight = LEXICON.get(token)
        if weight is None:
            continue

        window = tokens[max(0, index - 3):index]
        if any(word in NEGATORS for word in window):
            weight = -weight

        if index > 0 and tokens[index - 1] in INTENSIFIERS:
            weight *= INTENSIFIERS[tokens[index - 1]]

        score += weight
        keywords.append(token)

    score = round(score, 2)
    if score >= 1:
        label = "positive"
    elif score <= -1:
        label = "negative"
    else:
        label = "neutral"

    return {
        "label": label,
        "score": score,
        "keywords": keywords,
        "tokens": len(tokens),
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Analyze the sentiment of text.")
    parser.add_argument("text", nargs="?", default="-", help="Text to analyze, or - for stdin")
    parser.add_argument("-f", "--file", help="Read text from a file")
    parser.add_argument("--json", action="store_true", help="Print JSON")
    parser.add_argument("--min-score", type=float, help="Exit 1 if the score is below this")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.file:
        text = Path(args.file).read_text(encoding="utf-8-sig")
    elif args.text == "-":
        text = sys.stdin.read()
    else:
        text = args.text

    result = analyze(text)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"label: {result['label']}")
        print(f"score: {result['score']}")
        print("keywords: " + (", ".join(result["keywords"]) or "none"))

    if args.min_score is not None and result["score"] < args.min_score:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())