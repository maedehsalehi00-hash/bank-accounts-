
class BankAccount:

    # Constructor
    def __init__(self, owner, balance):
        self.owner = owner
        self._history = []
        self.is_active = True
        self.balance = balance

    # Getter
    @property
    def balance(self):
        return self._balance

    # Setter
    @balance.setter
    def balance(self, value):

        if self.is_active == False:
            raise ValueError("Account is blocked.")

        elif value < 0:
            raise ValueError("Balance can't be negative.")

        self._balance = value

    # History Property
    @property
    def history(self):
        return self._history.copy()

    # Getitem
    def __getitem__(self, index):
        return self._history[index]

    # Len
    def __len__(self):
        return len(self._history)

    # String
    def __str__(self):
        return f"Account {self.owner} | Balance: {self.balance} Toman"

    # Equal
    def __eq__(self, account):

        if not isinstance(account, BankAccount):
            return NotImplemented

        return self.balance == account.balance

    # Less Than
    def __lt__(self, account):

        if not isinstance(account, BankAccount):
            return NotImplemented

        return self.balance < account.balance

    # Add
    def __add__(self, account):

        if not isinstance(account, BankAccount):
            return NotImplemented

        return BankAccount(
            f"{self.owner} & {account.owner}",
            self.balance + account.balance
        )

    # In-place Add
    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    # Repr
    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance!r})"

    # Float
    def __float__(self):
        return float(self.balance)

    # Bool
    def __bool__(self):
        return self.is_active and self.balance > 0

    # Deposit
    def deposit(self, amount):

        if not self.is_active:
            raise ValueError("Account is blocked.")

        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")

        self.balance += amount

        self._history.append(f"Deposit: {amount}")

    # Withdraw
    def withdraw(self, amount):

        if not self.is_active:
            raise ValueError("Account is blocked.")

        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        elif amount > self.balance:
            raise ValueError("You don't have enough money.")

        self.balance -= amount

        self._history.append(f"Withdraw: {amount}")

    # Close Account
    def close_account(self):
        self.is_active = False


# ====================================
#              MAIN
# ====================================

def main():

    # 1. Create Account
    account = BankAccount("Ali", 5000)

    print("Account Information:")
    print(account)

    # 2. Deposit and Withdraw
    account.deposit(2000)
    account.withdraw(1000)

    print("\nTransaction History:")
    print(account.history)

    print("Number of Transactions:")
    print(len(account))

    print("First Transaction:")
    print(account[0])

    # 3. Test Negative Balance
    try:
        account.balance = -500

    except ValueError as e:
        print("Error:", e)

    # 4. Create Second Account
    acc2 = BankAccount("Reza", 3000)

    print("\nSecond Account:")
    print(acc2)

    # 5. Comparison
    print("\nComparison:")

    print("account == acc2:", account == acc2)

    print("account > acc2:", account > acc2)

    print("account < acc2:", account < acc2)

    # 6. Add Accounts
    acc3 = account + acc2

    print("\nNew Account:")
    print(acc3)

    # Test +=
    account += 1000

    print("\nAfter += 1000:")
    print(account)

    # 7. Close Account
    account.close_account()

    print("\nClose Account Test:")

    try:
        account.deposit(1000)

    except ValueError as e:
        print("Error:", e)

    # 8. Float
    print("\nFloat Balance:")
    print(float(account))

    # 9. Bool
    print("\nBoolean Test:")

    if account:
        print("Account is active and has balance.")

    else:
        print(
            f"is_active: {account.is_active}, "
            f"balance: {account.balance} Toman."
        )

    # 10. Repr
    print("\nRepr Test:")
    print(repr(acc2))


if __name__ == "__main__":
    main()
