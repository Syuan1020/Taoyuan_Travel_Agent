import unittest
from travel_agent.tools.agent_tools import AGENT_TOOLS


class TestAgentSetup(unittest.TestCase):

    def test_tool_registration(self):

        names = {tool.__name__ for tool in AGENT_TOOLS}

        expected = {
            "get_today",
            "search_attractions",
            "search_restaurants",
            "search_accommodation",
            "search_events",
            "search_news",
            "search_albums",
        }

        self.assertEqual(names, expected)

    def test_tool_descriptions(self):

        for tool in AGENT_TOOLS:
            self.assertTrue(tool.__doc__)


if __name__ == "__main__":
    unittest.main()
