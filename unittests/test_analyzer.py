import unittest
from text_utils import clean_words, split_lines, load_word_list, load_songs

class TestTextUtils(unittest.TestCase):
    def test_load_word_list_sensory(self):
        sensory = load_word_list("data/Lexicon/sensory_words.txt")
        self.assertGreater(len(sensory), 250)
        for word in sensory:
            self.assertFalse(word.startswith("#"))
            self.assertNotEqual(word, "")

    def test_clean_words_basic(self):
        self.assertEqual(clean_words("Hello, World! Don't stop"), ["hello", "world", "dont", "stop"])

    def test_clean_words_curly_apostrophe(self):
        self.assertEqual(clean_words("I'm here"), ["im", "here"])

    def test_clean_words_numbers_removed(self):
        self.assertEqual(clean_words("route 66 north"), ["route", "north"])

    def test_clean_words_empty(self):
        self.assertEqual(clean_words(""), [])

    def test_split_lines_skips_blanks(self):
        self.assertEqual(split_lines("first line\n\n    \nsecond line"), [])

    def test_split_lines_skips_blanks(self):
        self.assertEqual(split_lines("first line\n\n   \nsecond line"),
                         ["first line", "second line"])

    def test_split_lines_strips_spaces(self):
        self.assertEqual(split_lines("   padded line   "), ["padded line"])           

    def test_load_word_list_common(self):
        common = load_word_list("data/Lexicon/common_words.txt")
        self.assertEqual(len(common), 3000)
        self.assertIn("the", common)

    def test_load_songs_count(self):
        songs = load_songs("data/Lyrics")
        self.assertEqual(len(songs), 10)

    def test_load_songs_fields(self):
        songs = load_songs("data/Lyrics")
        for song in songs:
            self.assertIn("title", song)
            self.assertIn("album", song)
            self.assertIn("words", song)
            self.assertGreater(len(song["words"]), 0)

    def test_load_songs_two_albums(self):
        songs = load_songs("data/Lyrics")
        albums = set()
        for song in songs:
            albums.add(song["album"])
        self.assertEqual(len(albums), 2)


if __name__ == "__main__":
    unittest.main()