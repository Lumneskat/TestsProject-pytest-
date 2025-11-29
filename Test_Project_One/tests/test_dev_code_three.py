from src.dev_code_three import withdraw_money
import pytest

#Money Withdraw Tests

data = [
        (100, 50, 50),
        (50, 50, 0),
        (50.5, 0.5, 50)
        ]
@pytest.mark.parametrize("bank, out, result", data)
def test_withdraw(bank, out, result):
    deff =  withdraw_money(bank, out)
    assert deff == result

def test_withdraw_more():
    with pytest.raises(ValueError):
        withdraw_money(100, 101)

def test_negative_withdraw():
    with pytest.raises(ValueError):
        withdraw_money(100, -50)