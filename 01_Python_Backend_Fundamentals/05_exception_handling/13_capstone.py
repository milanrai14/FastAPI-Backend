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

def main():

    balance = 5000

    try:
        amount = float(input("Enter withdrawal amount: "))

        remaining_balance = withdraw_money(balance, amount)

    except ValueError:
        print("Please enter a valid number.")

    except InvalidAmountError as e:
        print("Invalid Amount:", e)

    except InsufficientBalanceError as e:
        print("Transaction Failed:", e)

    else:
        print("Withdrawal successful!")
        print("Remaining Balance:", remaining_balance)

    finally:
        print("Thank you for using our banking system.")


if __name__ == "__main__":
    main()