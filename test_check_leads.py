import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from check_leads import check


class LeadChecks(unittest.TestCase):
    def run_csv(self, body):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "test.csv"
            path.write_text(body, encoding="utf-8-sig")
            return check(path, {"CH"})

    def test_quoted(self):
        self.assertEqual(self.run_csv('company;domain;country\n"A;B";a.example;ch'), (1, []))

    def test_header(self):
        with self.assertRaises(ValueError):
            self.run_csv("company,domain\nDemo,a.example")

    def test_empty(self):
        with self.assertRaises(ValueError):
            self.run_csv("company,domain,country\n")

    def test_short_row(self):
        self.assertEqual(self.run_csv("company,domain,country\na,b")[1],
                         [(2, "column count mismatch")])

    def test_demo(self):
        self.assertEqual(check(Path(__file__).parent / "examples/demo.csv", {"CH","DE","AT"}),
                         (5, [(4, "possible duplicate of line 2"),
                              (5, "country outside selection"), (6, "missing company")]))

    def test_missing_domain(self):
        self.assertEqual(self.run_csv("company,domain,country\na,,CH")[1],
                         [(2, "missing domain")])
