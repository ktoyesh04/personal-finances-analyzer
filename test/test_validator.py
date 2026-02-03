import pytest
from src.validator import ValidationError, Validator

validator = Validator()


def test_validate_expense_passes():
	expense = {
		"date": "2025-01-15",
		"description": "Swiggy order",
		"amount": 300,
		"category": "food",
		"subcategory": "swiggy",
		"payment_mode": "upi",
		"source_file": "2025-01.txt"
	}
	
	result = validator.validate(expense)
	
	assert result["category"] == "food"
	assert result["amount"] == 300
	

def test_invalid_amount_raises_error():
	expense = {
		"date": "2025-01-15",
		"description": "Invalid expense",
		"amount": 0,
		"category": "food"
	}
	
	with pytest.raises(ValidationError):
		validator.validate(expense)
	
	
def test_invalid_category():
	expense = {
		"date": "2025-01-15",
		"description": "Random thing",
		"amount": 100,
		"category": "nonsense"
	}
	
	result = validator.validate(expense)
	
	assert result["category"] == "other"
	

def test_missing_fields():
	expense = {
		"date": "2025-01-15",
		"description": "Electricity bill",
		"amount": 900,
		"category": "utilities"
	}
	
	result = validator.validate(expense)
	
	assert result["subcategory"] == "unknown"
	assert result["payment_mode"] == "unknown"
	assert result["source_file"] == "unknown"
	