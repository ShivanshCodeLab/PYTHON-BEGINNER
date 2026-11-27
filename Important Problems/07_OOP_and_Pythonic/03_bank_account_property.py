# Question: Implement a BankAccount class with @property validation preventing negative balance.
class BankAccount:
    def __init__(self, balance=0):
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amt):
        if amt > 0:
            self._balance += amt

    def withdraw(self, amt):
        if 0 < amt <= self._balance:
            self._balance -= amt

acc = BankAccount(1000)
acc.deposit(500)
acc.withdraw(200)
print("Balance:", acc.balance)
