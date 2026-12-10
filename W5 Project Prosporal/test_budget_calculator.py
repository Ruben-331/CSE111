import budget_calculator

def test_calculate_total_income():
    transactions = [
        {"type": "income", "category": "salary", "amount": 1000},
        {"type": "income", "category": "bonus", "amount": 200},
        {"type": "expense", "category": "food", "amount": 50}
    ]

    assert budget_calculator.calculate_total_income(transactions) == 1200
    assert budget_calculator.calculate_total_income([]) == 0

def test_calculate_total_expenses():
    transactions = [
        {"type": "income", "category": "salary", "amount": 50},
        {"type": "income", "category": "bonus", "amount": 30},
        {"type": "expense", "category": "food", "amount": 80}
    ]

    assert budget_calculator.calculate_total_expenses(transactions) == 80
    assert budget_calculator.calculate_total_expenses([]) == 0

def test_calculate_balance():
    transactions = [
        {"type": "income", "category": "salary", "amount": 1000},
        {"type": "expense", "category": "food", "amount": 200}
    ]

    assert budget_calculator.calculate_balance(transactions) == 800
    assert budget_calculator.calculate_balance([]) == 0

def test_summarize_expenses_by_category():
    transactions = [
        {"type": "expense", "category": "food", "amount": 50},
        {"type": "expense", "category": "food", "amount": 30},
        {"type": "expense", "category": "transport", "amount": 20}
    ]

    assert budget_calculator.summarize_expenses_by_category(transactions) == {
        "food": 80,
        "transport": 20
    }

    assert budget_calculator.summarize_expenses_by_category([]) == {}

def test_save_and_load_transactions(tmp_path):
    transactions = [
        {"type": "expense", "category": "food", "amount": 50},
        {"type": "income", "category": "salary", "amount": 1000}
    ]

    original_file = budget_calculator.open

    budget_calculator.save_transactions(transactions)

    loaded = budget_calculator.load_transactions()

    assert len(loaded) == 2
    assert loaded == transactions

    budget_calculator.save_transactions(transactions)
    loaded = budget_calculator.load_transactions()

    assert len(loaded) == 2
    assert loaded == transactions