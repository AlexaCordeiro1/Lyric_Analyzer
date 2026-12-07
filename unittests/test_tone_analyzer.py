import unittest
from tone_analyzer import load_tone_lexicon, analyze_tone, describe_tone
from text_utils import load_songs

class TestToneAnalyzer(unittest.TestCase):

    def setUp(self):
        self.tones = load_tone_lexicon("data/Lexicon/tone_lexicon.csv")

    def test_lexicon_loaded(self):
        self.assertGreater(self.tones.size, 100)

    def test_lexicon_entry_format(self):
        entry = self.tones.lookup("tears")
        self.assertEqual(entry[0], "Melancholic")
        self.assertAlmostEqual(entry[1], -0.7)     # valence is a number, not text
        self.assertAlmostEqual(entry[2], -0.5)     # energy is a number, not text

    def test_lexicon_skips_header_and_comments(self):
        self.assertEqual(self.tones.lookup("word"), -1)    # header line not load
        self.assertEqual(self.tones.lookup("table"), -1)   # word not in the list

    def test_empty_song(self):
        result = analyze_tone([], self.tones)
        self.assertEqual(result["Dominant"], "Neutral")
        self.assertEqual(result["Found"], 0)

    def test_no_tone_words(self):
        result = analyze_tone(["the", "table", "chair"], self.tones)
        self.assertEqual(result["Dominant"], "Neutral")
        self.assertEqual(result["Valence"], 0)
        self.assertEqual(result["Energy"], 0)

    def test_single_word(self):
        result = analyze_tone(["tears"], self.tones)
        self.assertAlmostEqual(result["Valence"], -0.7)
        self.assertAlmostEqual(result["Energy"], -0.5)
        self.assertEqual(result["Dominant"], "Melancholic")
        self.assertEqual(result["Found"], 1)

    def test_non_tone_words_ignored(self):
        result = analyze_tone(["the", "tears", "chair"], self.tones)
        self.assertEqual(result["Found"], 1)                # only "tears" counts
        self.assertAlmostEqual(result["Valence"], -0.7)

    def test_average_of_mixed_words(self):
        # tears (-0.7) + tears (-0.7) + dance (+0.8) = -0.6, divided by 3 = -0.2
        result = analyze_tone(["tears", "tears", "dance"], self.tones)
        self.assertAlmostEqual(result["Valence"], -0.2)
        self.assertEqual(result["Found"], 3)

    def test_dominant_is_most_common(self):
        result = analyze_tone(["tears", "tears", "dance"], self.tones)
        self.assertEqual(result["Dominant"], "Melancholic")   # 2 vs 1

    def test_positive_song(self):
        result = analyze_tone(["dance", "happy", "smile"], self.tones)
        self.assertGreater(result["Valence"], 0)
        self.assertEqual(result["Dominant"], "Upbeat")

    def test_values_in_range(self):
        for song in load_songs("data/Lyrics"):
            result = analyze_tone(song["words"], self.tones)
            self.assertGreaterEqual(result["Valence"], -1)
            self.assertLessEqual(result["Valence"], 1)
            self.assertGreaterEqual(result["Energy"], -1)
            self.assertLessEqual(result["Energy"], 1)
    
    def test_describe_positive_intense(self):
        self.assertEqual(describe_tone({"Valence": 0.5, "Energy": 0.5}), "positive, intense")

    def test_describe_negative_calm(self):
        self.assertEqual(describe_tone({"Valence": -0.5, "Energy": -0.5}), "negative, calm")

    def test_describe_neutral(self):
        self.assertEqual(describe_tone({"Valence": 0, "Energy": 0}), "mixed, steady")

    def test_describe_boundary(self):
        # exactly 0.15 is NOT above 0.15, so it stays "mixed" / "steady"
        self.assertEqual(describe_tone({"Valence": 0.15, "Energy": -0.15}), "mixed, steady")

if __name__ == "__main__":
    unittest.main()