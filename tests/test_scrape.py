import unittest

from scrape import normalize


class NormalizeTests(unittest.TestCase):
    def test_normalizes_latest_readings(self):
        result = normalize(
            {
                "items": [
                    {
                        "@id": "measure-b",
                        "label": "River B",
                        "stationReference": "B",
                        "unitName": "m",
                        "latestReading": {"value": 1.25, "dateTime": "2026-01-01T10:00:00Z"},
                    },
                    {"@id": "measure-a", "label": "River A", "latestReading": {}},
                ]
            }
        )
        self.assertEqual(result["sample_size"], 2)
        self.assertEqual([item["id"] for item in result["readings"]], ["measure-a", "measure-b"])
        self.assertEqual(result["readings"][1]["value"], 1.25)

    def test_rejects_unexpected_response(self):
        with self.assertRaisesRegex(ValueError, "items list"):
            normalize({})


if __name__ == "__main__":
    unittest.main()
