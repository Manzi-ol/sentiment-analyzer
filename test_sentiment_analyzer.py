import unittest

from sentiment_analyzer import analyze, main, tokenize


class TokenTests(unittest.TestCase):
    def test_tokenize_keeps_contractions(self):
        self.assertEqual(tokenize("I don't like it"), ["i", "don't", "like", "it"])


class SentimentTests(unittest.TestCase):
    def test_positive(self):
        result = analyze("I love this product, it is amazing and helpful")
        self.assertEqual(result["label"], "positive")
        self.assertGreater(result["score"], 0)
        self.assertIn("love", result["keywords"])
        self.assertIn("amazing", result["keywords"])

    def test_negative(self):
        result = analyze("This is terrible and boring, a complete waste")
        self.assertEqual(result["label"], "negative")
        self.assertLess(result["score"], 0)
        self.assertIn("terrible", result["keywords"])

    def test_neutral(self):
        result = analyze("The book is on the table near the window")
        self.assertEqual(result["label"], "neutral")
        self.assertEqual(result["score"], 0)
        self.assertEqual(result["keywords"], [])

    def test_negation_flips_positive(self):
        result = analyze("This is not good")
        self.assertEqual(result["label"], "negative")
        self.assertLess(result["score"], 0)

    def test_negation_flips_negative(self):
        result = analyze("The service was not bad at all")
        self.assertEqual(result["label"], "positive")
        self.assertGreater(result["score"], 0)

    def test_negation_window_is_limited(self):
        result = analyze("I did not sleep well but the food was good")
        self.assertEqual(result["label"], "positive")

    def test_intensifier_scales(self):
        plain = analyze("good")
        strong = analyze("very good")
        self.assertGreater(strong["score"], plain["score"])

    def test_slightly_reduces(self):
        plain = analyze("bad")
        mild = analyze("slightly bad")
        self.assertGreater(mild["score"], plain["score"])

    def test_repeated_words_accumulate(self):
        once = analyze("good")
        twice = analyze("good good")
        self.assertGreater(twice["score"], once["score"])


class CliTests(unittest.TestCase):
    def test_min_score_exit_code(self):
        self.assertEqual(main(["terrible", "--min-score", "-1"]), 1)
        self.assertEqual(main(["amazing", "--min-score", "0"]), 0)


if __name__ == "__main__":
    unittest.main()