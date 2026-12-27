import tempfile
import unittest
from pathlib import Path

from tasklist.config import Config, ConfigError, load_config


class ConfigTest(unittest.TestCase):
    def load(self, text):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "tasklist.ini"
            path.write_text(text, encoding="utf-8")
            return load_config(path)

    def test_no_file_gives_the_defaults(self):
        self.assertEqual(load_config(Path("no/such/tasklist.ini")), Config())

    def test_empty_and_comment_only_files_use_defaults(self):
        for text in ("", "  \n", "# comment\n; another comment\n"):
            with self.subTest(text=text):
                self.assertEqual(self.load(text), Config())

    def test_reads_the_settings_and_the_aliases(self):
        config = self.load("[tasklist]\nfile = work.txt\ncolor = never\n[aliases]\na = add\n")
        self.assertEqual(config, Config(file="work.txt", color="never", aliases={"a": "add"}))

    def test_refuses_a_wrong_color_an_unknown_setting_and_a_file_that_is_no_ini(self):
        for text, why in [
            ("[tasklist]\ncolor = blue\n", "color is one of auto, always, never, not blue"),
            ("[tasklist]\nfiel = x\n", "unknown setting: fiel"),
            ("file = x\n", "cannot be read"),
        ]:
            with self.subTest(text=text), self.assertRaisesRegex(ConfigError, why):
                self.load(text)


if __name__ == "__main__":
    unittest.main()
