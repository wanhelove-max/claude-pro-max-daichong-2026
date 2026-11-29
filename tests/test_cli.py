import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from claude_env_doctor.core import diagnose_environment, format_markdown


class TestClaudeEnvDoctor(unittest.TestCase):
    def test_heavy_hours_recommends_max(self) -> None:
        res = diagnose_environment(daily_hours=5.0)
        self.assertEqual(res["recommendation"], "claude_max_plus_static_ip")
        self.assertIn("1299", format_markdown(res))

    def test_light_hours_recommends_api(self) -> None:
        res = diagnose_environment(daily_hours=1.0)
        self.assertEqual(res["recommendation"], "api_relay_zero_ban")


if __name__ == "__main__":
    unittest.main()
