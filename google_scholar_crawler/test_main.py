import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError

sys.path.insert(0, str(Path(__file__).resolve().parent))
import main


class SerpApiProfileTests(unittest.TestCase):
    def setUp(self):
        self.payload = {
            "search_parameters": {"author_id": "AMFFKhkAAAAJ"},
            "author": {"name": "Liding Zhang"},
            "cited_by": {
                "table": [
                    {"citations": {"all": 458, "since_2021": 440}},
                    {"h_index": {"all": 10, "since_2021": 10}},
                    {"i10_index": {"all": 12, "since_2021": 12}},
                ]
            },
            "articles": [
                {
                    "citation_id": "AMFFKhkAAAAJ:paper1",
                    "title": "Robotics paper",
                    "cited_by": {"value": 25},
                }
            ],
        }

    def test_reads_author_metrics_and_publications(self):
        result = main.parse_serpapi_profile(self.payload, "AMFFKhkAAAAJ")
        self.assertEqual(result["citedby"], 458)
        self.assertEqual(result["hindex"], 10)
        self.assertEqual(result["i10index"], 12)
        self.assertEqual(result["publications"]["AMFFKhkAAAAJ:paper1"]["num_citations"], 25)

    def test_rejects_mismatched_profile_and_api_errors(self):
        with self.assertRaises(ValueError):
            main.parse_serpapi_profile(self.payload, "different")
        with self.assertRaises(ValueError):
            main.parse_serpapi_profile({"error": "invalid api key"}, "AMFFKhkAAAAJ")

    def test_builds_author_api_request(self):
        captured = {}

        class Response:
            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

            def read(self):
                return json.dumps(self.payload).encode()

        response = Response()
        response.payload = self.payload

        def fake_urlopen(request, timeout):
            captured["url"] = request.full_url
            captured["timeout"] = timeout
            return response

        with patch.object(main, "urlopen", fake_urlopen):
            result = main.fetch_profile("secret", "AMFFKhkAAAAJ")

        self.assertEqual(result["citedby"], 458)
        self.assertIn("engine=google_scholar_author", captured["url"])
        self.assertIn("author_id=AMFFKhkAAAAJ", captured["url"])
        self.assertEqual(captured["timeout"], 30)

    def test_missing_key_is_a_successful_skip_in_actions(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "github-output"
            with patch.dict(os.environ, {"GITHUB_ACTIONS": "true", "GITHUB_OUTPUT": str(output)}, clear=False):
                with patch.dict(os.environ, {}, clear=False):
                    os.environ.pop("SERPAPI_API_KEY", None)
                    self.assertEqual(main.skip_refresh("missing key"), 0)
            self.assertEqual(output.read_text(), "updated=false\n")


if __name__ == "__main__":
    unittest.main()
