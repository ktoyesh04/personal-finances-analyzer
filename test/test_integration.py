from pathlib import Path
from src.main import run


def test_full(tmp_path: Path):
	input_dir = tmp_path / "input"
	output_dir = tmp_path / "output"
	input_dir.mkdir()
	output_dir.mkdir()
	
	input_file = input_dir / "2026-02.txt"
	input_file.write_text(
		"""
		Milk 50 cash
		Swiggy 300 upi
		Electricity 1000
		""",
		encoding="utf-8"
	)
	
	run(input_file, output_dir)
	output_file = output_dir / "2026-02.csv"
	assert output_file.exists()
	
		