import unittest

from inventory.stock import low_stock


class LowStockTests(unittest.TestCase):
    def test_item_below_threshold_is_low(self):
        items = [{"item": "tube", "qty": 2}]
        self.assertEqual(low_stock(items, 5), items)

    def test_item_above_threshold_is_not_low(self):
        items = [{"item": "helmet", "qty": 9}]
        self.assertEqual(low_stock(items, 5), [])

    def test_item_at_threshold_is_low(self):
        items = [{"item": "chain", "qty": 5}]
        self.assertEqual(low_stock(items, 5), items)


if __name__ == "__main__":
    unittest.main()
