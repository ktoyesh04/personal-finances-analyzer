from pathlib import Path

from parser import Parser
from categorizer import Categorizer
from validator import Validator
from exporter import CSVExporter


def run(input_file: Path, output_dir: Path = Path("output")):
	month = input_file.stem
	source_file = input_file.name
	
	parser = Parser()
	categorizer = Categorizer()
	validator = Validator()
	exporter = CSVExporter(output_dir)
	
	expenses = []
	
	with input_file.open("r", encoding="utf-8") as fp:
		for line in fp:
			parsed = parser.parse_line(line, month, source_file)
			if not parsed:
				continue
			
			categorizer.categorize(parsed)
			if not validator.validate(parsed):
				continue
			
			expenses.append(parsed)
	
	exporter.export(expenses, month)
	
if __name__ == "__main__":
	input_path = Path("input/2026-01.txt")
	run(input_path)
