import csv
from pathlib import Path

CSV_FIELDS = (
	"date",
	"description",
	"amount",
	"category",
	"subcategory",
	"payment_mode",
	"source_file",
)


class CSVExporter:
	def __init__(self, output_dir: Path):
		self.output_dir = output_dir
		self.output_dir.mkdir(parents=True, exist_ok=True)
		
	def export(self, expenses: list[dict], month: str) -> Path:
		output_file = self.output_dir / f"{month}.csv"
		
		with output_file.open("w", newline="", encoding="utf-8") as fp:
			writer = csv.DictWriter(fp, fieldnames=CSV_FIELDS)
			writer.writeheader()
			writer.writerows(expenses)
			
		return output_file
	