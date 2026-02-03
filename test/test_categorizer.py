from src.categorizer import Categorizer

categorizer = Categorizer()


def test_food_category():
    expense = {
        "description": "Swiggy order",
        "amount": 300
    }
    
    result = categorizer.categorize(expense)
    assert result["category"] == "food"
    assert result["subcategory"] == "swiggy"


def test_fallback_category():
    expense = {
        "description": "random unknown thing",
        "amount": 100
    }

    result = categorizer.categorize(expense)
    assert result["category"] == "other"
