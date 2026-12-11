from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from bundle import export_bundle


class SupportBundleTest(unittest.TestCase):
    def test_two_same_named_board_logs_and_root_summary_survive(self):
        captures = Path(__file__).with_name("captures")
        expected = ["board-a/boot.log", "board-b/boot.log", "summary.log"]
        with TemporaryDirectory() as temp:
            destination = Path(temp) / "support.zip"
            export_bundle(captures, destination)
            with ZipFile(destination) as archive:
                self.assertEqual(
                    archive.namelist(),
                    expected,
                    "The ZIP must contain each board's boot log and the root summary",
                )
                for name in expected:
                    self.assertEqual(archive.read(name), (captures / name).read_bytes())


if __name__ == "__main__":
    unittest.main()
