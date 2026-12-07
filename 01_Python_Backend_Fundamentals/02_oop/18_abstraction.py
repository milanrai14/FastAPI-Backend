"""
Abstraction means hiding internal implementation details and exposing only the essential functionality payment differently.

Python provides the abc module to implement abstract classes.
"""
from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class CardPayment(Payment):

    def pay(self, amount):
        print(f"Paid Rs. {amount} using card")


payment = CardPayment()
payment.pay(1000)