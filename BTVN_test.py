import unittest

from BTVN_main import calculate_energy_financials


class TestCalculateEnergyFinancials(unittest.TestCase):

    def test_case_1_below_threshold_no_discount(self):
        devices = [
            {'id': 'M01', 'location': 'Xưởng A', 'old_index': 0, 'new_index': 20000, 'status': 'Normal'},
            {'id': 'M02', 'location': 'Xưởng B', 'old_index': 0, 'new_index': 10000, 'status': 'Normal'},
        ]

        total_consumption, discount_percent, total_cost = calculate_energy_financials(devices)

        self.assertEqual(total_consumption, 30000)
        self.assertEqual(discount_percent, 0)
        self.assertEqual(total_cost, 90000000)

    def test_case_2_at_threshold_boundary_discount_applies(self):
        devices = [
            {'id': 'M01', 'location': 'Xưởng A', 'old_index': 0, 'new_index': 30000, 'status': 'Normal'},
            {'id': 'M02', 'location': 'Xưởng B', 'old_index': 0, 'new_index': 20000, 'status': 'Normal'},
        ]

        total_consumption, discount_percent, total_cost = calculate_energy_financials(devices)

        self.assertEqual(total_consumption, 50000)
        self.assertEqual(discount_percent, 3)
        self.assertEqual(total_cost, 145500000)

    def test_case_3_above_threshold_discount_applies(self):
        devices = [
            {'id': 'M01', 'location': 'Xưởng A', 'old_index': 1000, 'new_index': 41000, 'status': 'Normal'},
            {'id': 'M02', 'location': 'Xưởng B', 'old_index': 2000, 'new_index': 22000, 'status': 'Normal'},
        ]

        total_consumption, discount_percent, total_cost = calculate_energy_financials(devices)

        self.assertEqual(total_consumption, 60000)
        self.assertEqual(discount_percent, 3)
        self.assertEqual(total_cost, 174600000)


if __name__ == '__main__':
    unittest.main()