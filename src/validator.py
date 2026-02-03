from datetime import datetime

ALLOWED_CATEGORIES = {
	'food',
	'transport',
	'investment',
	'utilities',
	'shopping',
	'health',
	'transfer',
	'rent',
	'entertainment',
	'other'
}


class ValidationError(Exception):
	pass


class Validator:
	def validate(self, expense: dict) -> dict:
		self._validate_amount(expense)
		self._validate_date(expense)
		self._validate_category(expense)
		self._fill_defaults(expense)
		return expense
	
	def _validate_amount(self, expense: dict):
		amount = expense.get("amount")
		if amount is None or amount <= 0:
			raise ValidationError("Amount must be greater than or equal to zero")
		
	def _validate_date(self, expense: dict):
		date = expense.get("date")
		if not date:
			raise ValidationError("Date is required")
		
		try:
			datetime.strptime(date, "%Y-%m-%d")
		except ValueError:
			raise ValidationError(f"Invalid date format: {date}")
		
	def _validate_category(self, expense: dict):
		category = expense.get("category")
		if category not in ALLOWED_CATEGORIES:
			expense["category"] = "other"
	
	def _fill_defaults(self, expense):
		for field in ["subcategory", "payment_mode", "source_file"]:
			if not expense.get(field):
				expense[field] = "unknown"
	