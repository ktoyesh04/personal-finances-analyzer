
import re
# from datetime import datetime


AMOUNT_REGEX = re.compile(r"(\d+(?:\.\d+)?)(?!.*\d)")
DATE_REGEX = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")

PAYMENT_KEYWORDS = {
	"cash", "upi", "card", "debit", "credit", "netbanking", "wallet"
}


class Parser:
	def parse_line(self, line: str, file_month: str, source_file: str):
		line = line.strip()
		
		if not line or line.startswith("#") or line.startswith("//"):
			return None
		
		match = DATE_REGEX.search(line)
		if match:
			date = match.group(1)
			line = DATE_REGEX.sub("", line)
		else:
			date = f"{file_month}-01"
		
		amount = self._extract_amount(line)
		if amount is None:
			return None
		
		payment_mode = self._extract_payment_mode(line)
		description = self._extract_description(line, amount)
		
		return {
			"date": date,
			"description": description,
			"amount": amount,
			"payment_mode": payment_mode,
			"category": None,
			"subcategory": None,
			"source_file": source_file,
		}
		
	def _extract_amount(self, line: str) -> float | None:
		match = AMOUNT_REGEX.search(line)
		if not match:
			return None
		return float(match.group(1))
	
	def _extract_payment_mode(self, line: str) -> str | None:
		lower = line.lower()
		for keyword in PAYMENT_KEYWORDS:
			if keyword in lower:
				return keyword
		return None
	
	def _extract_description(self, line: str, amount: float) -> str:
		desc = line.lower()
		desc = desc.replace(str(int(amount)).lower(), "")
		desc = desc.replace(str(amount), "")
		
		for keyword in PAYMENT_KEYWORDS:
			desc = desc.replace(keyword, "")
		
		return " ".join(desc.split())
	