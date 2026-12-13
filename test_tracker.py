import pytest
import os
import json
from tracker import add_expense, show_summary, FILE_NAME

@pytest.fixture(autouse=True)
def cleanup():
    if os.path.exists(FILE_NAME):
        os.remove(FILE_NAME)
    yield
    if os.path.exists(FILE_NAME):
        os.remove(FILE_NAME)

def test_add_expense():
    add_expense(10.0, "food", "lunch")
    with open(FILE_NAME, 'r') as f:
        data = json.load(f)
    assert len(data) == 1
    assert data[0]['amount'] == 10.0
    assert data[0]['category'] == "food"

def test_invalid_amount():
    with pytest.raises(ValueError, match="Amount must be a positive number."):
        add_expense(-5.0, "food", "bad")

def test_summary(capsys):
    add_expense(10.0, "food", "lunch")
    add_expense(5.0, "food", "snack")
    add_expense(20.0, "transport", "bus")
    show_summary()
    captured = capsys.readouterr()
    assert "food: 15.00" in captured.out
    assert "transport: 20.00" in captured.out