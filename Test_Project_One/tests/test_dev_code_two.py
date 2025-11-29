from src.dev_code_two import security_check
import pytest

#Age Logic Check
test_data = [
            (0, False),
            (10, False),
            (18, True),
            (25, True)
             ]

@pytest.mark.parametrize("age, result", test_data)
def test_age_check(age, result):
    assert security_check(age) == result

def test_negative_age_check():
    with pytest.raises(ValueError):
        security_check(-5)