
# Decimal allows us to work with precise decimal numbers.
# This is especially useful when dealing with money.
from decimal import Decimal


class Account:

    # __init__ is the constructor.
    # It runs automatically when we create a new Account object.
    def __init__(self, name, balance):

        # Make sure the initial balance is not negative.
        if balance < Decimal('0.00'):
            raise ValueError("Initial balance must be >= 0.00.")

        # Store the account owner's name.
        # The underscore means these are intended for internal use.
        self._name = name

        # Store the initial account balance.
        self._balance = balance

    # @property allows us to access name like an attribute:
    # account.name instead of account.name()
    @property
    def name(self):
        return self._name

    # Allows us to read the account balance:
    # account.balance
    @property
    def balance(self):
        return self._balance

    # Method to add money to the account.
    def deposit(self, amount):

        # A deposit must be greater than zero.
        if amount <= Decimal('0.00'):
            raise ValueError('Deposit amount must be positive.')

        # Add the deposit amount to the current balance.
        self._balance += amount

    # Method to remove money from the account.
    def withdraw(self, amount):

        # A withdrawal must be greater than zero.
        if amount <= Decimal('0.00'):
            raise ValueError("Withdraw amount must be positive.")

        # Check that the account has enough money.
        if amount > self._balance:
            raise ValueError("You cannot overdraw your account.")

        # Subtract the withdrawal from the balance.
        self._balance -= amount

    # __repr__ defines how the object is represented as text.
    # Useful when printing or inspecting an Account object.
    def __repr__(self):
        return (
            f"Account(name='{self.name}', "
            f"balance={self.balance})"
        )
