import sys
import unittest
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).resolve().parent.parent / "scripts")
)

from alerts import check_thresholds


class TestInfrastructureAlerts(unittest.TestCase):

    def test_normal(self):
        metrics = {"cpu": 20, "memory": 40, "disk": 30}
        self.assertEqual(len(check_thresholds(metrics)), 0)

    def test_cpu_warning(self):
        metrics = {"cpu": 75, "memory": 40, "disk": 30}
        self.assertIn("WARNING", check_thresholds(metrics)[0])

    def test_cpu_critical(self):
        metrics = {"cpu": 95, "memory": 40, "disk": 30}
        self.assertIn("CRITICAL", check_thresholds(metrics)[0])

    def test_memory_critical(self):
        metrics = {"cpu": 20, "memory": 95, "disk": 30}
        self.assertIn("CRITICAL", check_thresholds(metrics)[0])

    def test_disk_critical(self):
        metrics = {"cpu": 20, "memory": 40, "disk": 98}
        self.assertIn("CRITICAL", check_thresholds(metrics)[0])

    def test_multiple_alerts(self):
        metrics = {"cpu": 95, "memory": 95, "disk": 98}
        self.assertEqual(len(check_thresholds(metrics)), 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
