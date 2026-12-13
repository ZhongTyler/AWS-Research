import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent


class VerificationLinks(unittest.TestCase):
    def test_verification_and_workflow_reference_each_other(self):
        guide = (HERE / "README.md").read_text(encoding="utf-8")
        verification = (HERE / "verification.md").read_text(encoding="utf-8")
        self.assertIn("](README.md#制作与检查)", verification)
        self.assertIn("## 制作与检查", guide.splitlines())
        section = guide.split("## 制作与检查", 1)[1].split("\n## ", 1)[0]
        self.assertIn("](verification.md)", section)


if __name__ == "__main__":
    unittest.main()
