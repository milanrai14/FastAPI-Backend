class InsufficientBalanceError(Exception): 
    pass

class InvalidAmountError(Exception): 
    pass

def withdraw_money(balance, amount):

    if amount <= 0:
        raise InvalidAmountError(
            "Amount must be greater than zero."
        )

    if amount > balance:
        raise InsufficientBalanceError(
            "Insufficient account balance."
        )

    return balance - amount