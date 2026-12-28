from io import BytesIO
import unittest
from unittest.mock import patch

from app import app, search_wikipedia


class PlagiarismCheckerTests(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_home_page_loads(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Plagiarism Checker", response.data)

    def test_requires_one_document(self):
        response = self.client.post(
            "/",
            data={},
            content_type="multipart/form-data",
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Please choose one document", response.data)

    @patch("app.search_wikipedia")
    def test_checks_one_uploaded_document_against_wikipedia(self, search):
        search.return_value = [
            {
                "title": "Sample article",
                "url": "https://en.wikipedia.org/?curid=123",
                "excerpt": "same sample text appears in a published article",
            }
        ]

        response = self.client.post(
            "/",
            data={"document": (BytesIO(b"The same sample text appears in both documents."), "paper.txt")},
            content_type="multipart/form-data",
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"paper.txt", response.data)
        self.assertIn(b"Sample article", response.data)
        self.assertIn(b"80.0%", response.data)
        self.assertEqual(search.call_count, 1)

    @patch("app.urlopen")
    def test_extracts_article_details_from_wikipedia_api(self, urlopen_mock):
        urlopen_mock.return_value = BytesIO(
            b'{"query":{"pages":[{"pageid":123,"title":"Sample article",'
            b'"extract":"A matching search excerpt."}]}}'
        )

        results = search_wikipedia("a matching search phrase")

        self.assertEqual(
            results,
            [
                {
                    "title": "Sample article",
                    "url": "https://en.wikipedia.org/?curid=123",
                    "excerpt": "A matching search excerpt.",
                }
            ],
        )

    @patch("app.search_wikipedia", side_effect=ValueError("Wikipedia search is temporarily unavailable."))
    def test_displays_wikipedia_search_errors(self, search):
        response = self.client.post(
            "/",
            data={"document": (BytesIO(b"Some readable document text."), "paper.txt")},
            content_type="multipart/form-data",
        )

        self.assertIn(b"Wikipedia search is temporarily unavailable", response.data)

    def test_rejects_unsupported_file_type(self):
        response = self.client.post(
            "/",
            data={"document": (BytesIO(b"not supported"), "upload.rtf")},
            content_type="multipart/form-data",
        )

        self.assertIn(b"only .docx, .pdf, and .txt files are supported", response.data)

    def test_rejects_malformed_pdf_with_a_clear_message(self):
        response = self.client.post(
            "/",
            data={"document": (BytesIO(b"not a PDF"), "broken.pdf")},
            content_type="multipart/form-data",
        )

        self.assertIn(b"this is not a readable PDF", response.data)


if __name__ == "__main__":
    unittest.main()
