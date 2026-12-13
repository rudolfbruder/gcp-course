"""The help desk JSON is valid and every article can be written as Markdown. No cloud needed.

Run after every change to data/helpdesk/*.json: python -m unittest
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import seed_helpdesk  # noqa: E402


class HelpdeskDataTest(unittest.TestCase):
    def test_the_json_is_valid(self):
        articles, contacts, tickets = seed_helpdesk.load()
        self.assertTrue(articles and contacts and tickets)

    def test_every_article_becomes_a_markdown_file_with_its_contact(self):
        articles, contacts, _ = seed_helpdesk.load()
        files = seed_helpdesk.markdown_files(articles, contacts)
        self.assertEqual(len(files), len(articles))
        for text in files.values():
            self.assertIn("## Steps", text)
            self.assertIn("## Who can help", text)

    def test_the_embedding_text_is_the_title_and_the_steps(self):
        article = seed_helpdesk.load()[0][0]
        text = seed_helpdesk.embedding_text(article)
        self.assertTrue(text.startswith(article.title))
        for step in article.steps:
            self.assertIn(step, text)


if __name__ == "__main__":
    unittest.main()
