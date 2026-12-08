
# Task 1: Modify the Account Class 

## The Problem 

Given an existing account `Account` class that represents a bank account.

The class currently stores the customer's name and account balance as public attributes.

For example:

```bash 
account.name = "John Doe"
account.balance = Decimal("100.00")
``` 

The problem is that these attributes can be modified directly, without controlling how the value are changed.

Need to improve the class by introducing encapsulation and implementing a withdrawal operation.

## Requirements
Modify the existing `Account` class to:

1. Rename the attributes to start with an underscore:
    * name become `_name`. 
    * balance become `_balance`. 

2. Add read-only properties that allow users to read these values.

3. Implement a withdraw() method.

4. Ensure an account cannot be overdrawn.

5. Ensure the withdrawal amount is positive. Otherwise, raise `ValueError`.

6. Test the updated class.

7. Investigate whether the renamed attributes are actually write -protected.
























































































































































