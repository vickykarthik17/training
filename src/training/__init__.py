def hello() -> str:
    return "Hello from training!"
def greet(name:str)->None:
    print(f"Hello, {name}")
greet("Karthik")


class InvalidAmountError(ValueError):
    pass


class InsufficientBalanceError(ValueError):
    pass


def withdraw(balance: int, amount: int) -> int:
    if balance < 0:
        raise InvalidAmountError("Balance cannot be negative")

    if amount <= 0:
        raise InvalidAmountError("Amount must be positive")

    if amount > balance:
        raise InsufficientBalanceError("Insufficient balance")

    return balance - amount


print(withdraw(5000, 2000))
print(withdraw(5000, 5000))