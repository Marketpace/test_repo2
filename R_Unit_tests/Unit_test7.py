import unittest


def process_min_bid(min_bid_text: str) -> str:
    # Ось функція, яку ви хочете протестувати
    return str(min_bid_text.replace("₴", "").split(".")[0].strip())


class TestMinBidProcessing(unittest.TestCase):

    def test_process_min_bid_valid(self):
        self.assertEqual(process_min_bid("₴1000.50"), "1000")
        self.assertEqual(process_min_bid("₴2000.99"), "2000")
        self.assertEqual(process_min_bid("₴100.00"), "100")

    def test_process_min_bid_no_decimal(self):
        self.assertEqual(process_min_bid("₴500"), "500")

    def test_process_min_bid_empty(self):
        self.assertEqual(process_min_bid("₴"), "")

    def test_process_min_bid_with_spaces(self):
        self.assertEqual(process_min_bid("₴  123.45 "), "123")


if __name__ == "__main__":
    unittest.main()