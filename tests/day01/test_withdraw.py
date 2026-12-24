import pytest

def can_withdraw(balance:int,amount:int)->bool:
    return 0<amount<=balance



@pytest.mark.parametrize(
    ("balance", "amount", "expected"),
    [
        (5000, 1000, True),
        (5000, 5000, True),
        (5000, 6000, False),
        (5000, -1000, False),
        (5000, 0, False),
    ],
)
def test_withdraw(
    balance: int,
    amount: int,
    expected: bool,
) -> None:
    assert can_withdraw(balance, amount) == expected



#Fixtures are a way to provide data, state, or configuration to your tests. They allow you to define reusable components that can be shared across multiple test functions. In this example, we define a fixture called balance that returns a fixed value of 5000. This fixture can then be used in the test_withdraw function to provide the balance parameter for the test cases.
@pytest.fixture
def balance() -> int:
    return 5000


@pytest.mark.parametrize(
    ("amount", "expected"),
    [
        (1000, True),
        (6000, False),
        (-500, False),
    ],
)
def test_withdraw(balance: int, amount: int, expected: bool) -> None:
    assert (0 < amount <= balance) == expected
