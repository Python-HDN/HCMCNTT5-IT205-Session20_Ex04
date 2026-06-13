import unittest
from roster_core import calculate_actual_salary

class TestRosterPayroll(unittest.TestCase):

    def test_active_player_salary(self):
        """Kiểm tra tuyển thủ trạng thái Active nhận đầy đủ 100% lương gốc."""
        result = calculate_actual_salary(5000.0, "Active")
        self.assertEqual(result, 5000.0)

    def test_benched_player_salary(self):
        """Kiểm tra tuyển thủ trạng thái Benched chỉ nhận 50% lương gốc."""
        result = calculate_actual_salary(6000.0, "Benched")
        self.assertEqual(result, 3000.0)

    def test_unknown_status_salary(self):
        """Kiểm tra trạng thái không xác định mặc định nhận 100% lương gốc."""
        result = calculate_actual_salary(4000.0, "Unknown")
        self.assertEqual(result, 4000.0)

if __name__ == "__main__":
    unittest.main()