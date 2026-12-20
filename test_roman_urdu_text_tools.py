import unittest

from roman_urdu_text_tools import clean_text, count_chars, count_words, slugify


class TestSlugify(unittest.TestCase):
    def test_basic_slug(self):
        self.assertEqual(slugify("Meri Kahani, Part 2!"), "meri-kahani-part-2")

    def test_extra_spaces_and_punctuation(self):
        self.assertEqual(slugify("  Yeh   ek test hai... "), "yeh-ek-test-hai")

    def test_apostrophe_removed(self):
        self.assertEqual(slugify("Dil's Kahani"), "dils-kahani")


class TestCleanText(unittest.TestCase):
    def test_collapses_spaces(self):
        self.assertEqual(clean_text("yeh   ek  test hai"), "yeh ek test hai")

    def test_punctuation_spacing(self):
        self.assertEqual(clean_text("theek hai , shukriya ?"), "theek hai, shukriya?")


class TestCounts(unittest.TestCase):
    def test_count_words(self):
        self.assertEqual(count_words("yeh ek test hai"), 4)
        self.assertEqual(count_words("   "), 0)

    def test_count_chars(self):
        self.assertEqual(
            count_chars("ab cd"), {"with_spaces": 5, "without_spaces": 4}
        )


if __name__ == "__main__":
    unittest.main()
