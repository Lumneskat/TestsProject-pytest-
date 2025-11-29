from src.dev_code_one import smart_divide
import pytest

#Division Test With Parametrization
operations = [
            (9, 2, 4.5),
            (5, 4, 1.25),
            (7, 5, 1.4),
            (-9, 2, -4.5),
            (9, -2, -4.5),
            (-5, -4, 1.25),
            (-7, 2, -3.5),
            (2.5, 0.5, 5.0)
            ]

@pytest.mark.parametrize("a, b, result", operations)
def test_divide_good(a, b, result):
    diff = a / b
    assert diff == result

#Zero Division Test With Exception
data = [1,0]
def test_devision_error():
    with pytest.raises(ZeroDivisionError) as e:
        smart_divide(data[0],data[1])
    assert "Cannot divide by zero!" in str(e.value)

