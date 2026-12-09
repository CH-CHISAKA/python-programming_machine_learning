


# Decimal allows us to work with precise decimal numbers.
# This is especially useful when dealing with money.
from decimal import Decimal

class Account:

    """ Represents a bank account."""
    def __init__(self, name, balance):
        '''Initialize the account.'''

        # An account cannot start with a negative balance
        if balance <= Decimal('0.00'):
            raise ValueError("Initial balance must be greater than or equal to 0")

        ## Internal attributes
        self._name = name 
        self._balance = balance


    ### Accessing the protected attributes 
    @property 
    def name(self):
        """Return the account holder's name."""
        return self._name

    @property
    def balance(self):
        """Return the current account balance."""
        return self._balance


    ### Methods for the attributes - What actions should the object perform?
    def deposit(self, amount):
        '''Add money to the account.'''
        if amount < Decimal('0.00'):
            raise ValueError("Amount must be positive.")

        self._balance += amount


    def withdraw(self, amount):
        '''Withdraw money without allowing an overdraft'''

        # Check that the withdrawal is positive.
        if amount <= Decimal('0.00'):
            raise ValueError('Withdrawal amount must be positive')

        # Check that sufficient money is available
        if amount > self._balance:
            raise ValueError('You may not overdraw your account.')

        # Execute the withdrawal.
        self._balance -= amount



    def __repr__(self):
        return (
            f"Account(name= '{self.name}',"
            f"balance={self.balance})"
        )


#### Understanding the implementation

### A. Why use _name and _balance?
'''
self._name = name 
self_balance = balance
'''
## The underscore indicates that these attributes are intended for internal use.
## It is a Python naming convention, not a strict access restriction

### B. Why use @property?
'''
@property
def balance(self):
    return self._balance
'''

## This allows us to read the balance using:
'''
account.balance
'''

## instead of:

'''
account.balance()
'''

## It also means we do not need to expose the internal attributes directly.

### C. How does withdrawal work?

'''
if amount <= Decimal('0.00'):
    raise ValueError(...)
'''

## Reject zero and negative withdrawals.

'''
if amount > self._balance:
    raise ValueError(...)
'''

## Prevents withdrawing more money than the account contains

## Finally

'''
self._balance -= amount
'''

## Updates the account balance.













