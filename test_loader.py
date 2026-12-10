import os
import tempfile
import unittest

from loader import TemplateLoader


class TestTemplateLoader(unittest.TestCase):
    def test_initializes_before_loading(self):
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", delete=False) as template_file:
            template_file.write("mode = tex\nstandalone = 1\n")
            template_path = template_file.name

        try:
            loader = TemplateLoader(template_path)
        finally:
            os.unlink(template_path)

        self.assertEqual(loader.get_parameters(), {"mode": "tex", "standalone": 1})


if __name__ == "__main__":
    unittest.main()
