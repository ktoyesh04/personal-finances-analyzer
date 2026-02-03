import yaml
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CATEGORY_FILE = PROJECT_ROOT / "config" / "categories.yaml"


class Categorizer:
	def __init__(self, category_file: Path = CATEGORY_FILE):
		self.rules = self._load_rules(category_file)
		# print(category_file)
		
	def _load_rules(self, category_file: Path):
		with category_file.open(mode="r", encoding="utf-8") as fp:
			data = yaml.safe_load(fp)["category"]
			# print(data.keys())
		
		rules = []
		for category, content in data.items():
			# print(category, content)
			for keyword in content.get("keywords", []):
				# print(keyword)
				rules.append((keyword.lower(), category))
		# print(rules)
		return rules
	
	def categorize(self, expense: dict) -> dict:
		description = expense.get("description", "").lower()
		
		for keyword, category in self.rules:
			if keyword in description:
				expense["category"] = category
				expense["subcategory"] = keyword
				return expense
		
		expense["category"] = "other"
		expense["subcategory"] = "unknow"
		return expense
	
	
cate = Categorizer()
