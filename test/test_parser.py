from src.parser import Parser

parser = Parser()


def test_basic_expense_parsing():
	
	line = "Swiggy dinner 450 upi"
	result = parser.parse_line(line, "2026-01", "2026-01.txt")
	
	assert result["amount"] == 450.0
	assert result["description"] == "swiggy dinner"
	assert result["payment_mode"] == "upi"
	assert result["date"] == "2026-01-01"
	

def test_date_in_line_overrides_file_month():
	
	line = "Electricity bill 980 2025-12-30"
	result = parser.parse_line(line, "2025-12", "2026-01.txt")
	
	assert result["date"] == "2025-12-30"
	
	
def test_line_without_amount_is_skipped():
	line = "This line has no number"
	result = parser.parse_line(line, "2026-01", "2026-01.txt")
	
	assert result is None
