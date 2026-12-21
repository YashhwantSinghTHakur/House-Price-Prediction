import csv
import json
import unittest
from pathlib import Path


class HousingInputs(unittest.TestCase):
    def test_data(self):
        with Path("housing.csv").open(encoding="utf-8-sig", newline="") as stream:
            rows = csv.DictReader(stream)
            required = {"median_house_value", "median_income", "ocean_proximity"}
            self.assertTrue(required.issubset(rows.fieldnames))
            count = 0
            for row in rows:
                self.assertGreater(float(row["median_house_value"]), 0)
                count += 1
            self.assertGreater(count, 1)

    def test_notebook(self):
        path = Path("California_Housing_Price_Prediction.ipynb")
        notebook = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(notebook["nbformat"], 4)
        cells = [c for c in notebook["cells"] if c["cell_type"] == "code"]
        self.assertTrue(cells)
        for cell in cells:
            compile("".join(cell["source"]), str(path), "exec")
