import unittest

from unittest.mock import patch

from travel_agent.tools.agent_tools import search_attractions, get_classes


class TestAgentTools(unittest.TestCase):

    def test_classes_string(self):

        record = {"Classes": {"Class": "歷史人文"}}

        self.assertEqual(get_classes(record), ["歷史人文"])

    def test_classes_null(self):

        self.assertEqual(get_classes({"Classes": None}), [])

    @patch("travel_agent.tools.agent_tools.fetch_page")
    def test_local_category(self, mock_fetch):

        mock_fetch.return_value = {
            "Infos": {
                "Declaration": {"Total": "2"},
                "Info": [
                    {"Id": "1", "Name": "測試老街", "Classes": {"Class": ["歷史人文"]}},
                    {"Id": "2", "Name": "測試公園", "Classes": {"Class": ["自然生態"]}},
                ],
            }
        }

        result = search_attractions(district="大溪區", category="歷史人文")

        self.assertEqual(result["returned"], 1)

        self.assertEqual(result["results"][0]["name"], "測試老街")

        self.assertNotIn("category", mock_fetch.call_args.kwargs)


if __name__ == "__main__":
    unittest.main()
