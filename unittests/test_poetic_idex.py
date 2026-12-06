import unittest
from poetic_index import build_table, poetic_score, poetic_label, rank_songs
from text_utils import load_word_list, load_songs

class TestPoeticIndex(unittest.TestCase):

    def setup(self):
        self.sensory = build_table(load_word_list("data/Lexicon/sensory_words.txt"))
        self.commono = build_table(load_word_list("data/Lexicon/common_words.txt"))

    def test_build_table(self):
        t = build_table(["velvet", "thunder"])
        self.assertTrue(t.contains("velvet"))
        self.assertTrue(t.contains("velvet"))
        self.assertFalse(t.contains("table"))
        self.assertEqual(t.size, 2)

    def test_build_table_dups(self):
        t = build_table(["rain", "rain", "rain"])
        self.assertEqual(t.size, 1) # duplicates should only be stored once

    def test_empty_song(self):
        result = poetic_score([], self.sensory, self.common)
        self.assertEqual(result["Score"], 0)

    def test_ttr_all_unique(self):
        result = poetic_score(["silver", "frost", "river"], self.sensory, self.common)
        self.assertAlmostEqual(result["TTR"], 1.0)

    def test_ttr_repetition(self):
        result = poetic_score(["dance", "dance", "dance", "night"], self.sensory, self.common)
        self.assertAlmostEqual(result["TTR"], 0.5)     # 2 unique / 4 total

    def test_sensory_detected(self):
        result = poetic_score(["velvet", "thunder"], self.sensory, self.common)
        self.assertGreater(result["Sensory"], 0)

    def test_no_sensory_words(self):
        result = poetic_score(["the", "and", "of"], self.sensory, self.common)
        self.assertEqual(result["Sensory"], 0)

    def test_common_words_not_rare(self):
        result = poetic_score(["the", "and", "of"], self.sensory, self.common)
        self.assertEqual(result["Rare"], 0)

    def test_score_in_range(self):
        tests = [
            ["the", "the", "the"],
            ["silver", "frost", "crimson", "velvet", "thunder", "ember"],
            ["dance", "all", "night", "baby", "dance", "all", "night"],
        ]
        for words in tests:
            score = poetic_score(words, self.sensory, self.common)["Score"]
            self.assertGreaterEqual(score, 0)
            self.assertLessEqual(score, 100)

    def test_poetic_beats_repetitive(self):
        poetic = ["silver", "frost", "on", "the", "crimson", "ember", "river"]
        repetitive = ["dance", "all", "night", "dance", "all", "night", "dance"]
        poetic_result = poetic_score(poetic, self.sensory, self.common)
        repetitive_result = poetic_score(repetitive, self.sensory, self.common)
        self.assertGreater(poetic_result["Score"], repetitive_result["Score"])

    def test_labels(self):
        self.assertEqual(poetic_label(75), "Poetic")
        self.assertEqual(poetic_label(60), "Poetic")             # boundary
        self.assertEqual(poetic_label(50), "Somewhat poetic")
        self.assertEqual(poetic_label(40), "Somewhat poetic")    # boundary
        self.assertEqual(poetic_label(10), "Not poetic")

    def test_rank_songs_count(self):
        ranked = rank_songs(load_songs("data/Lyrics"), self.sensory, self.common)
        self.assertEqual(len(ranked), 10)

    def test_rank_songs_sorted(self):
        ranked = rank_songs(load_songs("data/Lyrics"), self.sensory, self.common)
        for i in range(len(ranked) - 1):
            self.assertGreaterEqual(ranked[i][0], ranked[i + 1][0])

if __name__ == "__main__":
    unittest.main()